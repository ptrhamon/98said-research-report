# 各智能体安装说明 / Agent Installation Guide

所有 skill 都是标准的「SKILL.md + 附属文件」结构，任何能读 Markdown 指令文件的智能体都能用。下面给出主流智能体的安装方式。

> 以下示例以安装全部 4 个 skill 为例；也可以只复制你需要的单个 skill 目录。

## Claude Code

Claude Code 原生支持 Agent Skills（`SKILL.md` + frontmatter 格式，本仓库完全兼容）。

```bash
# 个人级（所有项目可用）
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/

# 项目级（仅当前项目，随 git 共享给团队）
mkdir -p .claude/skills
cp -r <本仓库>/skills/* .claude/skills/
```

安装后 Claude Code 会根据 frontmatter 的 `description` 自动触发，也可显式说「使用 investment-research-report 技能」。

## WorkBuddy

```bash
# 用户级
cp -r skills/* ~/.workbuddy/skills/

# 项目级
cp -r skills/* <你的项目>/.workbuddy/skills/
```

或直接对 WorkBuddy 说「从本地文件夹导入 skill」，指向本仓库的 `skills/` 目录。

## Codex CLI (OpenAI)

Codex 使用 `AGENTS.md` 作为指令入口。两种方式：

**方式一（推荐）**：把 skill 目录放进项目，在项目根的 `AGENTS.md` 中加入：

```markdown
## Research Skills
When the user asks for investment research reports, quality review, data
source strategy, or calibration loops, read and follow the corresponding
skill file first:
- skills/investment-research-report/SKILL.md
- skills/research-quality-gate/SKILL.md
- skills/financial-data-sources/SKILL.md
- skills/self-evolving-calibration/SKILL.md
```

**方式二**：把某个 SKILL.md 的正文直接合并进 `AGENTS.md`（适合只用一个 skill 的场景）。

## Qoder

Qoder 支持项目级规则/记忆文件。将 `skills/` 复制到项目中，然后在 Qoder 的规则文件（如 `.qoder/rules/` 或项目 Wiki/记忆）中加入与上述 Codex 相同的引用段落，指示智能体在研报任务时先读取对应 SKILL.md。

## Cursor

将 `skills/` 复制到项目中，在 `.cursor/rules/research-skills.mdc`（或旧版 `.cursorrules`）中加入：

```markdown
---
description: Investment research skills routing
alwaysApply: false
---
When the task involves investment research reports, report quality review,
financial data sources, or self-calibration, first read the matching
skills/<name>/SKILL.md and follow it.
```

## 其他智能体（通用方案）

任何支持系统提示 / 自定义指令 / 规则文件的智能体：

1. 把 `skills/` 目录放到智能体可读取的位置；
2. 在其指令入口（system prompt、rules 文件、CLAUDE.md/AGENTS.md 等价物）中加入路由说明：遇到研报类任务先读对应 SKILL.md；
3. 确保智能体有文件读取权限和（可选）Python 3.10+ 执行权限以运行校验脚本。

## 验证安装

安装后对智能体说：

> 用 investment-research-report 技能，给 贵州茅台（600519）做一份研报，as-of 今天，输出 report.json 和 report.md。

预期行为：智能体先读 `references/report-contract.md`，产出带证据表、评级+置信度、快照哈希、免责声明的报告，并（如有 Python 环境）用 `scripts/validate_report_json.py` 自检。

## 依赖说明

- 脚本仅需 **Python 3.10+ 标准库**，无第三方依赖。
- 数据源 key 均为可选，见 [SETUP-KEYS.md](SETUP-KEYS.md)。
