"""配置：读取 .env 中的 API key / base url / model，路径常量，价格表。

安全约束：API key 只从环境变量（或 .env）读取，不写入任何日志或文件。
"""
from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENT_DIR = ROOT / "agent"
LOG_DIR = ROOT / "logs" / "agent"
SANDBOX_DIR = LOG_DIR / "sandbox"
OUTPUT_DIR = AGENT_DIR / "outputs"


def _load_dotenv() -> None:
    """极简 .env 读取：KEY=VALUE，忽略注释与空行；已存在的环境变量优先。"""
    env_file = ROOT / ".env"
    if not env_file.exists():
        return
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key, val = key.strip(), val.strip().strip('"').strip("'")
        os.environ.setdefault(key, val)


_load_dotenv()


def get_llm_settings(prefix: str = "LLM") -> dict:
    """读取 LLM 配置。默认指向 DeepSeek（OpenAI 兼容接口）。

    可通过环境变量覆盖：
      LLM_API_KEY / DEEPSEEK_API_KEY  密钥
      LLM_BASE_URL                    默认 https://api.deepseek.com
      LLM_MODEL                       默认 deepseek-chat
    """
    api_key = os.environ.get(f"{prefix}_API_KEY") or os.environ.get("DEEPSEEK_API_KEY", "")
    base_url = os.environ.get(f"{prefix}_BASE_URL", "https://api.deepseek.com")
    model = os.environ.get(f"{prefix}_MODEL", "deepseek-chat")
    return {"api_key": api_key, "base_url": base_url, "model": model}


# 估算用价格（元 / 百万 token），仅用于成本对比，可按官网最新价格修改
PRICE_CNY_PER_M = {
    "deepseek-chat": {"input": 2.0, "output": 8.0},
    "deepseek-reasoner": {"input": 4.0, "output": 16.0},
}
