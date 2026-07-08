"""
AgentForge 工具模块 🔧
======================

Agent 的"工具箱"！
这里包含了工具基类和一系列内置工具。

工具就像 Agent 的手和脚——没有工具的 Agent 只是个"嘴强王者" 💪
"""

from .base import BaseTool
from .builtin_tools import Calculator, WeatherTool, FileReadTool, WebSearchTool

__all__ = [
    "BaseTool",
    "Calculator",
    "WeatherTool",
    "FileReadTool",
    "WebSearchTool",
]
