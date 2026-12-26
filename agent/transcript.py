"""对话记录与 log file 输出：每条消息同时写 JSONL（机器可读）与 Markdown（人可读）。"""
from __future__ import annotations

import json
import re
import time
from datetime import datetime
from pathlib import Path

from .config import LOG_DIR

_KEY_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9_\-]{8,}"),
    re.compile(r"(?i)(api[_-]?key\s*[=:]\s*)[\"']?[A-Za-z0-9_\-\.]{8,}"),
    re.compile(r"(?i)(authorization\s*:\s*bearer\s+)[A-Za-z0-9_\-\.]{8,}"),
]


def redact(text: str) -> str:
    """把可能出现的 key 形态字符串脱敏（双保险：正常情况 key 根本不会进入日志）。"""
    for rx in _KEY_PATTERNS:
        text = rx.sub(lambda m: (m.group(1) if m.lastindex else "") + "<REDACTED>", text)
    return text


class Transcript:
    """记录一次运行的完整对话与工具日志。"""

    def __init__(self, harness: str, task_name: str, run_id: str | None = None):
        ts = run_id or datetime.now().strftime("%Y%m%d_%H%M%S")
        self.harness = harness
        self.task_name = task_name
        self.dir = LOG_DIR / f"{harness}_{task_name}_{ts}"
        self.dir.mkdir(parents=True, exist_ok=True)
        self.jsonl_path = self.dir / "transcript.jsonl"
        self.md_path = self.dir / "transcript.md"
        self.log_path = self.dir / "run.log"
        self._seq = 0
        self._write_md(f"# Harness 对话记录：{harness} / {task_name}\n\n"
                       f"- 时间：{datetime.now().isoformat(timespec='seconds')}\n"
                       f"- harness：`{harness}`\n- task：`{task_name}`\n\n---\n")
        self.log("RUN", f"start harness={harness} task={task_name}")

    # ---------- 底层写入 ----------
    def _write_md(self, text: str) -> None:
        with open(self.md_path, "a", encoding="utf-8") as f:
            f.write(text)

    def _append_jsonl(self, rec: dict) -> None:
        with open(self.jsonl_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # ---------- 对外接口 ----------
    def log(self, level: str, msg: str) -> None:
        line = f"[{datetime.now().strftime('%H:%M:%S')}] [{level}] {redact(msg)}"
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(line + "\n")

    def record(self, kind: str, role: str, content: str, extra: dict | None = None) -> None:
        self._seq += 1
        rec = {"seq": self._seq, "time": datetime.now().isoformat(timespec="seconds"),
               "kind": kind, "role": role, "content": redact(content), **(extra or {})}
        self._append_jsonl(rec)
        self.log(kind, f"role={role} len={len(content)}")

    def user(self, content: str) -> None:
        self.record("user", "user", content)
        self._write_md(f"\n## [{self._seq}] 用户任务\n\n{redact(content)}\n")

    def system(self, content: str, label: str = "system") -> None:
        self.record("system", "system", content)
        self._write_md(f"\n### [{self._seq}] 系统提示（{label}）\n\n```text\n{redact(content)}\n```\n")

    def assistant(self, content: str, tool_calls: list[dict] | None = None, usage: dict | None = None) -> None:
        self.record("assistant", "assistant", content, {"tool_calls": tool_calls or [], "usage": usage or {}})
        body = content if content.strip() else "（无文本，发起工具调用）"
        md = f"\n## [{self._seq}] 助手\n\n{redact(body)}\n"
        for tc in tool_calls or []:
            fn = tc.get("function", {})
            args = fn.get("arguments", "")
            md += f"\n- 工具调用 `{fn.get('name')}`：\n\n```json\n{redact(args)}\n```\n"
        self._write_md(md)

    def tool(self, name: str, args: str, result: str) -> None:
        self.record("tool", "tool", result, {"name": name, "args": redact(args)})
        self._write_md(f"\n### [{self._seq}] 工具返回 `{name}`\n\n```text\n{redact(result)}\n```\n")

    def phase(self, name: str) -> None:
        self.record("phase", "system", name)
        self._write_md(f"\n---\n\n# 阶段：{name}\n")

    def final(self, content: str) -> None:
        self.record("final", "assistant", content)
        self._write_md(f"\n---\n\n## 最终答案\n\n{redact(content)}\n")
        (self.dir / "final_answer.md").write_text(redact(content), encoding="utf-8")

    def save_usage(self, usage: dict, cost: float) -> None:
        payload = {"harness": self.harness, "task": self.task_name, "usage": usage,
                   "cost_cny_estimate": cost, "finished_at": datetime.now().isoformat(timespec="seconds")}
        (self.dir / "usage.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        self.log("USAGE", json.dumps(payload, ensure_ascii=False))
