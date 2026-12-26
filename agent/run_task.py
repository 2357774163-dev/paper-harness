"""Harness Agent 命令行入口。

用法：
  .venv/bin/python agent/run_task.py --harness react        --task-file agent/tasks/reproduce_empirical.md
  .venv/bin/python agent/run_task.py --harness plan_execute --task-file agent/tasks/reproduce_empirical.md
  .venv/bin/python agent/run_task.py --harness react --task "直接给任务文本"
  .venv/bin/python agent/run_task.py --selftest          # 离线 mock 自测，不消耗 API
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.config import OUTPUT_DIR, ROOT  # noqa: E402
from agent.harness_plan_execute import PlanExecuteHarness  # noqa: E402
from agent.harness_react import ReActHarness  # noqa: E402
from agent.llm import LLMClient  # noqa: E402
from agent.transcript import Transcript  # noqa: E402

HARNESSES = {"react": ReActHarness, "plan_execute": PlanExecuteHarness}


def build_task(task_file: str | None, task_text: str | None, harness: str) -> tuple[str, str]:
    if task_file:
        p = Path(task_file)
        if not p.is_absolute():
            p = ROOT / p
        text = p.read_text(encoding="utf-8")
        name = p.stem
    else:
        text = task_text or ""
        name = "adhoc"
    out_dir = OUTPUT_DIR / harness
    out_dir.mkdir(parents=True, exist_ok=True)
    text = (f"（本次运行输出目录：`agent/outputs/{harness}/`，"
            f"所有需要保存的结果文件都写到这个目录下。）\n\n" + text)
    return text, name


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--harness", choices=list(HARNESSES), default="react")
    ap.add_argument("--task-file", default=None)
    ap.add_argument("--task", default=None)
    ap.add_argument("--max-steps", type=int, default=40)
    ap.add_argument("--selftest", action="store_true", help="用 MockLLM 离线自测，不调用 API")
    args = ap.parse_args()

    if args.selftest:
        from agent.selftest import run_selftest
        return run_selftest()

    task, task_name = build_task(args.task_file, args.task, args.harness)
    llm = LLMClient()
    if not llm.api_key:
        print("未检测到 API key：请在 .env 中写入 DEEPSEEK_API_KEY=...（该文件已被 .gitignore 排除）")
        return 2
    transcript = Transcript(args.harness, task_name)
    harness = HARNESSES[args.harness](llm, transcript, max_steps=args.max_steps)
    print(f"[run] harness={args.harness} task={task_name} model={llm.model}")
    print(f"[log ] {transcript.dir}")
    result = harness.run(task, task_name)
    print("\n===== 最终答案 =====\n" + result["final"])
    print(f"\n[usage] {json.dumps(result['usage'], ensure_ascii=False)}  cost≈{llm.cost_estimate()} 元")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
