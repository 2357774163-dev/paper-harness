"""构建「主谓宾」结构词典银行（语料：paper/references/ 下 2023 年前中文顶刊 PDF）。

用法：.venv/bin/python dictbank/build_dictbank.py
输出：dictbank/dictbank.jsonl（每条：原句 + 主语/谓语/宾语）
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import jieba.posseg as pseg
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "paper" / "references"
OUT = Path(__file__).resolve().parent / "dictbank.jsonl"

NOUN_FLAGS = ("n", "nr", "ns", "nt", "nz", "nrt", "ng", "r", "vn", "an", "j", "l")
VERB_FLAGS = ("v", "vd", "vn")
STOP_HEADS = {"本文", "我们", "他们", "它", "这", "那", "其", "该", "此"}
HEADER_PATTERNS = [
    re.compile(r"^\d{4}\s*年第\s*\d+\s*期$"),
    re.compile(r"^[-—–]\s*\d+\s*[-—–]$"),
    re.compile(r"^\d+$"),
]


def read_pdf_text(path: Path) -> str:
    reader = PdfReader(str(path))
    parts = []
    for page in reader.pages:
        txt = page.extract_text() or ""
        for line in txt.splitlines():
            line = line.strip()
            if not line or any(p.match(line) for p in HEADER_PATTERNS):
                continue
            parts.append(line)
    return "".join(parts)


def split_sentences(text: str) -> list[str]:
    # 先按句末标点切，再去掉过长/过短与含大量非中文的句子
    raw = re.split(r"(?<=[。！？])", text)
    out = []
    for s in raw:
        s = s.strip()
        if not (12 <= len(s) <= 160):
            continue
        cn = len(re.findall(r"[\u4e00-\u9fff]", s))
        if cn / max(len(s), 1) < 0.6:
            continue
        out.append(s)
    return out


def extract_spo(sentence: str) -> dict | None:
    """启发式抽取主谓宾：主语=首个名词性短语，谓语=其后首个动词，宾语=谓语后首个名词性短语。"""
    words = [(w.word, w.flag) for w in pseg.cut(sentence) if w.word.strip()]
    n = len(words)
    i = 0
    while i < n and not words[i][1].startswith(NOUN_FLAGS):
        i += 1
    if i >= n or words[i][0] in STOP_HEADS:
        return None
    subj = []
    while i < n and (words[i][1].startswith(NOUN_FLAGS) or words[i][1] == "u" and words[i][0] in {"的", "之"}) and len(subj) < 8:
        subj.append(words[i][0])
        i += 1
    while i < n and not words[i][1].startswith(VERB_FLAGS):
        i += 1
    if i >= n:
        return None
    verb = [words[i][0]]
    i += 1
    while i < n and words[i][1].startswith(("v", "d", "a", "p", "u")):
        if words[i][1].startswith("v") and len(verb) < 3:
            verb.append(words[i][0])
        i += 1
    obj = []
    while i < n and (words[i][1].startswith(NOUN_FLAGS) or (words[i][1] == "u" and words[i][0] in {"的", "之"})) and len(obj) < 10:
        obj.append(words[i][0])
        i += 1
    subj_s, verb_s, obj_s = "".join(subj), "".join(verb), "".join(obj)
    if not (subj_s and verb_s and obj_s) or len(obj_s) < 2:
        return None
    return {"subject": subj_s, "predicate": verb_s, "object": obj_s}


def main() -> None:
    pdfs = sorted(p for p in REF_DIR.glob("*.pdf") if re.search(r"[\u4e00-\u9fff]", p.name))
    if not pdfs:
        print("未找到中文 PDF（paper/references/ 下文件名含中文的 PDF）")
        return
    rows, n_sent = [], 0
    for pdf in pdfs:
        text = read_pdf_text(pdf)
        sents = split_sentences(text)
        n_sent += len(sents)
        for s in sents:
            spo = extract_spo(s)
            if spo:
                rows.append({"source": pdf.name, **spo, "sentence": s})
        print(f"{pdf.name}: 句子 {len(sents)}")
    with open(OUT, "w", encoding="utf-8") as f:
        for i, r in enumerate(rows, 1):
            r["id"] = i
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"语料 PDF {len(pdfs)} 篇，候选句 {n_sent}，抽取主谓宾 {len(rows)} 条 -> {OUT}")
    for r in rows[:5]:
        print("  ", r["subject"], "|", r["predicate"], "|", r["object"])


if __name__ == "__main__":
    main()
