"""Harness 架构一：ReAct 单循环。

模型在每一步自主决定调用哪个工具（Observation → Thought → Action），
直到不再发起工具调用、直接给出最终答案。全部消息写入 transcript。

内置三项 harness 级保护（用于避免模型陷入重复探查的退化循环）：
  1. 参数截断保护 / 重复失败拦截（见 tools.handle_tool_call）
  2. 重复结果检测：连续多次得到相同工具结果时注入干预提示，仍无进展则强制收尾
  3. 步数预算提醒：用掉一半步数时提醒模型立即进入产出阶段
"""
from __future__ import annotations

import json
from typing import Any

from .llm import LLMClient
from .tools import TOOL_SCHEMAS, handle_tool_call
from .transcript import Transcript

SYSTEM_PROMPT = """你是一名严谨的金融计量研究助手，在给定的本地工作区里完成实证任务。
你可以使用工具：list_files / read_file / write_file / grep_text / run_python。
工作方式（务必遵守）：
1. 先看规范与数据字段，但探查要克制：了解字段/口径后立即动手写代码，不要反复核对同一件事。
2. 正确姿势是「写脚本 → 运行脚本 → 读输出」：用 write_file 写出完整可复现脚本（可先写主体、再分块补全），
   再用 run_python 运行它（如 `import subprocess,sys; print(subprocess.run([sys.executable,'xxx.py'],capture_output=True,text=True).stdout)`）。
   每次 run_python 都应推进任务，禁止重复执行相同或近似的探查代码。
3. 不要臆造数字：所有数字必须由你运行代码得到；不要把论文正文中的数字直接当作自己的计算结果。
4. write_file 必须填相对路径；单个文件内容过长时拆成多次小块写入，避免参数被截断。
5. 结果必须写入任务指定的 results.json，然后读取它确认内容。
6. 全部完成后停止调用工具，用简洁中文给出最终答案，必须包含任务要求的关键数字。"""

INTERVENE_REPEAT = ("⚠️ 你已连续多次得到几乎相同的工具结果，说明在原地打转。"
                    "立即停止重复探查：下一步必须用 write_file 写出完整脚本，或直接运行计算脚本并写出 results.json。")
BUDGET_MSG = ("⏰ 步数预算提醒：已用 {used}/{total} 步。请立即进入产出阶段："
              "写脚本/运行/写 results.json，不要再做新的数据探查。")


class ReActHarness:
    name = "react"

    def __init__(self, llm: LLMClient, transcript: Transcript, max_steps: int = 30,
                 max_tokens: int = 8192):
        self.llm = llm
        self.t = transcript
        self.max_steps = max_steps
        self.max_tokens = max_tokens
        self.guard: dict = {}
        self._last_sig: tuple | None = None
        self._repeat = 0

    def _step(self, messages: list[dict], step_idx: int) -> tuple[bool, str]:
        """执行一步：调用模型并处理工具调用。返回 (是否结束, 文本)。"""
        resp = self.llm.chat(messages, tools=TOOL_SCHEMAS, max_tokens=self.max_tokens)
        self.t.assistant(resp.content, resp.tool_calls, resp.usage)
        messages.append(resp.message())
        if not resp.tool_calls:
            return True, resp.content
        for tc in resp.tool_calls:
            name, raw_args, result = handle_tool_call(tc, step_tag=f"react_{step_idx}", guard=self.guard)
            self.t.tool(name, raw_args, result)
            messages.append({"role": "tool", "tool_call_id": tc.get("id", ""), "content": result})
            sig = (name, result[:300])
            if sig == self._last_sig:
                self._repeat += 1
            else:
                self._repeat = 0
                self._last_sig = sig
        return False, ""

    def _inject(self, messages: list[dict], text: str, kind: str) -> None:
        self.t.record("intervention", "system", text, {"kind": kind})
        messages.append({"role": "user", "content": text})

    def run(self, task: str, task_name: str) -> dict[str, Any]:
        self.t.user(task)
        messages: list[dict] = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": task},
        ]
        self.t.system(SYSTEM_PROMPT, "react")
        final = ""
        steps = 0
        budget_at = max(6, self.max_steps // 2)
        for i in range(1, self.max_steps + 1):
            steps = i
            done, text = self._step(messages, i)
            if done:
                final = text
                break
            if i == budget_at:
                self._inject(messages, BUDGET_MSG.format(used=i, total=self.max_steps), "budget")
            if self._repeat == 2:
                self._inject(messages, INTERVENE_REPEAT, "repeat_warn")
            if self._repeat >= 4:
                self._inject(messages, "检测到持续重复且无进展，强制收尾。请基于当前已有信息给出最终答案并说明障碍。",
                             "repeat_abort")
                resp = self.llm.chat(messages, tools=None, max_tokens=self.max_tokens)
                self.t.assistant(resp.content, None, resp.usage)
                final = resp.content
                break
        if not final:
            messages.append({"role": "user", "content": "已达到步数上限。请不要再调用工具，直接给出最终答案。"})
            resp = self.llm.chat(messages, tools=None, max_tokens=self.max_tokens)
            self.t.assistant(resp.content, None, resp.usage)
            final = resp.content
        self.t.final(final)
        self.t.save_usage(self.llm.usage_totals, self.llm.cost_estimate())
        return {"harness": self.name, "final": final, "steps": steps,
                "transcript_dir": str(self.t.dir), "usage": self.llm.usage_totals}
