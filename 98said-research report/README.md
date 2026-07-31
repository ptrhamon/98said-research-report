# Research Report Skills / 投研研报智能体技能包

一套**证据驱动、可复现**的投研研报生成方法论，打包为通用 Agent Skills。可用于 Claude Code、Codex CLI、WorkBuddy、Qoder、Cursor 等任意支持 Markdown 指令文件的 AI 智能体。

> Evidence-grounded, reproducible investment-research skills for any AI coding/research agent (Claude Code, Codex, WorkBuddy, Qoder, Cursor, ...).

## 这套技能解决什么问题

普通 AI 写研报的通病：数据无出处、结论无证据、置信度拍脑袋、重跑结果不一致、合规红线随缘。本技能包把研报生成约束为**可复现的 research run**：

- 每条重要结论必须绑定证据 ID 与来源时间戳
- 数据快照哈希（SHA-256）保证可复现，快照变了必须升版本，禁止静默覆盖
- 硬质量门禁：单一来源不给过、期间口径混用不给过、无估值框架不给过
- 置信度必须随证据质量校准，缺数据必须降置信并显式披露
- 合规红线：不给个性化买卖建议、不承诺收益、必须带免责声明

## 包含的 Skills

| Skill | 用途 |
| --- | --- |
| [`investment-research-report`](skills/investment-research-report/) | 核心研报生成：工作流、报告合同（JSON+Markdown 结构）、评级/置信度规范、快照哈希与校验脚本 |
| [`research-quality-gate`](skills/research-quality-gate/) | 95+ 机构级质量门禁：证据覆盖、多源交叉验证、财务指标包、估值框架、阻塞项清单 |
| [`financial-data-sources`](skills/financial-data-sources/) | 数据源分级策略：official/licensed/connector 分级、防封优先级、免费源清单、可选 API key 连接器 |
| [`self-evolving-calibration`](skills/self-evolving-calibration/) | 安全自我进化：基于历史 run 的离线置信度校准、时序切分、白名单晋级、监控回滚 |

每个 skill 自包含（SKILL.md + references + scripts），可单独安装，也可整包使用。脚本仅依赖 Python 3.10+ 标准库，**零第三方依赖**。

## 快速开始

1. **安装到你的智能体** — 见 [docs/INSTALL.md](docs/INSTALL.md)（覆盖 Claude Code / Codex / WorkBuddy / Qoder / Cursor / 通用方案）。
2. **配置数据源 key（可选）** — 见 [docs/SETUP-KEYS.md](docs/SETUP-KEYS.md)。不配任何 key 也能用：免费无 key 数据源（腾讯行情、通达信、巨潮、SEC EDGAR 等）+ 你自己提供的资料即可跑通全流程；配 key 只是扩展宏观/美股/全球数据能力。
3. **对智能体说**：「用 investment-research-report 技能，给 XX 公司做一份研报，as-of 今天」。

## 目录结构

```text
.
├── README.md
├── LICENSE
├── .env.example              # 所有可选 key 的占位模板（无真实值）
├── .gitignore
├── docs/
│   ├── INSTALL.md            # 各智能体安装说明
│   └── SETUP-KEYS.md         # API key 获取与配置清单
└── skills/
    ├── investment-research-report/
    │   ├── SKILL.md
    │   ├── references/       # 报告合同 / 工作流与存储 / 评估打分表
    │   └── scripts/          # 快照哈希 / 报告校验（纯标准库）
    ├── research-quality-gate/
    │   ├── SKILL.md
    │   └── references/       # 质量审查清单与红旗项
    ├── financial-data-sources/
    │   └── SKILL.md
    └── self-evolving-calibration/
        └── SKILL.md
```

## 安全与合规声明

- 本仓库**不含任何真实 API key**。所有密钥通过环境变量注入，模板见 `.env.example`。
- 所有 skill 输出均为**信息整理与风险分析，不构成投资建议**。技能内置合规红线：不提供个性化买卖/仓位建议，不承诺收益。
- 请遵守各数据源的服务条款与访问频率限制。

## 致谢

方法论蒸馏自个人投研系统实践，报告合同结构参考了开源项目 FinSight-AI 的产物形态。

## License

MIT — see [LICENSE](LICENSE).
