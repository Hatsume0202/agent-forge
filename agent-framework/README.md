<!-- markdownlint-disable MD033 MD041 -->

<p align="center">
  <img src="https://via.placeholder.com/200x200/FF6B35/FFFFFF?text=🔥AF" alt="AgentForge Logo" width="200"/>
</p>

<h1 align="center">🔥 AgentForge</h1>

<p align="center">
  <strong>轻量级 Python AI 智能体框架</strong>
</p>

<p align="center">
  🤖 多智能体协作 · 🎨 多模态交互 · 🔧 工具调用 · ⏰ 任务编排 · 🧠 记忆管理
</p>

<p align="center">
  <a href="#-quick-start">快速开始</a> •
  <a href="#-features">特性</a> •
  <a href="#-installation">安装</a> •
  <a href="#-examples">示例</a> •
  <a href="#-architecture">架构</a>
</p>

---

## ✨ 简介

**AgentForge** 是一个面向 2026 年 AI 智能体技术趋势的轻量级开源框架。

它让你能够：
- 🤖 **快速构建 AI Agent** — 像搭积木一样简单
- 👥 **编排多 Agent 协作** — 让你的 AI 们组成梦之队
- 🔧 **使用和创建工具** — Agent 不再是"嘴强王者"
- ⏰ **调度任务流水线** — 自动化复杂工作流
- 🧠 **管理 Agent 记忆** — 让 Agent 不再"金鱼脑"
- 🎨 **多模态交互** — 文本、图片、音频全支持

最重要的是——**不需要 API key，不需要 GPU，开箱即用！** 🎉

## 🚀 快速开始

### 安装

```bash
cd agent-forge
pip install -e .
```

### 你的第一个 Agent

```python
from agent_forge import Agent

# 创建一个 Agent
agent = Agent(name="小 Forge 🔥")

# 让它干活！
result = agent.run("你好！请介绍一下你自己")
print(result)
```

### 多 Agent 协作

```python
from agent_forge import Agent, MultiAgentSystem

# 组建你的 AI 团队
writer = Agent(name="作家 📝", system_prompt="你是一个才华横溢的作家")
coder = Agent(name="程序员 💻", system_prompt="你是一个经验丰富的程序员")

team = MultiAgentSystem(name="AI 梦之队", agents={"writer": writer, "coder": coder})

# 委派任务
result = team.delegate_task("写一首诗", "writer")

# 编排工作流
results = team.orchestrate([
    {"agent": "writer", "task": "写一个故事大纲"},
    {"agent": "coder", "task": "根据故事写一个游戏", "depends_on": "步骤0"},
])
```

### 使用工具

```python
from agent_forge import Agent
from agent_forge.tools.builtin_tools import Calculator, WeatherTool

agent = Agent(
    name="工具人 🔧",
    tools=[Calculator(), WeatherTool()],
)

# Agent 会自动选择和使用工具！
result = agent.run("计算 2 的 10 次方")
print(result)
```

### 任务流水线

```python
from agent_forge import Agent, TaskScheduler

scheduler = TaskScheduler()
researcher = Agent(name="研究员 🔍")
analyst = Agent(name="分析狮 📊")

# 创建带依赖的任务
task1 = scheduler.add_task("研究 AI Agent", priority=1, agent=researcher)
task2 = scheduler.add_task("分析研究结果", priority=2, agent=analyst, dependencies=[task1])

# 执行调度
results = scheduler.run_cycle()
```

## 🎯 特性

| 特性 | 说明 |
|------|------|
| 🤖 **Agent 基类** | 集成了 LLM、工具、记忆的一体化 Agent |
| 👥 **多 Agent 系统** | 任务委派、工作流编排、广播 |
| 🔧 **工具系统** | 计算器、天气、搜索、文件读写... |
| 🧠 **记忆管理** | 短期记忆 + 关键词回忆 |
| ⏰ **任务调度** | 优先级队列、依赖管理、周期执行 |
| 🎨 **多模态** | 文本、图片、音频统一处理 |
| 🎭 **MockLLM** | 模拟 LLM，无需 API key |

## 🏗️ 项目结构

```
agent_forge/
├── core/           # 核心：Agent、MultiAgent、TaskScheduler
├── llm/            # LLM 接口和模拟实现
├── memory/         # 记忆系统
├── tools/          # 工具系统
├── multimodal/     # 多模态处理
└── examples/       # 示例代码
```

## 📦 安装

```bash
# 从源码安装
git clone https://github.com/agent-forge/agent-forge.git
cd agent-forge
pip install -e .
```

## 📚 示例

```bash
# "你好，世界！"
python -m agent_forge.examples.hello_agent

# 多智能体协作
python -m agent_forge.examples.multi_agent_demo

# 工具调用
python -m agent_forge.examples.tool_use_demo

# 任务流水线
python -m agent_forge.examples.task_pipeline
```

## 🧪 测试

```bash
python -m pytest tests/ -v
# 或
python -m unittest discover tests/ -v
```

## 🤝 贡献

AgentForge 欢迎贡献！无论是提 Issue、提交 PR，还是分享使用心得，都超级欢迎！

## 📄 许可证

[MIT License](LICENSE)

---

<p align="center">
  <strong>🔥 AgentForge — 你的 AI 智能体工厂</strong>
  <br>
  Made with ❤️ and 🐍 Python
</p>
