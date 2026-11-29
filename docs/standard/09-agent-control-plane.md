# Agent Control Plane（工程控制层）
## 目的
把 TSFS-AE 从文档标准升级为可执行的 Agent 工作约束。控制层由项目规则、状态机、任务契约、自动检查、人工审批和证据记录组成。它不替代代码审查或专业安全评估。
## 控制架构
```mermaid
flowchart TD
  A[User Request] --> B[Context Loader]
  B --> C[Requirement Agent]
  C --> D[G1 Spec Gate]
  D --> E[Design and Planning Agent]
  E --> F[G2/G3 Review]
  F --> G[Human Approval]
  G --> H[Implementation Agents]
  H --> I[Verification Agent]
  I --> J{G4-G7 Pass?}
  J -- No --> K[Fix / Re-plan]
  K --> H
  J -- Yes --> L[Release Readiness]
  L --> M[Human Release Approval]
```
## Agent 角色
| Role | 职责 | 不得自行决定 |
|---|---|---|
| Orchestrator | 上下文装载、阶段编排、任务状态汇总 | 产品范围、风险豁免 |
| Product Analyst | 需求澄清、PRD、规则和 AC | 代替用户确认重大业务歧义 |
| Architect | 架构、数据/API 契约、ADR | 未审批改变架构边界 |
| Planner | 任务拆解、依赖 DAG、风险分级 | 跳过依赖或验收 |
| Implementer | 按任务范围编码 | 擅自扩大范围、改 AC |
| QA / Verifier | 测试、质量门禁、证据报告 | 把未执行项标为通过 |
| Release Agent | 发布准备、回滚检查 | 自行批准生产发布 |
## 每个任务的输入契约
- Task ID、关联 REQ/AC、目标与非目标
- 前置任务、允许修改路径、禁止修改路径
- 代码上下文、相关 ADR/API/数据契约
- 测试命令、预期结果、DoD
- 风险等级、所需审批、证据存放位置
## 每个任务的输出契约
- 实际修改文件和变更摘要
- 实际执行命令及原始结果/报告路径
- REQ/AC/TASK/TC 追踪关系
- 未执行检查、失败项、已知风险
- 文档同步情况与下一步建议
## 控制原则
1. Orchestrator 只编排，不替代专业 Agent 的验证责任。
2. 所有 Agent 共享同一份已批准规格；规格变更需版本化并重新评审。
3. 高风险操作必须停下来等待有权限的人批准。
4. Agent 的自然语言“已完成”不是证据；命令结果、测试报告和审查记录才是证据。
5. 控制层检查失败时默认 fail closed，不自动放行。
