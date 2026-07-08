import {
  Layers,
  Cpu,
  Puzzle,
  Database,
  GitBranch,
  Shield,
} from 'lucide-react';
import './About.css';

const coreComponents = [
  {
    icon: <Cpu size={24} />,
    title: 'Agent 引擎',
    desc: '核心智能体运行时，负责消息处理、工具调用、记忆管理和决策循环。',
  },
  {
    icon: <Layers size={24} />,
    title: 'MultiAgentSystem',
    desc: '多智能体编排系统，支持 Agent 间的直接通信、任务分配与结果聚合。',
  },
  {
    icon: <Puzzle size={24} />,
    title: 'Tool 系统',
    desc: '可插拔工具注册机制，提供函数调用、API 集成和自定义工具链扩展。',
  },
  {
    icon: <Database size={24} />,
    title: 'Memory 模块',
    desc: '分层记忆架构，包括短期对话缓存和长期向量存储检索。',
  },
  {
    icon: <GitBranch size={24} />,
    title: 'TaskScheduler',
    desc: '任务调度引擎，支持定时触发、依赖解析和分布式执行。',
  },
  {
    icon: <Shield size={24} />,
    title: 'MockLLM',
    desc: '内置模拟 LLM 提供者，支持预设响应和可编程行为，方便测试。',
  },
];

const techStack = [
  { name: 'TypeScript', desc: '类型安全的全栈开发' },
  { name: 'Node.js', desc: '高性能事件驱动运行时' },
  { name: 'OpenAI API', desc: '兼容主流 LLM 接口' },
  { name: 'Vector DB', desc: '记忆检索后端适配' },
  { name: 'WebSocket', desc: '实时 Agent 通信' },
  { name: 'Docker', desc: '容器化一键部署' },
];

export default function About() {
  return (
    <div className="page-wrapper">
      {/* Header */}
      <section className="about-header">
        <div className="container">
          <div className="section-title">
            <h2>关于 AgentForge</h2>
            <p>重新定义多智能体开发体验</p>
          </div>
        </div>
      </section>

      {/* Background */}
      <section className="about-section">
        <div className="container about-grid">
          <div className="about-text">
            <h3>项目背景</h3>
            <p>
              随着大语言模型（LLM）能力的飞速发展，单个 Agent 已经能够完成越来越复杂的任务。
              然而，当面对需要多步骤推理、多样化技能组合和长期规划的现实场景时，
              单一 Agent 的能力边界逐渐显现。
            </p>
            <p>
              AgentForge 应运而生 —— 一个专注于多智能体编排的轻量级框架。
              它提供了从单 Agent 到多 Agent 协同的无缝升级路径，
              让你可以像搭建积木一样构建复杂的 AI 应用。
            </p>
            <p>
              我们相信，AI 的未来不是单个超级智能体，而是智能体生态系统的协作。
              AgentForge 正是为此而设计。
            </p>
          </div>
          <div className="about-arch">
            <div className="arch-diagram">
              <div className="arch-title">系统架构</div>
              <div className="arch-layer arch-app">
                <span>应用层</span>
                <div className="arch-inner">
                  <div className="arch-box">Chat</div>
                  <div className="arch-box">Workflow</div>
                  <div className="arch-box">API</div>
                </div>
              </div>
              <div className="arch-arrow">▼</div>
              <div className="arch-layer arch-orch">
                <span>编排层</span>
                <div className="arch-inner">
                  <div className="arch-box">MultiAgentSystem</div>
                  <div className="arch-box">TaskScheduler</div>
                </div>
              </div>
              <div className="arch-arrow">▼</div>
              <div className="arch-layer arch-agent">
                <span>Agent 层</span>
                <div className="arch-inner">
                  <div className="arch-box">Agent</div>
                  <div className="arch-box">Tool</div>
                  <div className="arch-box">Memory</div>
                </div>
              </div>
              <div className="arch-arrow">▼</div>
              <div className="arch-layer arch-llm">
                <span>LLM 层</span>
                <div className="arch-inner">
                  <div className="arch-box">LLM Provider</div>
                  <div className="arch-box">MockLLM</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Core Components */}
      <section className="about-section about-components">
        <div className="container">
          <div className="section-title">
            <h2>核心组件</h2>
            <p>模块化设计，灵活组合</p>
          </div>
          <div className="components-grid">
            {coreComponents.map((c, i) => (
              <div key={i} className="component-card">
                <div className="component-icon">{c.icon}</div>
                <h3>{c.title}</h3>
                <p>{c.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Tech Stack */}
      <section className="about-section">
        <div className="container">
          <div className="section-title">
            <h2>技术栈</h2>
            <p>现代技术，坚实根基</p>
          </div>
          <div className="tech-stack">
            {techStack.map((t, i) => (
              <div key={i} className="tech-item">
                <div className="tech-dot" />
                <div>
                  <strong>{t.name}</strong>
                  <span>{t.desc}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}
