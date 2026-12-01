# Horizon Academic Writing

[![English](https://img.shields.io/badge/Language-English-blue.svg)](README.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent-Skills-4B5563.svg)](https://agentskills.io)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/downloads/)

Horizon Academic Writing 是一个持续发展的 Agent Skills 系列，面向严谨、上下文感知的学术写作、科学论证审查与长篇幅技术论文工作流。

Horizon 将学术写作视为技术沟通，而不是一般性的文本生成。其 Skills 在改善可读性、结构连贯性与工作流质量的同时，着重保护论断、证据、不确定性、数值关系、引文、数学内容和受保护的 LaTeX。

## Skills

| Skill | 状态 | 重点 |
|---|---|---|
| **Horizon-Aurora** | 可用 | 全文润色、跨章节主张对齐与最终保真核查 |
| **Horizon-Aegis** | 可用 | 科学论证、证据充分性与实现一致性审查 |
| **Horizon-Verse** | 可用 | 面向中文长篇幅、多章节系统性论文的门禁式写作与审校工作流 |

`skills/` 目录收录当前公开维护的已实现 Skills，不为计划中的 Skills 设置占位目录。

## Horizon-Aurora

Horizon-Aurora 是 Horizon 系列中的全文润色工具。它可以润色英文学术论文，将中文学术文本翻译成英文，也可以直接处理 LaTeX/TeX 项目。

它主要解决两类全文编辑问题：

1. **孤立的局部修改**：单段文字有所改善，但术语、论断强度或适用范围在不同章节间发生偏移。
2. **不完整的最终核查**：只检查了中间版本，后续修复或包含文件没有得到验证。

Aurora 先进行一次整合式改写，再执行保真核查、全局读者通读与主张对齐、定点修复、重点一致性审查和最终核查。它保护科学含义，不评估创新性、不重新设计贡献，也不修复科学论证本身尚不稳定的论文。

1.0.0 版提供分章节指导、独立的原稿与候选项目管理，以及明确的全文／部分覆盖报告。检查器支持导言区和表格保护、自定义宏登记及翻译场景下的数值核查，并说明需要人工复核的范围。

### 模式

| 模式 | 使用场景 |
|---|---|
| **读者导向** | 全文润色，改善段落推进并核对跨章节主张 |
| **严格 token 保留** | 最小差异编辑和更强的机械保真 |
| **翻译加润色** | 将中文学术文本转换为自然英文，但不强化原文含义 |
| **核查** | 比较原文与修订稿，不进行改写 |
| **一致性审查** | 检查术语、符号、数值关系和反复出现的主张 |
| **仅诊断** | 识别高影响的可读性和保真问题，不进行改写 |

## Horizon-Aegis

Horizon-Aegis 是 Horizon 系列中的只读科学审查工具。它在投稿或大修前审查技术论文，核对创新性、方法、报告数值、证据，以及已提供的实现材料。

它主要解决两类常见问题：

1. **方法描述不一致**：文字、公式、设置、结果或代码对应了不同版本的方法。
2. **贡献归因尚未成立**：完整方法有效，但证据未能说明提升来自所声称的贡献，也未证明该贡献的必要性。

Aegis 建立论断—证据矩阵，检验可信的替代解释，并提出最小决定性证据、收窄论断或重构贡献的建议。它只返回审查结果，不修改论文。未提供代码只限制审查范围，本身不构成论文缺陷。

**1.0.0** 为首次公开发布。安装、提示词、报告说明和完整工作流程见 [Aegis 使用指南](skills/horizon-aegis/README.md)。

### 模式

| 模式 | 使用场景 |
|---|---|
| **完整审查** | 形成论断—证据矩阵，评估科学论证并按优先级提出修复建议 |
| **快速审查** | 简述最大风险、最强替代解释和最小修复方案 |
| **实现核查 AUTO / ON / OFF** | 有材料时自动核查、显式要求核查实现，或仅审查论文 |

## Horizon-Verse

Horizon-Verse 面向工科与机器人等领域的中文长篇幅、多章节系统性论文工作流，用于将分散的阶段性研究整合为主线清晰、章节咬合、符号术语统一、理论与实验相互印证的完整稿件。

它主要解决两类长篇幅写作问题：

1. **阶段性工作拼接导致的“拼盘感”**：独立研究直接并列，缺乏统一的上下游接口与问题映射，综述易流于按年份罗列文献。
2. **跨章节符号漂移与欧化表达**：不同子工作沿用各自的坐标系、变换记号或同义术语，英文素材转写时产生冗长定语与生硬翻译腔，且跨章实验指标易出现前后不一致。

Verse 采用**六阶段门禁式工作流**与**“写作—审查”双角色分离**机制：在关键节点停下等待作者确认，先锁定全局主线、三级目录与数学符号对照表，再逐章执行脱壳重构、三级因果过渡与独立审校。严禁编造数据或文献，缺失与存疑项统一汇总为《待作者确认清单》（`[TODO]` / `[CITE]` / `[VERIFY]`），且始终写入新文件以保护原稿。详见 [技能入口](skills/horizon-verse/SKILL.md) 与 [使用须知](skills/horizon-verse/使用须知.md)。

### 模式

| 模式 | 使用场景 |
|---|---|
| **全流程六阶段规划** | 从零盘点多项阶段性研究，依次锁定系统主线、三级目录、全局符号表、绪论与各核心章节 |
| **单章脱壳重构** | 主线与全局符号已定时，将已有单篇英文或中文研究重构并接入指定核心章节 |
| **独立审校与统稿** | 以独立 Reviewer 视角核查理论—实验闭环、跨章数值与术语一致性及学术中文流畅度 |

## 安装

### Codex

使用内置 Skill 安装器，从 GitHub 子目录安装所需 Skill：

```text
$skill-installer https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/main/skills/horizon-aurora
$skill-installer https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/main/skills/horizon-aegis
$skill-installer https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/main/skills/horizon-verse
```

安装后，当请求与 Skill 描述匹配时，Codex 可以自动选择相应 Skill；也可以显式调用：

```text
$horizon-aurora
$horizon-aegis
$horizon-verse
```

### Claude Code

克隆仓库，并将 Skill 目录复制到个人 Skills 目录：

```bash
git clone https://github.com/yujie-jason-zhang/horizon-academic-writing.git
cp -r horizon-academic-writing/skills/horizon-aurora ~/.claude/skills/
cp -r horizon-academic-writing/skills/horizon-aegis ~/.claude/skills/
cp -r horizon-academic-writing/skills/horizon-verse ~/.claude/skills/
```

只需复制自己需要的 Skill。若要在单个项目中安装，请改用项目内的 `.claude/skills/` 目录。

可以通过 `/horizon-aurora`、`/horizon-aegis` 或 `/horizon-verse` 显式调用 Skill，也可以让 Claude 根据请求自动选择。可选的 `agents/openai.yaml` 文件用于 OpenAI 界面元数据；Claude Code 使用共用的 `SKILL.md` 和随附资源，不依赖该元数据。

### 支持 Skill 文件夹或 ZIP 的客户端

如果客户端接受 Skill 文件夹或 ZIP，只打包 `skills/` 下所选的 Skill 目录。压缩包内应包含一个顶层 Skill 目录，其中含有 `SKILL.md` 和实际使用的 `agents/`、`references/`、`resources/` 或 `scripts/` 资源，而不是整个仓库。

同一份 Skill 目录可以同时安装到 Codex 和 Claude Code，不需要维护不同平台的副本。

Skill 本身由 Markdown 构成。Aurora 随附的可选保真检查器要求 Python 3.9 或更高版本，不依赖第三方包。

## 使用示例

直接用自然语言描述任务即可，无需固定命令格式。

```text
Polish the Methods section of this paper.
帮我润色这篇论文的引言部分。
Language-edit main.tex for journal submission. Keep the diff minimal.
Translate this Chinese abstract into English and polish it.
Fix the AI-sounding voice without changing any claims.
Check whether this revision changed any numbers, citations, or equations.
Audit this manuscript before submission: which central claims can the evidence defend?
请审查这篇论文的创新性、方法与数值一致性，以及证据是否足以支持结论。
Compare the supplied implementation with the paper and flag mismatches that affect its claims.
请做一次快速科学审查，指出最大风险和最小修复方案，不改写论文。
请按 horizon-verse 工作流协助我规划多章节系统性长文，每到一个阶段门禁请停下来等我确认。
全文目录和符号表已确定，请按阶段 5 将这篇单篇论文重构为全文的第 3 章，注意承接上一章输出并统一符号。
请用独立审查视角检查这章初稿，重点核对理论描述与实验结果是否对应、术语符号是否统一，先输出问题清单。
```

## 保真检查器

Aurora 的 `check_preservation.py` 比较原始文本和候选文本，报告受保护层中的变化。它能够发现机械性丢失，但不能证明语义完全保真，也不能取代仔细的差异审查。

```bash
# 读者导向润色
python3 skills/horizon-aurora/scripts/check_preservation.py \
  original.tex polished.tex --reader-oriented

# 严格 token 保留
python3 skills/horizon-aurora/scripts/check_preservation.py \
  original.tex polished.tex

# 使用独立原稿与候选副本的多文件 LaTeX 项目
python3 skills/horizon-aurora/scripts/check_preservation.py \
  original/main.tex candidate/main.tex --project --reader-oriented
```

检查器比较受保护的 TeX 结构、引文键和交叉引用键、数学内容及可识别的数值 token；数值与科学含义的绑定仍需人工核对。Aurora 将占位符键、硬编码编号和引用名称风格作为提示处理，并提供 `--protect-command NAME=N` 与 `--translation`，明确需要人工复核的范围。运行 `--help` 可以查看全部模式和参数。

运行 `python3 skills/horizon-aurora/scripts/test_check_preservation.py` 可以执行 Aurora 随附的回归测试。

## Aurora 的工作流程

```text
全局理解 → 锁定含义 → 诊断 → 一次整合式改写
    → 保真核查 → 全局读者通读与主张对齐
    → 定点修复 → 重点一致性审查 → 最终核查
```

Aurora 在章节之间保持论文级上下文，并在全部修复完成后核查最终交付文件。全文或部分覆盖状态以实际完成阅读、编辑与验证的材料为准。

## Aegis 的工作流程

```text
清点论文与材料 → 提取核心论断 → 核验相关工作
    → 检查方法与数值 → 有实现材料时核对代码
    → 建立论断—证据矩阵 → 校准风险等级 → 提出最小修复建议
```

审查区分已发现的缺陷与尚未核验的材料，只要求实际论断所需要的证据。报告优先呈现主要科学风险，修复建议同时考虑补充证据、收窄论断与重构贡献。

## Verse 的工作流程

```text
盘点研究与凝练主线 [门禁1] → 三级目录与章间接口设计 [门禁2]
    → 锁定全局符号与标准术语 [门禁3] → 论证式绪论撰写与审校 [门禁4]
    → 逐章脱壳重构 + 独立角色审查 → 全文收官与跨章指标统稿
```

Verse 在动笔撰写核心技术章节前通过门禁机制确认全局架构与符号表，并将起草与审查分离，使跨章节符号、因果过渡与实验指标在全文层面保持一致。

## 仓库结构

```text
.
├── README.md
├── README.zh-CN.md
├── LICENSE
├── CHANGELOG.md
└── skills/
    ├── horizon-aurora/
    │   ├── SKILL.md
    │   ├── agents/
    │   │   └── openai.yaml
    │   ├── references/
    │   │   ├── context_and_workflow.md
    │   │   ├── fidelity_and_tex.md
    │   │   ├── quality_control.md
    │   │   ├── section_guidance.md
    │   │   └── writing_rules.md
    │   └── scripts/
    │       ├── check_preservation.py
    │       └── test_check_preservation.py
    ├── horizon-aegis/
    │   ├── README.md
    │   ├── SKILL.md
    │   ├── agents/
    │   │   └── openai.yaml
    │   └── references/
    │       ├── calibration.md
    │       ├── implementation-fidelity.md
    │       ├── method-consistency.md
    │       └── validation-audit.md
    └── horizon-verse/
        ├── SKILL.md
        ├── 使用须知.md
        ├── agents/
        │   └── openai.yaml
        ├── references/
        │   ├── 01_mainline_and_toc.md
        │   ├── 02_intro_and_notation.md
        │   └── 03_writing_and_review.md
        └── resources/
            └── notation_template.md
```

每个已发布的 Skill 都直接位于 `skills/` 下，其目录名称与 `SKILL.md` frontmatter 中的 `name` 一致。

## 版本管理

仓库使用 Skill 范围的语义化版本标签：

```text
horizon-aurora-v1.0.0
horizon-aegis-v1.0.0
horizon-verse-v1.0.0
```

随着 Horizon Skills 演进，这种方式可以让每次发布保持清晰明确。

## 变更日志

参见 [CHANGELOG.md](CHANGELOG.md)。

## 许可证

MIT。参见 [LICENSE](LICENSE)。
