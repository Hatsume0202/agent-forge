import CodeBlock from '../components/CodeBlock';
import './APIDocs.css';

const sections = [
  {
    id: 'agent',
    title: 'Agent 类',
    desc: '核心智能体类，封装了 LLM 调用、工具使用和记忆管理。',
    api: [
      {
        name: 'constructor(options)',
        desc: '创建一个新的 Agent 实例。',
        params: [
          { name: 'options.name', type: 'string', desc: 'Agent 名称' },
          { name: 'options.llm', type: 'LLMProvider', desc: 'LLM 提供者实例' },
          { name: 'options.systemPrompt', type: 'string', desc: '系统提示词' },
          { name: 'options.tools', type: 'Tool[]', desc: '（可选）注册的工具列表' },
          { name: 'options.memory', type: 'Memory', desc: '（可选）记忆模块' },
        ],
        code: `const agent = new Agent({
  name: 'MyAgent',
  llm: new MockLLM({ responses: [...] }),
  systemPrompt: '你是一个助手',
  tools: [searchTool],
  memory: new BufferMemory(),
});`,
      },
      {
        name: 'agent.run(input)',
        type: 'Promise<string>',
        desc: '运行 Agent，处理输入并返回响应。',
        code: `const reply = await agent.run('你好！');
console.log(reply); // Agent 回复内容`,
      },
      {
        name: 'agent.addTool(tool)',
        desc: '向 Agent 注册一个工具。',
        code: `agent.addTool(new Tool({
  name: 'calculator',
  description: '执行数学计算',
  handler: (expr) => eval(expr),
}));`,
      },
      {
        name: 'agent.setMemory(memory)',
        desc: '设置 Agent 的记忆模块。',
        code: `agent.setMemory(new VectorMemory({
  dimension: 384,
  backend: new InMemoryBackend(),
}));`,
      },
    ],
  },
  {
    id: 'multi-agent',
    title: 'MultiAgentSystem 类',
    desc: '多智能体编排系统，管理多个 Agent 的协作。',
    api: [
      {
        name: 'constructor(options)',
        desc: '创建多智能体系统。',
        params: [
          { name: 'options.agents', type: 'Agent[]', desc: 'Agent 列表' },
          { name: 'options.strategy', type: 'string', desc: '编排策略（sequential/parallel/round-robin）' },
        ],
        code: `const system = new MultiAgentSystem({
  agents: [writer, reviewer, editor],
  strategy: 'sequential',
});`,
      },
      {
        name: 'system.start()',
        type: 'Promise<void>',
        desc: '启动系统，开始 Agent 间的协调运行。',
        code: `await system.start();
// 系统开始按策略调度 Agent`,
      },
      {
        name: 'system.broadcast(message)',
        type: 'Promise<AgentResponse[]>',
        desc: '向所有 Agent 广播消息。',
        code: `const responses = await system.broadcast(
  '请分析这份数据并给出建议'
);
responses.forEach(r => console.log(r.agent, r.text));`,
      },
      {
        name: 'system.getAgent(name)',
        type: 'Agent | undefined',
        desc: '按名称获取 Agent 实例。',
        code: `const agent = system.getAgent('Writer');
if (agent) {
  const result = await agent.run('写一首诗');
}`,
      },
    ],
  },
  {
    id: 'task-scheduler',
    title: 'TaskScheduler 类',
    desc: '任务调度器，支持定时、循环和依赖任务。',
    api: [
      {
        name: 'constructor()',
        desc: '创建任务调度器实例。',
        code: `const scheduler = new TaskScheduler();`,
      },
      {
        name: 'scheduler.addTask(task)',
        type: 'string',
        desc: '添加一个任务，返回任务 ID。',
        params: [
          { name: 'task.id', type: 'string', desc: '（可选）任务 ID' },
          { name: 'task.handler', type: 'Function', desc: '任务处理函数' },
          { name: 'task.schedule', type: 'Schedule', desc: '调度配置' },
          { name: 'task.dependsOn', type: 'string[]', desc: '（可选）依赖任务 ID' },
        ],
        code: `const taskId = scheduler.addTask({
  id: 'daily-report',
  handler: async () => {
    const report = await agent.run('生成日报');
    await sendEmail(report);
  },
  schedule: { cron: '0 9 * * *' },
});`,
      },
      {
        name: 'scheduler.removeTask(id)',
        type: 'boolean',
        desc: '移除一个任务。',
        code: `scheduler.removeTask('daily-report');`,
      },
      {
        name: 'scheduler.listTasks()',
        type: 'Task[]',
        desc: '列出所有已注册的任务。',
        code: `const tasks = scheduler.listTasks();
tasks.forEach(t => {
  console.log(t.id, t.status);
});`,
      },
    ],
  },
  {
    id: 'tool',
    title: 'Tool 类',
    desc: '工具类，为 Agent 提供可调用的外部能力。',
    api: [
      {
        name: 'constructor(options)',
        desc: '创建一个工具。',
        params: [
          { name: 'options.name', type: 'string', desc: '工具名称' },
          { name: 'options.description', type: 'string', desc: '工具描述' },
          { name: 'options.handler', type: 'Function', desc: '工具处理函数' },
          { name: 'options.parameters', type: 'object', desc: '（可选）参数 JSON Schema' },
        ],
        code: `const weatherTool = new Tool({
  name: 'getWeather',
  description: '查询城市天气',
  parameters: {
    type: 'object',
    properties: {
      city: { type: 'string' },
    },
  },
  handler: async ({ city }) => {
    const data = await fetchWeatherAPI(city);
    return data;
  },
});

agent.addTool(weatherTool);`,
      },
    ],
  },
  {
    id: 'memory',
    title: 'Memory 模块',
    desc: '记忆模块，为 Agent 提供短期和长期记忆能力。',
    api: [
      {
        name: 'BufferMemory',
        desc: '缓冲记忆，在上下文中保留最近的对话历史。',
        code: `const memory = new BufferMemory({
  maxTokens: 4000,
  maxMessages: 20,
});

await memory.add({ role: 'user', content: '你好' });
await memory.add({ role: 'assistant', content: '你好！' });
const history = await memory.getContext();`,
      },
      {
        name: 'VectorMemory',
        desc: '向量记忆，基于语义相似度检索相关记忆。',
        code: `const memory = new VectorMemory({
  dimension: 384,
  topK: 5,
  backend: new InMemoryBackend(),
});

await memory.store(
  '用户偏好：喜欢简洁的回答',
  { type: 'preference' }
);

const related = await memory.query(
  '用户喜欢什么风格？'
);`,
      },
    ],
  },
  {
    id: 'mock-llm',
    title: 'MockLLM 类',
    desc: '模拟 LLM 提供者，用于开发和测试。',
    api: [
      {
        name: 'constructor(options)',
        desc: '创建模拟 LLM。',
        params: [
          { name: 'options.responses', type: 'string[]', desc: '预设响应列表（循环使用）' },
          { name: 'options.delay', type: 'number', desc: '（可选）模拟延迟（ms）' },
        ],
        code: `const llm = new MockLLM({
  responses: [
    '这是第一次回复',
    '这是第二次回复',
    '这是第三次回复',
  ],
  delay: 500, // 模拟 500ms 延迟
});

const agent = new Agent({
  name: 'TestAgent',
  llm,
});`,
      },
    ],
  },
];

export default function APIDocs() {
  return (
    <div className="page-wrapper">
      <div className="container">
        <div className="section-title">
          <h2>API 文档</h2>
          <p>完整的 API 参考手册</p>
        </div>

        {/* Sidebar nav */}
        <div className="api-layout">
          <nav className="api-sidebar">
            <h4>类参考</h4>
            <ul>
              {sections.map((s) => (
                <li key={s.id}>
                  <a href={`#/api#${s.id}`}>{s.title}</a>
                </li>
              ))}
            </ul>
          </nav>

          <div className="api-content">
            {sections.map((section) => (
              <section key={section.id} id={section.id} className="api-section">
                <h3>{section.title}</h3>
                <p className="api-section-desc">{section.desc}</p>

                {section.api.map((item, i) => (
                  <div key={i} className="api-item">
                    <h4 className="api-item-name">{item.name}</h4>
                    {item.type && (
                      <span className="api-item-type">→ {item.type}</span>
                    )}
                    <p className="api-item-desc">{item.desc}</p>

                    {item.params && (
                      <div className="api-params">
                        <h5>参数</h5>
                        <table className="params-table">
                          <thead>
                            <tr>
                              <th>名称</th>
                              <th>类型</th>
                              <th>描述</th>
                            </tr>
                          </thead>
                          <tbody>
                            {item.params.map((p, j) => (
                              <tr key={j}>
                                <td><code>{p.name}</code></td>
                                <td><code>{p.type}</code></td>
                                <td>{p.desc}</td>
                              </tr>
                            ))}
                          </tbody>
                        </table>
                      </div>
                    )}

                    {item.code && <CodeBlock language="javascript" code={item.code} />}
                  </div>
                ))}
              </section>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
