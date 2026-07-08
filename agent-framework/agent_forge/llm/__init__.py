"""
AgentForge LLM 模块 🤖
=======================

LLM（大语言模型）是 Agent 的"大脑"🧠。
这个模块提供了统一的 LLM 接口和模拟实现。

让你在没有真实 API key 的情况下也能愉快地开发 AI Agent！
"""

from .base import BaseLLM
from .mock_llm import MockLLM

__all__ = [
    "BaseLLM",
    "MockLLM",
]
