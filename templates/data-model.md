---
id: DATA-001
title: 数据模型与数据库设计
status: DRAFT
version: 0.1
---

# 数据模型（Data Model）

## 1. 数据边界与所有权
- 数据域：
- 数据 Owner：
- 数据分类/敏感级别：
- 保留与删除策略：

## 2. ER 图
提供 Mermaid ER 图，并解释实体关系、聚合边界和生命周期。

## 3. 数据字典
| Entity/Table | Field | Type | Nullable | Default | Constraint | Index | Sensitivity | Description |
|---|---|---|---|---|---|---|---|---|

## 4. 主键与租户隔离
- 主键策略：
- tenant_id 策略（如适用）：
- 查询/写入/缓存/任务/文件隔离：
- 隔离测试：

## 5. 索引与容量
- 核心查询：
- 索引设计：
- 预估数据量：
- 分区/归档策略：

## 6. 迁移
- Migration ID：
- 向前迁移：
- 向后兼容：
- 回滚或恢复：
- 数据修复脚本：
- 锁表/停机风险：

## 7. 数据质量
唯一性、完整性、一致性、审计字段和数据校验规则。
