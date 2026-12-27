"""对作答结果按 A 标准答案与评分规则打分（LLM 评审，temperature=0）。

用法：
  .venv/bin/python agent/questions/score_answers.py --method direct rag react plan_execute
输出：agent/questions/results/{method}_scored.json 与 agent/questions/results/score_summary.md
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from agent.llm import LLMClient  # noqa: E402

QDIR = Path(__file__).resolve().parent
RES = QDIR / "results"

JUDGE_SYS = """你是严格的评分员。请对照「A 标准答案」与「评分规则」给「待评答案」打分。
只输出一个 JSON 对象：{"score": 0到5的整数, "reason": "不超过30字的理由"}。
评分要点：
- 数值题：关键数值与标准答案一致（相对误差≤1%）给 5 分；方向/量级对但数值偏差给 2–3 分；答错或未答给 0–1 分。
- 文本题：答全全部要点给 5 分；缺 1 个要点给 3 分；缺 2 个及以上或方向错误给 0–2 分。
- 不要因为答案更长而加分；以标准答案的要点为准。"""


def judge(llm: LLMClient, q: dict, answer: str) -> dict:
    user = (f"题目：{q['question']}\n\nA 标准答案：{q['answer']}\n\n评分规则：{q['scoring']}\n\n"
            f"待评答案：{answer[:2000]}")
    resp = llm.chat([{"role": "system", "content": JUDGE_SYS}, {"role": "user", "content": user}],
                    max_tokens=200)
    m = re.search(r"\{[\s\S]*\}", resp.content)
    try:
        data = json.loads(m.group(0)) if m else {}
    except json.JSONDecodeError:
        data = {}
    score = data.get("score", 0)
    try:
        score = max(0, min(5, int(round(float(score)))))
    except (TypeError, ValueError):
        score = 0
    return {"score": score, "reason": str(data.get("reason", ""))[:80]}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", nargs="+", required=True)
    ap.add_argument("--force", action="store_true", help="忽略已有评分文件，重新评分")
    args = ap.parse_args()
    qs = {q["id"]: q for q in json.loads((QDIR / "questions_50.json").read_text(encoding="utf-8"))}
    llm = LLMClient()
    summary_rows = []
    for method in args.method:
        fp = RES / f"{method}.json"
        if not fp.exists():
            print(f"跳过 {method}：未找到 {fp}")
            continue
        payload = json.loads(fp.read_text(encoding="utf-8"))
        cached = RES / f"{method}_scored.json"
        if cached.exists() and not args.force and len(json.loads(cached.read_text(encoding="utf-8")).get("records", [])) == len(payload["records"]):
            out = json.loads(cached.read_text(encoding="utf-8"))
            # 用逐题 usage 重算成本（跨多次运行累计更准确）
            out["cost_cny_estimate"] = round(sum(
                r.get("usage", {}).get("prompt_tokens", 0) / 1e6 * 2.0
                + r.get("usage", {}).get("completion_tokens", 0) / 1e6 * 8.0
                for r in out["records"]), 4)
            out["total_tokens"] = sum(r.get("usage", {}).get("total_tokens", 0) for r in out["records"])
            summary_rows.append(out)
            print(f"{method}: 复用已有评分 {out['total']}/{out['max']}（均分 {out['mean']}）成本≈{out['cost_cny_estimate']} 元")
            continue
        scored = []
        for rec in payload["records"]:
            q = qs[rec["id"]]
            j = judge(llm, q, rec["answer"])
            scored.append({**rec, "category": q["category"], "score": j["score"], "reason": j["reason"]})
            print(f"  {method} {rec['id']} -> {j['score']} 分  {j['reason']}")
        total = sum(s["score"] for s in scored)
        full = 5 * len(scored)
        by_cat: dict[str, list[int]] = {}
        for s in scored:
            by_cat.setdefault(s["category"], []).append(s["score"])
        out = {"method": method, "model": payload.get("model"), "total": total, "max": full,
               "mean": round(total / max(len(scored), 1), 3),
               "by_category": {k: round(sum(v) / len(v), 2) for k, v in by_cat.items()},
               "usage_total": payload.get("usage_total"), "cost_cny_estimate": payload.get("cost_cny_estimate"),
               "records": scored}
        (RES / f"{method}_scored.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
        summary_rows.append(out)
        print(f"{method}: {total}/{full}（均分 {out['mean']}）成本≈{out['cost_cny_estimate']} 元")

    lines = ["# 50 题评分汇总\n",
             "| 方法 | 总分 | 均分 | tokens | 成本(元) | " + " | ".join(next(iter(summary_rows))["by_category"]) + " |",
             "|---|---:|---:|---:|---:|" + "---:|" * len(next(iter(summary_rows))["by_category"])]
    for o in summary_rows:
        cats = " | ".join(str(o["by_category"].get(c, "")) for c in next(iter(summary_rows))["by_category"])
        lines.append(f"| {o['method']} | {o['total']}/{o['max']} | {o['mean']} | {o.get('total_tokens', '')} | "
                     f"{o['cost_cny_estimate']} | {cats} |")
    (RES / "score_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\n汇总已写入 {RES / 'score_summary.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
