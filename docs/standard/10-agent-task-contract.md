# Agent Task Contract
每一个交给子 Agent 的任务必须有可机器读取、可审查的任务契约。
## Task Contract 模板
```yaml
task_id: TASK-001
title: Implement [specific behavior]
status: TODO
risk: R1
requirements: [REQ-001]
acceptance_criteria: [AC-001]
depends_on: []
allowed_paths:
  - src/modules/example/**
forbidden_paths:
  - infra/production/**
inputs:
  - docs/features/FEAT-001/spec.md
  - docs/features/FEAT-001/plan.md
outputs:
  - implementation
  - tests
  - evidence/verification.md
verification:
  commands:
    - "<project-specific test command>"
definition_of_done:
  - acceptance_criteria_pass
  - tests_pass
  - docs_updated
approval:
  required: false
  approver_role: engineering_owner
```
## 分工与并行
- 先由 Architect 固定共享契约，再并行开发独立模块。
- 同一文件、同一数据库迁移、同一公共接口默认串行。
- 每个子 Agent 使用独立分支或工作区；由 Orchestrator 汇总冲突。
- 集成 Agent 必须运行跨模块测试，不能只采信各子 Agent 的自测。
## 完成判定
任务状态只能是 TODO / IN_PROGRESS / BLOCKED / REVIEW / DONE。DONE 必须附测试与证据；BLOCKED 必须有阻塞原因和责任人。
