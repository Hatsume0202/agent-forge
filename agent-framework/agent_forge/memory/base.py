"""
AgentForge 记忆模块 - 基类 🧠
=============================

记忆是 Agent 的灵魂！没有记忆的 Agent 就像金鱼——只有 7 秒的"智商"🐠

这个模块定义了记忆系统的统一接口。
不管是短期记忆（今天中午吃了啥）还是长期记忆（Python 语法规则），
都得实现这些方法！

记忆系统设计理念：
  🧩 统一接口：所有记忆实现都继承 BaseMemory
  🔌 即插即用：可以在 SimpleMemory（内存）和未来更高级的实现之间自由切换
  🤝 与 Agent 无缝集成：Agent 自动使用记忆来增强对话
"""

from abc import ABC, abstractmethod
from typing import Any, Optional


class BaseMemory(ABC):
    """
    🧠 记忆接口基类 —— "记忆宫殿"的蓝图

    定义了一套完整的记忆操作接口：
    - 📝 存储记忆 (store)
    - 🔍 检索记忆 (retrieve)
    - 🎯 回忆相关记忆 (recall)
    - 🗑️ 清除记忆 (clear)
    - 📊 查看记忆统计 (stats)

    想创建自己的记忆系统？继承这个类就行了！
    """

    @abstractmethod
    def store(self, key: str, value: Any) -> None:
        """
        📝 存储一条记忆

        就像在大脑里"刻"下一个印记。
        可以存任何东西——字符串、数字、甚至整个 DataFrame！

        参数:
            key (str): 记忆的"标签"，方便以后查找
            value (Any): 要记住的内容

        示例:
            >>> memory.store("user_name", "小明")
            >>> memory.store("last_topic", "Python 异步编程")
        """
        pass

    @abstractmethod
    def retrieve(self, key: str) -> Optional[Any]:
        """
        🔍 根据键名检索记忆

        从记忆库中找到特定标签的内容。
        就像在脑海里搜索"我今天把钥匙放哪了？"

        参数:
            key (str): 要查找的记忆标签

        返回:
            Optional[Any]: 找到的记忆内容，没找到返回 None

        示例:
            >>> memory.retrieve("user_name")
            '小明'
        """
        pass

    @abstractmethod
    def recall(self, query: str, top_k: int = 5) -> list[dict]:
        """
        🎯 基于语义回忆相关记忆

        这是最"AI"的方法！不是精确匹配，而是"模糊回忆"。
        就像有人问你"昨天聊了什么有趣的"，你会自动想起相关的内容。

        参数:
            query (str): 回忆的线索/查询
            top_k (int): 返回最相关的 K 条记忆

        返回:
            list[dict]: 相关记忆列表，每条包含 key 和 value
                        格式：[{"key": "...", "value": "..."}]

        示例:
            >>> memory.recall("python")
            [{"key": "last_topic", "value": "Python 异步编程"}]
        """
        pass

    @abstractmethod
    def clear(self) -> None:
        """
        🗑️ 清除所有记忆

        一键"失忆"！慎用 —— 就像《黑衣人》里的记忆清除器 ⚡

        示例:
            >>> memory.clear()  # 我！不！记！得！了！
        """
        pass

    @abstractmethod
    def stats(self) -> dict:
        """
        📊 查看记忆统计信息

        返回记忆库的"健康检查报告"。

        返回:
            dict: 包含记忆数量、类型分布等信息

        示例:
            >>> memory.stats()
            {'total_memories': 42, 'memory_types': {...}}
        """
        pass
