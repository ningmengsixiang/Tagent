# 需求追踪与证据标准

## 目标
实现 Requirement → Acceptance Criteria → Feature → Task → Code Change → Test Case → Execution Evidence → Release 的双向追踪。

## 最低要求
- 每条 Must 需求至少关联一个验收标准。
- 每条验收标准至少关联一个测试用例或明确的人工验证步骤。
- 每个实现任务关联需求/Feature ID。
- 测试报告记录提交 SHA、环境、命令、时间和结果。
- 无证据的 PASS 不成立；NOT RUN 不得当作通过。
- 删除或取消需求必须保留状态和原因。

## 追踪矩阵字段
| Requirement ID | AC ID | Feature ID | Task ID | Code/PR/Commit | Test ID | Evidence | Status |
|---|---|---|---|---|---|---|---|

## 覆盖率
分别统计需求覆盖率、验收标准覆盖率、测试通过率和证据完整率。不要只给一个综合分数掩盖阻断缺陷。

## 证据可信度
- 自动化测试：保存原始机器报告及运行命令。
- 人工验收：记录执行人、日期、环境、步骤和观察结果。
- 性能测试：记录负载模型、数据规模、环境、工具和原始结果。
- 安全测试：记录扫描工具/版本、范围、发现项和处理状态。
