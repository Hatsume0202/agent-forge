import { useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Menu, X, ExternalLink } from 'lucide-react';
import './Navbar.css';

const links = [
  { path: '/', label: '首页' },
  { path: '/about', label: '介绍' },
  { path: '/quickstart', label: '快速上手' },
  { path: '/api', label: 'API文档' },
  { path: '/demo', label: '在线演示' },
];

export default function Navbar() {
  const [open, setOpen] = useState(false);
  const location = useLocation();

  const close = () => setOpen(false);

  return (
    <nav className="navbar">
      <div className="navbar-inner container">
        <Link to="/" className="navbar-logo" onClick={close}>
          <span className="logo-icon">🔥</span>
          <span className="logo-text">AgentForge</span>
        </Link>

        <button
          className="navbar-toggle"
          onClick={() => setOpen(!open)}
          aria-label="Toggle menu"
        >
          {open ? <X size={24} /> : <Menu size={24} />}
        </button>

        <div className={`navbar-menu ${open ? 'open' : ''}`}>
          {links.map((l) => (
            <Link
              key={l.path}
              to={l.path}
              className={`navbar-link ${location.pathname === l.path ? 'active' : ''}`}
              onClick={close}
            >
              {l.label}
            </Link>
          ))}
          <a
            href="https://github.com"
            target="_blank"
            rel="noopener noreferrer"
            className="navbar-github"
            onClick={close}
          >
            <ExternalLink size={16} />
            <span>GitHub</span>
          </a>
        </div>
      </div>
    </nav>
  );
}
