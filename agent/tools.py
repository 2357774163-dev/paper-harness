"""工具层：Agent 可调用的文件与代码执行工具（限定在工作区内）。"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

from .config import ROOT, SANDBOX_DIR

MAX_OUTPUT = 6000  # 工具返回给模型的最大字符数


def _safe_path(rel: str) -> Path:
    p = (ROOT / rel).resolve()
    if not str(p).startswith(str(ROOT.resolve())):
        raise ValueError(f"路径越界：{rel}")
    return p


def _truncate(text: str, limit: int = MAX_OUTPUT) -> str:
    if len(text) <= limit:
        return text
    return text[:limit] + f"\n...[截断，共 {len(text)} 字符]"


# ---------------- 工具实现 ----------------

def list_files(path: str = ".", recursive: bool = False) -> str:
    p = _safe_path(path)
    if not p.exists():
        return f"路径不存在：{path}"
    if p.is_file():
        return f"{p.relative_to(ROOT)}  ({p.stat().st_size} bytes)"
    it = p.rglob("*") if recursive else p.iterdir()
    rows = []
    for f in sorted(it):
        if any(part in {".git", ".venv", "__pycache__"} for part in f.parts):
            continue
        rel = f.relative_to(ROOT)
        rows.append(f"{'DIR ' if f.is_dir() else 'FILE'} {rel}"
                    + ("" if f.is_dir() else f"  ({f.stat().st_size} bytes)"))
        if len(rows) >= 200:
            rows.append("...（更多文件已省略）")
            break
    return "\n".join(rows) or "(空目录)"


def read_file(path: str, start_line: int = 1, max_lines: int = 200) -> str:
    p = _safe_path(path)
    if not p.exists() or p.is_dir():
        return f"文件不存在：{path}"
    try:
        lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception as e:  # noqa: BLE001
        return f"读取失败：{e}"
    start = max(int(start_line), 1) - 1
    seg = lines[start:start + int(max_lines)]
    body = "\n".join(f"{start + i + 1}\t{l}" for i, l in enumerate(seg))
    tail = "" if start + len(seg) >= len(lines) else f"\n...[还有 {len(lines) - start - len(seg)} 行]"
    return body + tail if body else "(文件为空)"


def write_file(path: str, content: str) -> str:
    p = _safe_path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return f"已写入 {p.relative_to(ROOT)}（{len(content)} 字符）"


def grep_text(pattern: str, path: str = ".", glob: str = "") -> str:
    root = _safe_path(path)
    files = [root] if root.is_file() else sorted(root.rglob(glob or "*"))
    rx = re.compile(pattern)
    hits = []
    for f in files:
        if not f.is_file() or any(x in f.parts for x in {".git", ".venv", "__pycache__"}):
            continue
        if f.suffix not in {".py", ".md", ".txt", ".csv", ".json", ".html", ".log"}:
            continue
        try:
            for i, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if rx.search(line):
                    hits.append(f"{f.relative_to(ROOT)}:{i}: {line.strip()[:200]}")
                    if len(hits) >= 60:
                        return "\n".join(hits) + "\n...[更多命中已省略]"
        except Exception:  # noqa: BLE001
            continue
    return "\n".join(hits) or "(无匹配)"


def run_python(code: str, timeout: int = 300, step_tag: str = "step") -> str:
    """在工作区根目录用当前 Python 解释器执行代码，返回 stdout/stderr。"""
    SANDBOX_DIR.mkdir(parents=True, exist_ok=True)
    script = SANDBOX_DIR / f"{step_tag}.py"
    script.write_text(code, encoding="utf-8")
    env = {k: v for k, v in os.environ.items()
           if not any(s in k.upper() for s in ("API_KEY", "TOKEN", "SECRET", "PASSWORD"))}
    env["PYTHONIOENCODING"] = "utf-8"
    try:
        proc = subprocess.run(
            [sys.executable, str(script)], cwd=str(ROOT), env=env,
            capture_output=True, text=True, timeout=int(timeout),
        )
        out = (proc.stdout or "") + (("\n[stderr]\n" + proc.stderr) if proc.stderr else "")
        return _truncate(f"[exit={proc.returncode}]\n{out}".strip())
    except subprocess.TimeoutExpired:
        return f"[超时] 执行超过 {timeout} 秒"
    except Exception as e:  # noqa: BLE001
        return f"[执行失败] {e}"


# ---------------- 工具 schema（OpenAI function calling 格式） ----------------

TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "列出工作区某个目录下的文件（含大小）。",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "相对工作区根的路径，默认 '.'"},
                    "recursive": {"type": "boolean", "description": "是否递归，默认 false"},
                },
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "读取工作区内文本文件的指定行区间（带行号）。",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "相对路径"},
                    "start_line": {"type": "integer", "description": "起始行，从 1 开始"},
                    "max_lines": {"type": "integer", "description": "最多读取行数，默认 200"},
                },
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "把文本内容写入工作区内的文件（会覆盖同名文件、自动创建目录）。",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "相对路径"},
                    "content": {"type": "string", "description": "完整文件内容"},
                },
                "required": ["path", "content"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "grep_text",
            "description": "在工作区文本文件中按正则搜索，返回 文件:行号: 内容。",
            "parameters": {
                "type": "object",
                "properties": {
                    "pattern": {"type": "string", "description": "正则表达式"},
                    "path": {"type": "string", "description": "搜索目录或文件，默认 '.'"},
                    "glob": {"type": "string", "description": "文件名过滤，如 '*.py'"},
                },
                "required": ["pattern"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "run_python",
            "description": "在工作区根目录用项目 Python 环境执行一段 Python 代码并返回 stdout/stderr。"
                           "适合读取数据、跑回归、打印结果；每次调用相互独立（变量不保留），需把代码写完整。",
            "parameters": {
                "type": "object",
                "properties": {
                    "code": {"type": "string", "description": "完整的 Python 代码"},
                    "timeout": {"type": "integer", "description": "超时秒数，默认 300"},
                },
                "required": ["code"],
            },
        },
    },
]


def execute_tool(name: str, args: dict, step_tag: str = "step") -> str:
    """按名称分发工具调用；任何异常都转成字符串返回给模型。"""
    try:
        if name == "list_files":
            return list_files(args.get("path", "."), bool(args.get("recursive", False)))
        if name == "read_file":
            return read_file(args.get("path", ""), int(args.get("start_line", 1)),
                             int(args.get("max_lines", 200)))
        if name == "write_file":
            if not str(args.get("path", "")).strip():
                return "[参数错误] write_file 的 path 不能为空，请填写相对路径，例如 agent/outputs/react/results.json"
            return write_file(args.get("path", ""), args.get("content", ""))
        if name == "grep_text":
            return grep_text(args.get("pattern", ""), args.get("path", "."), args.get("glob", ""))
        if name == "run_python":
            return run_python(args.get("code", ""), int(args.get("timeout", 300)), step_tag=step_tag)
        return f"未知工具：{name}"
    except Exception as e:  # noqa: BLE001
        return f"[工具异常] {type(e).__name__}: {e}"


_FAIL_PREFIXES = ("[工具异常]", "[执行失败]", "[超时]", "[参数错误]", "[参数解析失败]", "[重复调用拦截]")


def handle_tool_call(tc: dict, step_tag: str, guard: dict) -> tuple[str, str, str]:
    """解析并执行一个 tool_call，带参数截断保护与重复失败拦截。

    guard: 记录 (name, raw_args) -> 连续失败次数（跨步骤共享）。
    返回 (工具名, 原始参数, 结果文本)。
    """
    fn = tc.get("function", {}) or {}
    name, raw = fn.get("name", ""), fn.get("arguments", "") or ""
    key = (name, raw)
    if guard.get(key, 0) >= 2:
        return name, raw, ("[重复调用拦截] 相同参数的调用已经失败 2 次，禁止再次重试。"
                           "请换一种做法：例如把长文件拆成多次小块 write_file，"
                           "或改用 run_python 生成文件；先向用户/任务说明当前障碍。")
    try:
        args = json.loads(raw) if raw.strip() else {}
        if not isinstance(args, dict):
            raise ValueError("arguments 不是 JSON 对象")
    except Exception:  # noqa: BLE001
        guard[key] = guard.get(key, 0) + 1
        return name, raw, ("[参数解析失败] arguments 不是合法 JSON（通常是输出被截断）。"
                           "请缩短本次写入的内容：把文件拆成 2–3 段分次 write_file 追加，"
                           "或改用 run_python 生成文件。")
    result = execute_tool(name, args, step_tag=step_tag)
    if result.startswith(_FAIL_PREFIXES):
        guard[key] = guard.get(key, 0) + 1
    else:
        guard.pop(key, None)
    return name, raw, result
