"""
AgentForge 工具系统 - 工具基类 🔧
=================================

"工欲善其事，必先利其器。"
Agent 再聪明，没有工具也只能纸上谈兵。

这个模块定义了 AgentForge 的工具接口标准。
所有工具（计算器、搜索、文件操作...）都继承 BaseTool 类。

工具系统设计理念：
  🎯 每个工具干一件事，干到最好（Unix 哲学！）
  🔌 即插即用：写好 execute 方法就能被 Agent 使用
  📋 自我描述：每个工具都有 name 和 description，Agent 能自动选择
"""

from abc import ABC, abstractmethod
from typing import Any


class BaseTool(ABC):
    """
    🔧 工具基类 —— Agent 的"瑞士军刀"

    所有工具的基类。子类需要实现：
    - name: 工具名称（Agent 通过这个名字调用你）
    - description: 工具描述（Agent 根据这个决定用不用你）
    - execute(): 干活！（这才是真本事）

    示例:
        >>> class MyTool(BaseTool):
        ...     name = "my_tool"
        ...     description = "我做一件很酷的事情"
        ...     def execute(self, **kwargs):
        ...         return "搞定！✨"
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """
        🏷️ 工具名称

        唯一标识这个工具的名字。
        Agent 通过这个名字来决定调用哪个工具。

        返回:
            str: 简短的工具名，如 "calculator", "weather"
        """
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """
        📖 工具描述

        告诉 Agent 这个工具能干什么。
        好的描述 = Agent 更准确的使用你！

        返回:
            str: 工具功能说明
        """
        pass

    @abstractmethod
    def execute(self, **kwargs) -> Any:
        """
        🚀 执行工具的核心逻辑

        这是工具的"灵魂"！在这里实现真正的功能。

        参数:
            **kwargs: 工具需要的参数

        返回:
            Any: 工具执行结果

        示例:
            >>> tool.execute(a=1, b=2)
            3
        """
        pass

    def to_dict(self) -> dict:
        """
        📋 工具的"简历"

        把工具信息格式化成字典，方便 Agent 了解你。

        返回:
            dict: 包含工具的名称、描述和参数信息
        """
        return {
            "name": self.name,
            "description": self.description,
        }

    def __repr__(self) -> str:
        return f"{self.name}(🔧) - {self.description}"
