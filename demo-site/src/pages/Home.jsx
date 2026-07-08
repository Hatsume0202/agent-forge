import { Link } from 'react-router-dom';
import {
  Bot,
  Workflow,
  Wrench,
  Eye,
  HardDrive,
  CalendarClock,
  ArrowRight,
  ChevronRight,
} from 'lucide-react';
import './Home.css';

const features = [
  {
    icon: <Bot size={28} />,
    title: '多智能体编排',
    desc: '定义、编排和协调多个 AI 智能体，实现复杂任务的自动化协作与分工。',
  },
  {
    icon: <Workflow size={28} />,
    title: '模拟 LLM',
    desc: '内置 MockLLM 引擎，无需外部 API 即可快速开发和测试智能体行为。',
  },
  {
    icon: <Wrench size={28} />,
    title: '工具系统',
    desc: '灵活的 Tool 定义和注册机制，轻松扩展智能体的能力边界。',
  },
  {
    icon: <Eye size={28} />,
    title: '多模态处理',
    desc: '支持文本、图像、代码等多模态输入的处理与理解能力。',
  },
  {
    icon: <HardDrive size={28} />,
    title: '记忆管理',
    desc: '短期与长期记忆模块，让智能体持续学习和积累经验。',
  },
  {
    icon: <CalendarClock size={28} />,
    title: '任务调度',
    desc: '强大的 TaskScheduler 支持定时、循环、依赖任务的灵活调度。',
  },
];

export default function Home() {
  return (
    <div className="page-wrapper">
      {/* Hero */}
      <section className="hero-section">
        <div className="hero-bg" />
        <div className="container hero-content">
          <div className="hero-badge">v2.0.0 — 新一代多智能体框架</div>
          <h1 className="hero-title">
            构建、编排、扩展
            <br />
            <span className="hero-title-glow">你的 AI 智能体</span>
          </h1>
          <p className="hero-subtitle">
            AgentForge 是一个轻量级、高性能的多智能体编排框架，
            提供模拟 LLM、工具系统、记忆管理等开箱即用的能力。
          </p>
          <div className="hero-actions">
            <Link to="/quickstart" className="btn-primary">
              快速上手 <ArrowRight size={18} />
            </Link>
            <Link to="/api" className="btn-secondary">
              API 文档
            </Link>
          </div>
          <div className="hero-stats">
            <div className="hero-stat">
              <span className="hero-stat-value">10k+</span>
              <span className="hero-stat-label">周下载量</span>
            </div>
            <div className="hero-stat">
              <span className="hero-stat-value">99%</span>
              <span className="hero-stat-label">测试覆盖率</span>
            </div>
            <div className="hero-stat">
              <span className="hero-stat-value">零依赖</span>
              <span className="hero-stat-label">核心模块</span>
            </div>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="features-section">
        <div className="container">
          <div className="section-title">
            <h2>核心特性</h2>
            <p>AgentForge 提供全方位智能体开发能力</p>
          </div>
          <div className="features-grid">
            {features.map((f, i) => (
              <div key={i} className="feature-card">
                <div className="feature-icon">{f.icon}</div>
                <h3>{f.title}</h3>
                <p>{f.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="cta-section">
        <div className="container cta-content">
          <h2>准备好开始了吗？</h2>
          <p>只需几分钟，即可体验 AgentForge 的强大能力。</p>
          <Link to="/quickstart" className="btn-primary">
            开始使用 <ChevronRight size={18} />
          </Link>
        </div>
      </section>
    </div>
  );
}
