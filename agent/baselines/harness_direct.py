"""B1 对照 harness：单轮直接问答（无工具、无检索）。

标准「chat」harness：把问题直接交给 LLM API，一次调用得到答案。
"""
from __future__ import annotations

from ..llm import LLMClient

SYSTEM = ("你是一名金融计量研究助手。请直接、简洁地回答用户问题；"
          "如果不知道精确数字，请说明不确定，不要编造。")


class DirectHarness:
    name = "B1_direct"

    def __init__(self, llm: LLMClient):
        self.llm = llm

    def answer(self, question: str) -> str:
        resp = self.llm.chat([{"role": "system", "content": SYSTEM},
                              {"role": "user", "content": question}], max_tokens=600)
        return resp.content.strip()
