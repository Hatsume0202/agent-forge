# 🔥 AgentForge — 你的 AI 智能体工坊

> **2026 年 AI 智能体技术趋势 · 轻量级开源框架**
>
> 多智能体编排 · 多模态交互 · 零外部依赖 · 纯 Python

---

## 🎯 项目简介

**AgentForge** 是一个面向 2026 年 AI 智能体技术趋势的轻量级 Python 框架。它让你可以：

- 🤖 **轻松创建 AI 智能体** — 几行代码就能拥有一个智能体
- 👥 **编排多智能体团队** — 让多个 Agent 协作完成复杂任务
- 🔧 **扩展工具系统** — 内置计算器、天气、搜索等工具
- 🧠 **管理记忆** — 短期 + 长期记忆，让 Agent"记住"上下文
- 🎨 **多模态交互** — 文本、图片、音频处理（模拟）
- ⏰ **任务调度编排** — 优先级队列、依赖链管理

无需 API Key，无需 GPU，**开箱即用**！

---

## 🚀 快速开始

### 安装

```bash
pip install agent-forge
# 或从源码安装
git clone https://github.com/Hatsume0202/agent-forge.git
cd agent-forge/agent-framework
pip install -e .
```

### 第一个智能体

```python
from agent_forge import Agent

# 创建你的第一个 AI 智能体
agent = Agent(name="小助手 ✨")

# 和它聊天
result = agent.run("你好！今天天气怎么样？")
print(result)
```

### 多智能体协作

```python
from agent_forge import Agent, MultiAgentSystem

# 创建三个专业 Agent
writer = Agent(name="写作助手 ✍️", system_prompt="你是文案写作专家")
coder = Agent(name="代码助手 💻", system_prompt="你是 Python 开发专家")
analyst = Agent(name="数据分析师 📊", system_prompt="你是数据分析专家")

# 创建多智能体系统
system = MultiAgentSystem(agents=[writer, coder, analyst])

# 编排工作流：写作 → 编码实现 → 数据分析
results = system.orchestrate([
    {"agent": "写作助手 ✍️", "task": "写一个计算器应用的介绍"},
    {"agent": "代码助手 💻", "task": "用 Python 实现这个计算器"},
    {"agent": "数据分析师 📊", "task": "分析计算器的使用场景"},
])
```

---

## 🏗️ 项目结构

```
agent-forge/
├── agent-framework/          # Python 框架核心
│   ├── agent_forge/          # 源码
│   │   ├── core/             # 核心：Agent、MultiAgent、TaskScheduler
│   │   ├── llm/              # LLM 接口：BaseLLM、MockLLM
│   │   ├── memory/           # 记忆系统
│   │   ├── tools/            # 工具系统
│   │   ├── multimodal/       # 多模态处理器
│   │   └── examples/         # 开箱即用的示例
│   ├── tests/                # 42 个单元测试
│   └── setup.py              # pip install 支持
├── demo-site/                # React 演示网站
├── diagrams/                 # 架构图等资源
└── README.md                 # 就是本文件
```

---

## ✨ 核心特性

| 特性 | 说明 | 难度 |
|:-----|:-----|:----:|
| 🤖 **Agent 引擎** | 集 LLM、工具、记忆于一体 | ⭐ |
| 👥 **多智能体编排** | 任务委派、工作流编排、广播通信 | ⭐⭐ |
| 🔧 **工具系统** | Calculator、Weather、File、WebSearch | ⭐ |
| 🧠 **模拟 LLM** | 无需 API Key，4 种人格预设 | ⭐ |
| 🧩 **记忆管理** | 关键词回忆、自动记忆 | ⭐⭐ |
| 🎨 **多模态处理** | 文本、图片、音频统一接口 | ⭐⭐ |
| ⏰ **任务调度** | 优先级队列、依赖链管理 | ⭐⭐⭐ |
| 🔌 **插件架构** | 自定义工具、自定义 LLM | ⭐⭐⭐ |

---

## 🧪 运行测试

```bash
cd agent-framework
python3 -m pytest tests/ -v
```

42 个测试全部通过 ✅

---

## 🌐 演示网站

访问 [AgentForge 官方演示站](https://Hatsume0202.github.io/agent-forge/) 在线体验。

---

## 📊 2026 AI Agent 技术趋势

AgentForge 充分吸收了以下 2026 年 AI Agent 技术趋势：

1. **多智能体编排 (Multi-Agent Orchestration)** — Agent 团队协作
2. **多模态交互** — 文本 + 图像 + 音频融合
3. **工具学习 (Tool Learning)** — 智能体自主调用工具
4. **记忆增强 (Memory-Augmented Agents)** — 层次化记忆架构
5. **任务编排 (Task Orchestration)** — 复杂任务流水线
6. **可解释性 (Explainability)** — 透明的决策过程
7. **轻量化部署** — 零外部依赖，即装即用

---

## 📝 开源协议

本项目基于 **MIT License** 开源。

---

## 💬 加入我们

- ⭐ Star 这个仓库
- 🐛 提交 Issue
- 🔀 发起 Pull Request

**让 AI Agent 开发变得简单有趣！** 🚀
