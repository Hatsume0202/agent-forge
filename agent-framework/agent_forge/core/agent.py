"""
AgentForge 核心 —— Agent 基类 🤖
====================================

"Agent"（智能体）是 AgentForge 中最基本的概念。
一个 Agent 就像一个"数字员工"——它有大脑（LLM）、
有工具（Tools）、有记忆（Memory），能独立完成任务！

Agent 的工作流程：
  1. 接收任务（run）
  2. 用 LLM 理解任务
  3. 选择合适的工具执行
  4. 记忆重要信息
  5. 返回结果

用了 AgentForge，你就是"AI 老板"！👔
"""

from typing import Any, Optional
from ..llm.base import BaseLLM
from ..llm.mock_llm import MockLLM
from ..memory.base import BaseMemory
from ..memory.simple_memory import SimpleMemory
from ..tools.base import BaseTool


class Agent:
    """
    🤖 Agent 智能体 —— 你的 AI 得力干将

    Agent 是框架的核心概念，它集成了：
    - 🧠 LLM（大脑）：思考和决策
    - 🔧 Tools（工具）：执行具体操作
    - 🧠 Memory（记忆）：记住重要信息
    - 🎭 人格（Personality）：独特的性格

    参数:
        name (str): Agent 的名字 —— 给它起个好听的名字！
        system_prompt (str): 系统提示词，定义 Agent 的角色和行为准则
        llm (BaseLLM, optional): LLM 实例，默认使用 MockLLM
        memory (BaseMemory, optional): 记忆模块，默认使用 SimpleMemory
        tools (list[BaseTool], optional): 可用工具列表

    示例:
        >>> agent = Agent(
        ...     name="小助手",
        ...     system_prompt="你是一个热心的小助手",
        ... )
        >>> result = agent.run("你好！")
        >>> print(result)
        '🤗 嗨！我是你的贴心小助手～'
    """

    def __init__(
        self,
        name: str,
        system_prompt: str = "你是一个有用的 AI 助手。",
        llm: Optional[BaseLLM] = None,
        memory: Optional[BaseMemory] = None,
        tools: Optional[list[BaseTool]] = None,
    ):
        """
        初始化一个 Agent ✨
        """
        self.name = name
        self.system_prompt = system_prompt

        # LLM —— Agent 的"大脑" 🧠
        self.llm = llm or MockLLM(personality="helper")

        # 记忆 —— Agent 的"笔记本" 📝
        self.memory = memory if memory is not None else SimpleMemory(name=f"{name}_memory")

        # 工具 —— Agent 的"瑞士军刀" 🔧
        self.tools: dict[str, BaseTool] = {}
        if tools:
            for tool in tools:
                self.register_tool(tool)

        # 状态追踪
        self._task_count: int = 0

    def register_tool(self, tool: BaseTool) -> None:
        """
        🔧 给 Agent 装备一个新工具

        就像给 Agent 发了一把"新武器"！
        注册后 Agent 就能在任务中使用这个工具了。

        参数:
            tool: 要实现 BaseTool 接口的工具实例

        示例:
            >>> from agent_forge.tools.builtin_tools import Calculator
            >>> agent.register_tool(Calculator())
            ✅ 工具 calculator 已注册！
        """
        self.tools[tool.name] = tool

    def remove_tool(self, tool_name: str) -> None:
        """
        🔧 卸下 Agent 的某个工具

        参数:
            tool_name: 要移除的工具名称
        """
        if tool_name in self.tools:
            del self.tools[tool_name]

    def list_tools(self) -> list[str]:
        """
        📋 查看 Agent 拥有的所有工具

        返回:
            list[str]: 工具名称列表
        """
        return list(self.tools.keys())

    def run(self, task: str, **kwargs) -> str:
        """
        🚀 执行任务 —— Agent 的"主战场"

        这是 Agent 最核心的方法！处理流程：

        1️⃣ 用 memory 回忆相关上下文
        2️⃣ 用 LLM "思考"如何完成任务
        3️⃣ 如需工具调用，自动选择合适的工具
        4️⃣ 把结果存到记忆里
        5️⃣ 返回最终结果

        参数:
            task (str): 要执行的任务描述
            **kwargs: 额外参数

        返回:
            str: 任务的执行结果
        """
        self._task_count += 1

        # Step 1: 构建完整的提示词
        prompt = self._build_prompt(task)

        # Step 2: 让 LLM 生成响应
        response = self.llm.generate(prompt, **kwargs)

        # Step 3: 检测是否需要调用工具
        response = self._check_and_execute_tools(task, response)

        # Step 4: 把重要的信息存入记忆
        self._remember_task(task, response)

        return response

    def _build_prompt(self, task: str) -> str:
        """
        构建完整的提示词 🏗️

        把系统提示词、记忆上下文、可用工具信息
        和用户任务整合成一个完整的提示词。

        参数:
            task: 用户的任务

        返回:
            str: 整合后的完整提示词
        """
        parts = [self.system_prompt]

        # 添加记忆上下文（如果有相关记忆）
        related_memories = self.memory.recall(task, top_k=3)
        if related_memories:
            memory_context = "\n".join(
                f"  - {m['key']}: {m['value']}"
                for m in related_memories
                if m['relevance'] > 0.3
            )
            if memory_context:
                parts.append(f"\n📝 **相关记忆：**\n{memory_context}")

        # 添加可用工具信息
        if self.tools:
            tools_desc = "\n".join(
                f"  🔧 {tool.name}: {tool.description}"
                for tool in self.tools.values()
            )
            parts.append(f"\n🛠️ **可用工具：**\n{tools_desc}")
            parts.append("\n如果需要使用工具，在回答中直接说出工具名和参数即可。")

        # 添加用户任务
        parts.append(f"\n\n📋 **任务：**\n{task}")

        return "\n".join(parts)

    def _check_and_execute_tools(self, task: str, response: str) -> str:
        """
        检测并执行工具调用 🔍

        魔法般的工具匹配机制！
        三种方式匹配（按优先级）：
        1️⃣ LLM 回复中有 "tool_name(...)" 模式（精确调用）
        2️⃣ 任务文本包含工具英文名（如 "calculator"）
        3️⃣ 任务文本包含工具描述中的关键词（如 "计算", "天气"）

        参数:
            task: 原始任务
            response: LLM 的回复

        返回:
            str: 工具执行结果或原始回复
        """
        import re as _re

        task_lower = task.lower()

        for tool_name, tool in self.tools.items():
            # 方式1: 查找 "tool_name(...)" 模式的调用
            pattern = rf"{tool_name}\((.*?)\)"
            match = _re.search(pattern, response)

            if match:
                args_str = match.group(1)
                kwargs = self._parse_args(args_str)
                try:
                    result = tool.execute(**kwargs)
                    return f"🔧 我已使用 [{tool_name}] 来处理你的请求：\n\n{result}"
                except Exception as e:
                    return f"❌ 执行工具 {tool_name} 时出错：{e!s}"

        # 方式2 & 3: 基于工具名和描述关键词匹配
        for tool_name, tool in self.tools.items():
            # 构建关键词列表：工具名 + 描述中的关键词
            keywords = [tool_name.lower()]
            desc_lower = tool.description.lower()
            # 从描述中提取有意义的词汇作为关键词
            meaningful_words = ['计算', '数学', '天气', '查询', '搜索', '网络',
                                '文件', '读取', '打开', '温度', '预报',
                                '加', '减', '乘', '除', '平方', '根号',
                                '面积', '半径', '圆周', 'π', 'pi']
            for word in meaningful_words:
                if word in desc_lower:
                    keywords.append(word)

            if any(kw in task_lower for kw in keywords):
                try:
                    result = tool.execute(task)
                    return f"🔧 已使用 [{tool_name}] 来处理你的请求：\n\n{result}"
                except Exception:
                    pass

        return response

    def _parse_args(self, args_str: str) -> dict:
        """
        解析参数字符串 🧩

        把 "key1=value1, key2=value2" 格式的字符串解析成字典。

        参数:
            args_str: 参数字符串

        返回:
            dict: 解析后的参数字典
        """
        import re as _re

        kwargs = {}
        if not args_str.strip():
            return kwargs

        # 匹配 key=value 对
        pairs = _re.findall(r'(\w+)\s*=\s*["\']?([^,"\')]+)["\']?', args_str)
        for key, value in pairs:
            kwargs[key.strip()] = value.strip()

        return kwargs

    def _remember_task(self, task: str, result: str) -> None:
        """
        记住任务和结果 📝

        把重要的信息记到记忆里，方便以后回忆。

        参数:
            task: 执行的任务
            result: 执行结果
        """
        # 只记忆关键信息，防止记忆库被无关信息填满
        task_key = f"task_{self._task_count}"
        self.memory.store(task_key, {"task": task, "result": result[:100]})

        # 如果任务问到了个人信息，也记住
        if "我叫" in task or "我是" in task:
            import re as _re
            name_match = _re.search(r"(?:我叫|我是)(\w+)", task)
            if name_match:
                self.memory.store("user_name", name_match.group(1))

    def reset(self) -> None:
        """
        🔄 重置 Agent 状态

        清空记忆和任务记录，让 Agent 回到"出厂设置"。
        """
        self.memory.clear()
        self._task_count = 0
        if isinstance(self.llm, MockLLM):
            self.llm.reset_conversation()

    @property
    def task_count(self) -> int:
        """
        📊 Agent 已经完成的任务数

        返回:
            int: 已经执行的任务数量
        """
        return self._task_count

    def __repr__(self) -> str:
        tools_str = ", ".join(self.tools.keys()) if self.tools else "无"
        return (
            f"Agent(name='{self.name}', tools=[{tools_str}], "
            f"tasks_done={self._task_count})"
        )
