# Agent 状态机与升级规则
## 推荐状态
DRAFT → ANALYZING → SPEC_READY → PLAN_READY → APPROVED → IMPLEMENTING → VERIFYING → CONVERGING → READY_FOR_RELEASE → RELEASED。
BLOCKED 可从任何阶段进入；修复后回到受影响阶段，不得跳过验证。
## 状态出口
| State | Exit criteria |
|---|---|
| ANALYZING | 上下文、目标、范围、未知项记录完成 |
| SPEC_READY | 需求/规则/AC 完整且通过 G1 |
| PLAN_READY | 架构、依赖、任务和验证计划完成 |
| APPROVED | 所需人工审批已记录 |
| IMPLEMENTING | 任务按批准范围执行 |
| VERIFYING | 测试与门禁真实运行 |
| CONVERGING | 失败项修复、文档和追踪同步 |
| READY_FOR_RELEASE | G0-G9 适用门禁全部通过 |
| RELEASED | 发布获批且发布后检查完成 |
## 强制升级人工
安全/隐私/认证授权、支付、医疗/金融等高影响业务、公共 API 破坏性变化、数据库不可逆迁移、生产写操作、权限扩大、合规风险接受。
## 禁止状态转换
- 不得从 IMPLEMENTING 直接到 RELEASED。
- 不得将 NOT RUN 当作 PASS。
- 不得由执行 Agent 自行批准 R2/R3 风险。
- 不得在验收失败时修改 AC 让实现“通过”。
