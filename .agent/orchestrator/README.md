# TSFS-AE Orchestrator V2

本目录定义可移植的 Agent 编排协议。当前仓库提供确定性 CLI、任务 DAG 校验、生命周期状态、审批记录和 dry-run 执行计划。

## 边界声明

- CLI 不调用模型，也不启动 Codex/Claude Code 子 Agent。
- Provider adapter 是集成边界；实际运行需由宿主环境实现 adapter，并显式配置权限。
- dry-run 只生成执行顺序，不修改业务代码、不声称任务已完成。
- 任务状态只能由真实执行器/人工根据证据更新；NOT_RUN 不等于 PASS。

## 快速开始

```bash
python scripts/tsfs_orchestrator.py init-feature FEAT-001 --title "用户注册"
python scripts/tsfs_orchestrator.py validate-plan docs/features/FEAT-001/tasks.json
python scripts/tsfs_orchestrator.py run docs/features/FEAT-001/tasks.json --dry-run
python scripts/tsfs_orchestrator.py status docs/features/FEAT-001/orchestration.json
python scripts/tsfs_orchestrator.py approve docs/features/FEAT-001/orchestration.json --gate implementation --approver product-owner --note "规格与计划评审通过"
```

## 执行器接入约定

宿主适配器必须实现：读取 Task Contract、检查路径白名单、将输入/输出/证据绑定到 task_id、限制重试、返回结构化结果。执行器不得扩大任务范围或自行批准门禁。
