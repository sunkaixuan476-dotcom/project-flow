# Project Flow

一个 Codex 插件，按项目进度调用已安装的本地 Skills，组织需求梳理、架构、实现、代码审查、返修和验收。插件本身只提供流程编排。被调用的 Skills 由用户自行安装并由本机加载。

## 环境要求

- Codex CLI，支持插件与 marketplace 命令
- Python 3.9 或更高版本
- 按需安装下列 Codex Skills。插件不会复制或分发这些第三方 Skill

## 安装

```powershell
codex plugin marketplace add sunkaixuan476-dotcom/project-flow
codex plugin add project-flow@project-flow
```

在 Codex 中调用 `$project-flow:project-flow`，或描述希望从头开发、继续开发、审查验收的项目。

## 项目阶段

| 阶段 | 作用 | 自动调用的 Skill |
| --- | --- | --- |
| `start` | 澄清用户、问题与最小可用结果 | `in-your-own-words`、`reframe` |
| `decide` | 找出影响范围和验收的产品决策 | 可选 `grilling` |
| `spec` | 写清输入、预期行为和验收条件 | `sharpen` |
| `design` | 确定接口、模块职责和可运行切片 | `architect` |
| `compare` | 对有实质影响的技术候选做比较 | `arena` |
| `build` | 分块实现并运行相应检查 | `poteto-mode`，按需 `tdd` |
| `review` | 查影响范围、尝试反例与复查实现 | `blast-radius`、`interrogate`、`arena` |
| `verify` | 按验收条件运行实际入口 | 无额外 Skill |
| `repair` | 定位验收失败，修复后重新审查与验收 | `poteto-mode`，按需 `tdd` |

Skill 是否适用取决于项目阶段与本机安装情况。`tdd` 在用户明确要求 TDD 或存在低成本本地回归测试时启用。`grilling` 用于确有关键产品决策的情况。技术比较只在不同方案会影响结果时使用。

## Skills 安装

可用的项目工作流 Skill 名称包括 `architect`、`arena`、`blast-radius`、`grilling`、`in-your-own-words`、`interrogate`、`poteto-mode`、`reframe`、`sharpen` 和 `tdd`。请确认这些 Skill 的来源、许可证和内容，再安装到 Codex 的 Skills 目录。Project Flow 会从本机 `$CODEX_HOME/skills` 和 `$HOME/.agents/skills` 读取 `SKILL.md`，不需要额外服务或 API 密钥。

## 手动加载阶段说明

在插件的 `skills/project-flow/scripts` 目录中运行：

```powershell
python -X utf8 stage.py start
python -X utf8 stage.py build --tdd
python -X utf8 stage.py build --refactor
python -X utf8 stage.py repair --tdd
python -X utf8 stage.py review
python -X utf8 stage.py verify
```

脚本只打印阶段所需的本机 Skill 原文和 playbook。项目文件的分析、编辑和验证由 Codex 执行。若缺少 Skill，脚本会指出缺失项，主 Skill 中列出了手动处理办法。

## 许可证

本仓库采用 MIT License。见 [LICENSE](LICENSE)。

