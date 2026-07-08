"""
工具单元测试 🧪
===============
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import unittest
from agent_forge.tools.builtin_tools import Calculator, WeatherTool, FileReadTool, WebSearchTool


class TestCalculator(unittest.TestCase):
    """测试计算器工具"""

    def setUp(self):
        self.calc = Calculator()

    def test_addition(self):
        """加法"""
        result = self.calc.execute(expression="1 + 1")
        self.assertIn("2", result)

    def test_subtraction(self):
        """减法"""
        result = self.calc.execute(expression="5 - 3")
        self.assertIn("2", result)

    def test_multiplication(self):
        """乘法"""
        result = self.calc.execute(expression="4 * 5")
        self.assertIn("20", result)

    def test_division(self):
        """除法"""
        result = self.calc.execute(expression="10 / 2")
        self.assertIn("5", result)

    def test_complex_expression(self):
        """复杂表达式"""
        result = self.calc.execute(expression="(1 + 2) * 3")
        self.assertIn("9", result)

    def test_power(self):
        """幂运算"""
        result = self.calc.execute(expression="2 ** 10")
        self.assertIn("1024", result)

    def test_divide_by_zero(self):
        """除以零"""
        result = self.calc.execute(expression="1 / 0")
        self.assertIn("不能为零", result)

    def test_name_and_description(self):
        """名称和描述"""
        self.assertEqual(self.calc.name, "calculator")
        self.assertTrue(len(self.calc.description) > 0)

    def test_to_dict(self):
        """转字典"""
        d = self.calc.to_dict()
        self.assertEqual(d["name"], "calculator")


class TestWeatherTool(unittest.TestCase):
    """测试天气工具"""

    def setUp(self):
        self.weather = WeatherTool()

    def test_query_beijing(self):
        """查询北京"""
        result = self.weather.execute(city="北京")
        self.assertIn("北京", result)
        self.assertIn("°C", result)

    def test_query_unknown_city(self):
        """查询未知城市"""
        result = self.weather.execute(city="火星")
        self.assertIn("火星", result)

    def test_empty_city(self):
        """空城市名"""
        result = self.weather.execute(city="")
        self.assertIn("告诉我", result)

    def test_name(self):
        """名称"""
        self.assertEqual(self.weather.name, "weather")


class TestWebSearchTool(unittest.TestCase):
    """测试搜索工具"""

    def setUp(self):
        self.search = WebSearchTool()

    def test_search_python(self):
        """搜索 Python"""
        result = self.search.execute(query="Python")
        self.assertIn("Python", result)

    def test_search_empty(self):
        """空查询"""
        result = self.search.execute(query="")
        self.assertIn("搜索关键词", result)

    def test_name(self):
        """名称"""
        self.assertEqual(self.search.name, "web_search")


class TestFileReadTool(unittest.TestCase):
    """测试文件读取工具"""

    def setUp(self):
        self.file_tool = FileReadTool()

    def test_nonexistent_file(self):
        """不存在的文件"""
        result = self.file_tool.execute(path="/tmp/不存在_文件_12345.txt")
        self.assertIn("找不到", result)

    def test_name(self):
        """名称"""
        self.assertEqual(self.file_tool.name, "file_reader")


if __name__ == "__main__":
    unittest.main(verbosity=2)
