---
name: implement-and-verify
description: 按批准的功能规格和任务实施代码，运行真实测试并生成追踪证据。
---
# Implement and Verify
## 前置条件
Feature Spec、Plan、Tasks 已审查；R2/R3 风险审批完成。
## 步骤
1. 读取任务依赖，检查工作区和分支。
2. 确认任务范围、调用方、相关代码和测试。
3. 最小化实现，更新测试、迁移、API 文档。
4. 运行针对性测试，再运行项目强制检查。
5. 失败时保留原始输出、分析根因、修复并重跑。
6. 不得修改 AC 迁就实现；需求变化先走规格变更。
7. 更新任务状态、追踪矩阵，记录 commit/path/test/evidence。
8. 生成 Verification Report，明确 PASS/FAIL/BLOCKED/NOT RUN。
## 禁止
伪造测试结果；删除测试制造通过；把未执行检查说成通过。
## 输出
变更摘要、文件清单、命令及真实结果、证据路径、风险、文档同步情况。
