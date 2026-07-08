import { Heart } from 'lucide-react';
import './Footer.css';

export default function Footer() {
  return (
    <footer className="footer">
      <div className="container footer-inner">
        <div className="footer-brand">
          <span className="footer-logo">🔥 AgentForge</span>
          <p className="footer-desc">
            下一代多智能体编排框架 —— 构建、协调、扩展你的 AI 智能体。
          </p>
        </div>

        <div className="footer-links">
          <div className="footer-col">
            <h4>导航</h4>
            <a href="#/">首页</a>
            <a href="#/about">介绍</a>
            <a href="#/quickstart">快速上手</a>
            <a href="#/api">API文档</a>
            <a href="#/demo">在线演示</a>
          </div>
          <div className="footer-col">
            <h4>资源</h4>
            <a href="https://github.com" target="_blank" rel="noopener noreferrer">GitHub</a>
            <a href="https://github.com" target="_blank" rel="noopener noreferrer">Issues</a>
            <a href="https://github.com" target="_blank" rel="noopener noreferrer">Releases</a>
          </div>
        </div>

        <div className="footer-bottom">
          <p>
            &copy; {new Date().getFullYear()} AgentForge. Built with{' '}
            <Heart size={14} className="footer-heart" /> and React.
          </p>
        </div>
      </div>
    </footer>
  );
}
