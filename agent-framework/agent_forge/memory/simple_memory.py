"""
AgentForge 简单内存记忆 🧠💾
============================

一个基于 Python 字典的"说走就走"记忆系统！
数据存在内存里，速度快但不持久——程序重启就"失忆"了。

适合：
  - 🏃 快速原型开发
  - 🧪 单次会话场景
  - 📚 学习记忆系统概念

不适合：
  - 🏭 生产环境（数据会丢！）
  - 🔄 需要跨会话持久化的场景

基本原理：
  SimpleMemory 使用一个 Python dict 来存储所有记忆。
  "回忆"功能通过关键词匹配实现——简单但有效！
"""

import re
from typing import Any, Optional
from datetime import datetime
from .base import BaseMemory


class SimpleMemory(BaseMemory):
    """
    🧠 简单记忆系统 —— "记事本"风格的记忆

    把记忆存在 Python 字典里，通过关键词匹配来"回忆"。
    简单、直接、不玩虚的！

    参数:
        name (str): 记忆库的名字，方便区分不同 Agent 的记忆

    示例:
        >>> memory = SimpleMemory(name="小助手的记忆库")
        >>> memory.store("user_name", "小明")
        >>> memory.retrieve("user_name")
        '小明'
        >>> memory.recall("名字")
        [{'key': 'user_name', 'value': '小明', 'time': '...', 'relevance': 1.0}]
    """

    def __init__(self, name: str = "default"):
        """
        初始化一个干净的记忆库 ✨

        参数:
            name: 记忆库的名字（用来区分不同 Agent 的记忆）
        """
        self.name = name
        self._storage: dict[str, Any] = {}
        self._metadata: dict[str, dict] = {}  # key -> {time, type}

    def store(self, key: str, value: Any) -> None:
        """
        📝 记住一件事！

        把信息存到记忆库里，以后随时可以回想起来。

        参数:
            key: 记忆的"文件名"，比如 "user_preference"、"last_result"
            value: 要记住的内容，可以是任何 Python 对象

        示例:
            >>> memory.store("favorite_food", "火锅 🍲")
            >>> memory.store("math_result", 42)
        """
        self._storage[key] = value
        self._metadata[key] = {
            "time": datetime.now().isoformat(),
            "type": type(value).__name__,
        }

    def retrieve(self, key: str) -> Optional[Any]:
        """
        🔍 回想特定的事情

        根据"文件名"找到之前存的内容。

        参数:
            key: 要查找的记忆标签

        返回:
            找到的内容，或者 None（"呃...我忘了"）

        示例:
            >>> memory.retrieve("favorite_food")
            '火锅 🍲'
            >>> memory.retrieve("不存在的记忆")
            None  # 🤔 我没印象...
        """
        return self._storage.get(key, None)

    def recall(self, query: str, top_k: int = 5) -> list[dict]:
        """
        🎯 "诶，上次那个...叫什么来着？"

        通过关键词模糊匹配来回忆相关记忆。
        不需要精确的键名，给个提示就行！

        参数:
            query: 回忆线索，比如 "python"、"喜欢的东西"
            top_k: 最多回忆几条

        返回:
            list[dict]: 相关记忆列表，按相关度排序，每条包含：
                - key: 记忆的键名
                - value: 记忆内容
                - time: 存储时间
                - relevance: 相关度分数 (0~1)

        示例:
            >>> memory.recall("编程语言")
            [
                {'key': 'favorite_language', 'value': 'Python', 'relevance': 0.85},
                {'key': 'last_project', 'value': 'Web 应用', 'relevance': 0.30}
            ]
        """
        query_lower = query.lower()
        query_words = set(re.findall(r'\w+', query_lower))

        scored_results = []

        for key, value in self._storage.items():
            # 计算关键词匹配得分
            key_lower = str(key).lower()
            value_str = str(value).lower()

            score = 0.0

            # 1. 键名完全匹配 -> 最高分
            if query_lower in key_lower:
                score += 0.5

            # 2. 值内容匹配
            if query_lower in value_str:
                score += 0.3

            # 3. 单词级匹配
            key_words = set(re.findall(r'\w+', key_lower))
            value_words = set(re.findall(r'\w+', value_str))

            if query_words and key_words:
                intersection = query_words & key_words
                score += len(intersection) * 0.1

            if query_words and value_words:
                intersection = query_words & value_words
                score += len(intersection) * 0.05

            if score > 0:
                metadata = self._metadata.get(key, {})
                scored_results.append({
                    "key": key,
                    "value": value,
                    "time": metadata.get("time", "unknown"),
                    "relevance": round(min(score, 1.0), 2),
                })

        # 按相关度从高到低排序
        scored_results.sort(key=lambda x: x["relevance"], reverse=True)

        return scored_results[:top_k]

    def clear(self) -> None:
        """
        🗑️ 一键清空记忆 —— "我是谁？我在哪？"

        所有记忆都会消失... 慎用！
        """
        self._storage.clear()
        self._metadata.clear()

    def stats(self) -> dict:
        """
        📊 查看记忆统计报告

        返回:
            dict: 包含记忆总数、各种统计信息
        """
        if not self._metadata:
            return {
                "name": self.name,
                "total_memories": 0,
                "memory_types": {},
            }

        type_counts = {}
        for meta in self._metadata.values():
            t = meta.get("type", "unknown")
            type_counts[t] = type_counts.get(t, 0) + 1

        return {
            "name": self.name,
            "total_memories": len(self._storage),
            "memory_types": type_counts,
        }

    def __contains__(self, key: str) -> bool:
        """检查某条记忆是否存在"""
        return key in self._storage

    def __len__(self) -> int:
        """记忆的数量"""
        return len(self._storage)

    def __repr__(self) -> str:
        return f"SimpleMemory(name='{self.name}', memories={len(self._storage)})"
