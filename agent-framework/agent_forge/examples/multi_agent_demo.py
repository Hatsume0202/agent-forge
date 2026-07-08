"""
🤝 AgentForge 多智能体协作示例

"一个人可以走得很快，但一群人可以走得更远。"

这个示例展示如何让多个 Agent 像团队一样协作：
  1. 🏗️ 创建三个不同角色的 Agent
  2. 🎯 任务委派：把任务分配给最擅长的 Agent
  3. 🔄 工作流编排：让 Agent 们按顺序协作

三个 Agent:
  📝 写作助手 (Writer)  - 负责内容创作
  💻 代码助手 (Coder)   - 负责写代码
  📊 数据助手 (Analyst) - 负责数据分析

运行方式:
    python -m agent_forge.examples.multi_agent_demo
"""
from agent_forge import Agent, MultiAgentSystem


def main():
    """
    🎬 多智能体协作演示
    """
    print("=" * 60)
    print("  🤝 AgentForge 多智能体协作示例")
    print("=" * 60)

    # --------------------------------------------------
    # Step 1: 创建三个不同角色的 Agent
    # --------------------------------------------------
    print("\n📋 Step 1: 组建 AI 团队...")

    # 📝 写作助手
    writer = Agent(
        name="文豪 📝",
        system_prompt=(
            "你是一个才华横溢的写作助手，擅长写故事、诗歌、文章。"
            "你的文字生动优美，充满想象力。"
            "喜欢用比喻和修辞，让文字活起来！"
        ),
    )

    # 💻 代码助手
    coder = Agent(
        name="码神 💻",
        system_prompt=(
            "你是一个经验丰富的程序员，精通 Python。"
            "写代码时注重可读性和最佳实践，会加详细的注释。"
            "回答简洁专业，喜欢用技术术语。"
        ),
    )

    # 📊 数据助手
    analyst = Agent(
        name="分析狮 📊",
        system_prompt=(
            "你是一个严谨的数据分析师，善于从数据中发现规律。"
            "分析问题条理清晰，会用数据说话。"
            "喜欢用列表和结构化方式来呈现分析结果。"
        ),
    )

    # 把所有 Agent 组成团队
    team = MultiAgentSystem(
        name="AI 创作天团 🌟",
        agents={
            "writer": writer,
            "coder": coder,
            "analyst": analyst,
        },
    )

    print(f"    团队成员: {team.list_agents()}")
    print(f"    团队规模: {team.agent_count} 人")

    # --------------------------------------------------
    # Step 2: 任务委派演示
    #
    # 把合适的任务分配给最擅长的 Agent。
    # 就像项目经理给不同组员派活一样！
    # --------------------------------------------------
    print("\n\n📋 Step 2: 任务委派演示 🎯")
    print("-" * 50)

    # 让写作助手写诗
    print("\n   ➡️  把「写诗」任务委派给 writer...")
    result = team.delegate_task("写一首关于人工智能的四行诗", "writer")
    print(f"\n   📝 writer 的作品:\n{result}\n")

    # 让代码助手写代码
    print("\n   ➡️  把「写代码」任务委派给 coder...")
    result = team.delegate_task(
        "写一个 Python 函数：检查一个字符串是不是回文（正读反读都一样）",
        "coder",
    )
    print(f"\n   💻 coder 的代码:\n{result}\n")

    # 让数据分析师分析
    print("\n   ➡️  把「数据分析」任务委派给 analyst...")
    result = team.delegate_task(
        "分析为什么 Python 是 AI 领域最流行的编程语言（列举 3 个原因）",
        "analyst",
    )
    print(f"\n   📊 analyst 的分析:\n{result}\n")

    # --------------------------------------------------
    # Step 3: 工作流编排演示
    #
    # 让多个 Agent 按顺序协作完成一个完整项目。
    # 每个步骤的输出自动传递给下一步！
    # --------------------------------------------------
    print("\n\n📋 Step 3: 工作流编排 🔄")
    print("-" * 50)
    print("   工作流: 头脑风暴 📝 → 代码实现 💻 → 审查分析 📊")
    print("-" * 50)

    # 定义工作流：写作助手先写策划，代码助手再实现，数据分析师最后审查
    workflow_results = team.orchestrate([
        {
            "name": "头脑风暴",
            "agent": "writer",
            "task": "想一个有趣的 Python 小项目创意（1-2句话描述），适合初学者练习。",
        },
        {
            "name": "代码实现",
            "agent": "coder",
            "task": "根据上面的项目创意，写出核心代码实现。包括必要的注释。",
            "depends_on": "头脑风暴",  # 等 writer 完成后才执行
        },
        {
            "name": "审查分析",
            "agent": "analyst",
            "task": "审查上面的代码，分析它的优缺点和改进建议。",
            "depends_on": "代码实现",  # 等 coder 完成后才执行
        },
    ])

    # 打印工作流结果
    print(f"\n   工作流执行完毕！共 {len(workflow_results)} 个步骤:\n")
    for step_result in workflow_results:
        status_icon = "✅" if "完成" in str(step_result.get("result", "")) else "📌"
        print(f"   {status_icon} 步骤 {step_result['step']}: [{step_result['agent']}] {step_result['task']}")
        result_text = str(step_result["result"])[:120]
        print(f"      ↳ {result_text}...\n")

    # --------------------------------------------------
    # Summary
    # --------------------------------------------------
    print("\n" + "=" * 60)
    print("  📊 团队工作汇总")
    print("=" * 60)
    print(f"  🤖 团队: {team.name}")
    print(f"  👥 成员: {team.agent_count} 人")
    print(f"  ✅ 总任务数: {team.total_tasks_done}")
    print(f"  📜 历史记录: {len(team.history())} 条")
    print("\n" + "=" * 60)
    print("  🎉 多智能体协作演示完成！")
    print("  接下来试试: python -m agent_forge.examples.tool_use_demo")
    print("=" * 60)


if __name__ == "__main__":
    main()
