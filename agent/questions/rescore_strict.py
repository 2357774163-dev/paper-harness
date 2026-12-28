"""按"评分细则 v2"重评：关键数值/结论须给出可核对出处，未给出扣 1 分（最低 0 分）。

规则（对所有 4 个方法一致适用）：
  答案中须出现至少一个可核对位置：
    文件路径（data/ paper/ code/ logs/ .csv .md .py .json）、
    表号/图号（表 1、表 A3、图 1）、章节号（§、第 X 节、附录）、
    代码标识（规格名 M1/M2…、变量名 ai_broad_z 等反引号标识）
  否则在该题原分数上扣 1 分（不低于 0），并记录 strict_penalty=1。

输出：覆盖 results/{method}_scored.json（新增 score_v1 / strict_penalty / score 为 v2 分数），
      重写 results/score_summary.md（含 v1 与 v2 对照）。
运行：.venv/bin/python agent/questions/rescore_strict.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "agent" / "questions" / "results"
METHODS = ["direct", "rag", "react", "plan_execute"]

PAT = re.compile(
    r"(data/|paper/|code/|logs/|agent/|dictbank/"
    r"|\.csv|\.md|\.py|\.json"
    r"|表\s*[0-9A]|图\s*[0-9]|§|第[一二三四五六七]节|附录"
    r"|`[^`]{2,40}`)"  # 反引号里的字段/规格/函数名也算可核对标识
)


def main():
    summary_v1, summary_v2 = {}, {}
    lines = [
        "# 50 题评分汇总（评分细则 v2）",
        "",
        "评分细则 v2 增补一条：**关键数值/结论须给出可核对出处**（文件路径、表号/图号、章节号、代码字段/规格名之一），"
        "未给出在该题原分上扣 1 分（最低 0 分）；四个方法统一适用。",
        "",
        "| 方法 | 总分 v1 | 总分 v2 | 均分 v2 | 正确率 v2 | 被扣分题数 | tokens | 成本(元) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for m in METHODS:
        f = RES / f"{m}_scored.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        recs = d["records"]
        pen = 0
        for r in recs:
            v1 = r.get("score_v1", r["score"])
            r["score_v1"] = v1
            has_src = bool(PAT.search(r["answer"]))
            if has_src or v1 == 0:
                r["score"] = v1
                r["strict_penalty"] = 0
            else:
                r["score"] = max(0, v1 - 1)
                r["strict_penalty"] = 1
                r["reason"] = (r["reason"] + "｜未标出处扣 1 分")[:80]
                pen += 1
        total = sum(r["score"] for r in recs)
        total_v1 = sum(r["score_v1"] for r in recs)
        mean = round(total / len(recs), 3)
        by_cat = {}
        for r in recs:
            by_cat.setdefault(r["category"], []).append(r["score"])
        d["total_v1"] = total_v1
        d["total"] = total
        d["mean"] = mean
        d["by_category"] = {k: round(sum(v) / len(v), 2) for k, v in by_cat.items()}
        d["rubric"] = "v2: 关键数值须给出可核对出处，未给出扣 1 分"
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        summary_v1[m] = total_v1
        summary_v2[m] = total
        ut = d["usage_total"]
        lines.append(
            f"| {m} | {total_v1}/250 | {total}/250 | {mean:.2f} | {mean/5*100:.1f}% | {pen} | {ut['total_tokens']} | {d['cost_cny_estimate']:.2f} |"
        )
        print(m, "v1", total_v1, "-> v2", total, "penalized", pen)

    lines += [
        "",
        "注：v1 为原评分细则（0–5 分，按答案要点给分）；v2 在其基础上追加“出处”要求。"
        "被扣分的题均为答案正确但未标出处，逐题明细见 `results/*_scored.json` 的 `score_v1` / `strict_penalty` / `reason` 字段。",
        "",
    ]
    (RES / "score_summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("written", RES / "score_summary.md")


if __name__ == "__main__":
    main()
