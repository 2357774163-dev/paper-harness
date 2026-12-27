"""Harness 架构二：Plan-and-Execute。

阶段 1 规划（Planner）：先输出结构化步骤清单（JSON）。
阶段 2 执行（Executor）：逐步用 ReAct 子循环调用工具完成每一步，记录中间产物。
阶段 3 汇总（Synthesizer）：基于各步产物给出最终答案。
"""
from __future__ import annotations

import json
import re
from typing import Any

from .llm import LLMClient
from .tools import TOOL_SCHEMAS, handle_tool_call
from .transcript import Transcript

PLANNER_PROMPT = """你是一名实证研究项目的规划者。请把用户的实证任务拆解为 2–6 个可执行步骤
（简单问答 1–2 步即可；复杂复现任务 4–6 步）。
只输出一个 JSON 对象，格式：
{"steps": [{"title": "步骤标题", "goal": "这一步要做什么、用哪些文件、产出什么"}]}
要求：步骤按依赖顺序排列；复现类任务第一步必须查看工作区/数据结构，最后一步包含写出结果文件与核对关键数字。"""

EXECUTOR_PROMPT = """你是一名严谨的金融计量研究助手，正在执行多步计划中的某一步。
可用工具：list_files / read_file / write_file / grep_text / run_python。
要求：
1. 实际运行代码得到结果，不要臆造数字；只完成当前步骤，完成后停止调用工具，用简洁中文汇报关键数字或文件。
2. 探查要克制：了解字段后立即写脚本并运行；禁止反复执行相同或近似的探查代码。
3. 正确姿势是「write_file 写脚本 → run_python 运行脚本 → 读输出」；每次 run_python 都必须推进任务。
4. write_file 必须填相对路径；内容过长时分块写入，避免参数被截断。
5. 若某个工具调用失败，不要用相同参数反复重试，换一种做法。"""

SYNTH_PROMPT = """你是实证研究项目的汇总者。根据各步骤的执行记录，给出最终答案。
要求：用简洁中文；必须逐项列出任务要求核对的关键数字，并说明是否与目标一致；
不要编造未在步骤记录中出现的数字。"""


def _extract_json(text: str) -> dict:
    m = re.search(r"\{[\s\S]*\}", text)
    if not m:
        return {}
    try:
        return json.loads(m.group(0))
    except json.JSONDecodeError:
        return {}


class PlanExecuteHarness:
    name = "plan_execute"

    def __init__(self, llm: LLMClient, transcript: Transcript,
                 max_steps: int = 8, max_substeps: int = 10, max_tokens: int = 8192):
        self.llm = llm
        self.t = transcript
        self.max_steps = max_steps
        self.max_substeps = max_substeps
        self.max_tokens = max_tokens
        self.guard: dict = {}

    # ---------- 阶段 1：规划 ----------
    def _plan(self, task: str) -> list[dict]:
        self.t.phase("PLAN（规划）")
        self.t.system(PLANNER_PROMPT, "planner")
        messages = [{"role": "system", "content": PLANNER_PROMPT},
                    {"role": "user", "content": task}]
        resp = self.llm.chat(messages, tools=None, max_tokens=1500)
        self.t.assistant(resp.content, None, resp.usage)
        data = _extract_json(resp.content)
        steps = data.get("steps", []) if isinstance(data, dict) else []
        steps = steps[: self.max_steps]
        if not steps:
            steps = [{"title": "直接完成任务", "goal": task}]
        self.t.record("plan", "assistant", json.dumps(steps, ensure_ascii=False))
        return steps

    # ---------- 阶段 2：逐步执行 ----------
    def _run_step(self, task: str, steps: list[dict], idx: int, prior: list[dict]) -> str:
        step = steps[idx]
        plan_txt = "\n".join(f"{i + 1}. {s.get('title', '')} —— {s.get('goal', '')}" for i, s in enumerate(steps))
        prior_txt = "\n\n".join(f"[步骤 {p['idx']}] 产出：\n{p['output'][:1200]}" for p in prior) or "（无）"
        user_msg = (f"总任务：\n{task}\n\n完整计划：\n{plan_txt}\n\n"
                    f"已完成步骤的产出：\n{prior_txt}\n\n"
                    f"现在请执行【步骤 {idx + 1}】：{step.get('title', '')}\n目标：{step.get('goal', '')}")
        messages = [{"role": "system", "content": EXECUTOR_PROMPT},
                    {"role": "user", "content": user_msg}]
        self.t.system(EXECUTOR_PROMPT, f"executor step {idx + 1}")
        self.t.user(user_msg)
        output = ""
        last_sig: tuple | None = None
        repeat = 0
        for sub in range(1, self.max_substeps + 1):
            resp = self.llm.chat(messages, tools=TOOL_SCHEMAS, max_tokens=self.max_tokens)
            self.t.assistant(resp.content, resp.tool_calls, resp.usage)
            messages.append(resp.message())
            if not resp.tool_calls:
                output = resp.content
                break
            for tc in resp.tool_calls:
                name, raw_args, result = handle_tool_call(
                    tc, step_tag=f"plan_step{idx + 1}_sub{sub}", guard=self.guard)
                self.t.tool(name, raw_args, result)
                messages.append({"role": "tool", "tool_call_id": tc.get("id", ""), "content": result})
                sig = (name, result[:300])
                repeat = repeat + 1 if sig == last_sig else 0
                last_sig = sig
            if repeat >= 2:
                msg = "⚠️ 检测到重复探查，立即停止，基于已有信息完成本步骤并汇报。"
                self.t.record("intervention", "system", msg, {"kind": "repeat_warn"})
                messages.append({"role": "user", "content": msg})
            if repeat >= 4:
                break
        if not output:
            messages.append({"role": "user", "content": "请停止调用工具，直接汇报本步骤结果。"})
            resp = self.llm.chat(messages, tools=None, max_tokens=1200)
            self.t.assistant(resp.content, None, resp.usage)
            output = resp.content
        return output

    # ---------- 阶段 3：汇总 ----------
    def _synthesize(self, task: str, prior: list[dict]) -> str:
        self.t.phase("SYNTHESIZE（汇总）")
        self.t.system(SYNTH_PROMPT, "synthesizer")
        prior_txt = "\n\n".join(f"[步骤 {p['idx']}：{p['title']}]\n{p['output'][:2000]}" for p in prior)
        messages = [{"role": "system", "content": SYNTH_PROMPT},
                    {"role": "user", "content": f"总任务：\n{task}\n\n各步骤记录：\n{prior_txt}\n\n请给出最终答案。"}]
        resp = self.llm.chat(messages, tools=None, max_tokens=1500)
        self.t.assistant(resp.content, None, resp.usage)
        return resp.content

    def run(self, task: str, task_name: str) -> dict[str, Any]:
        self.t.user(task)
        steps = self._plan(task)
        prior: list[dict] = []
        for idx in range(len(steps)):
            self.t.phase(f"EXECUTE 步骤 {idx + 1}/{len(steps)}：{steps[idx].get('title', '')}")
            out = self._run_step(task, steps, idx, prior)
            prior.append({"idx": idx + 1, "title": steps[idx].get("title", ""), "output": out})
            self.t.record("step_output", "assistant", out, {"step": idx + 1})
        final = self._synthesize(task, prior)
        self.t.final(final)
        self.t.save_usage(self.llm.usage_totals, self.llm.cost_estimate())
        return {"harness": self.name, "final": final, "steps": len(steps), "plan": steps,
                "transcript_dir": str(self.t.dir), "usage": self.llm.usage_totals}
