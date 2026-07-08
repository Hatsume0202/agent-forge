"""
🎉 AgentForge 入门示例 —— "你好，世界！"

这个示例展示了 AgentForge 最基础的使用方式：
  1. 🏗️ 创建一个 Agent
  2. 🎤 让 Agent 自我介绍
  3. 🌤️ 问 Agent 天气怎么样
  4. 🧠 看看 Agent 的记忆功能

运行方式:
    python -m agent_forge.examples.hello_agent
"""
# ============================================================
# 🚀 导入 AgentForge
# ============================================================
from agent_forge import Agent
from agent_forge.tools.builtin_tools import WeatherTool


def main():
    """
    主函数 —— "一切从这里开始！" 🎬
    """
    print("=" * 55)
    print("  🔥 AgentForge 入门示例 —— 你好，世界！")
    print("=" * 55)

    # --------------------------------------------------
    # Step 1: 创建 Agent
    #
    # 创建一个名叫"小 Forge"的 Agent，
    # 给它一个有趣的 system_prompt。
    # --------------------------------------------------
    print("\n📋 Step 1: 创建 Agent...")
    agent = Agent(
        name="小 Forge 🔥",
        system_prompt=(
            "你是一个热情、幽默的 AI 助手，名叫'小 Forge'。"
            "你喜欢用表情符号，说话活泼可爱。"
            "当别人问你问题时，你会尽力回答，"
            "如果不知道也会诚实地告诉对方。"
        ),
    )
    print(f"    ✅ 创建成功: {agent}")

    # --------------------------------------------------
    # Step 2: 自我介绍
    #
    # 调用 agent.run() 让 Agent 执行任务。
    # 只需要传入任务描述，Agent 就会自动处理！
    # --------------------------------------------------
    print("\n📋 Step 2: 让 Agent 自我介绍...")
    result = agent.run("请介绍一下你自己！")
    print(f"\n    🤖 Agent 说:\n{result}")

    # --------------------------------------------------
    # Step 3: 查询天气（使用工具）
    #
    # Agent + 工具 = 超能力！
    # 先注册一个 WeatherTool，再问天气。
    # --------------------------------------------------
    print("\n\n📋 Step 3: 注册天气工具并查询天气...")
    agent.register_tool(WeatherTool())
    print(f"    ✅ 工具已注册: {agent.list_tools()}")

    result = agent.run("今天天气怎么样？北京")
    print(f"\n    🤖 Agent 说:\n{result}")

    # --------------------------------------------------
    # Step 4: 查看 Agent 的记忆
    #
    # Agent 能记住之前聊过的内容！
    # --------------------------------------------------
    print("\n\n📋 Step 4: 查看 Agent 的记忆...")
    memory_stats = agent.memory.stats()
    print(f"    📊 记忆统计: {memory_stats}")

    # 回忆关于"天气"的内容
    memories = agent.memory.recall("天气", top_k=3)
    if memories:
        print(f"\n    🧠 Agent 回忆起了 {len(memories)} 条相关记忆:")
        for m in memories:
            print(f"       [{m['key']}] (相关度: {m['relevance']}): {str(m['value'])[:60]}...")

    # --------------------------------------------------
    # Step 5: 多轮对话
    #
    # Agent 能结合之前的对话内容继续聊天。
    # --------------------------------------------------
    print("\n\n📋 Step 5: 多轮对话测试...")
    result = agent.run("我叫小明，很高兴认识你！")
    print(f"    🤖 Agent 说:\n{result}")

    # 看看 Agent 是否记住了名字
    result = agent.run("你还记得我叫什么名字吗？")
    print(f"    🤖 Agent 说:\n{result}")

    print("\n" + "=" * 55)
    print("  🎉 恭喜！你已完成 AgentForge 入门示例！")
    print("  接下来试试: python -m agent_forge.examples.multi_agent_demo")
    print("=" * 55)


if __name__ == "__main__":
    main()
