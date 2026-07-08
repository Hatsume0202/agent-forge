import CodeBlock from '../components/CodeBlock';
import './QuickStart.css';

export default function QuickStart() {
  return (
    <div className="page-wrapper">
      <div className="container">
        {/* Header */}
        <div className="section-title">
          <h2>快速上手</h2>
          <p>5 分钟体验 AgentForge</p>
        </div>

        {/* Install */}
        <section className="qs-section">
          <h3>📦 安装</h3>
          <p>使用 npm 或 yarn 安装 AgentForge：</p>

          <div className="qs-tabs">
            <div className="qs-tab-content">
              <CodeBlock
                language="bash"
                code="npm install agent-forge"
              />
            </div>
          </div>

          <p>或使用 yarn：</p>
          <CodeBlock
            language="bash"
            code="yarn add agent-forge"
          />
        </section>

        {/* Hello World */}
        <section className="qs-section">
          <h3>👋 Hello World</h3>
          <p>创建一个简单的 Agent，让它在 MockLLM 驱动下回答问题：</p>

          <CodeBlock
            language="javascript"
            code={`import { Agent, MockLLM } from 'agent-forge';

// 创建模拟 LLM
const llm = new MockLLM({
  responses: [
    "你好！我是 AgentForge 智能体。",
    "我可以帮助你完成各种任务。",
    "请问有什么可以帮你的？",
  ],
});

// 创建 Agent
const agent = new Agent({
  name: 'HelloAgent',
  llm,
  systemPrompt: '你是一个友好的助手。',
});

// 运行
async function main() {
  const reply = await agent.run('你好！');
  console.log(reply);
  // 输出: 你好！我是 AgentForge 智能体。
}

main();`}
          />

          <p>
            通过 <code>MockLLM</code>，你可以在不连接任何外部 API 的情况下
            测试 Agent 的行为逻辑。当需要接入真实模型时，只需替换为对应的 LLM Provider。
          </p>
        </section>

        {/* Multi-Agent */}
        <section className="qs-section">
          <h3>🤖 多 Agent 协作</h3>
          <p>AgentForge 的核心能力在于多智能体的编排。下面展示两个 Agent 协作完成任务：</p>

          <CodeBlock
            language="javascript"
            code={`import {
  Agent,
  MockLLM,
  MultiAgentSystem,
} from 'agent-forge';

// 创建两个 Agent
const writer = new Agent({
  name: 'Writer',
  llm: new MockLLM({
    responses: [
      "标题：AI 改变世界\\n\\n人工智能正在以前所未有的速度改变我们的生活。",
    ],
  }),
  systemPrompt: '你是一个作家，负责创作内容。',
});

const reviewer = new Agent({
  name: 'Reviewer',
  llm: new MockLLM({
    responses: [
      "文章写得不错！建议增加一些具体案例来增强说服力。",
    ],
  }),
  systemPrompt: '你是一个编辑，负责审阅内容。',
});

// 创建多 Agent 系统
const system = new MultiAgentSystem({
  agents: [writer, reviewer],
});

// Writer 写作 → Reviewer 审阅
async function main() {
  const article = await writer.run('写一篇关于 AI 的文章');
  console.log('Writer:', article);

  const feedback = await reviewer.run(
    '请审阅以下文章：\\n' + article
  );
  console.log('Reviewer:', feedback);
}

main();`}
          />

          <p>
            <code>MultiAgentSystem</code> 提供了更高级的编排能力，
            包括 Agent 间通信、任务路由、结果聚合等。
          </p>
        </section>

        {/* Next steps */}
        <section className="qs-section">
          <h3>🚀 下一步</h3>
          <ul className="qs-next-list">
            <li>📖 阅读完整的 <a href="#/api">API 文档</a></li>
            <li>🎮 在 <a href="#/demo">在线演示</a> 中体验更多功能</li>
            <li>📚 查看 GitHub 上的示例项目</li>
            <li>💬 加入社区讨论和贡献</li>
          </ul>
        </section>
      </div>
    </div>
  );
}
