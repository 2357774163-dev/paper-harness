"""离线自测：用 MockLLMClient 验证两套 harness 的循环、工具执行与日志落盘。"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.harness_plan_execute import PlanExecuteHarness  # noqa: E402
from agent.harness_react import ReActHarness  # noqa: E402
from agent.llm import LLMResponse, MockLLMClient  # noqa: E402
from agent.transcript import Transcript  # noqa: E402


def _tc(name: str, args: dict, cid: str = "call_1") -> dict:
    return {"id": cid, "type": "function",
            "function": {"name": name, "arguments": json.dumps(args, ensure_ascii=False)}}


def run_selftest() -> int:
    task = "自测任务：用 run_python 计算 1+1 并写出结果文件。"

    # ---- ReAct：一步工具 + 一步收尾 ----
    mock_react = MockLLMClient([
        LLMResponse(tool_calls=[_tc("run_python", {"code": "print(1+1)"})]),
        LLMResponse(content="计算完成：1+1=2。"),
    ])
    t1 = Transcript("react_selftest", "mock")
    r1 = ReActHarness(mock_react, t1).run(task, "mock")
    assert "2" in r1["final"], r1
    assert (t1.dir / "transcript.jsonl").exists() and (t1.dir / "transcript.md").exists()
    assert (t1.dir / "usage.json").exists()
    lines = (t1.dir / "transcript.jsonl").read_text(encoding="utf-8").strip().splitlines()
    assert any(json.loads(l)["kind"] == "tool" and "2" in json.loads(l)["content"] for l in lines)

    # ---- Plan-Execute：规划 + 2 步执行 + 汇总 ----
    plan = json.dumps({"steps": [{"title": "列目录", "goal": "查看工作区"},
                                 {"title": "计算", "goal": "运行代码计算 1+1"}]}, ensure_ascii=False)
    mock_pe = MockLLMClient([
        LLMResponse(content=plan),                                                   # planner
        LLMResponse(tool_calls=[_tc("list_files", {"path": "agent"})]),              # step1 tool
        LLMResponse(content="已查看 agent 目录。"),                                    # step1 final
        LLMResponse(tool_calls=[_tc("run_python", {"code": "print('answer', 1+1)"})]),  # step2 tool
        LLMResponse(content="运行结果为 2。"),                                         # step2 final
        LLMResponse(content="最终答案：1+1=2。"),                                      # synth
    ])
    t2 = Transcript("plan_execute_selftest", "mock")
    r2 = PlanExecuteHarness(mock_pe, t2).run(task, "mock")
    assert r2["steps"] == 2 and "2" in r2["final"], r2
    assert (t2.dir / "transcript.md").exists()

    print("selftest OK")
    print("  react        ->", r1["transcript_dir"])
    print("  plan_execute ->", r2["transcript_dir"])
    return 0


if __name__ == "__main__":
    raise SystemExit(run_selftest())
