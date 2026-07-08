"""
AgentForge LLM 接口基类 🤖
====================================

所有 LLM 实现的抽象基类。想接入真实的大模型？
继承这个类，实现 generate() 方法就行啦！

就像一个"万能插头"——不管背后是 GPT、Claude 还是文心一言，
都在 AgentForge 里用同一套方式调用 ✨
"""

from abc import ABC, abstractmethod
from typing import Optional


class BaseLLM(ABC):
    """
    🧠 大语言模型抽象基类

    这是 AgentForge 和外部 LLM 之间的"翻译官"。
    所有 LLM 实现都必须继承这个类，并实现 generate 方法。

    使用方式：
        >>> class MyLLM(BaseLLM):
        ...     def generate(self, prompt, **kwargs):
        ...         return "你好！我是你的 AI 助手～"
    """

    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        """
        🎯 生成响应的核心方法

        参数:
            prompt (str): 输入给模型的提示词
            **kwargs: 额外的生成参数（温度、最大长度等）

        返回:
            str: 模型生成的响应文本

        子类必须实现这个方法！别偷懒哦 😉
        """
        pass

    @abstractmethod
    def chat(self, messages: list, **kwargs) -> str:
        """
        💬 聊天式对话接口

        参数:
            messages (list): 消息列表，格式为 [{"role": "user", "content": "你好"}, ...]
            **kwargs: 额外的生成参数

        返回:
            str: 模型生成的回复

        支持多轮对话的模型请实现这个方法来获得更自然的对话体验～
        """
        pass
