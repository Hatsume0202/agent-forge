"""
AgentForge 任务调度器 ⏰
========================

"时间就是金钱，效率就是生命。"

TaskScheduler 是 AgentForge 的"任务管家"，负责：
  - 📋 任务队列管理
  - ⚡ 优先级调度
  - 🔗 任务依赖管理
  - 🔄 调度周期执行

你可以把它想象成一个"AI 待办事项管理器"！

调度策略：
  - 默认按优先级排序（数字越小优先级越高）
  - 支持任务依赖（A 完成后才能执行 B）
  - 支持一次性或重复执行
"""

import heapq
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Optional, Callable
from datetime import datetime, timedelta
from .agent import Agent


class TaskStatus(Enum):
    """
    📋 任务状态枚举

    - PENDING: 等待执行（刚创建）
    - RUNNING: 正在执行（干得正欢）
    - COMPLETED: 执行完成（完美收工）
    - FAILED: 执行失败（翻车了 😅）
    - BLOCKED: 被阻塞（等大哥先做完）
    """
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    BLOCKED = "blocked"


@dataclass(order=True)
class ScheduledTask:
    """
    📋 调度任务 —— 待办事项的"高级版"

    包含任务的所有信息：
    - priority: 优先级（越小越优先）
    - description: 任务描述
    - agent: 负责执行的 Agent
    - dependencies: 依赖的任务 ID 列表
    - status: 当前状态

    参数:
        priority (int): 优先级，1 最高，数字越大优先级越低
        task_id (str): 任务唯一 ID
        description (str): 任务描述
        agent (Agent, optional): 负责执行的 Agent
        dependencies (list): 依赖的任务 ID 列表
    """
    priority: int
    task_id: str = field(compare=False)
    description: str = field(compare=False)
    agent: Optional[Agent] = field(default=None, compare=False)
    dependencies: list = field(default_factory=list, compare=False)
    status: TaskStatus = field(default=TaskStatus.PENDING, compare=False)
    result: Optional[str] = field(default=None, compare=False)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat(), compare=False)


class TaskScheduler:
    """
    ⏰ 任务调度器 —— "AI 团队的 Scrum Master"

    负责任务的排队、调度和执行。

    使用方式:
        >>> scheduler = TaskScheduler()
        >>> agent = Agent(name="打工人")
        >>>
        >>> # 添加任务
        >>> scheduler.add_task("写周报", priority=1, agent=agent)
        >>> scheduler.add_task("修 Bug", priority=2, agent=agent)
        >>>
        >>> # 执行一个调度周期
        >>> results = scheduler.run_cycle()
        >>> print(results)

    调度规则:
      1. 优先级高的任务先执行
      2. 依赖未满足的任务被阻塞
      3. 没有 Agent 的任务会被跳过
    """

    def __init__(self):
        """初始化一个空的任务调度器 🚀"""
        self._tasks: dict[str, ScheduledTask] = {}
        self._queue: list[tuple[int, str]] = []  # (priority, task_id) 堆
        self._next_id: int = 0

    def add_task(
        self,
        description: str,
        priority: int = 5,
        agent: Optional[Agent] = None,
        dependencies: Optional[list[str]] = None,
    ) -> str:
        """
        📋 添加一个任务到调度队列

        参数:
            description (str): 任务描述
            priority (int): 优先级，1~10，1 最高
            agent (Agent, optional): 负责这个任务的 Agent
            dependencies (list[str], optional): 依赖的任务 ID 列表

        返回:
            str: 任务 ID（可以用来查询或设置依赖）

        示例:
            >>> task_id = scheduler.add_task("写代码", priority=1, agent=coder)
            >>> print(f"任务已创建，ID: {task_id}")
        """
        # 生成任务 ID
        task_id = f"task_{self._next_id}"
        self._next_id += 1

        # 创建任务对象
        task = ScheduledTask(
            task_id=task_id,
            description=description,
            priority=max(1, min(10, priority)),  # 限制在 1~10
            agent=agent,
            dependencies=dependencies or [],
        )

        self._tasks[task_id] = task

        # 如果任务没有依赖，加入就绪队列
        # 如果有依赖，标记为 BLOCKED 等待解锁
        if not task.dependencies:
            heapq.heappush(self._queue, (task.priority, task_id))
        else:
            task.status = TaskStatus.BLOCKED

        return task_id

    def run_cycle(self, max_tasks: int = 5) -> list[dict]:
        """
        🔄 执行一个调度周期！

        处理队列中优先级最高的任务。
        每个周期最多执行 max_tasks 个任务。

        执行流程:
          1. 从优先级队列取出任务
          2. 检查依赖是否已满足
          3. 执行任务
          4. 检查是否有被阻塞的任务可以解锁

        参数:
            max_tasks (int): 一个周期最多执行的任务数

        返回:
            list[dict]: 执行结果列表

        示例:
            >>> results = scheduler.run_cycle(max_tasks=3)
            >>> for r in results:
            ...     print(f"{r['task_id']}: {r['result']}")
        """
        completed_tasks = []

        for _ in range(min(max_tasks, len(self._queue))):
            if not self._queue:
                break

            # 取出优先级最高的任务
            priority, task_id = heapq.heappop(self._queue)
            task = self._tasks.get(task_id)

            if task is None:
                continue

            # 检查依赖是否都已满足
            if not self._check_dependencies(task):
                task.status = TaskStatus.BLOCKED
                continue

            # 执行任务
            task.status = TaskStatus.RUNNING

            if task.agent is None:
                # 没有 Agent，返回模拟结果
                task.result = (
                    f"✅ 任务 '{task.description}' 已完成（没有指定 Agent，自动完成）"
                )
                task.status = TaskStatus.COMPLETED
            else:
                try:
                    result = task.agent.run(task.description)
                    task.result = result
                    task.status = TaskStatus.COMPLETED
                except Exception as e:
                    task.result = f"❌ 执行失败：{e!s}"
                    task.status = TaskStatus.FAILED

            completed_tasks.append({
                "task_id": task.task_id,
                "description": task.description,
                "status": task.status.value,
                "result": task.result,
            })

            # 检查是否有被阻塞的任务可以解锁
            self._unlock_blocked_tasks(task_id)

        return completed_tasks

    def _check_dependencies(self, task: ScheduledTask) -> bool:
        """
        检查任务的所有依赖是否都已完成 ✅

        参数:
            task: 要检查的任务

        返回:
            bool: 依赖是否都满足
        """
        for dep_id in task.dependencies:
            dep_task = self._tasks.get(dep_id)
            if dep_task is None:
                continue  # 依赖任务不存在，忽略
            if dep_task.status != TaskStatus.COMPLETED:
                return False  # 依赖未完成 -> 阻塞
        return True

    def _unlock_blocked_tasks(self, completed_task_id: str) -> None:
        """
        解锁依赖已满足的任务 🔓

        当一个任务完成时，检查是否有其他任务在等待它。
        如果有且其他依赖也已满足，把该任务加入就绪队列。

        参数:
            completed_task_id: 刚刚完成的任务 ID
        """
        for task_id, task in self._tasks.items():
            if task.status == TaskStatus.BLOCKED:
                if completed_task_id in task.dependencies:
                    if self._check_dependencies(task):
                        task.status = TaskStatus.PENDING
                        heapq.heappush(self._queue, (task.priority, task_id))

    def get_task(self, task_id: str) -> Optional[ScheduledTask]:
        """
        🔍 查询任务状态

        参数:
            task_id: 任务 ID

        返回:
            ScheduledTask 或 None
        """
        return self._tasks.get(task_id)

    def list_pending(self) -> list[dict]:
        """
        📋 查看所有待处理的任务

        返回:
            list[dict]: 待处理任务列表
        """
        return [
            {
                "task_id": t.task_id,
                "description": t.description,
                "priority": t.priority,
                "status": t.status.value,
                "agent": t.agent.name if t.agent else None,
            }
            for t in self._tasks.values()
            if t.status in (TaskStatus.PENDING, TaskStatus.BLOCKED)
        ]

    def list_completed(self) -> list[dict]:
        """
        ✅ 查看所有已完成的任务

        返回:
            list[dict]: 已完成任务列表
        """
        return [
            {
                "task_id": t.task_id,
                "description": t.description,
                "result": t.result,
            }
            for t in self._tasks.values()
            if t.status == TaskStatus.COMPLETED
        ]

    def cancel_task(self, task_id: str) -> bool:
        """
        🛑 取消一个待处理的任务

        参数:
            task_id: 要取消的任务 ID

        返回:
            bool: 是否成功取消
        """
        if task_id in self._tasks:
            task = self._tasks[task_id]
            if task.status == TaskStatus.PENDING:
                task.status = TaskStatus.FAILED
                return True
        return False

    @property
    def pending_count(self) -> int:
        """
        📊 等待中的任务数量

        返回:
            int: 待处理任务数
        """
        return sum(
            1 for t in self._tasks.values()
            if t.status in (TaskStatus.PENDING, TaskStatus.BLOCKED)
        )

    @property
    def completed_count(self) -> int:
        """
        ✅ 已完成的任务数量

        返回:
            int: 已完成任务数
        """
        return sum(
            1 for t in self._tasks.values()
            if t.status == TaskStatus.COMPLETED
        )

    def __repr__(self) -> str:
        return (
            f"TaskScheduler(tasks={len(self._tasks)}, "
            f"pending={self.pending_count}, "
            f"completed={self.completed_count})"
        )
