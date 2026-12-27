"""词典银行检索（RAG）：按关键词或相似句检索顶刊的主谓宾结构表达，用于写作阶段对照。

用法：
  .venv/bin/python dictbank/query.py --pattern "数字化转型"
  .venv/bin/python dictbank/query.py --similar "数字化转型显著提升了股票流动性" --topk 5
  .venv/bin/python dictbank/query.py --stats
"""
from __future__ import annotations

import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path

DB = Path(__file__).resolve().parent / "dictbank.jsonl"


def load() -> list[dict]:
    if not DB.exists():
        raise SystemExit("词典库尚未构建：先运行 .venv/bin/python dictbank/build_dictbank.py")
    return [json.loads(l) for l in DB.read_text(encoding="utf-8").splitlines() if l.strip()]


def bigrams(s: str) -> Counter:
    cn = re.findall(r"[\u4e00-\u9fff]+", s)
    grams = [c[i:i + 2] for c in cn for i in range(len(c) - 1)]
    return Counter(grams)


def cosine(a: Counter, b: Counter) -> float:
    if not a or not b:
        return 0.0
    common = set(a) & set(b)
    num = sum(a[k] * b[k] for k in common)
    den = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return num / den if den else 0.0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pattern", default=None, help="按关键词/正则检索原句")
    ap.add_argument("--similar", default=None, help="找与给定句子最相似的顶刊句子")
    ap.add_argument("--topk", type=int, default=5)
    ap.add_argument("--stats", action="store_true")
    args = ap.parse_args()

    rows = load()
    if args.stats or (not args.pattern and not args.similar):
        by_src = Counter(r["source"] for r in rows)
        print(f"词条总数：{len(rows)}")
        for k, v in by_src.items():
            print(f"  {k}: {v}")
        return 0

    if args.pattern:
        rx = re.compile(args.pattern)
        hits = [r for r in rows if rx.search(r["sentence"])]
        print(f"命中 {len(hits)} 条（显示前 {args.topk} 条）")
        for r in hits[: args.topk]:
            print(f"\n[{r['id']}] 主语：{r['subject']}｜谓语：{r['predicate']}｜宾语：{r['object']}")
            print(f"    原句：{r['sentence']}\n    来源：{r['source']}")
        return 0

    q = bigrams(args.similar)
    scored = sorted(((cosine(q, bigrams(r["sentence"])), r) for r in rows), key=lambda x: -x[0])
    print(f"与「{args.similar}」最相似的顶刊表达：")
    for score, r in scored[: args.topk]:
        print(f"\n  相似度 {score:.3f}  [{r['id']}] {r['subject']}｜{r['predicate']}｜{r['object']}")
        print(f"    原句：{r['sentence']}\n    来源：{r['source']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
