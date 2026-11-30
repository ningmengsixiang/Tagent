# Tagent — TSFS-AE Agent Engineering Standard

> 面向 Codex、Claude Code、Cursor、GitHub Copilot 及通用 AI coding agents 的规格驱动软件工程标准与文档模板库。

**版本**：1.0.0  
**语言**：中文为主，关键术语保留英文  
**适用范围**：新项目（Greenfield）、存量系统迭代（Brownfield）、缺陷修复、技术重构。

## 目标

把自然语言需求转化为可审查、可执行、可测试、可追溯的工程规格。标准采用 Spec-Driven Development（SDD）思路：**Specify → Clarify → Design/Plan → Tasks → Implement → Verify → Converge → Release**。

本仓库提供：
- 项目级工程宪法与 Agent 行为规则
- 项目、产品、架构、接口、数据、UI、任务、测试和发布文档模板
- 可复用 Agent Skills 与工作流提示
- 需求追踪、质量门禁和证据报告规范
- 示例 Feature，帮助团队快速开始

## 快速开始

1. 将本仓库的 `AGENTS.md` 和 `.agent/` 复制或合并到目标项目根目录。
2. 阅读 `docs/standard/01-lifecycle.md`，按阶段创建文档。
3. 先完成项目级文件：`constitution.md`、`project-brief.md`、`architecture.md`、`definition-of-done.md`。
4. 每个功能在 `docs/features/FEAT-XXX/` 中维护独立规格、计划、任务和测试。
5. 规格评审通过后再编码；每次实现后运行真实测试并保存证据。
6. 所有门禁通过后才能标记为可发布。

## 文档入口

| 目录 | 内容 |
|---|---|
| `AGENTS.md` | Agent 仓库入口与强制执行规则 |
| `.agent/` | 工程宪法、Agent 规则、质量政策 |
| `docs/standard/` | TSFS-AE 标准说明 |
| `templates/` | 可复制的文档模板 |
| `skills/` | Agent 可调用的技能说明 |
| `workflows/` | 阶段工作流与检查清单 |
| `examples/` | 示例 Feature 文档 |
| `schemas/` | 机器可校验的元数据 Schema |

## 核心原则

1. 规格先于实现；重大歧义必须澄清或显式记录假设。
2. 需求必须有唯一 ID，并能追踪到任务、代码变更、测试和证据。
3. 架构边界、数据权限、安全与兼容性不得由 Agent 擅自弱化。
4. Agent 不得伪造测试结果、覆盖失败、删除验收标准或自我批准高风险变更。
5. 文档与代码同步演进；发现不一致时先识别事实来源，再提出修订。
6. 生产级不是“文档齐全”或“编译成功”，而是满足适用的功能、质量、安全、运维和发布标准。

## 参考方法

本标准借鉴公开的 Spec-Driven Development 实践，并结合企业软件交付所需的安全、可观测性、追踪和发布门禁。它不是对任何第三方标准的认证或替代。

- [GitHub Spec Kit](https://github.com/github/spec-kit)
- [Spec-Driven Development](https://github.github.com/spec-kit/how-to/sdd.html)

## 许可证

当前模板内容可按仓库实际 LICENSE 使用；如需对外发布，请补充明确的 LICENSE 文件。

## Agent Skills

| Skill | 用途 |
|---|---|
| `skills/01-requirement-to-prd/SKILL.md` | 需求分析与 PRD 生成 |
| `skills/02-design-and-plan/SKILL.md` | 架构设计、接口/数据/UI 规格与任务规划 |
| `skills/03-implement-and-verify/SKILL.md` | 受控编码、测试与证据生成 |
| `skills/04-bugfix-and-refactor/SKILL.md` | 缺陷修复与安全重构 |

## 核心模板

Project Brief、PRD、Business Rules、Architecture/SDD、Data Model、API Contract、UI Spec、Feature Spec、Implementation Plan、Tasks、Test Spec、ADR、Security Review、Traceability Matrix、Verification Report、Definition of Done、Release Checklist、Runbook、Changelog。

## 工作流

- `workflows/production-feature-workflow.md`：从需求到生产发布的完整功能工作流。
- `workflows/bugfix-workflow.md`：缺陷复现、定位、修复与回归工作流。

## 重要说明

TSFS-AE 是工程治理与文档模板，不会自动保证软件达到生产级。生产就绪必须以项目真实测试、代码审查、安全评估、性能验证、运维演练和明确的人类审批为依据。模板需结合项目风险和适用法规裁剪。

## Agent 工程控制层（Control Plane）

本仓库已提供一个无第三方依赖的 Python CLI，用于执行基础工程门禁：

```bash
# 检查标准仓库、必需文件、Skills frontmatter 和 JSON Schema
python scripts/tsfs.py validate

# 从模板复制 Feature Bundle 后校验
python scripts/tsfs.py feature docs/features/FEAT-001

# 单独检查需求追踪 CSV
python scripts/tsfs.py traceability docs/features/FEAT-001/traceability.csv

# 初始化项目生命周期状态（不会覆盖已有文件）
python scripts/tsfs.py state-init --path .tsfs/state.json

# 受控状态流转；进入审批/发布阶段必须提供审批人
python scripts/tsfs.py transition APPROVED --path .tsfs/state.json --approver engineering-owner --note "Design review passed"
```

### 控制层目录

| 路径 | 作用 |
|---|---|
| `.agent/control-plane.yml` | 项目配置、风险等级、门禁和 Agent 权限边界 |
| `docs/standard/09-agent-control-plane.md` | 多 Agent 角色、职责与控制架构 |
| `docs/standard/10-agent-task-contract.md` | 子 Agent 任务输入/输出契约 |
| `docs/standard/11-implementation-playbook.md` | 初始化、新功能、存量系统实施手册 |
| `templates/feature/` | 一次功能交付所需的完整文档包 |
| `scripts/tsfs.py` | 本地质量检查与生命周期状态 CLI |
| `tests/` | 控制层自动化单元测试 |
| `.github/workflows/tsfs-ae-quality.yml` | Pull Request / main 分支自动门禁 |

CI 当前验证标准文件、Feature 模板、追踪 CSV 和控制层单元测试。它**不会**替代业务项目自身的 build、lint、类型检查、安全扫描、集成/E2E、性能测试或人工审批；这些命令需在采用项目中按真实技术栈配置。


## Agent Orchestrator V2（可插拔编排骨架）

V2 增加了任务 DAG、角色卡、结构化任务/结果契约、Feature Bundle 初始化、审批记录、状态查看和 dry-run 调度。

```bash
# 初始化一个独立功能目录（不会覆盖已有目录）
python scripts/tsfs_orchestrator.py init-feature FEAT-001 --title "用户注册"

# 校验任务依赖图，检测重复 ID、未知依赖和循环依赖
python scripts/tsfs_orchestrator.py validate-plan docs/features/FEAT-001/tasks.json

# 只输出拓扑执行顺序；不会调用模型或修改业务代码
python scripts/tsfs_orchestrator.py run docs/features/FEAT-001/tasks.json --dry-run

# 查看编排状态、记录人工审批
python scripts/tsfs_orchestrator.py status docs/features/FEAT-001/orchestration.json
python scripts/tsfs_orchestrator.py approve docs/features/FEAT-001/orchestration.json --gate implementation --approver owner
```

**运行边界：** 当前提供的是确定性编排骨架，不包含 LLM Runtime。未配置宿主 Provider 时，非 dry-run 执行会明确阻断。Codex、Claude Code 等环境需分别实现 Provider Adapter，并在适配器内落实路径白名单、权限隔离、任务结果契约、重试上限和证据采集；不得将 dry-run 或 NOT_RUN 视为任务完成。
