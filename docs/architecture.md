# Aegis Multi-Agent OS 架构文档

## 系统定位

Aegis Multi-Agent OS Skill Pack 是一个**面向单智能体与多智能体系统的系统级能力底座**。
它的目标不是零散提供技能，而是提供一套可安装、可配置、可治理、可测试、可扩展的 Agent OS 风格能力系统。

## 核心目标

- 让用户在安装 Skill Pack 后，通过引导式配置快速生成稳定、可靠、具备记忆与治理能力的单 Agent 或多 Agent 系统
- 支持 Builder 引导式组装
- 支持 Soul / 性格 / 边界设定
- 支持 Memory / Knowledge 管理
- 支持 Safety / Reliability 治理
- 支持协作、共享记忆、消息总线、聚合与冲突处理
- 支持 Blueprint 模板快速安装

## 模块总览

| 模块 | 作用 | 核心能力 |
|------|------|----------|
| soul_configuration_pack | 角色、人格、风格、边界、系统提示 | Soul Prompt 生成、人格调优、价值观、边界策略 |
| core_agent_runtime_pack | 意图识别、任务拆解、技能路由、上下文管理 | 意图检测、目标澄清、任务拆解、计划、路由、上下文、会话 |
| memory_knowledge_pack | 短中长期记忆、检索、写入、共享记忆 | 检索、写入、共享同步、完整性检查、备份恢复 |
| safety_reliability_pack | 安全、输出审查、事实核查、恢复回滚 | 输入净化、事实核查、不确定性、幻觉防护、输出审查、健康检查、自动恢复、回滚 |
| execution_tools_pack | 工具接入：搜索、文档、消息、日历、数据库、API | 搜索、文档操作、消息发送、日历管理、数据库查询、API 调用、工作流 |
| multi_agent_collaboration_pack | 团队组装、任务分发、消息、共享、聚合、冲突处理 | 组队、分发、消息总线、共享记忆、聚合、冲突解决、投票、流水线、主控 |
| evolution_governance_pack | 反馈、评估、优化、灰度发布、版本比较 | 反馈收集、周/月评估、Prompt 优化、Skill 优化、灰度发布、版本比较、回滚建议 |
| agent_builder_orchestrator | Builder 总控：需求、蓝图、推荐、策略生成 | 需求采集、蓝图生成、多 Agent 配置、推荐、策略生成 |

## 系统输出物

- **Agent Blueprint**：可安装配置
- **安装模块清单**：模块化安装
- **Skill 安装计划**：依赖解析
- **Policy Bundle**：治理策略
- **Soul Prompt**：人格配置
- **协作拓扑配置**：多 Agent 拓扑

## 架构优化建议

1. **Safety 与 Reliability 在目录层面拆分**：代码目录和文档建议分开
2. **Multi-Agent 的"协作基础设施"和"控制决策"分开**：core/（基础设施）+ control/（控制策略）
3. **每个 Skill 增加统一元数据**：owner、maturity、input_examples、output_examples、compatibility、test_coverage_target、sla_class

## 权限模型

- **默认拒绝**：deny_by_default
- 每个 Skill 必须声明权限
- 高风险权限必须可审计
- 支持用户、Agent、团队、环境四级范围控制
