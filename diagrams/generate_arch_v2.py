#!/usr/bin/env python3
"""
使用 Graphviz 生成 AgentForge 架构图
"""
from graphviz import Digraph
import os

def create_arch_graphviz():
    dot = Digraph(name='AgentForge Architecture', format='png')
    dot.attr(rankdir='TB', bgcolor='#0a0e27', fontname='Noto Sans CJK SC', 
             label='🔥 AgentForge 架构图 (2026 AI Agent 技术趋势)', 
             labelloc='t', fontcolor='#FFD700', fontsize='24',
             pad='0.5', nodesep='0.5', ranksep='0.6')
    
    # 全局节点样式
    dot.attr('node', shape='box', style='filled,rounded', 
             fontname='Noto Sans CJK SC', fontsize='11')
    
    # ========== 用户层 ==========
    with dot.subgraph(name='cluster_user') as sub:
        sub.attr(label='👤 用户交互层', style='filled,rounded,dashed', 
                 fillcolor='#0D2137', fontcolor='#90CAF9', fontsize='14', color='#42A5F5')
        sub.node('user', '📱 应用 / CLI / API', fillcolor='#1565C0', fontcolor='white', 
                 shape='box3d', fontsize='12')
    
    # ========== 编排层 ==========
    with dot.subgraph(name='cluster_orch') as sub:
        sub.attr(label='🎯 智能体编排引擎', style='filled,rounded', 
                 fillcolor='#0A1628', fontcolor='#BBDEFB', fontsize='14', color='#1976D2')
        sub.node('orchestrator', 'MultiAgentSystem\n任务委派 · 工作流编排\n广播通信', 
                fillcolor='#0D47A1', fontcolor='white')
        sub.node('scheduler', 'TaskScheduler\n优先级队列 · 依赖管理\n任务流水线', 
                fillcolor='#1565C0', fontcolor='white')
        sub.edge('orchestrator', 'scheduler', style='dashed', color='#64B5F6')
    
    # ========== Agent 核心 ==========
    with dot.subgraph(name='cluster_agent') as sub:
        sub.attr(label='🤖 Agent 核心', style='filled,rounded', 
                 fillcolor='#1A0A2E', fontcolor='#CE93D8', fontsize='14', color='#7C4DFF')
        sub.node('agent', 'Agent 类\nLLM集成 · 工具调用 · 记忆管理\n上下文处理 · 状态维护', 
                fillcolor='#1A237E', fontcolor='white')
    
    # ========== LLM 层 ==========
    with dot.subgraph(name='cluster_llm') as sub:
        sub.attr(label='🧠 LLM 接口层', style='filled,rounded', 
                 fillcolor='#1A0A00', fontcolor='#FFAB91', fontsize='14', color='#FF9800')
        sub.node('llm', 'BaseLLM / MockLLM\nOpenAI 适配器\n可扩展 LLM 接口', 
                fillcolor='#E65100', fontcolor='white')
    
    # ========== 记忆模块 ==========
    with dot.subgraph(name='cluster_memory') as sub:
        sub.attr(label='🧩 记忆系统', style='filled,rounded', 
                 fillcolor='#1A0500', fontcolor='#FFAB91', fontsize='14', color='#FF5722')
        sub.node('memory', 'BaseMemory / SimpleMemory\n短期记忆 · 长期记忆\n语义回忆', 
                fillcolor='#BF360C', fontcolor='white')
    
    # ========== 工具系统 ==========
    with dot.subgraph(name='cluster_tools') as sub:
        sub.attr(label='🔧 工具系统', style='filled,rounded', 
                 fillcolor='#1A0020', fontcolor='#CE93D8', fontsize='14', color='#7C4DFF')
        sub.node('tools', 'Calculator · WeatherTool\nFileReadTool · WebSearchTool\n自定义工具扩展', 
                fillcolor='#4A148C', fontcolor='white')
    
    # ========== 多模态 ==========
    with dot.subgraph(name='cluster_multi') as sub:
        sub.attr(label='🎨 多模态引擎', style='filled,rounded', 
                 fillcolor='#00201A', fontcolor='#80CBC4', fontsize='14', color='#009688')
        sub.node('multimodal', 'MultimodalProcessor\n文本处理 · 图片分析\n音频处理', 
                fillcolor='#004D40', fontcolor='white')
    
    # ========== 底部数据层 ==========
    with dot.subgraph(name='cluster_data') as sub:
        sub.attr(label='📦 数据流与基础设施', style='filled,rounded', 
                 fillcolor='#1A1A1A', fontcolor='#B0BEC5', fontsize='14', color='#546E7A')
        sub.node('data', '事件驱动数据流 · 状态同步\n日志监控 · 错误处理', 
                fillcolor='#37474F', fontcolor='white')
    
    # ========== 连接线 ==========
    dot.edge('user', 'orchestrator', color='#42A5F5', penwidth='2')
    dot.edge('orchestrator', 'agent', color='#42A5F5', penwidth='2')
    dot.edge('scheduler', 'agent', color='#64B5F6', penwidth='1.5', style='dashed')
    
    # Agent ↔ 各模块双向连接
    dot.edge('agent', 'llm', color='#FF9800', penwidth='2', dir='both')
    dot.edge('agent', 'memory', color='#FF5722', penwidth='2', dir='both')
    dot.edge('agent', 'tools', color='#7C4DFF', penwidth='2', dir='both')
    dot.edge('agent', 'multimodal', color='#009688', penwidth='2', dir='both')
    
    # 数据流
    dot.edge('agent', 'data', color='#78909C', penwidth='1.5', style='dotted')
    dot.edge('llm', 'data', color='#78909C', penwidth='1', style='dotted')
    dot.edge('multimodal', 'data', color='#78909C', penwidth='1', style='dotted')
    
    # 工具之间的连接
    dot.edge('tools', 'data', color='#78909C', penwidth='1', style='dotted')
    
    # ========== 渲染 ==========
    output_path = '/work/agent-forge/diagrams/agentforge_architecture_v2'
    dot.render(output_path, format='png', cleanup=True)
    print(f'✅ Graphviz 架构图已生成: {output_path}.png')

create_arch_graphviz()
