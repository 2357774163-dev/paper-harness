"""Harness 架构一：ReAct 单循环。

模型在每一步自主决定调用哪个工具（Observation → Thought → Action），
直到不再发起工具调用、直接给出最终答案。全部消息写入 transcript。
"""
from __future__ import annotations

import json
from typing import Any

from .llm import LLMClient
from .tools import TOOL_SCHEMAS, execute_tool
from .transcript import Transcript

SYSTEM_PROMPT = """你是一名严谨的金融计量研究助手，在给定的本地工作区里完成实证任务。
你可以使用工具：list_files / read_file / write_file / grep_text / run_python。
要求：
1. 先查看工作区已有文件，理解数据与代码，再动手；不要臆造数字。
2. 用 run_python 实际运行代码得到结果，把关键结果打印出来。
3. 把最终需要提交的结果写入任务指定的文件（JSON 或文本）。
4. 全部完成后，停止调用工具，用简洁中文给出最终答案，必须包含任务要求的关键数字。
5. 每次工具调用相互独立，run_python 中的变量不会保留到下一次调用。"""


def parse_args(raw: str) -> dict:
    try:
        val = json.loads(raw) if raw else {}
        return val if isinstance(val, dict) else {}
    except json.JSONDecodeError:
        return {}


class ReActHarness:
    name = "react"

    def __init__(self, llm: LLMClient, transcript: Transcript, max_steps: int = 40):
        self.llm = llm
        self.t = transcript
        self.max_steps = max_steps

    def _step(self, messages: list[dict], step_idx: int) -> tuple[bool, str]:
        """执行一步：调用模型并处理工具调用。返回 (是否结束, 文本)。"""
        resp = self.llm.chat(messages, tools=TOOL_SCHEMAS, max_tokens=2048)
        self.t.assistant(resp.content, resp.tool_calls, resp.usage)
        messages.append(resp.message())
        if not resp.tool_calls:
            return True, resp.content
        for tc in resp.tool_calls:
            fn = tc.get("function", {})
            name, raw_args = fn.get("name", ""), fn.get("arguments", "")
            result = execute_tool(name, parse_args(raw_args), step_tag=f"react_{step_idx}")
            self.t.tool(name, raw_args, result)
            messages.append({"role": "tool", "tool_call_id": tc.get("id", ""), "content": result})
        return False, ""

    def run(self, task: str, task_name: str) -> dict[str, Any]:
        self.t.user(task)
        messages: list[dict] = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": task},
        ]
        self.t.system(SYSTEM_PROMPT, "react")
        final = ""
        steps = 0
        for i in range(1, self.max_steps + 1):
            steps = i
            done, text = self._step(messages, i)
            if done:
                final = text
                break
        if not final:
            messages.append({"role": "user", "content": "已达到步数上限。请不要再调用工具，直接给出最终答案。"})
            resp = self.llm.chat(messages, tools=None, max_tokens=2048)
            self.t.assistant(resp.content, None, resp.usage)
            final = resp.content
        self.t.final(final)
        self.t.save_usage(self.llm.usage_totals, self.llm.cost_estimate())
        return {"harness": self.name, "final": final, "steps": steps,
                "transcript_dir": str(self.t.dir), "usage": self.llm.usage_totals}
