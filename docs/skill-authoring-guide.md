# Skill Authoring Guide

## 创建新 Skill

### 1. 创建 Skill 目录

```
skills/<skill_id>/
├─ skill.yaml       # 必填
├─ README.md        # 建议
├─ examples/        # 建议
│   ├─ input.basic.yaml
│   └─ output.basic.yaml
└─ tests/          # 建议
    ├─ schema.test.yaml
    ├─ happy_path.test.yaml
    ├─ invalid_input.test.yaml
    └─ permission.test.yaml
```

### 2. skill.yaml 字段说明

**必填字段**：
```yaml
skill:
  skill_id: domain.name.v1      # 格式：域.名称.v版本号
  skill_name: 显示名称
  version: 1.0.0                # 语义化版本
  category:                     # builder/soul/core_runtime/memory/safety/reliability/tool/multi_agent/evolution
  description: >                # 至少 20 字
  goal: >                       # 目标描述
  input_schema:                 # JSON Schema 格式
  output_schema:                 # JSON Schema 格式
  execution:
    mode: sync|async|streaming
    timeout_ms: 
  constraints: []               # 约束列表
  evaluation:
    criteria: []                # 评估标准
```

**建议字段**：
```yaml
  owner: system
  maturity: draft|alpha|beta|stable
  permissions: []
  compatibility:
    runtime_contract: "1.0.0"
    pack_version: "1.0.0"
  test_coverage_target: 0.8
  sla_class: standard|critical
```

### 3. 触发器配置

```yaml
trigger:
  type: user|internal|system
  always_run: true|false
  requires: [skill_id.v1]     # 前置依赖
  condition: "表达式"            # 触发条件
  scenarios: []                  # 适用场景
```

### 4. 权限声明

高风险 Skill 必须声明：
```yaml
permissions:
  required: [network.access, filesystem.write]
```

## 命名规范

- Skill ID：`[a-z][a-z0-9_]*.v\d+`
- 版本号：`\d+\.\d+\.\d+`
- Category：必须是预定义枚举之一

## 评估标准

每个 Skill 必须有可量化的评估标准：
```yaml
evaluation:
  criteria:
    - 路由命中率 >= 90%
    - 无环路依赖
```
