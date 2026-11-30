# Workflow: Plan to Implementation

1. 仅调度依赖完成且审批满足的任务。
2. 每个任务独立提供 Task Contract、相关文档、上下文和允许路径。
3. 并行任务不得写入重叠路径；有冲突则串行。
4. 执行器返回 Agent Result；Orchestrator 校验 schema、路径和证据。
5. FAILED/BLOCKED 任务停止其下游；按配置有限重试，超限转人工。
6. 实现结束后冻结变更集，交由独立 QA 验证。
