# Multi-Agent 编排文档

## 三种协作模式

### 1. Pipeline（流水线）

**适用场景**：研究团队、内容生产流水线

```
输入 → [Planner] → [Researcher] → [Analyst] → [Writer] → 输出
```

**核心 Skill**：`agent.pipeline.control.v1`

**特点**：
- 阶段推进、前后依赖、产物交接
- 失败时支持回退到上一阶段
- 高可见性、高一致性

### 2. Peer Collaboration（平等协作）

**适用场景**：创意脑暴、多方案评估

```
[Ideator A] ←→ 消息总线 ←→ [Ideator B]
                  ↓
            [Evaluator] → 投票决策
```

**核心 Skill**：`agent.vote.decision.v1`、`agent.conflict.resolve.v1`

**特点**：
- 多个 Agent 平等协作
- 通过投票形成集体决策
- 冲突可解释

### 3. Central Controller（中心指挥）

**适用场景**：日常执行团队、任务调度

```
        [Master]
        /    \
[Scheduler] [Executor]
```

**核心 Skill**：`agent.master_control.v1`

**特点**：
- Master 管理整体节奏和决策路径
- 异常升级机制
- 人机确认协调

## 团队组建流程

```
用户需求 → builder.multi_agent_config.v1
        → agent.team.compose.v1
        → 生成 team_id + agents + topology
```

## 消息总线

`agent.message_bus.v1` 提供：
- 点对点消息
- 广播消息
- 优先级控制
- 消息追踪与重放

## 共享记忆

`agent.shared_memory.v1` 提供：
- 知识区（团队共享知识）
- 任务状态区（当前任务进展）
- 协作上下文区（决策过程）
- 公共结论区（最终结论）
