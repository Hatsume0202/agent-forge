"""
AgentForge 🔥 — 轻量级 Python AI 智能体框架
==============================================

    ╔══════════════════════════════════════════╗
    ║    🔥 AgentForge v0.1.0                 ║
    ║    你的 AI 智能体工厂！                   ║
    ╚══════════════════════════════════════════╝

快速开始:
    >>> from agent_forge import Agent
    >>> agent = Agent(name="小助手")
    >>> agent.run("你好！")
    '🤗 嗨！我是你的贴心小助手～'

主要特性:
    🤖  多智能体协作 (Multi-Agent)
    🎨  多模态交互 (Multimodal)
    🔧  工具调用 (Tool Use)
    ⏰  任务调度编排 (Task Scheduling)
    🧠  记忆管理 (Memory)

项目地址: https://github.com/agent-forge/agent-forge
"""

__version__ = "0.1.0"
__author__ = "AgentForge Team"

from .core.agent import Agent
from .core.multi_agent import MultiAgentSystem
from .core.task_scheduler import TaskScheduler
from .llm.mock_llm import MockLLM
from .memory.simple_memory import SimpleMemory
from .tools.builtin_tools import Calculator, WeatherTool, FileReadTool, WebSearchTool
from .multimodal.processor import MultimodalProcessor

__all__ = [
    "Agent",
    "MultiAgentSystem",
    "TaskScheduler",
    "MockLLM",
    "SimpleMemory",
    "Calculator",
    "WeatherTool",
    "FileReadTool",
    "WebSearchTool",
    "MultimodalProcessor",
]
