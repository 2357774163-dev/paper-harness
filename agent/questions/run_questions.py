"""对 50 道题逐题作答并保存结果（B 对照 / C 自建 Agent）。

用法：
  .venv/bin/python agent/questions/run_questions.py --method direct
  .venv/bin/python agent/questions/run_questions.py --method rag
  .venv/bin/python agent/questions/run_questions.py --method react
  .venv/bin/python agent/questions/run_questions.py --method plan_execute
可选：--limit N  --start K  --force（忽略已有结果重跑）
结果：agent/questions/results/{method}.json
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from agent.baselines.harness_direct import DirectHarness  # noqa: E402
from agent.baselines.harness_rag import RAGHarness  # noqa: E402
from agent.harness_plan_execute import PlanExecuteHarness  # noqa: E402
from agent.harness_react import ReActHarness  # noqa: E402
from agent.llm import LLMClient  # noqa: E402
from agent.transcript import Transcript  # noqa: E402

QDIR = Path(__file__).resolve().parent
RES = QDIR / "results"

TASK_TMPL = """请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：{question}
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", required=True, choices=["direct", "rag", "react", "plan_execute"])
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--max-steps", type=int, default=8)
    ap.add_argument("--plan-steps", type=int, default=3, help="plan_execute 每题的规划步数上限")
    ap.add_argument("--substeps", type=int, default=4, help="plan_execute 每步子循环上限")
    args = ap.parse_args()

    RES.mkdir(parents=True, exist_ok=True)
    qs = json.loads((QDIR / "questions_50.json").read_text(encoding="utf-8"))
    out_fp = RES / f"{args.method}.json"
    existing: dict[str, dict] = {}
    if out_fp.exists() and not args.force:
        existing = {r["id"]: r for r in json.loads(out_fp.read_text(encoding="utf-8"))["records"]}

    llm = LLMClient()
    if not llm.api_key:
        print("缺少 API key（.env）")
        return 2
    direct = DirectHarness(llm) if args.method == "direct" else None
    rag = RAGHarness(llm) if args.method == "rag" else None

    sel = qs[args.start:]
    if args.limit:
        sel = sel[: args.limit]
    t0 = time.time()
    for q in sel:
        qid = q["id"]
        if qid in existing and not args.force:
            print(f"[skip] {qid}")
            continue
        u0 = dict(llm.usage_totals)
        transcript_dir = None
        try:
            if args.method == "direct":
                ans = direct.answer(q["question"])
            elif args.method == "rag":
                ans = rag.answer(q["question"])
            elif args.method == "react":
                t = Transcript("react", f"question_{qid}")
                ans = ReActHarness(llm, t, max_steps=args.max_steps).run(
                    TASK_TMPL.format(question=q["question"]), f"question_{qid}")["final"]
                transcript_dir = str(t.dir)
            else:
                t = Transcript("plan_execute", f"question_{qid}")
                ans = PlanExecuteHarness(llm, t, max_steps=args.plan_steps, max_substeps=args.substeps).run(
                    TASK_TMPL.format(question=q["question"]), f"question_{qid}")["final"]
                transcript_dir = str(t.dir)
        except Exception as e:  # noqa: BLE001
            ans = f"[运行失败] {type(e).__name__}: {e}"
        du = {k: llm.usage_totals[k] - u0.get(k, 0) for k in ("prompt_tokens", "completion_tokens", "total_tokens", "calls")}
        rec = {"id": qid, "question": q["question"], "answer": ans, "usage": du,
               "transcript_dir": transcript_dir, "time": time.strftime("%H:%M:%S")}
        existing[qid] = rec
        payload = {"method": args.method, "model": llm.model, "records": [existing[k] for k in sorted(existing)],
                   "usage_total": llm.usage_totals, "cost_cny_estimate": llm.cost_estimate()}
        out_fp.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[{qid}] {rec['answer'][:70].replace(chr(10), ' ')}  (calls={du['calls']}, {rec['time']})")
    print(f"完成 {len(sel)} 题，用时 {time.time() - t0:.0f}s，累计 {llm.usage_totals['calls']} 次调用，"
          f"估算成本 {llm.cost_estimate()} 元 -> {out_fp}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
