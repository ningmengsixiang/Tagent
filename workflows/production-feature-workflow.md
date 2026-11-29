# Production Feature Workflow
按阶段执行；每阶段产物写入仓库。轻量任务可裁剪并说明原因。
## 0 Context
读取 AGENTS、宪法、Brief、架构、模块、测试、ADR，输出 Context Brief。
## 1 Specify
调用 requirement-to-prd skill，生成 PRD、规则、Stories、AC，执行 G1。
## 2 Clarify
列出矛盾、歧义、假设、风险和待决策项；阻断问题未解决不得批准。
## 3 Design & Plan
调用 design-and-plan skill，生成架构/数据/API/UI、ADR、Plan、Tasks，执行 G2/G3。
## 4 Human Review
产品负责人审行为和 AC；技术负责人审架构/数据/API；安全负责人审高风险控制。
## 5 Implement
调用 implement-and-verify skill，按依赖执行任务，小步提交。
## 6 Verify
运行静态检查、单元/集成/E2E、安全/性能及验收测试，生成报告和追踪矩阵。
## 7 Converge
修复强制失败，检查规格与代码漂移，更新 Changelog、Known Issues、Tech Debt。
## 8 Release
检查制品、迁移、备份、监控、回滚和审批。未经授权不得执行生产部署。
