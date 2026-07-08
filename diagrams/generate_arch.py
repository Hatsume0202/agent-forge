#!/usr/bin/env python3
"""
AgentForge 智能体架构图生成器
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import os

# 设置中文字体
plt.rcParams["font.sans-serif"] = ["Noto Sans CJK SC"]
plt.rcParams["axes.unicode_minus"] = False

def create_architecture_diagram():
    """生成 AgentForge 架构图"""
    
    fig, ax = plt.subplots(1, 1, figsize=(20, 14))
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 14)
    ax.axis('off')
    
    # 背景渐变效果
    bg = plt.Rectangle((0, 0), 20, 14, facecolor='#0a0e27', edgecolor='none', zorder=0)
    ax.add_patch(bg)
    
    # 装饰性粒子效果
    np = __import__('numpy')
    for _ in range(60):
        x = np.random.uniform(0, 20)
        y = np.random.uniform(0, 14)
        size = np.random.uniform(1, 3)
        alpha = np.random.uniform(0.1, 0.3)
        circle = plt.Circle((x, y), size * 0.05, color='#4fc3f7', alpha=alpha, zorder=1)
        ax.add_patch(circle)
    
    # ========== 标题 ==========
    ax.text(10, 13.2, '🔥 AgentForge 架构总览', fontsize=28, fontweight='bold',
            color='#FFD700', ha='center', va='center', zorder=5)
    ax.text(10, 12.5, '轻量级 · 可扩展 · 多模态 · 纯 Python', fontsize=14,
            color='#90CAF9', ha='center', va='center', zorder=5, style='italic')
    
    def draw_rounded_box(ax, x, y, w, h, color, label, details=None, emoji='', 
                          border_color='#ffffff33', text_color='white'):
        """绘制圆角矩形框"""
        box = FancyBboxPatch((x, y), w, h, 
                             boxstyle=f"round,pad=0.15,rounding_size=0.3",
                             facecolor=color, edgecolor=border_color, 
                             linewidth=2, zorder=3)
        ax.add_patch(box)
        
        # 添加阴影
        shadow = FancyBboxPatch((x+0.08, y-0.08), w, h,
                                boxstyle=f"round,pad=0.15,rounding_size=0.3",
                                facecolor='black', edgecolor='none',
                                alpha=0.3, zorder=2)
        ax.add_patch(shadow)
        
        cx, cy = x + w/2, y + h/2
        ax.text(cx, cy + 0.15, f'{emoji} {label}', fontsize=13, fontweight='bold',
                color=text_color, ha='center', va='center', zorder=4)
        
        if details:
            for i, detail in enumerate(details):
                ax.text(cx, cy - 0.35 - i*0.30, detail, fontsize=9,
                        color='#E0E0E0', ha='center', va='center', zorder=4,
                        style='italic')
    
    # ========== 核心模块 - 左侧 ==========
    col1_x = 0.5
    col_w = 4.2
    col_h = 1.6
    
    # 用户层
    draw_rounded_box(ax, col1_x, 10.8, col_w, 0.8, '#1565C0', 
                     '👤 用户/应用层', ['User Apps', 'CLI', 'API Calls'],
                     border_color='#42A5F5')
    
    # 编排层
    draw_rounded_box(ax, col1_x, 8.8, col_w, 1.6, '#0D47A1',
                     '🎯 编排引擎', ['Multi-Agent Orchestration', 
                                    'Task Scheduling & Pipeline',
                                    'Workflow Management'],
                     border_color='#1976D2')
    
    # Agent 核心
    draw_rounded_box(ax, col1_x, 6.6, col_w, 1.8, '#1A237E',
                     '🤖 Agent 核心', ['Agent Lifecycle', 
                                       'System Prompt Mgmt',
                                       'Context & State'],
                     border_color='#3F51B5')
    
    # ========== 中间模块 ==========
    col2_x = 5.5
    col2_w = 4.5
    
    # LLM 层
    draw_rounded_box(ax, col2_x, 10.8, col2_w, 0.8, '#E65100',
                     '🧠 LLM 接口层', ['MockLLM', 'OpenAI Compatible', 
                                      'Extensible LLM Adapter'],
                     border_color='#FF9800')
    
    # 记忆模块
    draw_rounded_box(ax, col2_x, 8.8, col2_w, 1.6, '#BF360C',
                     '🧩 记忆系统', ['Short-term Memory', 
                                    'Long-term Memory',
                                    'Semantic Recall'],
                     border_color='#FF5722')
    
    # 工具系统
    draw_rounded_box(ax, col2_x, 6.6, col2_w, 1.8, '#4A148C',
                     '🔧 工具系统', ['Calculator Tool', 
                                     'Weather Tool',
                                     'File Read Tool',
                                     'Web Search Tool'],
                     border_color='#7C4DFF')
    
    # ========== 右侧模块 ==========
    col3_x = 10.8
    col3_w = 4.3
    
    # 多模态处理器
    draw_rounded_box(ax, col3_x, 10.8, col3_w, 0.8, '#004D40',
                     '🎨 多模态引擎', ['Text Processing', 
                                      'Image Analysis (Simulated)',
                                      'Audio Processing (Simulated)'],
                     border_color='#009688')
    
    # 通信层
    draw_rounded_box(ax, col3_x, 8.8, col3_w, 1.6, '#1B5E20',
                     '📡 通信协议', ['Agent-to-Agent Protocol',
                                    'Event Bus',
                                    'Message Queue'],
                     border_color='#4CAF50')
    
    # 扩展接口
    draw_rounded_box(ax, col3_x, 6.6, col3_w, 1.8, '#311B92',
                     '🔌 扩展接口', ['Plugin System',
                                    'Custom Tool API',
                                    'Third-party Integrations'],
                     border_color='#B388FF')
    
    # ========== 底部 - 数据流层 ==========
    draw_rounded_box(ax, 0.5, 4.2, 14.6, 1.0, '#263238',
                     '📦 数据流与状态管理', ['Event-Driven Data Flow', 
                                           'State Synchronization',
                                           'Logging & Monitoring'],
                     border_color='#546E7A')
    
    # ========== 最底部 - 技术栈 ==========
    tech_str = '🧰 技术栈: Python 3.10+  |  零外部依赖  |  Type Hints  |  模块化设计  |  MIT 开源协议'
    draw_rounded_box(ax, 0.5, 2.5, 14.6, 0.9, '#1a1a2e',
                     '', [''],
                     border_color='#FFD700', text_color='#FFD700')
    ax.text(7.8, 3.0, tech_str, fontsize=12, color='#FFD700',
            ha='center', va='center', zorder=5, fontweight='bold')
    
    # ========== 连接箭头 ==========
    def draw_arrow(ax, x1, y1, x2, y2, color='#42A5F5', style='-'):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=color,
                                    linewidth=2, connectionstyle='arc3,rad=0.1'),
                    zorder=2)
    
    # 用户层 → 编排层
    draw_arrow(ax, col1_x + col_w/2, 10.8, col1_x + col_w/2, 10.5, '#42A5F5')
    # 编排层 → Agent核心
    draw_arrow(ax, col1_x + col_w/2, 8.8, col1_x + col_w/2, 8.5, '#42A5F5')
    # Agent核心 → 数据流
    draw_arrow(ax, col1_x + col_w/2, 6.6, col1_x + col_w/2, 5.2, '#42A5F5')
    
    # LLM ↔ Agent核心
    draw_arrow(ax, col1_x + col_w, 7.5, col2_x, 7.5, '#FF9800')
    # 记忆 ↔ Agent核心
    draw_arrow(ax, col1_x + col_w, 8.0, col2_x, 8.0, '#FF5722')
    # 工具 → Agent核心
    draw_arrow(ax, col2_x + col2_w, 7.5, col3_x, 7.5, '#7C4DFF')
    
    # 右侧连接
    draw_arrow(ax, 10.8, 7.5, col2_x + col2_w, 7.5, '#009688')
    
    # 多模态 → 数据流
    draw_arrow(ax, col3_x + col3_w/2, 10.8, col3_x + col3_w/2, 5.2, '#009688', style='--')
    # 扩展 → 数据流
    draw_arrow(ax, col3_x + col3_w/2, 6.6, col3_x + col3_w/2, 5.2, '#B388FF', style='--')
    
    # ========== 图例 ==========
    legend_y = 0.6
    legend_items = [
        ('🎯 编排与核心', '#0D47A1'),
        ('🧠 LLM 接口', '#E65100'),
        ('🎨 多模态', '#004D40'),
        ('🔧 工具与扩展', '#4A148C'),
        ('🧩 记忆系统', '#BF360C'),
        ('📡 通信层', '#1B5E20'),
    ]
    
    for i, (label, color) in enumerate(legend_items):
        patch = mpatches.Patch(facecolor=color, edgecolor='#ffffff44', label=label)
        plt.legend(handles=[patch for _ in range(1)], loc='lower center',
                   framealpha=0.8, fontsize=8, ncol=6)
    
    # 手动绘制图例
    for i, (label, color) in enumerate(legend_items):
        x = 2.0 + i * 2.5
        rect = FancyBboxPatch((x, legend_y), 0.4, 0.3,
                              boxstyle="round,pad=0.05",
                              facecolor=color, edgecolor='#ffffff44',
                              linewidth=1, zorder=5)
        ax.add_patch(rect)
        ax.text(x + 0.5, legend_y + 0.15, label, fontsize=9, color='white',
                va='center', zorder=5)
    
    # 版本信息
    ax.text(10, 0.15, 'AgentForge v0.1.0  |  2026 AI Agent 技术趋势  |  架构图',
            fontsize=8, color='#666666', ha='center', va='center', zorder=5,
            style='italic')
    
    plt.tight_layout()
    output_path = '/work/agent-forge/diagrams/agentforge_architecture.png'
    plt.savefig(output_path, dpi=150, bbox_inches='tight', 
                facecolor='#0a0e27', edgecolor='none')
    plt.close()
    print(f'✅ 架构图已生成: {output_path}')
    return output_path

if __name__ == '__main__':
    create_architecture_diagram()
