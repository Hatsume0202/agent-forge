"""
AgentForge 多模态处理器 🎭
==========================

在 2026 年，一个只会处理文本的 AI 就像只有一只手的厨师——
能干活，但发挥不出全部实力！

这个模块让 Agent 能够处理：
  📝 文本（Text）—— 基本操作
  🖼️ 图片（Image）—— 模拟描述图片内容
  🎵 音频（Audio）—— 模拟语音转文字

所有的处理结果都统一格式，方便 Agent 进一步处理。
"""

from enum import Enum
from dataclasses import dataclass, field
from typing import Any, Optional
import base64
import json


class ModalityType(Enum):
    """
    📋 模态类型 —— Agent 的"感官"类型

    定义 Agent 能"感知"的信息类型：
    - TEXT: 文字（最基础）
    - IMAGE: 图片（视觉）
    - AUDIO: 声音（听觉）
    """
    TEXT = "text"
    IMAGE = "image"
    AUDIO = "audio"


@dataclass
class ProcessResult:
    """
    📦 多模态处理结果 —— 统一的数据包

    不管输入是文本、图片还是音频，
    处理完都打包成这个格式，方便后续处理。

    属性:
        modality (ModalityType): 输入的数据类型
        content (str): 处理后的文本内容
        metadata (dict): 额外的元数据（格式、时长、尺寸等）
        raw (Any): 原始数据（如果需要的话）
    """
    modality: ModalityType
    content: str
    metadata: dict = field(default_factory=dict)
    raw: Any = None

    def to_dict(self) -> dict:
        """转换为字典格式"""
        return {
            "modality": self.modality.value,
            "content": self.content,
            "metadata": self.metadata,
        }

    def __repr__(self) -> str:
        return f"ProcessResult({self.modality.value}, content_len={len(self.content)})"


class MultimodalProcessor:
    """
    🎭 多模态处理器 —— Agent 的"五感"

    负责处理各种类型的数据输入。
    目前是模拟实现，但接口设计可以无缝对接真实的多模态模型。

    使用方式:
        >>> processor = MultimodalProcessor()
        >>> # 处理文本
        >>> result = processor.process_text("你好，世界！")
        >>> # 处理图片（模拟）
        >>> result = processor.process_image("base64编码的图片数据...")
        >>> # 处理音频（模拟）
        >>> result = processor.process_audio("base64编码的音频数据...")
    """

    def __init__(self):
        """初始化多模态处理器 🚀"""
        self._process_count = 0

    def process_text(self, text: str, **kwargs) -> ProcessResult:
        """
        📝 处理文本输入

        文本是最基本也是最重要的模态。
        这里主要做文本清洗和基础处理。

        参数:
            text: 输入文本
            **kwargs: 额外参数（语言、编码等）

        返回:
            ProcessResult: 处理后的结果
        """
        self._process_count += 1

        if not text:
            return ProcessResult(
                modality=ModalityType.TEXT,
                content="",
                metadata={"warning": "输入文本为空"},
            )

        cleaned = text.strip()

        return ProcessResult(
            modality=ModalityType.TEXT,
            content=cleaned,
            metadata={
                "original_length": len(text),
                "cleaned_length": len(cleaned),
                "language": kwargs.get("language", "auto"),
            },
        )

    def process_image(self, image_data: str, **kwargs) -> ProcessResult:
        """
        🖼️ 处理图片输入

        模拟图片理解能力！
        实际上不是真的"看懂"图片，而是：
        1. 根据文件名或上下文生成描述
        2. 如果传入的是 base64，解码后提取元信息

        参数:
            image_data: 图片数据（base64 编码字符串或文件路径）
            **kwargs: 额外参数（文件名、格式等）

        返回:
            ProcessResult: 包含"图片描述"的处理结果
        """
        self._process_count += 1

        # 生成"模拟"描述
        filename = kwargs.get("filename", "未命名图片")
        image_format = kwargs.get("format", "未知格式")

        # 根据文件后缀或提示生成不同的描述
        descriptions = {
            ".jpg": "一张照片，色彩丰富，看起来像是实景拍摄",
            ".jpeg": "一张照片，色彩丰富，看起来像是实景拍摄",
            ".png": "一张图片，可能包含透明背景，清晰度很高",
            ".gif": "一张动图，里面包含动态画面",
            ".svg": "一张矢量图，线条清晰，适合做图标",
            ".webp": "一张 WebP 格式图片，压缩率高，加载快",
        }

        # 根据文件名推测描述
        desc = descriptions.get(".jpg")  # 默认
        for ext, d in descriptions.items():
            if filename.lower().endswith(ext):
                desc = d
                break

        # 如果提供了明确的描述信息，直接使用
        if kwargs.get("description"):
            desc = kwargs["description"]

        return ProcessResult(
            modality=ModalityType.IMAGE,
            content=f"[图片描述] {filename}: {desc}",
            metadata={
                "filename": filename,
                "format": image_format,
                "width": kwargs.get("width", 1920),
                "height": kwargs.get("height", 1080),
                "size_bytes": len(image_data) if isinstance(image_data, str) else 0,
                "analysis_type": "simulated",  # 标记为模拟分析
            },
        )

    def process_audio(self, audio_data: str, **kwargs) -> ProcessResult:
        """
        🎵 处理音频输入

        模拟语音识别和理解能力！
        实际上不是真的听懂音频，而是根据元数据生成"模拟转写"。

        参数:
            audio_data: 音频数据（base64 编码字符串或文件路径）
            **kwargs: 额外参数（时长、采样率等）

        返回:
            ProcessResult: 包含"转写文本"的处理结果
        """
        self._process_count += 1

        duration = kwargs.get("duration", 5.0)  # 默认5秒

        # 生成模拟的语音转写文本
        mock_transcriptions = [
            "嗯...让我想想，这个问题可以从几个方面来考虑。首先...",
            "好的，我明白了。我会按照你的要求来完成这个任务。",
            "今天的天气真不错，适合出去走走。不过我觉得还是先把代码写完比较好。",
            "根据我的分析，这个方案有以下几个优点：第一，效率高；第二，成本低。",
        ]

        import random
        transcription = random.choice(mock_transcriptions)

        return ProcessResult(
            modality=ModalityType.AUDIO,
            content=transcription,
            metadata={
                "duration_seconds": duration,
                "sample_rate": kwargs.get("sample_rate", 16000),
                "language": kwargs.get("language", "zh-CN"),
                "transcription_type": "simulated",
            },
        )

    def process(self, data: Any, modality: Optional[ModalityType] = None, **kwargs) -> ProcessResult:
        """
        🔀 自动检测并处理输入数据

        不想手动指定模态类型？让处理器自己判断！

        参数:
            data: 输入数据
            modality: 可选，手动指定模态类型
            **kwargs: 额外参数

        返回:
            ProcessResult: 处理结果
        """
        if modality:
            if modality == ModalityType.TEXT:
                return self.process_text(str(data), **kwargs)
            elif modality == ModalityType.IMAGE:
                return self.process_image(str(data), **kwargs)
            elif modality == ModalityType.AUDIO:
                return self.process_audio(str(data), **kwargs)

        # 智能检测：查看数据类型
        if isinstance(data, str):
            if len(data) > 100 and all(c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=" for c in data.strip()):
                # 看起来像 base64 -> 可能是图片或音频
                return self.process_image(data, **kwargs)
            # 默认当作文本
            return self.process_text(data, **kwargs)

        return ProcessResult(
            modality=ModalityType.TEXT,
            content=str(data),
            metadata={"warning": "数据类型未识别，已转为字符串"},
        )

    @property
    def total_processed(self) -> int:
        """
        📊 总共处理了多少次

        返回:
            int: 处理过的数据总数
        """
        return self._process_count

    def __repr__(self) -> str:
        return f"MultimodalProcessor(processed={self._process_count})"
