---
id: REL-001
title: Release Readiness Checklist
status: DRAFT
version: 0.1
---
# 发布就绪清单
## 变更
- [ ] 发布范围/版本已批准
- [ ] 需求、追踪矩阵和 Changelog 已更新
## 质量
- [ ] CI 强制检查通过
- [ ] AC 验收完成
- [ ] 无未解决 P0/P1
- [ ] 安全评审完成
- [ ] 性能目标达成或风险获批
## 生产准备
- [ ] 构建制品可识别且不可变
- [ ] 配置/密钥已检查
- [ ] 数据库迁移已审查
- [ ] 备份完成
- [ ] 监控告警就绪
- [ ] Runbook 更新
- [ ] 回滚/恢复方案演练
## 审批
Product Owner / Engineering Owner / Security / Release Approver
## 发布后
- [ ] 健康检查与 Smoke Test 通过
- [ ] 核心业务指标正常
- [ ] 日志告警持续观察
- [ ] 证据归档
