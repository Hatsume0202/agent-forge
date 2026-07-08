"""
AgentForge 模拟 LLM 🎭
======================

这个模块提供了一个"假装自己是大模型"的 MockLLM 类。
不需要 API key，不需要 GPU，不需要联网——连咖啡都不用！

通过关键词匹配 + 预设模板 + 一点点"魔法"✨，模拟出真实的 AI 对话体验。
非常适合：
  - 🏃 快速原型开发
  - 🧪 单元测试
  - 📚 学习 AI Agent 框架设计
  - 🎤 演示和路演

用法：
    >>> from agent_forge.llm.mock_llm import MockLLM
    >>> llm = MockLLM(personality="helper")
    >>> llm.generate("今天天气怎么样？")
    '☀️ 今天是个好天气！...'
"""

import random
import re
from typing import Optional
from .base import BaseLLM


class MockLLM(BaseLLM):
    """
    🎭 模拟大语言模型 —— "戏精"本精

    这个类模拟了一个真实 LLM 的行为，支持：
    - 🎯 关键词匹配响应（看起来像真的在"理解"你的问题）
    - 💭 思维链模拟（假装在认真思考）
    - 🎭 多种人格（helper / coder / critic / poet）
    - 📝 记忆关联响应（结合 SimpleMemory 使用）
    - 🔧 工具调用模拟

    参数:
        personality (str): 人格类型，可选值：
            - "helper" 🤗: 热心助人的小助手（默认）
            - "coder" 💻: 冷静的技术专家
            - "critic" 🧐: 爱挑刺的评论家
            - "poet" 🎨: 文艺诗人
        seed (int): 随机种子，固定后每次回复内容一致

    示例:
        >>> llm = MockLLM(personality="poet")
        >>> llm.generate("写一首关于代码的诗")
        '🌙 在二进制的月光下，指针轻轻跳动...'
    """

    # ==================== 预设人格 ====================
    PERSONALITIES = {
        "helper": {
            "prefix": "🤗 嗨！我是你的贴心小助手～",
            "style": "热情亲切，喜欢用表情符号，语气活泼",
            "suffix": "\n\n💡 还有什么我能帮你的吗？",
        },
        "coder": {
            "prefix": "💻 系统就绪。正在分析你的问题...",
            "style": "专业严谨，逻辑清晰，偶尔冒出一句技术黑话",
            "suffix": "\n\n---\n*以上分析基于当前代码上下文*",
        },
        "critic": {
            "prefix": "🧐 嗯，让我仔细看看...",
            "style": "一针见血，说话不留情面但很有道理",
            "suffix": "\n\n⚠️ 以上纯属个人观点，但大概率是对的。",
        },
        "poet": {
            "prefix": "🎨 月光洒落在键盘上，思绪如流水...",
            "style": "诗意盎然，喜欢用比喻和意象",
            "suffix": "\n\n✨ *轻轻地，我走了，正如我轻轻地来*",
        },
    }

    # ==================== 响应模板库 ====================
    # 关键词 → (匹配成功时的回复模板, 没匹配到时的回复模板)
    RESPONSE_TEMPLATES = {
        "你好|嗨|hello|hi": [
            "你好呀！👋 很高兴见到你！我是 AgentForge 框架中的 AI 助手，有什么可以帮你的吗？",
            "嗨！😊 今天想让我帮你做什么呢？从写代码到聊天打屁，样样都行！",
            "Hello! 🌟 我是你的 AI Agent，随时待命！",
        ],
        "天气|weather|rain|sunny": [
            "☀️ 今天天气不错！温度 22°C，湿度适中，适合出门走走～当然，也适合写代码！",
            '🌤️ 据我观察，今天的天气就像程序员的心情——大部分时间晴朗，偶尔有「乌云」(bug) 出没！',
            "🌧️ 嗯...天气预报说今天有 30% 的概率下雨，但 100% 的概率你会写出优雅的代码！",
        ],
        "代码|code|编程|python|bug": [
            "💻 说到代码我就来劲了！Python 是世界上最好的语言——别跟我说 Java，我不听！",
            '🐛 Bug？不存在的！那叫「意外特性」(unexpected feature)！让我帮你看看...',
            "✨ 写代码就像写诗，每一行都要优美。记得遵循 PEP 8，你的代码就是艺术品！",
        ],
        "名字|who|你是谁": [
            "🤖 我是 AgentForge 框架中的 AI Agent！你可以叫我小 Forge～",
            "🌟 我是 AgentForge 智能体，你的 AI 得力助手！没有 API key，全靠[yanyan]的那种 😎",
            "🎭 我是 MockLLM，一个[xijin] AI——虽然我是模拟的，但我的心是真诚的！❤️",
        ],
        "帮助|help|怎么用": [
            "📖 你需要帮助吗？我可以：\n  🔹 回答你的问题\n  🔹 写代码\n  🔹 分析数据\n  🔹 陪你聊天\n尽管问我！",
            "🆘 Help 来了！AgentForge 的用法超简单：创建 Agent → 添加工具 → 让他跑任务！就像点外卖一样简单 🛵",
        ],
        "谢谢|thanks|thank": [
            "不客气！😊 为你服务是我的荣幸～记得给 AgentForge 点个 ⭐ 哦！",
            "❤️ 我的快乐就是能帮到你！下次有问题随时找我！",
        ],
    }

    # 默认回复池（当没有关键词匹配时使用）
    FALLBACK_RESPONSES = [
        "🤔 嗯，这是个有趣的问题！让我想想...虽然我是 Mock（模拟）的，但我会尽力回答！{thinking}",
        "💭 关于这个问题，我认为可以从多个角度来看待...首先，{thinking}",
        "🔍 让我分析一下...根据我的[模拟知识库]，{thinking}",
        "🎯 好问题！虽然我是 MockLLM，但我的回答可是很认真的：{thinking}",
        "🌟 这个问题触及了本质！{thinking}",
    ]

    # 思维链模板
    THINKING_CHAINS = [
        "让我先理解一下问题的核心... 嗯，关键在于把握需求。然后我们一步步拆解，最后给出最优解！",
        "分析中... 第一步：明确问题边界。第二步：梳理已知信息。第三步：构建解决方案。搞定！💪",
        "思考过程：这个问题涉及多个维度，我们需要从系统整体角度来考量，兼顾效率与可维护性...",
        "根据我的分析，这是一个典型的[看起来复杂其实不难]的问题。让我们从最简单的部分开始...",
        "🧠 神经网络已启动！数据处理中... 模式匹配中... 结论生成中... 完成！✨",
    ]

    def __init__(self, personality: str = "helper", seed: Optional[int] = None):
        """
        创建一个 MockLLM 实例 ✨

        参数:
            personality: 人格类型，可选 "helper", "coder", "critic", "poet"
            seed: 随机种子，固定回复内容的一致性
        """
        if personality not in self.PERSONALITIES:
            raise ValueError(f"未知人格类型：{personality}。可选：{list(self.PERSONALITIES.keys())}")

        self.personality = personality
        self._persona = self.PERSONALITIES[personality]

        if seed is not None:
            random.seed(seed)

        # 对话历史
        self._conversation_history: list[dict] = []

    def generate(self, prompt: str, **kwargs) -> str:
        """
        根据输入生成响应 🎯

        处理流程：
        1. 加入"人格前缀"（让回复有独特的性格）
        2. 关键词匹配（找到最合适的回复模板）
        3. 加入"思维链"（模拟推理过程）
        4. 加入"人格后缀"（让人设更完整）

        参数:
            prompt: 输入的提示词
            **kwargs: 额外参数（如 temperature, max_tokens 等）

        返回:
            str: 生成的响应文本
        """
        # 记录到对话历史
        self._conversation_history.append({"role": "user", "content": prompt})

        # 生成响应
        response = self._build_response(prompt, **kwargs)

        # 记录响应到历史
        self._conversation_history.append({"role": "assistant", "content": response})

        return response

    def chat(self, messages: list, **kwargs) -> str:
        """
        聊天式对话接口 💬

        支持多轮对话，会参考历史消息。

        参数:
            messages: 消息列表，如 [{"role": "user", "content": "你好"}, ...]
            **kwargs: 额外参数

        返回:
            str: 回复内容
        """
        if not messages:
            return self.generate("你好", **kwargs)

        # 取最后一条用户消息作为输入
        last_user_msg = ""
        for msg in reversed(messages):
            if msg.get("role") == "user":
                last_user_msg = msg.get("content", "")
                break

        if not last_user_msg:
            return self.generate("你好", **kwargs)

        return self.generate(last_user_msg, **kwargs)

    def _build_response(self, prompt: str, **kwargs) -> str:
        """
        构建响应 —— 核心"魔法"方法 ✨

        通过关键词匹配 + 模板组合来生成"看起来像 AI 回复"的文本。
        """
        # 1. 人格前缀
        prefix = self._persona["prefix"]

        # 2. 匹配关键词并选择模板
        body = self._match_response(prompt)

        # 3. 人格后缀
        suffix = self._persona["suffix"]

        return f"{prefix}\n\n{body}{suffix}"

    def _match_response(self, prompt: str) -> str:
        """
        关键词匹配引擎 🔍

        遍历所有预设关键词，找到匹配的响应模板。
        如果匹配到多个关键词，随机选一个最"精准"的。
        """
        prompt_lower = prompt.lower()

        matched_templates = []

        for patterns_str, templates in self.RESPONSE_TEMPLATES.items():
            patterns = patterns_str.split("|")
            for pattern in patterns:
                if pattern.lower() in prompt_lower:
                    matched_templates.append(templates)
                    break

        if matched_templates:
            # 有匹配到关键词 —— 从匹配的模板中选一个
            chosen_template = random.choice(random.choice(matched_templates))
            return chosen_template

        # 没有匹配到关键词 —— 使用通用回复 + 思维链
        thinking = random.choice(self.THINKING_CHAINS)
        fallback = random.choice(self.FALLBACK_RESPONSES)
        return fallback.format(thinking=thinking)

    def reset_conversation(self):
        """
        重置对话历史 🔄

        让 Agent 忘记之前的所有对话，"重新认识"你！
        """
        self._conversation_history = []

    @property
    def conversation_length(self) -> int:
        """
        当前对话轮数 📊

        返回:
            int: 已进行的对话轮次（用户消息数）
        """
        user_msgs = [m for m in self._conversation_history if m["role"] == "user"]
        return len(user_msgs)

    def __repr__(self) -> str:
        return f"MockLLM(personality='{self.personality}', persona='{self._persona['style']}')"
