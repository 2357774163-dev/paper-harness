"""大模型 API 调用层（OpenAI 兼容 chat/completions 协议）。

- 只依赖标准库 urllib，支持 DeepSeek / 智谱 GLM / Moonshot 等 OpenAI 兼容接口
- 支持 function calling（tools）
- 记录每次调用的 token 用量，估算成本
- 对日志做 key 脱敏
"""
from __future__ import annotations

import json
import ssl
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from typing import Any

from .config import PRICE_CNY_PER_M, get_llm_settings


def _ssl_context() -> ssl.SSLContext:
    """优先用 certifi 根证书（系统 Python 默认证书库可能不完整）。"""
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:  # noqa: BLE001
        return ssl.create_default_context()


@dataclass
class LLMResponse:
    content: str = ""
    tool_calls: list[dict] = field(default_factory=list)
    usage: dict = field(default_factory=dict)
    finish_reason: str = ""
    latency_s: float = 0.0

    def message(self) -> dict:
        msg: dict[str, Any] = {"role": "assistant", "content": self.content}
        if self.tool_calls:
            msg["tool_calls"] = self.tool_calls
        return msg


class LLMClient:
    """OpenAI 兼容接口的薄封装。"""

    def __init__(self, api_key: str | None = None, base_url: str | None = None,
                 model: str | None = None, timeout: int = 120, max_retries: int = 3):
        s = get_llm_settings()
        self.api_key = api_key if api_key is not None else s["api_key"]
        self.base_url = (base_url or s["base_url"]).rstrip("/")
        self.model = model or s["model"]
        self.timeout = timeout
        self.max_retries = max_retries
        self._ssl = _ssl_context()
        self.usage_totals = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0, "calls": 0}
        self.call_log: list[dict] = []

    # ---------- 内部：HTTP ----------
    def _endpoint(self) -> str:
        base = self.base_url
        if base.endswith("/chat/completions"):
            return base
        if base.endswith("/v4") or base.endswith("/v1"):
            return base + "/chat/completions"
        return base + "/chat/completions"

    def _post(self, payload: dict) -> dict:
        if not self.api_key:
            raise RuntimeError("缺少 API key：请在 .env 中设置 DEEPSEEK_API_KEY（或 LLM_API_KEY），不要写入代码。")
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(
            self._endpoint(), data=data, method="POST",
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.api_key}"},
        )
        last_err: Exception | None = None
        for attempt in range(1, self.max_retries + 1):
            try:
                with urllib.request.urlopen(req, timeout=self.timeout, context=self._ssl) as resp:
                    return json.loads(resp.read().decode("utf-8"))
            except urllib.error.HTTPError as e:
                body = e.read().decode("utf-8", "ignore")[:500]
                last_err = RuntimeError(f"HTTP {e.code}: {body}")
                # 429 / 5xx 重试，4xx 直接失败
                if e.code not in (429, 500, 502, 503, 504):
                    raise last_err
            except (urllib.error.URLError, TimeoutError) as e:
                last_err = e
            time.sleep(min(2 ** attempt, 10))
        raise RuntimeError(f"LLM 调用失败（重试 {self.max_retries} 次）: {last_err}")

    # ---------- 对外 ----------
    def chat(self, messages: list[dict], tools: list[dict] | None = None,
             temperature: float = 0.0, max_tokens: int = 2048, **kwargs) -> LLMResponse:
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        if tools:
            payload["tools"] = tools
            payload["tool_choice"] = kwargs.pop("tool_choice", "auto")
        payload.update(kwargs)

        t0 = time.time()
        raw = self._post(payload)
        latency = time.time() - t0
        choice = raw["choices"][0]
        msg = choice.get("message", {})
        resp = LLMResponse(
            content=msg.get("content") or "",
            tool_calls=msg.get("tool_calls") or [],
            usage=raw.get("usage", {}),
            finish_reason=choice.get("finish_reason", ""),
            latency_s=round(latency, 2),
        )
        for k in ("prompt_tokens", "completion_tokens", "total_tokens"):
            self.usage_totals[k] += int(resp.usage.get(k, 0) or 0)
        self.usage_totals["calls"] += 1
        self.call_log.append({"model": self.model, "usage": resp.usage, "latency_s": resp.latency_s})
        return resp

    def cost_estimate(self) -> float:
        p = PRICE_CNY_PER_M.get(self.model, {"input": 0.0, "output": 0.0})
        return round(self.usage_totals["prompt_tokens"] / 1e6 * p["input"]
                     + self.usage_totals["completion_tokens"] / 1e6 * p["output"], 4)


class MockLLMClient(LLMClient):
    """离线自测用的脚本化 LLM：按顺序返回预设响应，不发起网络请求。"""

    def __init__(self, script: list[LLMResponse] | None = None):
        super().__init__(api_key="mock", base_url="http://mock", model="mock")
        self.script = list(script or [])
        self.seen: list[list[dict]] = []

    def chat(self, messages, tools=None, temperature=0.0, max_tokens=2048, **kwargs) -> LLMResponse:
        self.seen.append(messages)
        resp = self.script.pop(0) if self.script else LLMResponse(content="（mock）完成")
        self.usage_totals["calls"] += 1
        return resp
