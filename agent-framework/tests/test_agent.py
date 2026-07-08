"""
Agent 单元测试 🧪
==================
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import unittest
from agent_forge import Agent
from agent_forge import MockLLM, SimpleMemory
from agent_forge.tools.builtin_tools import Calculator, WeatherTool


class TestAgentCreation(unittest.TestCase):
    """测试 Agent 的创建和基本属性"""

    def test_create_basic_agent(self):
        """最基本的 Agent 创建"""
        agent = Agent(name="测试助手")
        self.assertEqual(agent.name, "测试助手")
        self.assertEqual(agent.task_count, 0)
        self.assertIsNotNone(agent.llm)
        self.assertIsNotNone(agent.memory)
        self.assertEqual(len(agent.tools), 0)

    def test_agent_with_custom_llm(self):
        """使用自定义 LLM"""
        llm = MockLLM(personality="coder")
        agent = Agent(name="代码助手", llm=llm)
        self.assertEqual(agent.name, "代码助手")
        # 确认我们的 LLM 是 coder 人格
        self.assertEqual(agent.llm.personality, "coder")

    def test_agent_with_custom_memory(self):
        """使用自定义记忆"""
        memory = SimpleMemory(name="专属记忆")
        agent = Agent(name="记忆大师", memory=memory)
        self.assertEqual(agent.memory.name, "专属记忆")

    def test_agent_with_tools(self):
        """带工具的 Agent"""
        tools = [Calculator(), WeatherTool()]
        agent = Agent(name="工具狂魔", tools=tools)
        self.assertEqual(len(agent.tools), 2)
        self.assertIn("calculator", agent.tools)
        self.assertIn("weather", agent.tools)

    def test_register_remove_tool(self):
        """注册和移除工具"""
        agent = Agent(name="测试")
        agent.register_tool(Calculator())
        self.assertIn("calculator", agent.tools)
        agent.remove_tool("calculator")
        self.assertNotIn("calculator", agent.tools)


class TestAgentRun(unittest.TestCase):
    """测试 Agent 执行任务"""

    def setUp(self):
        self.agent = Agent(name="测试助手", system_prompt="你是一个测试助手，回答问题简洁明了。")

    def test_run_simple_task(self):
        """执行简单的对话任务"""
        result = self.agent.run("你好！")
        self.assertIsInstance(result, str)
        self.assertTrue(len(result) > 0)

    def test_run_multiple_tasks(self):
        """连续执行多个任务"""
        self.agent.run("任务1")
        self.agent.run("任务2")
        self.agent.run("任务3")
        self.assertEqual(self.agent.task_count, 3)

    def test_memory_works(self):
        """记忆功能正常"""
        self.agent.run("我叫张三")
        memories = self.agent.memory.recall("张三")
        self.assertTrue(len(memories) > 0)

    def test_reset_agent(self):
        """重置 Agent"""
        self.agent.run("你好")
        self.assertEqual(self.agent.task_count, 1)
        self.agent.reset()
        self.assertEqual(self.agent.task_count, 0)


class TestAgentWithTools(unittest.TestCase):
    """测试 Agent 使用工具"""

    def setUp(self):
        self.agent = Agent(
            name="工具测试",
            system_prompt="你是一个测试助手，会使用工具。",
            tools=[Calculator()],
        )

    def test_tool_list(self):
        """工具列表"""
        tools = self.agent.list_tools()
        self.assertIn("calculator", tools)

    def test_calculator_tool_direct(self):
        """直接使用计算器工具"""
        calc = Calculator()
        result = calc.execute(expression="1 + 1")
        self.assertIn("2", result)

    def test_weather_tool(self):
        """天气工具"""
        weather = WeatherTool()
        result = weather.execute(city="北京")
        self.assertIn("北京", result)
        self.assertIn("°C", result)


if __name__ == "__main__":
    unittest.main(verbosity=2)
