"""
AgentForge 多智能体编排 🎭
===========================

"一个人走得快，一群人走得远。"

多智能体系统（Multi-Agent System）是 AgentForge 的杀手锏！
它让多个 Agent 像团队一样协作：
  - 🎯 任务委派：把任务分配给最合适的 Agent
  - 🔄 工作流编排：串行或并行执行多步骤任务
  - 🤝 团队协作：Agent 之间可以传递信息和结果

适合的场景：
  - 📝 写作+编程+数据分析的团队协作
  - 🏭 复杂的多步骤流水线
  - 🤖 模拟一个"AI 公司"的各个部门
"""

from typing import Any, Optional
from .agent import Agent


class MultiAgentSystem:
    """
    🎭 多智能体系统 —— Agent 的"团队经理"

    管理一群 Agent，负责：
    - 📋 Agent 的注册和发现
    - 🎯 任务委派（Delegate）
    - 🔄 工作流编排（Orchestrate）
    - 📊 团队状态监控

    你可以把它想象成一个"AI 团队的项目经理"！

    参数:
        name (str): 团队的名字
        agents (dict[str, Agent], optional): 初始的 Agent 字典

    示例:
        >>> system = MultiAgentSystem(name="创作天团")
        >>> system.register_agent(Agent(name="写手", system_prompt="你是个作家"))
        >>> system.register_agent(Agent(name="程序员", system_prompt="你是个程序员"))
        >>> result = system.delegate_task("写一首诗", "写手")
    """

    def __init__(self, name: str = "MultiAgentSystem", agents: Optional[dict[str, Agent]] = None):
        """
        初始化多智能体系统 🚀
        """
        self.name = name
        self._agents: dict[str, Agent] = {}
        self._orchestration_history: list[dict] = []

        if agents:
            for name, agent in agents.items():
                self.register_agent(agent, name)

    def register_agent(self, agent: Agent, name: Optional[str] = None) -> None:
        """
        📋 注册一个 Agent 到团队

        把 Agent 加入你的"AI 团队"！

        参数:
            agent: 要注册的 Agent 实例
            name: 可选，覆盖 Agent 在系统中的名字

        示例:
            >>> writer = Agent(name="作家", system_prompt="你是个作家")
            >>> system.register_agent(writer)
            ✅ 作家 已加入团队！
        """
        agent_name = name or agent.name
        self._agents[agent_name] = agent

    def remove_agent(self, name: str) -> None:
        """
        👋 从团队中移除一个 Agent

        参数:
            name: 要移除的 Agent 名字
        """
        if name in self._agents:
            del self._agents[name]

    def get_agent(self, name: str) -> Optional[Agent]:
        """
        🔍 根据名字获取 Agent

        参数:
            name: Agent 的名字

        返回:
            Agent 实例，如果不存在则返回 None
        """
        return self._agents.get(name)

    def list_agents(self) -> list[str]:
        """
        📋 查看团队中所有 Agent 的名字

        返回:
            list[str]: Agent 名字列表
        """
        return list(self._agents.keys())

    def delegate_task(self, task: str, agent_name: Optional[str] = None) -> str:
        """
        🎯 将任务委派给指定的 Agent！

        这是多智能体系统最常用的方法。
        如果指定了 agent_name，任务会分配给那个 Agent。
        如果没有指定，系统会自动选择一个最合适的 Agent。

        参数:
            task (str): 要执行的任务
            agent_name (str, optional): 指定 Agent 的名字

        返回:
            str: Agent 执行任务的结果

        示例:
            >>> system.delegate_task("写一首关于代码的诗", "诗人")
            '✨ 在二进制的月光下...'
        """
        if agent_name:
            if agent_name not in self._agents:
                return f"❌ 团队中没有叫 '{agent_name}' 的 Agent！可用的有：{list(self._agents.keys())}"
            agent = self._agents[agent_name]
        else:
            # 自动选择 —— 简单的轮询或随机策略
            if not self._agents:
                return "❌ 团队中还没有任何 Agent！先注册一些吧～"
            # 默认选择第一个
            agent = list(self._agents.values())[0]
            agent_name = list(self._agents.keys())[0]

        # 记录委派历史
        self._orchestration_history.append({
            "type": "delegate",
            "agent": agent_name,
            "task": task,
        })

        return agent.run(task)

    def orchestrate(self, workflow: list[dict]) -> list[dict]:
        """
        🔄 编排多 Agent 工作流！

        这是多智能体系统的"王炸"功能！
        你可以定义一个工作流，让多个 Agent 按顺序或并行执行任务。

        工作流是一个步骤列表，每个步骤是一个字典：
        {
            "agent": "Agent 名字",       # 指定哪个 Agent 执行
            "task": "任务描述",           # 要做什么
            "depends_on": "上一步名字"    # 可选，依赖的上一步骤
        }

        参数:
            workflow (list[dict]): 工作流步骤列表

        返回:
            list[dict]: 每个步骤的执行结果列表

        示例:
            >>> workflow = [
            ...     {"agent": "研究员", "task": "搜索 AI 的最新发展"},
            ...     {"agent": "写手", "task": "把研究结果写成文章", "depends_on": "步骤0"},
            ... ]
            >>> results = system.orchestrate(workflow)
        """
        if not workflow:
            return []

        results = []
        completed = {}  # 步骤索引 -> 结果

        for i, step in enumerate(workflow):
            agent_name = step.get("agent", "")
            task = step.get("task", "")
            step_name = step.get("name", f"步骤{i}")

            # 检查依赖
            depends_on = step.get("depends_on")
            if depends_on:
                # 查找依赖的步骤结果
                dep_result = None
                for j, r in enumerate(results):
                    if r.get("step_name") == depends_on or str(j) == depends_on:
                        dep_result = r
                        break

                if dep_result:
                    # 把依赖结果添加到任务描述中
                    task = f"{task}\n\n📎 上一步结果：\n{dep_result.get('result', '')[:200]}"

            # 检查 Agent 是否存在
            if agent_name not in self._agents:
                results.append({
                    "step": i,
                    "step_name": step_name,
                    "agent": agent_name,
                    "task": task,
                    "result": f"❌ 找不到 Agent '{agent_name}'",
                })
                continue

            # 执行任务
            agent = self._agents[agent_name]
            result = agent.run(task)

            step_result = {
                "step": i,
                "step_name": step_name,
                "agent": agent_name,
                "task": task[:50] + "..." if len(task) > 50 else task,
                "result": result,
            }

            results.append(step_result)

            # 记录编排历史
            self._orchestration_history.append({
                "type": "orchestrate",
                "step": i,
                "agent": agent_name,
                "task": task,
            })

        return results

    def broadcast(self, task: str) -> dict[str, str]:
        """
        📢 向所有 Agent 广播任务

        所有 Agent 同时执行同一个任务，各自给出答案。
        适合收集多方意见或并行处理的场景。

        参数:
            task (str): 要广播的任务

        返回:
            dict[str, str]: Agent 名字 -> 执行结果
        """
        results = {}
        for name, agent in self._agents.items():
            results[name] = agent.run(f"{task}\n\n（请以 {name} 的身份回答）")
        return results

    def history(self) -> list[dict]:
        """
        📜 查看团队的工作历史

        返回:
            list[dict]: 所有委派和编排的历史记录
        """
        return self._orchestration_history.copy()

    @property
    def agent_count(self) -> int:
        """
        📊 团队规模

        返回:
            int: 团队中的 Agent 数量
        """
        return len(self._agents)

    @property
    def total_tasks_done(self) -> int:
        """
        📊 团队完成的总任务数

        返回:
            int: 所有 Agent 的任务数之和
        """
        return sum(agent.task_count for agent in self._agents.values())

    def __repr__(self) -> str:
        agents_str = ", ".join(self._agents.keys()) if self._agents else "空"
        return (
            f"MultiAgentSystem(name='{self.name}', "
            f"agents=[{agents_str}], "
            f"total_tasks={self.total_tasks_done})"
        )
