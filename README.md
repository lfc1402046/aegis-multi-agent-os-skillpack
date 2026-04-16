# Aegis Multi-Agent OS Skill Pack

> 面向单智能体与多智能体系统的系统级能力底座。

## 目标

提供一套**可安装、可配置、可治理、可测试、可扩展**的 Agent OS 风格能力系统。
支持单 Agent 与多 Agent 两种模式，通过 Builder 引导式组装，快速生成稳定、可靠、具备记忆与治理能力的智能体系统。

## 核心模块

| 模块 | 说明 |
|------|------|
| **Builder Orchestrator** | 需求采集、蓝图生成、多 Agent 配置、推荐、策略生成 |
| **Soul Configuration** | 角色、人格、价值观、沟通风格、边界策略 |
| **Core Runtime** | 意图识别、目标澄清、任务拆解、计划、路由、上下文、会话管理 |
| **Memory & Knowledge** | 短中长期记忆、共享记忆、完整性检查、备份恢复 |
| **Safety & Reliability** | 输入净化、事实核查、幻觉防护、输出审查、健康检查、自动恢复、回滚 |
| **Execution Tools** | 搜索、文档、消息、日历、数据库、API、工作流 |
| **Multi-Agent Collaboration** | 组队、分发、消息总线、共享记忆、聚合、冲突、投票、流水线、主控 |
| **Evolution & Governance** | 反馈收集、周/月评估、Prompt 优化、Skill 优化、灰度发布、版本比较 |

## 已收录 Skill（58个）

```
Builder(5) + Soul(7) + Core Runtime(8) + Memory(5) + Safety/Reliability(8)
+ Tool(8) + Multi-Agent(9) + Evolution(8) = 58 Skills
```

## 预置 Blueprint（5个）

| Blueprint | 模式 | 协作方式 |
|-----------|------|----------|
| `single_agent.efficient_assistant.v1` | 单 Agent | — |
| `single_agent.learning_tutor.v1` | 单 Agent | — |
| `multi_agent.research_team.v1` | 多 Agent | Pipeline |
| `multi_agent.brainstorm_team.v1` | 多 Agent | Peer Collaboration |
| `multi_agent.daily_ops_team.v1` | 多 Agent | Central Controller |

## 目录结构

```
aegis-multi-agent-os-skillpack/
├─ pack.yaml                    # Pack 清单
├─ modules/                      # 8 个模块定义
├─ skills/                      # 58 个 Skill Schema
├─ blueprints/                  # 5 个 Blueprint 模板
├─ runtime/
│   └─ runtime-contract.yaml   # 统一执行协议
├─ schemas/
│   └─ skill-schema.json       # Skill YAML Schema
├─ docs/
├─ tests/
├─ examples/
└─ tools/
    └─ validate_skills.py       # Schema 校验脚本
```

## 快速开始

```bash
# 校验所有 Skill Schema
python tools/validate_skills.py

# 查看 Runtime Contract
cat runtime/runtime-contract.yaml
```

## 文档

- [Architecture](docs/architecture.md)
- [Installation](docs/installation.md)
- [Skill Authoring Guide](docs/skill-authoring-guide.md)
- [Blueprint Guide](docs/blueprint-guide.md)
- [Runtime Contract](docs/runtime-contract.md)
- [Safety & Reliability](docs/safety-and-reliability.md)
- [Memory System](docs/memory-system.md)
- [Multi-Agent Orchestration](docs/multi-agent-orchestration.md)

## 许可证

MIT License
