"""
AgentForge 多模态模块 🎨🔊📝
===========================

让 Agent 不仅能看懂文字，还能"看懂"图片、"听懂"音频！
这里是通往多模态世界的入口。

目前支持：
  - 📝 文本处理
  - 🖼️ 图片处理（模拟提取文字描述）
  - 🎵 音频处理（模拟语音转文字）
"""

from .processor import MultimodalProcessor, ModalityType, ProcessResult

__all__ = [
    "MultimodalProcessor",
    "ModalityType",
    "ProcessResult",
]
