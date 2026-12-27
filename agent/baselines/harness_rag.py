"""B2 对照 harness：检索增强问答（RAG，单轮）。

标准「RAG」harness：先按问题关键词从论文文本（paper/论文.md、paper/研究设计.md）检索最相关段落，
拼入 prompt 后一次调用 LLM API 回答。不执行代码、不读数据文件。
"""
from __future__ import annotations

import re

from ..config import ROOT
from ..llm import LLMClient

SYSTEM = ("你是一名金融计量研究助手。请仅根据提供的资料回答问题；"
          "资料中没有的数字，请明确说明无法从资料中得到，不要编造。")

DOCS = ["paper/论文.md", "paper/研究设计.md"]


def _chunks() -> list[str]:
    chunks: list[str] = []
    for rel in DOCS:
        text = (ROOT / rel).read_text(encoding="utf-8")
        for para in re.split(r"\n\s*\n", text):
            para = para.strip()
            if len(para) >= 20:
                chunks.append(para[:1200])
    return chunks


def _tokens(s: str) -> set[str]:
    # 中文按 2-gram，英文/数字按词
    cn = re.findall(r"[\u4e00-\u9fff]+", s)
    grams = {c[i:i + 2] for c in cn for i in range(len(c) - 1)}
    en = {w.lower() for w in re.findall(r"[A-Za-z0-9\.\-]+", s)}
    return grams | en


class RAGHarness:
    name = "B2_rag"

    def __init__(self, llm: LLMClient, top_k: int = 3):
        self.llm = llm
        self.top_k = top_k
        self.corpus = _chunks()
        self.doc_tokens = [_tokens(c) for c in self.corpus]

    def retrieve(self, question: str) -> list[str]:
        q = _tokens(question)
        scored = sorted(((len(q & dt), i) for i, dt in enumerate(self.doc_tokens)), reverse=True)
        return [self.corpus[i] for s, i in scored[: self.top_k] if s > 0]

    def answer(self, question: str) -> str:
        ctx = "\n\n".join(f"【资料 {i + 1}】{c}" for i, c in enumerate(self.retrieve(question))) or "（未检索到相关资料）"
        prompt = f"资料：\n{ctx}\n\n问题：{question}\n请根据资料简洁回答。"
        resp = self.llm.chat([{"role": "system", "content": SYSTEM},
                              {"role": "user", "content": prompt}], max_tokens=600)
        return resp.content.strip()
