# Feature Bundle
复制本目录到 `docs/features/FEAT-XXX/`，并将占位内容替换为已确认的信息。
- `spec.md`：目标、范围、行为和验收标准
- `plan.md`：设计影响、实施方案、文件影响、验证策略
- `tasks.md`：有依赖关系的可执行任务
- `tests.md`：测试用例和执行记录
- `traceability.csv`：需求到测试和证据的映射
完成后运行：`python scripts/tsfs.py feature docs/features/FEAT-XXX`
