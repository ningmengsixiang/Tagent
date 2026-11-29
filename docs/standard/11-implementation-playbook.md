# 实施手册：从零到可交付功能
## A. 初始化项目
1. 复制并审查 AGENTS.md、.agent/ 与 control-plane.yml。
2. 建立 Project Brief、当前架构基线、技术栈和运行手册。
3. 盘点构建、测试、部署命令；不允许猜测命令。
4. 运行基线测试，记录初始失败和技术债。
5. 选择 prototype 或 production 风险配置。
## B. 新功能
1. 建立 docs/features/FEAT-XXX/。
2. 需求 Agent 生成 spec.md、规则和 AC。
3. 产品负责人确认范围、优先级和 AC。
4. 架构 Agent 完成 plan.md、ADR、数据/API/UI 影响分析。
5. Planner 生成 tasks.md、依赖 DAG 和任务契约。
6. Engineering Owner 审批任务范围和风险。
7. Implementer 逐任务实现，QA 同步维护测试。
8. Verifier 执行门禁并生成 verification.md。
9. 检查追踪矩阵，解决所有未覆盖 Must AC。
10. Release Agent 准备发布清单，人工批准后执行发布。
## C. 存量系统
- 先画 As-Is，读取真实代码、配置、迁移、日志和测试。
- 不把代码现状自动当作业务正确性依据。
- 无文档时先形成反向工程基线，未知项标记 UNKNOWN。
- 先补关键路径测试，再实施重构。
## D. 失败与回退
- 需求不清：回到澄清，不允许凭空补业务规则。
- 架构冲突：创建 ADR 并暂停受影响任务。
- 测试失败：保留失败证据，定位根因，修复后重跑。
- 范围变化：更新规格、影响分析和审批。
- 迁移失败：按预先演练的恢复方案执行，不临时编造恢复步骤。
