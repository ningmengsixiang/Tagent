---
id: TASKSET-001
title: 任务清单
status: DRAFT
feature: FEAT-001
---

# Task Breakdown

> 每个任务应可在一个可审查的工作单元内完成。任务过大时继续拆分。

## 任务模板
### TASK-001 — [动词 + 交付物]
- **Requirement / AC**：
- **Objective**：
- **Dependencies**：
- **Allowed scope / files**：
- **Implementation notes**：
- **Inputs / outputs**：
- **Tests**：
- **Definition of Done**：
- **Risk / approval**：
- **Status**：TODO

## 任务清单
| Task ID | Title | Dependencies | Owner/Agent | Risk | Status | Evidence |
|---|---|---|---|---|---|---|

## 并行规则
- 只有无写冲突、接口契约稳定、依赖已满足的任务才可并行。
- 共享数据库/API/公共组件变更先确定契约。
- 合并前运行集成测试；冲突由主 Agent 协调，不得静默覆盖。
