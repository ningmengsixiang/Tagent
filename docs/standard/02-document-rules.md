# 文档编写与治理规则

## 元数据头
所有重要工程文档建议包含：
- ID、Title、Status、Version、Owner、Created、Updated
- Source / Related IDs
- Decision Log（如适用）

## 文档状态
DRAFT、IN_REVIEW、APPROVED、IMPLEMENTING、VERIFIED、DEPRECATED。

## 编号规则
- 项目：PRJ-XXX
- 需求：REQ-XXX
- 用户故事：US-XXX
- 业务规则：BR-XXX
- Feature：FEAT-XXX
- Task：TASK-XXX
- 测试：TC-XXX
- 缺陷：BUG-XXX
- 架构决策：ADR-XXX
- 风险：RISK-XXX

编号创建后不复用；取消的 ID 保留并标记 CANCELLED。

## 内容规则
1. 一条需求表达一个主要可验证结果。
2. 每条验收标准有唯一 ID，使用 Given/When/Then 或等价结构。
3. 业务规则必须明确触发条件、规则、例外和优先级。
4. API 契约必须写明认证、授权、输入、输出、错误和幂等性（适用时）。
5. 数据字典必须说明类型、约束、敏感级别、索引和生命周期。
6. 架构图必须配套文字说明、边界、信任区和失败路径。
7. 未知值使用 TBD，并附责任人/解决日期；不得编造。
8. 文档冲突必须登记，不得静默覆盖。

## 变更管理
需求变化时，分析对 PRD、规则、架构、API、数据、任务、测试、运维的影响。修改后更新追踪矩阵与版本记录。
