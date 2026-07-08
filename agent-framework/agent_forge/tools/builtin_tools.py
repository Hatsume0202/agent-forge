"""
AgentForge 内置工具集 🛠️
=========================

Agent 的"标配"工具箱 —— 开箱即用！
目前包含：

  🧮 Calculator    - 数学计算（加减乘除、平方根…）
  🌤️  WeatherTool   - 天气查询（模拟版，不需要联网）
  📂 FileReadTool  - 文件读取（安全地读文件）
  🌐 WebSearchTool - 网络搜索（模拟版，假装在搜索）

这些工具都继承自 BaseTool，遵循统一的接口规范。
你可以把它们当作参考，来创建自己的工具！
"""

import math
import random
import os
from datetime import datetime, timezone
from typing import Any, Optional
from .base import BaseTool


# ============================================================
# 🧮 计算器工具
# ============================================================

class Calculator(BaseTool):
    """
    🧮 计算器 —— "妈，我再也不用计算器了！我有 AI！"

    支持加减乘除、幂运算、平方根等基础数学运算。
    使用 Python 的 eval 实现，但做了安全限制（不让你乱搞系统！）。

    支持的操作：
      - +, -, *, /, **, %
      - abs(), round(), min(), max()
      - math 模块的所有函数（sqrt, sin, cos...）

    示例:
        >>> calc = Calculator()
        >>> calc.execute(expression="1 + 2 * 3")
        '🧮 计算结果: 1 + 2 * 3 = 7'
    """

    name = "calculator"
    description = "执行数学计算，支持加减乘除、幂运算、平方根等。传入 'expression' 参数，如 '1 + 2 * 3'"

    # 安全的函数白名单 —— 不让用户执行危险操作！
    SAFE_FUNCTIONS = {
        "abs": abs,
        "round": round,
        "min": min,
        "max": max,
        "sum": sum,
        "sqrt": math.sqrt,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "log": math.log,
        "log10": math.log10,
        "pi": math.pi,
        "e": math.e,
        "ceil": math.ceil,
        "floor": math.floor,
        "pow": pow,
    }

    def execute(self, expression: str = "", **kwargs) -> str:
        """
        执行数学计算 🧮

        参数:
            expression: 数学表达式字符串，如 "2 + 3 * 4"
                       也可以直接传自然语言任务，会自动提取表达式

        返回:
            str: 带表情符号的计算结果

        示例:
            >>> calc.execute(expression="2 ** 10")
            '🧮 计算结果: 2 ** 10 = 1024'
            >>> calc.execute("帮我计算 1 + 2 等于多少")
            '🧮 计算结果: 1 + 2 = 3'
        """
        # 支持从 **kwargs 或其他参数名获取表达式
        if not expression:
            expression = kwargs.get("expr", kwargs.get("eq", kwargs.get("task", "")))

        if not expression:
            return "❌ 请给我一个数学表达式！比如 calculator(expression='1 + 2')"

        # 🔥 智能提取：从自然语言中提取数学表达式
        expression = self._extract_math_expr(expression)

        if not expression:
            return "❌ 没找到有效的数学表达式。试试类似 '计算 1 + 2' 的说法！"

        try:
            # 安全检查：只允许数学运算，不允许系统调用！
            allowed = set("0123456789+-*/().,% eE ")
            for c in expression:
                if c not in allowed and not c.isalpha():
                    return f"❌ 表达式包含非法字符：'{c}'"

            # 使用安全的命名空间计算
            safe_dict = self.SAFE_FUNCTIONS.copy()
            result = eval(expression, {"__builtins__": {}}, safe_dict)

            return f"🧮 计算结果: {expression} = {result}"
        except ZeroDivisionError:
            return "❌ 除数不能为零！你想把宇宙撕裂吗？🌌"

        try:
            # 安全检查：只允许数学运算，不允许系统调用！
            allowed = set("0123456789+-*/().,% eE ")
            for c in expression:
                if c not in allowed and not c.isalpha():
                    return f"❌ 表达式包含非法字符：'{c}'"

            # 使用安全的命名空间计算
            safe_dict = self.SAFE_FUNCTIONS.copy()
            # 禁止 __builtins__ 防止危险操作
            result = eval(expression, {"__builtins__": {}}, safe_dict)

            return f"🧮 计算结果: {expression} = {result}"
        except ZeroDivisionError:
            return "❌ 除数不能为零！你想把宇宙撕裂吗？🌌"
        except SyntaxError:
            return "❌ 表达式语法有误！检查一下括号是不是配对的？🤔"
        except Exception as e:
            return f"❌ 计算失败：{e!s}"

    def _extract_math_expr(self, text: str) -> str:
        """
        🔍 从自然语言中智能提取数学表达式

        比如 "帮我计算 2 + 3 * 4 等于多少" → "2 + 3 * 4"
             "2的10次方是多少" → "2 ** 10"
             "半径为5的圆的面积" → "3.14 * 5 ** 2"

        参数:
            text: 自然语言文本

        返回:
            str: 提取出的数学表达式，如果没找到返回空字符串
        """
        import re as _re

        text = text.strip()

        # 如果已经是纯数学表达式，直接返回
        cleaned = text.replace(" ", "")
        if _re.match(r'^[\d\+\-\*/\(\)\.%eE]+$', cleaned) and _re.search(r'\d', cleaned):
            return text

        # 1. 替换中文运算符和说法
        result = text
        result = result.replace("×", "*").replace("÷", "/")
        result = result.replace("＝", "=")
        result = _re.sub(r'等于$', '', result)
        result = _re.sub(r'^.*?等于', '', result)
        result = result.replace("等于多少", "")
        result = result.replace("是多少", "")
        result = result.replace("等于", "")

        # 2. 处理次方/幂/平方/立方表达
        result = result.replace("的平方", "**2").replace("的立方", "**3")
        result = result.replace("平方", "**2")
        result = result.replace("立方", "**3")
        # X的Y次方 → X ** Y
        result = _re.sub(r'(\d+)\s*的?\s*(\d+)\s*次方', r'\1 ** \2', result)
        result = _re.sub(r'(\d+)\s*的?\s*(\d+)\s*次幂', r'\1 ** \2', result)
        # "次方"简化为 **
        result = _re.sub(r'(\d+)\s*次方', r'\1 ** 2', result)

        # 3. 替换中文数字（只处理简单情况）
        cn_digits = {'零': '0', '一': '1', '二': '2', '两': '2', '三': '3',
                     '四': '4', '五': '5', '六': '6', '七': '7', '八': '8', '九': '9'}
        for cn, d in cn_digits.items():
            result = result.replace(cn, d)

        # 4. 从结果中提取纯数学表达式部分
        # 移除中文字符和无关文本
        result = _re.sub(r'[^\d\+\-\*/\(\)\.\s]', ' ', result)
        # 合并多余空格
        result = _re.sub(r'\s+', ' ', result).strip()
        # 清理边缘的操作符
        result = _re.sub(r'^[\s\+\-\*/\(\)]+', '', result)
        result = _re.sub(r'[\s\+\-\*/\(\)]+$', '', result)

        # 5. 查找最好的表达式
        if result and _re.search(r'\d', result):
            return result

        # 6. 最后尝试：从原始文本中提取包含数字的片段
        candidates = _re.findall(r'[\d\s\+\-\*/\(\)\.]{3,}', text.replace(',', ''))
        best = ""
        for c in candidates:
            c = c.strip()
            if _re.search(r'\d', c) and len(c) > len(best):
                best = c
        if best:
            best = _re.sub(r'[^\d\+\-\*/\(\)\.\s]', '', best).strip()
            if best:
                return best

        return ""

    def __repr__(self) -> str:
        return "🧮 Calculator - 数学计算器"


# ============================================================
# 🌤️ 天气查询工具
# ============================================================

class WeatherTool(BaseTool):
    """
    🌤️ 天气查询工具 —— "今天出门要不要带伞？"

    模拟的天气查询工具，不需要真实 API。
    根据城市名返回"模拟天气数据"，
    看起来像模像样，但其实全靠随机数生成 😅

    示例:
        >>> wt = WeatherTool()
        >>> wt.execute(city="北京")
        '🌤️ 北京天气: 22°C, 晴, 湿度 45%'
    """

    name = "weather"
    description = "查询天气情况。传入 'city' 参数指定城市名，如 '北京'"

    # 城市天气形容词
    WEATHER_CONDITIONS = [
        "☀️ 晴空万里",
        "⛅ 多云转晴",
        "🌤️ 晴间多云",
        "🌥️ 阴天",
        "🌧️ 小雨",
        "⛈️ 雷阵雨",
        "🌦️ 阵雨转晴",
        "🌫️ 有雾",
        "❄️ 小雪",
        "🌬️ 大风",
    ]

    # 城市温度基准（°C）—— 让模拟数据看起来更真实
    CITY_TEMPS = {
        "北京": (18, 30),
        "上海": (22, 33),
        "广州": (25, 35),
        "深圳": (25, 34),
        "杭州": (20, 32),
        "成都": (18, 30),
        "武汉": (22, 35),
        "西安": (16, 32),
        "哈尔滨": (8, 25),
        "三亚": (26, 34),
        "拉萨": (5, 20),
        "香港": (26, 33),
        "台北": (24, 33),
        "东京": (20, 30),
        "纽约": (18, 28),
        "伦敦": (12, 22),
        "巴黎": (14, 25),
        "悉尼": (8, 18),
        "新加坡": (26, 32),
    }

    def execute(self, city: str = "", **kwargs) -> str:
        """
        查询天气 🌤️

        参数:
            city: 城市名

        返回:
            str: 格式化的天气信息（含表情符号）
        """
        # 如果 city 为空，尝试从 kwargs 获取
        if not city:
            city = kwargs.get("location") or kwargs.get("place") or kwargs.get("task", "")

        # 如果 city 不是已知的城市名且看起来像一句话（包含"天气"、"的"或长度超过6），
        # 尝试从文本中提取城市名
        if city and city not in self.CITY_TEMPS:
            if len(city) > 6 or '天气' in city or '的' in city:
                extracted = self._extract_city(city)
                if extracted:
                    city = extracted

        # 仍然没有有效城市，返回错误提示
        if not city:
            return "❌ 请告诉我你想查询哪个城市的天气！比如 weather(city='北京')"

        # 获取该城市的温度范围
        if city in self.CITY_TEMPS:
            temp_min, temp_max = self.CITY_TEMPS[city]
        else:
            # 未知城市的"合理"温度范围
            temp_min, temp_max = 10, 35

        # 模拟生成天气数据
        temp = random.randint(temp_min, temp_max)
        humidity = random.randint(30, 85)
        wind_speed = random.randint(0, 5)
        condition = random.choice(self.WEATHER_CONDITIONS)

        # 根据当前月份添加季节提示
        month = datetime.now().month
        if 3 <= month <= 5:
            season = "🌸 春天"
        elif 6 <= month <= 8:
            season = "☀️ 夏天"
        elif 9 <= month <= 11:
            season = "🍂 秋天"
        else:
            season = "❄️ 冬天"

        return (
            f"🌤️ **{city} 天气预报**\n\n"
            f"  当前温度: {temp}°C\n"
            f"  天气状况: {condition}\n"
            f"  湿度: {humidity}%\n"
            f"  风速: {wind_speed} 级\n"
            f"  季节: {season}\n\n"
            f"{'☂️ 建议带伞!' if '雨' in condition else '🌞 适合出门!' if temp > 20 else '🧥 有点凉，建议加件外套'}"
        )

    def _extract_city(self, text: str) -> str:
        """
        🔍 从自然语言中提取城市名

        比如 "帮我查一下北京的天气" → "北京"
             "上海今天热吗" → "上海"
             "三亚天气怎么样" → "三亚"
        """
        import re as _re

        # 直接匹配已知城市名
        for city_name in self.CITY_TEMPS:
            if city_name in text:
                return city_name

        # 尝试匹配"XX天气"或"XX的天气"模式（使用 CJK 统一汉字范围）
        cjk_pat = r'[一-鿿]{2,4}'
        city_match = _re.search(f'({cjk_pat})(?:的?天气|天气)', text)
        if city_match:
            return city_match.group(1)

        # 如果是纯英文输入，取最后一个词作为候选城市
        if not _re.search(r'[一-鿿]', text):
            words = text.strip().split()
            if words:
                return words[-1]

        # 没找到明确的城市名，返回空字符串（调用方会保持原值）
        return ""

    def __repr__(self) -> str:
        return "🌤️ WeatherTool - 天气查询"


# ============================================================
# 📂 文件读取工具
# ============================================================

class FileReadTool(BaseTool):
    """
    📂 文件读取工具 —— "让我看看你写了什么好东西"

    安全地读取指定文件的内容。
    默认在当前目录下操作，不能读取系统关键文件（安全第一！）。

    示例:
        >>> frt = FileReadTool()
        >>> frt.execute(path="hello.txt")
        '📄 文件内容: 你好，世界！'
    """

    name = "file_reader"
    description = "读取文件内容。传入 'path' 参数指定文件路径"

    # 禁止读取的危险路径
    FORBIDDEN_PATHS = [
        "/etc", "/sys", "/proc", "/dev", "/boot",
        "/var/log", "/root", "/bin", "/sbin", "/usr/bin",
        "~/.ssh", "~/.aws",
    ]

    def execute(self, path: str = "", **kwargs) -> str:
        """
        读取文件内容 📖

        参数:
            path: 文件路径

        返回:
            str: 文件内容或错误信息
        """
        if not path:
            path = kwargs.get("filepath", kwargs.get("filename", ""))

        if not path:
            return "❌ 请告诉我文件路径！比如 file_reader(path='hello.txt')"

        # 安全检查：防止读取系统关键文件
        abs_path = os.path.abspath(os.path.expanduser(path))
        for forbidden in self.FORBIDDEN_PATHS:
            if abs_path.startswith(forbidden):
                return f"❌ 安全限制：不允许读取系统目录 {forbidden} 下的文件！"

        try:
            with open(abs_path, "r", encoding="utf-8") as f:
                content = f.read()

            # 限制返回长度，防止刷屏
            max_len = 2000
            if len(content) > max_len:
                content = content[:max_len] + "\n\n... (文件太长，已截断)"

            return f"📄 文件内容 ({path}):\n\n```\n{content}\n```"

        except FileNotFoundError:
            return f"❌ 找不到文件：{path}"
        except IsADirectoryError:
            return f"❌ {path} 是一个目录，不是文件！"
        except PermissionError:
            return f"❌ 没有权限读取文件：{path}"
        except UnicodeDecodeError:
            return f"❌ 无法读取文件：{path}（可能不是文本文件）"
        except Exception as e:
            return f"❌ 读取失败：{e!s}"

    def __repr__(self) -> str:
        return "📂 FileReadTool - 文件读取工具"


# ============================================================
# 🌐 网络搜索工具（模拟版）
# ============================================================

class WebSearchTool(BaseTool):
    """
    🌐 网络搜索工具 —— "假装我在 Google 了一下"

    模拟的网络搜索工具，不需要真的联网。
    根据关键词返回"编造的"搜索结果 😅

    在演示和测试中超级好用！
    等你有真实搜索 API 了，可以轻松替换成真正的实现。

    示例:
        >>> wst = WebSearchTool()
        >>> wst.execute(query="Python 教程")
        '🔍 搜索结果: ...'
    """

    name = "web_search"
    description = "搜索网络信息。传入 'query' 参数指定搜索关键词"

    # 模拟搜索引擎的"数据库"
    MOCK_DATABASE = {
        "python": [
            ("Python 官方文档", "https://docs.python.org/zh-cn/3/", "Python 官方中文文档，包含详细的教程和 API 参考"),
            ("Python 教程 - 菜鸟教程", "https://www.runoob.com/python3/", "适合初学者的 Python 教程"),
            ("Real Python", "https://realpython.com/", "高质量的 Python 教程和文章（英文）"),
        ],
        "ai": [
            ("AgentForge 框架文档", "https://agent-forge.dev", "轻量级 Python AI Agent 框架，支持多智能体协作"),
            ("OpenAI API 文档", "https://platform.openai.com/docs", "OpenAI 官方 API 文档"),
            ("Hugging Face", "https://huggingface.co/", "AI 模型社区，大量预训练模型"),
        ],
        "天气": [
            ("中国天气网", "https://www.weather.com.cn/", "中国权威天气预报网站"),
            ("AccuWeather", "https://www.accuweather.com/", "全球天气预报服务（英文）"),
        ],
        "美食": [
            ("下厨房", "https://www.xiachufang.com/", "海量菜谱分享社区"),
            ("豆果美食", "https://www.douguo.com/", "美食菜谱大全"),
        ],
    }

    # 通用搜索结果（当没命中关键词时）
    GENERIC_RESULTS = [
        ("百度百科", "https://baike.baidu.com/", "百度百科，全球最大中文百科全书"),
        ("维基百科", "https://en.wikipedia.org/", "Wikipedia, the free encyclopedia"),
        ("GitHub", "https://github.com/", "全球最大的代码托管平台"),
        ("Stack Overflow", "https://stackoverflow.com/", "程序员问答社区"),
    ]

    def execute(self, query: str = "", **kwargs) -> str:
        """
        搜索网络 🔍

        参数:
            query: 搜索关键词

        返回:
            str: 格式化的搜索结果
        """
        if not query:
            query = kwargs.get("q", kwargs.get("keyword", ""))

        if not query:
            return "❌ 请告诉我搜索关键词！比如 web_search(query='Python 教程')"

        query_lower = query.lower()

        # 尝试匹配预设数据库
        results = None
        for keyword, data in self.MOCK_DATABASE.items():
            if keyword in query_lower or query_lower in keyword:
                results = data
                break

        if results is None:
            # 没有精确匹配，返回通用结果
            results = self.GENERIC_RESULTS

        # 格式化搜索结果
        output = f"🔍 **搜索: {query}**\n\n"
        output += f"找到 {len(results)} 条结果（模拟数据）:\n\n"

        for i, (title, url, desc) in enumerate(results, 1):
            output += f"{i}. **{title}**\n"
            output += f"   🔗 {url}\n"
            output += f"   📝 {desc}\n\n"

        output += "---\n"
        output += "💡 *这是模拟搜索结果。接入真实搜索 API 后可以获得更准确的结果！*"

        return output

    def __repr__(self) -> str:
        return "🌐 WebSearchTool - 网络搜索（模拟）"
