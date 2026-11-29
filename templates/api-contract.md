---
id: API-001
title: API 接口契约
status: DRAFT
version: 0.1
---

# API Contract

## 接口元数据
- Method / Path：
- Purpose：
- Owner：
- Version：
- Requirement IDs：
- Idempotency：适用时说明

## Authentication & Authorization
- 认证方式：
- 所需权限：
- 资源级授权：
- Tenant scope：

## Request
Headers、Path、Query、Body；字段类型、约束、默认值、示例。

## Response
成功状态码、响应 Schema、示例、分页/排序语义。

## Errors
| HTTP | Error Code | Condition | Client Action |
|---|---|---|---|

## Side Effects
数据库变更、事件、通知、外部调用、审计记录。

## Reliability
超时、重试、幂等、限流、并发控制。

## Compatibility
向后兼容策略、弃用计划、版本迁移。

## Tests
正常、异常、边界、权限、租户隔离、重复请求和并发测试。
