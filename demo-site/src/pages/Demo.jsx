import { useState, useCallback, useRef } from 'react';
import { Play, RotateCcw, Terminal as TerminalIcon } from 'lucide-react';
import CodeBlock from '../components/CodeBlock';
import './Demo.css';

const examples = [
  {
    id: 'hello',
    title: 'Hello Agent',
    desc: '创建一个简单的 Agent 并对话',
    code: `import { Agent, MockLLM } from 'agent-forge';

const agent = new Agent({
  name: 'HelloAgent',
  llm: new MockLLM({
    responses: [
      "你好！我是 AgentForge 智能体。很高兴认识你！",
      "我可以帮你完成各种任务，比如搜索信息、编写代码、分析数据等。",
    ],
  }),
  systemPrompt: '你是一个友好的 AI 助手。',
});

const reply = await agent.run('你好！请问你能做什么？');
console.log(reply);`,
    output: [
      { type: 'system', text: '🚀 Agent "HelloAgent" 启动中...' },
      { type: 'system', text: '📝 System Prompt: "你是一个友好的 AI 助手。"' },
      { type: 'user', text: '你好！请问你能做什么？' },
      { type: 'agent', text: '你好！我是 AgentForge 智能体。很高兴认识你！', agent: 'HelloAgent' },
      { type: 'thinking', text: '🤔 Agent 正在处理..."我可以帮你完成各种任务..."' },
      { type: 'agent', text: '我可以帮你完成各种任务，比如搜索信息、编写代码、分析数据等。', agent: 'HelloAgent' },
      { type: 'system', text: '✅ 对话完成 (2 轮)' },
    ],
  },
  {
    id: 'multi-agent',
    title: '多 Agent 协作',
    desc: 'Writer 和 Reviewer 协作完成文章',
    code: `import { Agent, MockLLM, MultiAgentSystem } from 'agent-forge';

const writer = new Agent({
  name: 'Writer',
  llm: new MockLLM({
    responses: [
      "# AI 改变世界\\n\\n人工智能技术正在重塑各行各业...",
    ],
  }),
  systemPrompt: '你是一个专业的科技作家。',
});

const reviewer = new Agent({
  name: 'Reviewer',
  llm: new MockLLM({
    responses: [
      "文章架构清晰，建议增加数据支撑。整体评价: 优秀。",
    ],
  }),
  systemPrompt: '你是一个资深编辑。',
});

const system = new MultiAgentSystem({
  agents: [writer, reviewer],
  strategy: 'sequential',
});

// Writer 先写，Reviewer 再审
const article = await writer.run(\`写一篇关于 AI 的文章\`);
const feedback = await reviewer.run(\`审阅文章:\n\${article}\`);
console.log('Feedback:', feedback);`,
    output: [
      { type: 'system', text: '🤖 MultiAgentSystem 初始化完成' },
      { type: 'system', text: '📋 策略: sequential | Agents: [Writer, Reviewer]' },
      { type: 'system', text: '▶️ 阶段 1/2: Writer 开始写作...' },
      { type: 'user', text: '写一篇关于 AI 的文章', agent: 'Writer' },
      { type: 'thinking', text: '✍️ Writer 正在创作...' },
      { type: 'agent', text: '# AI 改变世界\n\n人工智能技术正在重塑各行各业...', agent: 'Writer' },
      { type: 'system', text: '✅ Writer 完成' },
      { type: 'system', text: '▶️ 阶段 2/2: Reviewer 开始审阅...' },
      { type: 'user', text: '审阅文章:\n# AI 改变世界...', agent: 'Reviewer' },
      { type: 'thinking', text: '🔍 Reviewer 正在审阅...' },
      { type: 'agent', text: '文章架构清晰，建议增加数据支撑。整体评价: 优秀。', agent: 'Reviewer' },
      { type: 'system', text: '✅ 多 Agent 协作完成' },
    ],
  },
  {
    id: 'tools',
    title: '工具调用',
    desc: 'Agent 使用工具查询天气和计算',
    code: `import { Agent, MockLLM, Tool } from 'agent-forge';

const weatherTool = new Tool({
  name: 'getWeather',
  description: '获取城市天气',
  handler: ({ city }) => {
    const data = { '北京': '晴 25°C', '上海': '多云 28°C' };
    return data[city] || '未知城市';
  },
});

const calcTool = new Tool({
  name: 'calculator',
  description: '数学计算',
  handler: ({ expr }) => String(eval(expr)),
});

const agent = new Agent({
  name: 'ToolAgent',
  llm: new MockLLM({
    responses: [
      "让我帮你查一下北京的天气。",
      "北京今天天气晴朗，气温25°C。",
      "计算结果是 42。",
    ],
  }),
  systemPrompt: '你是一个可以使用工具的助手。',
  tools: [weatherTool, calcTool],
});

await agent.run('北京天气怎么样？');
await agent.run('计算 6 * 7');`,
    output: [
      { type: 'system', text: '🔧 已注册工具: [getWeather, calculator]' },
      { type: 'user', text: '北京天气怎么样？' },
      { type: 'thinking', text: '🔍 Agent 选择工具: getWeather' },
      { type: 'agent', text: '让我帮你查一下北京的天气。', agent: 'ToolAgent' },
      { type: 'tool', text: '🔧 getWeather({ city: "北京" }) → "晴 25°C"' },
      { type: 'agent', text: '北京今天天气晴朗，气温25°C。', agent: 'ToolAgent' },
      { type: 'user', text: '计算 6 * 7' },
      { type: 'thinking', text: '🔍 Agent 选择工具: calculator' },
      { type: 'tool', text: '🔧 calculator({ expr: "6 * 7" }) → "42"' },
      { type: 'agent', text: '计算结果是 42。', agent: 'ToolAgent' },
      { type: 'system', text: '✅ 工具调用完成' },
    ],
  },
  {
    id: 'pipeline',
    title: '任务流水线',
    desc: '多阶段任务编排与调度',
    code: `import { TaskScheduler, Agent, MockLLM } from 'agent-forge';

const scheduler = new TaskScheduler();

const agent = new Agent({
  name: 'PipelineAgent',
  llm: new MockLLM({
    responses: [
      "数据提取完成: 共 100 条记录。",
      "数据分析完成: 平均值为 42。",
      "报告生成完毕，已保存。",
    ],
  }),
});

// 定义流水线任务
scheduler.addTask({
  id: 'extract',
  handler: () => agent.run('从数据库提取数据'),
  schedule: { now: true },
});

scheduler.addTask({
  id: 'analyze',
  handler: ()  => agent.run('分析提取的数据'),
  schedule: { now: true },
  dependsOn: ['extract'],
});

scheduler.addTask({
  id: 'report',
  handler: () => agent.run('生成分析报告'),
  schedule: { now: true },
  dependsOn: ['analyze'],
});

// 依赖: extract → analyze → report
await scheduler.run();`,
    output: [
      { type: 'system', text: '📋 任务流水线初始化' },
      { type: 'system', text: '📊 任务: [extract → analyze → report]' },
      { type: 'system', text: '▶️ 步骤 1/3: extract 开始' },
      { type: 'thinking', text: '💾 正在提取数据...' },
      { type: 'agent', text: '数据提取完成: 共 100 条记录。', agent: 'PipelineAgent' },
      { type: 'system', text: '✅ extract 完成 - 触发 analyze' },
      { type: 'system', text: '▶️ 步骤 2/3: analyze 开始' },
      { type: 'thinking', text: '📊 正在分析数据...' },
      { type: 'agent', text: '数据分析完成: 平均值为 42。', agent: 'PipelineAgent' },
      { type: 'system', text: '✅ analyze 完成 - 触发 report' },
      { type: 'system', text: '▶️ 步骤 3/3: report 开始' },
      { type: 'thinking', text: '📝 正在生成报告...' },
      { type: 'agent', text: '报告生成完毕，已保存。', agent: 'PipelineAgent' },
      { type: 'system', text: '✅ 流水线全部完成' },
    ],
  },
];

export default function Demo() {
  const [active, setActive] = useState(examples[0]);
  const [log, setLog] = useState([]);
  const [running, setRunning] = useState(false);
  const terminalRef = useRef(null);

  const runExample = useCallback(() => {
    if (running) return;
    setRunning(true);
    setLog([]);

    // Simulate streaming output
    const lines = active.output;
    let i = 0;
    const interval = setInterval(() => {
      if (i < lines.length) {
        setLog((prev) => [...prev, lines[i]]);
        // Auto scroll
        requestAnimationFrame(() => {
          if (terminalRef.current) {
            terminalRef.current.scrollTop = terminalRef.current.scrollHeight;
          }
        });
        i++;
      } else {
        clearInterval(interval);
        setRunning(false);
      }
    }, 400);
  }, [active, running]);

  const clearLog = useCallback(() => {
    setLog([]);
  }, []);

  return (
    <div className="page-wrapper">
      <div className="container">
        <div className="section-title">
          <h2>在线演示</h2>
          <p>在浏览器中体验 AgentForge 的核心功能</p>
        </div>

        <div className="demo-layout">
          {/* Left panel */}
          <div className="demo-left">
            <div className="demo-selector">
              <h4>选择示例</h4>
              <div className="demo-examples">
                {examples.map((ex) => (
                  <button
                    key={ex.id}
                    className={`demo-example-btn ${active.id === ex.id ? 'active' : ''}`}
                    onClick={() => {
                      if (!running) {
                        setActive(ex);
                        setLog([]);
                      }
                    }}
                  >
                    <span className="demo-example-title">{ex.title}</span>
                    <span className="demo-example-desc">{ex.desc}</span>
                  </button>
                ))}
              </div>
            </div>

            <div className="demo-code">
              <div className="demo-code-header">
                <h4>代码</h4>
              </div>
              <CodeBlock language="javascript" code={active.code} />
            </div>
          </div>

          {/* Right panel - Terminal */}
          <div className="demo-right">
            <div className="demo-terminal">
              <div className="demo-terminal-header">
                <div className="terminal-dots">
                  <span className="terminal-dot dot-red" />
                  <span className="terminal-dot dot-yellow" />
                  <span className="terminal-dot dot-green" />
                </div>
                <span className="terminal-title">
                  <TerminalIcon size={14} />
                  模拟终端
                </span>
                <div className="terminal-actions">
                  <button
                    className="terminal-btn"
                    onClick={runExample}
                    disabled={running}
                    title="运行"
                  >
                    <Play size={14} />
                  </button>
                  <button
                    className="terminal-btn"
                    onClick={clearLog}
                    disabled={running}
                    title="清空"
                  >
                    <RotateCcw size={14} />
                  </button>
                </div>
              </div>
              <div className="terminal-body" ref={terminalRef}>
                {log.length === 0 && (
                  <div className="terminal-placeholder">
                    <TerminalIcon size={32} />
                    <p>点击"运行"按钮查看模拟输出</p>
                  </div>
                )}
                {log.map((line, i) => (
                  <div key={i} className={`terminal-line terminal-${line.type}`}>
                    {line.type === 'user' && <span className="tl-prefix">🧑 </span>}
                    {line.type === 'agent' && <span className="tl-prefix">🤖 [{line.agent}] </span>}
                    {line.type === 'tool' && <span className="tl-prefix">🔧 </span>}
                    {line.type === 'thinking' && <span className="tl-prefix" />}
                    {line.type === 'system' && <span className="tl-prefix" />}
                    <span>{line.text}</span>
                  </div>
                ))}
                {running && (
                  <div className="terminal-cursor">▊</div>
                )}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
