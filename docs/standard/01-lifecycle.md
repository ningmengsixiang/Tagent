# TSFS-AE 1.0 — 生命周期标准

## 目的
建立跨 Agent、跨技术栈的规格驱动交付流程。文档是持续维护的工程资产，不是一次性审批附件。

## 生命周期阶段

| 阶段 | 输入 | 必需产物 | 出口条件 |
|---|---|---|---|
| 0 Context | 仓库、知识库、项目约束 | Context Brief、现状清单 | 事实来源和缺口清晰 |
| 1 Intake | 商业/用户需求 | Project Brief、Scope、风险初评 | 目标、用户、边界明确 |
| 2 Specify | Brief、调研、规则 | PRD、Stories、Business Rules、AC | G1 通过 |
| 3 Design | 已批准规格 | Architecture、ADR、Data/API/UI Specs | G2 通过 |
| 4 Plan | 设计规格 | Implementation Plan、Tasks、Dependencies | G3 通过 |
| 5 Implement | 已批准任务 | 代码、迁移、测试、变更记录 | 实现范围受控 |
| 6 Verify | 代码、测试规格 | Test Report、Security/Performance Evidence | G4-G8 通过 |
| 7 Converge | 失败项、偏差 | 修复记录、规格同步、最终追踪矩阵 | 无未处理阻断项 |
| 8 Release | 可发布构建 | Release Checklist、Runbook、Rollback Plan | G9 通过 |

## 规格细化原则
- 不要求所有项目都生成所有文档；按风险、复杂度和交付类型裁剪。
- 每份文档必须有状态、版本、负责人、来源和更新时间。
- 关键需求必须有唯一 ID；同一 ID 不得在不同需求中复用。
- 规格应描述可观察行为与约束，避免把实现细节误写成业务需求。
- 高风险事项必须有人类审批；审批记录应可追溯。

## 状态模型
DRAFT → IN_REVIEW → APPROVED → IMPLEMENTING → VERIFYING → CONVERGED → RELEASED。
被拒绝或阻塞时使用 CHANGES_REQUESTED / BLOCKED；不得跳过审批状态。

## Greenfield 与 Brownfield
- Greenfield：先定义项目边界和宪法，再定义产品与架构。
- Brownfield：先盘点真实代码、依赖、数据和测试；文档描述“现状”与“目标”两部分，不得假设代码符合旧文档。
- Bug Fix：记录复现、预期/实际行为、根因证据、回归测试。
- Refactor：先建立行为基线，确保重构不偷偷改变外部行为。
