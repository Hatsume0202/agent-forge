"""
⏰ AgentForge 任务流水线示例

"把大象放进冰箱需要几步？三步！
把复杂任务自动化需要几步？看你定义几个步骤！"

这个示例展示如何使用 TaskScheduler 创建任务流水线：
  1. 📋 创建带优先级的任务队列
  2. 🔗 设置任务依赖关系
  3. ⏰ 执行调度周期
  4. 📊 查看执行结果

流水线场景：一个"研究 → 分析 → 总结"的自动化工作流

运行方式:
    python -m agent_forge.examples.task_pipeline
"""
from agent_forge import Agent, TaskScheduler, WebSearchTool


def main():
    """
    🎬 主函数 —— 任务流水线大作战！
    """
    print("=" * 55)
    print("  ⏰ AgentForge 任务流水线示例")
    print("=" * 55)

    # --------------------------------------------------
    # Step 1: 创建 Agent 和调度器
    # --------------------------------------------------
    print("\n📋 Step 1: 初始化 Agent 和调度器...")

    # 研究助手 —— 负责搜索和收集信息
    researcher = Agent(
        name="研究员 🔍",
        system_prompt="你是一个认真的研究员，擅长搜索和研究各种话题。",
        tools=[WebSearchTool()],
    )

    # 分析助手 —— 负责分析和深度思考
    analyst = Agent(
        name="分析师 📊",
        system_prompt=(
            "你是一个思维缜密的分析师，擅长分析复杂问题。"
            "你会从多个角度审视问题，给出深入的分析。"
        ),
    )

    # 总结助手 —— 负责提炼和总结
    summarizer = Agent(
        name="总结师 ✨",
        system_prompt=(
            "你是一个出色的总结者，擅长从大量信息中提取关键点。"
            "你的总结简洁明了，让人一目了然。"
        ),
    )

    # 创建调度器
    scheduler = TaskScheduler()

    print("    ✅ Agent 创建成功")
    print("    ✅ 调度器初始化成功")

    # --------------------------------------------------
    # Step 2: 创建任务流水线
    #
    # 我们创建一个"AI 技术调研"流水线：
    #   任务 1（高优先级）: 研究员搜索 -> 任务 2（中等优先级）: 分析师分析
    #   -> 任务 3（低优先级）: 总结师总结
    #
    # 每个任务依赖于前一个任务的结果。
    # --------------------------------------------------
    print("\n\n📋 Step 2: 创建任务流水线 📋")
    print("-" * 50)
    print("  流水线: 研究 🔍 → 分析 📊 → 总结 ✨")
    print("-" * 50)

    # 任务 1: 研究 —— 高优先级，必须先做
    task1_id = scheduler.add_task(
        description="搜索并整理关于 AI Agent 框架的最新发展趋势",
        priority=1,  # 最高优先级！
        agent=researcher,
    )
    print(f"\n   📌 任务 1 [优先级 1]: AI Agent 研究")
    print(f"      ID: {task1_id} | 负责人: {researcher.name}")

    # 任务 2: 分析 —— 中等优先级，依赖任务 1
    task2_id = scheduler.add_task(
        description="分析 AI Agent 框架的核心技术和关键特性",
        priority=5,  # 中等优先级
        agent=analyst,
        dependencies=[task1_id],  # 等研究完成！
    )
    print(f"\n   📌 任务 2 [优先级 5]: 技术分析")
    print(f"      ID: {task2_id} | 负责人: {analyst.name}")
    print(f"      ⛓️ 依赖: {task1_id}")

    # 任务 3: 总结 —— 低优先级，依赖任务 2
    task3_id = scheduler.add_task(
        description="将分析结果总结为 3 个要点，供团队参考",
        priority=10,  # 最低优先级
        agent=summarizer,
        dependencies=[task2_id],  # 等分析完成！
    )
    print(f"\n   📌 任务 3 [优先级 10]: 总结报告")
    print(f"      ID: {task3_id} | 负责人: {summarizer.name}")
    print(f"      ⛓️ 依赖: {task2_id}")

    # 另外加一个"抢先任务"（高优先级但不依赖其他任务）
    task_urgent_id = scheduler.add_task(
        description="紧急！检查 Python 3.12 有哪些新特性",
        priority=1,
        agent=researcher,
    )
    print(f"\n   📌 任务 URGENT [优先级 1]: 紧急检查 Python 3.12")
    print(f"      ID: {task_urgent_id} | 负责人: {researcher.name}")

    # --------------------------------------------------
    # Step 3: 执行调度周期
    #
    # 自动按优先级和依赖关系执行任务。
    # --------------------------------------------------
    print("\n\n📋 Step 3: 执行调度周期 🔄")
    print("-" * 50)

    # 第一轮：执行优先级最高的任务
    print("\n   ⚡ 第一轮调度...")
    results = scheduler.run_cycle(max_tasks=3)
    for r in results:
        status_emoji = "✅" if r["status"] == "completed" else "❌"
        print(f"   {status_emoji} [{r['task_id']}] {r['description'][:40]}... -> {r['status']}")

    # 查看待处理任务
    pending = scheduler.list_pending()
    if pending:
        print(f"\n   ⏳ 还有 {len(pending)} 个任务待处理:")
        for p in pending:
            print(f"      - [{p['task_id']}] {p['description'][:40]}... (状态: {p['status']})")

    # 第二轮：执行剩余任务
    print("\n   ⚡ 第二轮调度（处理依赖已满足的任务）...")
    results = scheduler.run_cycle(max_tasks=5)
    for r in results:
        status_emoji = "✅" if r["status"] == "completed" else "❌"
        print(f"   {status_emoji} [{r['task_id']}] {r['description'][:40]}... -> {r['status']}")

    # 第三轮：收尾（如果还有剩余任务）
    pending = scheduler.list_pending()
    if pending:
        print("\n   ⚡ 第三轮调度（收尾）...")
        results = scheduler.run_cycle(max_tasks=5)
        for r in results:
            status_emoji = "✅" if r["status"] == "completed" else "❌"
            print(f"   {status_emoji} [{r['task_id']}] {r['description'][:40]}... -> {r['status']}")

    # --------------------------------------------------
    # Step 4: 查看最终结果
    # --------------------------------------------------
    print("\n\n📋 Step 4: 📊 查看执行结果")
    print("-" * 50)

    completed = scheduler.list_completed()
    print(f"\n   共完成 {len(completed)} 个任务:\n")
    for c in completed:
        result_preview = str(c["result"])[:80] + "..." if c["result"] and len(str(c["result"])) > 80 else str(c["result"])
        print(f"   ✅ [{c['task_id']}] {c['description'][:40]}...")
        print(f"      ↳ {result_preview}")
        print()

    # --------------------------------------------------
    # Summary
    # --------------------------------------------------
    print("=" * 55)
    print("  📊 调度器报告")
    print("=" * 55)
    print(f"  📋 总任务数: {scheduler.pending_count + scheduler.completed_count}")
    print(f"  ✅ 已完成: {scheduler.completed_count}")
    print(f"  ⏳ 待处理: {scheduler.pending_count}")
    print(f"\n  🎯 流水线执行成功！")
    print(f"\n  💡 要点回顾:")
    print(f"     - 高优先级任务先执行")
    print(f"     - 有依赖的任务会等待依赖完成")
    print(f"     - 调度器自动管理任务队列")
    print("\n" + "=" * 55)
    print("  🎉 任务流水线演示完成！")
    print("=" * 55)


if __name__ == "__main__":
    main()
