"""
AgentForge 记忆模块 🧠
=====================

记忆让 Agent 不再"金鱼脑"！
这里提供了记忆的接口和实现。

目前支持：
  - SimpleMemory: 基于内存的短期记忆（开机即用，关机即丢 😅）
  - 未来还会有 RedisMemory、FileMemory、VectorMemory...
"""

from .base import BaseMemory
from .simple_memory import SimpleMemory

__all__ = [
    "BaseMemory",
    "SimpleMemory",
]
