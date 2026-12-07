# Horizon Academic Writing

[![English](https://img.shields.io/badge/Language-English-blue.svg)](README.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent-Skills-4B5563.svg)](https://agentskills.io)

Horizon Academic Writing 是一个面向严谨学术写作的 Agent Skills 系列，覆盖 SCI / IEEE 英文期刊与会议论文工作流，以及中文长篇幅、多章节系统性技术论文工作流。

Horizon 将学术写作视为技术沟通，而不是一般性的文本生成。其 Skills 通过门禁式人机协同、前置符号与术语锁定及“写作—审查”角色隔离，在提升叙事质感与结构连贯性的同时，严格保护论断、证据、数值关系、引文、数学公式与受保护的 LaTeX 结构。

## Skills

| Skill | 状态 | 重点 |
|---|---|---|
| **Horizon-Uni** | 可用 | 面向 SCI / IEEE 英文学术论文的结构化起草、原生重铸润色与独立审校工作流 |
| **Horizon-Verse** | 可用 | 面向中文长篇幅、多章节系统性论文的门禁式写作与审校工作流 |

`skills/` 目录收录当前公开维护的已实现 Skills，不为计划中的 Skills 设置占位目录。

## Horizon-Uni

Horizon-Uni 是 Horizon 系列面向 SCI / IEEE 英文期刊与会议论文的结构化工作流，覆盖机器人、光学测量、多传感器标定、SLAM、控制与机电工程领域。

它主要解决两类英文论文写作痛点：

1. **中式逐句翻译腔与“代码说明书病”**：先写中文再逐句对译导致英文信息流生硬、小节开头突兀，且把核心科学机理淹没在底层工程细节中。
2. **源材料未经校准与主张漂移**：默认草稿或代码天然无误，容易遗留公式与实验不自洽、悬空模块、主张过满，以及摘要、表格与结论之间的数字漂移。

Uni 采用**“中文控盘沟通 + 英文母语原生直出”**与**“写作—审查”双角色分离**机制：前期 Storyline、符号术语对照表、段落因果大纲与《待作者确认清单》均用中文与作者对齐；正文按英语母语学术信息流原生起草或重铸。严禁编造数据或文献，缺失与存疑项统一汇总为 `[TODO]` / `[CITE]` / `[VERIFY]` / `[AUTHOR]` 清单，且始终写入新文件以保护原稿。详见 [技能入口](skills/horizon-uni/SKILL.md) 与 [使用须知](skills/horizon-uni/使用须知.md)。

### 模式

| 模式 | 使用场景 |
|---|---|
| **起草模式** | 基于提纲、实验表、代码或笔记，先用中文确认主线与符号术语表，再逐节原生起草地道英文 `.tex` |
| **润色 / 重铸模式** | 将中文草稿抽离事实后原生重铸为顶刊级英文，或对已有英文 `.tex` 初稿执行单轮精准打磨 |
| **复查模式** | 仅以独立 Reviewer 视角核查逻辑、理实对应、主张强度、文献描述与可读性，不直接改写原稿 |

## Horizon-Verse

Horizon-Verse 面向工科与机器人等领域的中文长篇幅、多章节系统性论文工作流，用于将分散的阶段性研究整合为主线清晰、章节咬合、符号术语统一、理论与实验相互印证的完整稿件。

它主要解决两类长篇幅写作问题：

1. **阶段性工作拼接导致的“拼盘感”**：独立研究直接并列，缺乏统一的上下游接口与问题映射，综述易流于按年份罗列文献。
2. **跨章节符号漂移与欧化表达**：不同子工作沿用各自的坐标系、变换记号或同义术语，英文素材转写时产生冗长定语与生硬翻译腔，且跨章实验指标易出现前后不一致。

Verse 采用**六阶段门禁式工作流**与**“整编润色（Editor）—独立审校（Reviewer）”双角色分离**机制：在关键节点停下等待作者确认，先锁定全局主线、三级大纲与数学符号对照表，再逐章执行脱壳重构、三级因果过渡与独立审校；核心方法节保持纯数学符号化表述，将软件框架名与经验常数统一后置至实验节。**1.2.0** 版进一步规范了“原始底稿只读 + 工作主稿唯一就地更新”（避免衍生 `_v2`/`_revised` 副本），兼容 LaTeX 与面向 Word 排版的 Markdown 工作流；严禁编造数据或文献，缺失与存疑项统一汇总为《待作者确认清单》（`[VERIFY]` / `[TODO]` / `[CITE]` / `[AUTHOR]`）。详见 [技能入口](skills/horizon-verse/SKILL.md) 与 [使用须知](skills/horizon-verse/使用须知.md)。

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
$skill-installer https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/main/skills/horizon-uni
$skill-installer https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/main/skills/horizon-verse
```

安装后，当请求与 Skill 描述匹配时，Codex 可以自动选择相应 Skill；也可以显式调用：

```text
$horizon-uni
$horizon-verse
```

### Claude Code

克隆仓库，并将 Skill 目录复制到个人 Skills 目录：

```bash
git clone https://github.com/yujie-jason-zhang/horizon-academic-writing.git
cp -r horizon-academic-writing/skills/horizon-uni ~/.claude/skills/
cp -r horizon-academic-writing/skills/horizon-verse ~/.claude/skills/
```

只需复制自己需要的 Skill。若要在单个项目中安装，请改用项目内的 `.claude/skills/` 目录。

可以通过 `/horizon-uni` 或 `/horizon-verse` 显式调用 Skill，也可以让 Claude 根据请求自动选择。可选的 `agents/openai.yaml` 文件用于 OpenAI 界面元数据；Claude Code 使用共用的 `SKILL.md` 和随附资源，不依赖该元数据。

### 支持 Skill 文件夹或 ZIP 的客户端

如果客户端接受 Skill 文件夹或 ZIP，只打包 `skills/` 下所选的 Skill 目录。压缩包内应包含一个顶层 Skill 目录，其中含有 `SKILL.md` 和实际使用的 `agents/`、`references/`、`resources/` 或 `templates/` 目录，而不是整个仓库。

同一份 Skill 目录可以同时安装到 Codex 和 Claude Code，不需要维护不同平台的副本。所有 Skills 均为纯 Markdown 构成，无外部运行环境依赖。

## 使用示例

直接用自然语言描述任务即可，无需固定命令格式。

```text
用 horizon-uni 起草模式，目标投 IEEE RA-L。附件是实验结果、核心公式/代码和几点中文思路，请先用中文整理 Storyline、符号术语表和段落大纲。
用 horizon-uni 润色/重铸模式将这篇中文草稿重构为地道 SCI/IEEE 英文 .tex，注意按英文母语段落结构重写过渡与立意，不要逐句死译。
用 horizon-uni 复查模式处理 paper.tex，重点核查公式与实验结论是否前后一致、主张强度与引文描述是否准确，不直接改原稿。
请按 horizon-verse 工作流协助我规划多章节系统性长文，每到一个阶段门禁请停下来等我确认。
全文目录和符号表已确定，请按阶段 5 将这篇单篇论文重构为全文的第 3 章，注意承接上一章输出并统一符号。
请用独立审查视角检查这章初稿，重点核对理论描述与实验结果是否对应、术语符号是否统一，先输出问题清单。
```

## Uni 的工作流程

```text
中文对齐主线、符号术语表与段落因果大纲 [门禁1]
    → 英文母语原生起草或重铸（Methodology → Experiments → Intro → Abstract）
    → 独立 Reviewer 复查（理实一致、主张强度、引文与 TeX 保真）→ 无痕修订交付
```

Uni 在控制层用中文降低逻辑与主张拍板门槛，在正文层按英文母语信息流原生直出，并在交付前完成理实闭环、主张边界与 TeX 保真核验。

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
    ├── horizon-uni/
    │   ├── SKILL.md
    │   ├── 使用须知.md
    │   ├── agents/
    │   │   └── openai.yaml
    │   ├── references/
    │   │   ├── 01_storyline_and_drafting.md
    │   │   ├── 02_writing_style.md
    │   │   └── 03_claims_and_review.md
    │   └── templates/
    │       └── notation_template.md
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
horizon-uni-v1.0.0
horizon-verse-v1.2.0
```

随着 Horizon Skills 演进，这种方式可以让每次发布保持清晰明确。

## 变更日志

参见 [CHANGELOG.md](CHANGELOG.md)。

## 许可证

MIT。参见 [LICENSE](LICENSE)。
