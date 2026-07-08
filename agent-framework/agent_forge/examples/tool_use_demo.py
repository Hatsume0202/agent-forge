"""
🔧 AgentForge 工具调用示例

"给我一个工具，我能撬动地球。"
—— Agent 们共同的座右铭 🌍

这个示例展示 Agent 如何使用各种工具：
  1. 🧮 Calculator - 数学计算
  2. 🌤️ WeatherTool - 查询天气
  3. 🌐 WebSearchTool - 模拟网络搜索（AgentForge 专属！）

运行方式:
    python -m agent_forge.examples.tool_use_demo
"""
from agent_forge import Agent
from agent_forge.tools.builtin_tools import Calculator, WeatherTool, WebSearchTool


def main():
    """
    🎬 主函数 —— 工具调用大乱斗！
    """
    print("=" * 55)
    print("  🔧 AgentForge 工具调用示例")
    print("=" * 55)

    # --------------------------------------------------
    # Step 1: 创建一个"全能"Agent
    #
    # 这个 Agent 装备了所有内置工具！
    # --------------------------------------------------
    print("\n📋 Step 1: 创建全能 Agent...")

    agent = Agent(
        name="工具人 🔧",
        system_prompt=(
            "你是一个装备了各种工具的 AI 助手。"
            "你会使用计算器做数学运算，查询天气信息，搜索网络知识。"
            "当用户需要计算时，请使用 calculator(expression=...)。"
            "当用户查询天气时，请使用 weather(city=...)。"
            "当用户搜索信息时，请使用 web_search(query=...)。"
        ),
        tools=[
            Calculator(),
            WeatherTool(),
            WebSearchTool(),
        ],
    )

    print(f"    ✅ 创建成功: {agent}")
    print(f"    🔧 可用工具: {agent.list_tools()}")

    # --------------------------------------------------
    # Step 2: 🧮 使用计算器
    # --------------------------------------------------
    print("\n\n📋 Step 2: 🧮 使用计算器")
    print("-" * 40)

    tasks = [
        "帮我计算 2 + 3 * 4 等于多少？",
        "计算 2 的 10 次方是多少？",
        "一个圆的半径是 5 厘米，面积是多少？π 取 3.14",
    ]

    for i, task in enumerate(tasks, 1):
        print(f"\n   🎯 任务 {i}: {task}")
        result = agent.run(task)
        print(f"   🤖 结果: {result[:150]}...\n")

    # --------------------------------------------------
    # Step 3: 🌤️ 使用天气工具
    # --------------------------------------------------
    print("\n📋 Step 3: 🌤️ 查询天气")
    print("-" * 40)

    cities = ["北京", "三亚", "拉萨"]
    for city in cities:
        print(f"\n   🎯 查询 {city} 天气...")
        result = agent.run(f"今天{city}的天气怎么样？")
        print(f"   🤖 结果:\n{result}\n")

    # --------------------------------------------------
    # Step 4: 🌐 使用搜索工具
    # --------------------------------------------------
    print("\n📋 Step 4: 🌐 模拟网络搜索")
    print("-" * 40)

    queries = ["Python 教程", "AI 最新发展"]
    for query in queries:
        print(f"\n   🎯 搜索: {query}")
        result = agent.run(f"帮我搜索一下关于{query}的信息")
        print(f"   🤖 结果:\n{result}\n")

    # --------------------------------------------------
    # Summary
    # --------------------------------------------------
    print("=" * 55)
    print("  📊 工具使用报告")
    print("=" * 55)
    print(f"  🤖 Agent: {agent.name}")
    print(f"  🔧 可用工具: {len(agent.list_tools())} 个")
    print(f"  ✅ 完成任务: {agent.task_count} 个")
    print(f"  🧠 记忆条数: {len(agent.memory)} 条")
    print("\n" + "=" * 55)
    print("  🎉 工具调用演示完成！")
    print("  接下来试试: python -m agent_forge.examples.task_pipeline")
    print("=" * 55)


if __name__ == "__main__":
    main()
