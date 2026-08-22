# 🛡️ Aegis Multi-Agent OS Skill Pack

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Tests: 6/6 passing](https://img.shields.io/badge/Tests-6%2F6-brightgreen.svg)](#测试)

> 面向单智能体与多智能体系统的**系统级能力底座**。

提供一套**可安装、可配置、可治理、可测试、可扩展**的 Agent OS 风格能力系统。支持单 Agent 与多 Agent 两种模式，通过 Builder 引擎、Registry 注册中心、Router 路由器、Orchestrator 编排器与 Tool System 工具系统，实现多智能体协同。

---

## ⚡ 快速开始

```bash
git clone https://github.com/lfc1402046/aegis-multi-agent-os-skillpack.git
cd aegis-multi-agent-os-skillpack

# 跑演示
python demo.py

# 跑测试
python tests.py
```

---

## 🧩 5 大核心模块

| 模块 | 文件 | 职责 |
|---|---|---|
| **Agent 基类** | `agent.py` | 所有 Agent 必须继承的抽象类 |
| **Registry** | `registry.py` | Agent 注册中心，支持按能力查找 |
| **Router** | `router.py` | 任务路由（精准优先 > 通配符） |
| **Orchestrator** | `orchestrator.py` | 编排器：单调用 / 并行 / 流水线 |
| **Tool System** | `tools.py` | 工具注册与调用 |

---

## 🎯 4 种核心用法（来自 demo.py）

### 用法 1：单 Agent 调用

```python
orch = Orchestrator()
orch.add_agent(EchoAgent())

result = orch.dispatch({"type": "echo", "input": "Hello Aegis"})
# → {'status': 'success', 'agent': 'echo', 'output': 'Echo: Hello Aegis'}
```

### 用法 2：Agent 调用工具

```python
orch.add_tool("calculator", safe_calc, "安全计算")
result = orch.dispatch({
    "type": "math",
    "input": "12 * 8 + 5",
    "context": {"tools": orch.tools},
})
# → {'status': 'success', 'agent': 'math', 'output': '101'}
```

### 用法 3：串行流水线（占位符）

```python
tasks = [
    {"type": "echo", "input": "长文本..."},
    {"type": "summary", "input": "{step_1}"},  # 自动替换为 step_1 的 output
]
results = orch.pipeline(tasks)
```

### 用法 4：并行多视角

```python
results = orch.dispatch_parallel({"type": "echo", "input": "hi"})
# 所有能处理此类型的 Agent 同时跑
```

---

## 🏗️ 架构

```
                    ┌─────────────────────────┐
                    │      Orchestrator        │
                    │  (编排器：调度多 Agent)   │
                    └───────────┬──────────────┘
                                │
              ┌─────────────────┼─────────────────┐
              │                 │                 │
       ┌──────▼──────┐  ┌──────▼──────┐  ┌──────▼──────┐
       │   Router    │  │    Tools    │  │   Pipeline  │
       │ (任务路由)  │  │  (工具系统) │  │  (流水线)   │
       └──────┬──────┘  └──────▲──────┘  └──────▲──────┘
              │                 │                 │
              ▼                 │                 │
       ┌──────────────┐        │                 │
       │   Registry   │        │                 │
       │  (Agent 注册) │        │                 │
       └──────┬───────┘        │                 │
              │                │                 │
       ┌──────▼───────┬────────┴──┬──────────────┘
       │              │           │
   ┌───▼───┐    ┌────▼────┐  ┌───▼────┐
   │ Echo  │    │  Math   │  │Summary │
   │ Agent │    │  Agent  │  │ Agent  │
   └───────┘    └─────────┘  └────────┘
```

---

## 📦 项目结构

```
aegis-multi-agent-os-skillpack/
├── agent.py              # Agent 抽象基类
├── registry.py           # Agent 注册中心
├── router.py             # 任务路由
├── orchestrator.py       # 编排器
├── tools.py              # 工具系统
├── example_agents.py     # 3 个示例 Agent
├── demo.py               # 演示脚本（4 种用法）
├── tests.py              # 6 个单元测试
├── blueprints/           # 部署蓝图（预留）
├── schemas/              # 数据模型（预留）
├── runtime/              # 运行时（预留）
├── skills/               # 内置技能（预留）
├── tools/                # 内置工具（预留）
└── docs/                 # 架构文档（预留）
```

---

## 🧪 测试

```bash
python tests.py
```

**结果：6/6 通过**

| 测试 | 验证内容 |
|---|---|
| `test_dispatch_echo` | 单 Agent 调用 |
| `test_dispatch_math_uses_tool` | Agent 调用工具 |
| `test_exact_match_priority_over_wildcard` | 精准匹配优先于通配符 |
| `test_wildcard_fallback` | 未知类型兜底 |
| `test_pipeline_placeholder` | 流水线占位符替换 |
| `test_parallel_dispatch` | 并行多视角分派 |

---

## 🛠️ 扩展指南

### 添加自定义 Agent

```python
from agent import Agent

class MyAgent(Agent):
    def __init__(self):
        super().__init__("my_agent", capabilities=["my_task"])

    def handle(self, task: dict) -> dict:
        # 你的逻辑
        return {"status": "success", "agent": self.name, "output": "..."}

orch.add_agent(MyAgent())
```

### 添加自定义工具

```python
def my_tool(arg1: str) -> str:
    return f"processed: {arg1}"

orch.add_tool("my_tool", my_tool, "我的工具")
```

---

## 🎯 设计原则

1. **能力声明式** — Agent 通过 `capabilities` 声明能处理的任务类型
2. **精准优先** — 路由时精准匹配优先于通配符
3. **工具解耦** — 工具独立于 Agent，可被任意 Agent 调用
4. **优雅失败** — 无匹配 Agent 时返回详细错误信息
5. **可观测** — 每个结果都包含 `agent` 字段，便于追溯

---

## License

MIT — 随便用，保留出处即可。