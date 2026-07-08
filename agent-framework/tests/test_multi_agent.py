"""
多智能体系统单元测试 🧪
========================
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import unittest
from agent_forge import Agent, MultiAgentSystem


class TestMultiAgentSystem(unittest.TestCase):
    """测试多智能体系统的基本功能"""

    def setUp(self):
        self.writer = Agent(name="writer", system_prompt="你是一个作家。")
        self.coder = Agent(name="coder", system_prompt="你是一个程序员。")
        self.system = MultiAgentSystem(name="测试团队")

    def test_register_agent(self):
        """注册 Agent"""
        self.system.register_agent(self.writer)
        self.assertEqual(self.system.agent_count, 1)
        self.assertIn("writer", self.system.list_agents())

    def test_register_multiple_agents(self):
        """注册多个 Agent"""
        self.system.register_agent(self.writer)
        self.system.register_agent(self.coder)
        self.assertEqual(self.system.agent_count, 2)

    def test_remove_agent(self):
        """移除 Agent"""
        self.system.register_agent(self.writer)
        self.system.remove_agent("writer")
        self.assertEqual(self.system.agent_count, 0)

    def test_get_agent(self):
        """获取 Agent"""
        self.system.register_agent(self.writer)
        agent = self.system.get_agent("writer")
        self.assertIsNotNone(agent)
        self.assertEqual(agent.name, "writer")

    def test_get_nonexistent_agent(self):
        """获取不存在的 Agent"""
        agent = self.system.get_agent("不存在")
        self.assertIsNone(agent)

    def test_delegate_task(self):
        """委派任务"""
        self.system.register_agent(self.writer)
        result = self.system.delegate_task("写一句话", "writer")
        self.assertIsInstance(result, str)
        self.assertTrue(len(result) > 0)

    def test_delegate_to_nonexistent(self):
        """委派给不存在的 Agent"""
        result = self.system.delegate_task("测试", "不存在")
        self.assertIn("不存在", result)

    def test_orchestrate_workflow(self):
        """编排工作流"""
        self.system.register_agent(self.writer, "writer")
        self.system.register_agent(self.coder, "coder")

        workflow = [
            {"agent": "writer", "task": "写一句话"},
            {"agent": "coder", "task": "写一行代码", "depends_on": "步骤0"},
        ]

        results = self.system.orchestrate(workflow)
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["agent"], "writer")
        self.assertEqual(results[1]["agent"], "coder")

    def test_broadcast(self):
        """广播任务"""
        self.system.register_agent(self.writer, "writer")
        self.system.register_agent(self.coder, "coder")

        results = self.system.broadcast("说你好")
        self.assertIn("writer", results)
        self.assertIn("coder", results)

    def test_history(self):
        """查看历史记录"""
        self.system.register_agent(self.writer, "writer")
        self.system.delegate_task("任务1", "writer")
        self.assertEqual(len(self.system.history()), 1)

    def test_total_tasks_done(self):
        """团队总任务数"""
        self.system.register_agent(self.writer, "writer")
        self.system.delegate_task("任务1", "writer")
        self.system.delegate_task("任务2", "writer")
        self.assertEqual(self.system.total_tasks_done, 2)

    def test_agent_count_on_init(self):
        """初始化时传入 Agent"""
        agents = {"writer": self.writer, "coder": self.coder}
        system = MultiAgentSystem(name="初始团队", agents=agents)
        self.assertEqual(system.agent_count, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
