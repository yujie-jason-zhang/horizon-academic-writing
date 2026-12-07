# Horizon Academic Writing

[![中文](https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E4%B8%AD%E6%96%87-red.svg)](README.zh-CN.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent-Skills-4B5563.svg)](https://agentskills.io)

A focused family of agent skills for rigorous, workflow-driven academic writing across English journal/conference papers and long-form Chinese technical manuscripts.

Horizon treats scholarly writing as technical communication rather than generic prose generation. Its skills pair author-gated workflows, upfront notation/terminology locking, and Writer–Reviewer role isolation to improve narrative clarity and structural coherence while preserving claims, evidence, numerical relationships, citations, mathematics, and protected LaTeX.

## Skills

| Skill | Status | Focus |
|---|---|---|
| **Horizon-Uni** | Available | Structured workflow for SCI / IEEE English research papers (drafting, native re-authoring, polishing, and independent review) |
| **Horizon-Verse** | Available | Gated workflow for long-form, multi-chapter Chinese technical manuscripts |

The `skills/` directory contains implemented skills; planned skills do not have placeholder directories.

## Horizon-Uni

Horizon-Uni is the English journal and conference paper workflow in the Horizon family, tailored for robotics, optical measurement, multi-sensor calibration, SLAM, control, and engineering venues.

It addresses two recurring failure modes in English paper writing:

1. **Translationese and code-manual prose**: drafting in Chinese and translating sentence by sentence produces stiff English information flow, abrupt section openings, and implementation-heavy paragraphs that bury core mechanisms under low-level engineering boilerplate.
2. **Unverified source assumptions and claim drift**: treating draft notes or code as automatically consistent leaves equation–experiment mismatches, dangling modules, inflated claims, or inconsistent numbers across abstract, tables, and conclusions.

Uni uses a **Chinese control plane + native English authoring** mechanism with **Writer–Reviewer role separation**. Storylines, notation/terminology lock tables, paragraph-level causal outlines, and author confirmation checklists are aligned in Chinese before drafting, while `.tex` prose is authored natively in English. It never fabricates data or citations and never overwrites source files, surfacing unresolved items as explicit `[TODO]`, `[CITE]`, `[VERIFY]`, and `[AUTHOR]` checklists. See the [skill entrypoint](skills/horizon-uni/SKILL.md) and [Chinese usage guide](skills/horizon-uni/使用须知.md).

### Modes

| Mode | Use case |
|---|---|
| **Drafting** | Turn outlines, experiment tables, code, or notes into a structured `.tex` manuscript after locking the storyline and notation table |
| **Polishing & Re-authoring** | Natively re-author a Chinese draft into journal-grade English, or polish an existing English `.tex` draft in one controlled pass |
| **Review Only** | Run an independent Reviewer audit on logic, theory–experiment alignment, claims, citations, and readability without editing source files |

## Horizon-Verse

Horizon-Verse is the long-form, multi-chapter workflow profile in the Horizon family, designed for engineering and robotics manuscripts written in academic Chinese. It helps authors integrate staged sub-studies and modular research into a unified, chapter-interlocked manuscript with consistent notation and mutually supporting theory and experiments.

It addresses two common long-form failure modes:

1. **Patchwork assembly**: standalone studies are placed side by side without explicit upstream–downstream interfaces, problem-to-chapter mapping, or trade-off-driven literature synthesis.
2. **Cross-chapter drift and translationese**: separate sub-studies carry conflicting coordinate frames, transform conventions, or synonymous terms, while adapting English drafts introduces rigid passive syntax and inconsistent metrics across chapters.

Verse pairs a **six-stage author-gated workflow** with **Editor–Reviewer role separation**. It pauses at explicit confirmation gates to lock the system mainline, three-level outline, and global notation/terminology table before drafting core chapters, then performs chapter-by-chapter de-shelling, pure-math method separation (deferring middleware/empirical constants to experimental sections), causal-transition building, and independent review. Version **1.2.0** also enforces single working-master in-place updates (keeping original sources read-only while avoiding `_v2`/`_revised` sprawl), supports both LaTeX and Markdown-for-Word drafting, and never fabricates data or citations—surfacing unresolved items as explicit `[VERIFY]`, `[TODO]`, `[CITE]`, and `[AUTHOR]` checklists. See the [skill entrypoint](skills/horizon-verse/SKILL.md) and [Chinese usage guide](skills/horizon-verse/使用须知.md).

### Modes

| Mode | Use case |
|---|---|
| **Full gated workflow** | Plan and draft a multi-chapter manuscript end to end across all six author-confirmed stages |
| **Single-chapter refactoring** | De-shell and adapt an existing standalone paper into a target chapter under a locked notation table |
| **Independent review & alignment** | Audit theory–experiment closure, cross-chapter numerical/notation consistency, and Chinese prose flow |

## Install

### Codex

Ask the built-in installer to install a skill from its GitHub subdirectory:

```text
$skill-installer https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/main/skills/horizon-uni
$skill-installer https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/main/skills/horizon-verse
```

After installation, Codex can select the appropriate skill automatically when a request matches its description. You can also invoke one explicitly:

```text
$horizon-uni
$horizon-verse
```

### Claude Code

Clone the repository and copy the skill directory into your personal skills directory:

```bash
git clone https://github.com/yujie-jason-zhang/horizon-academic-writing.git
cp -r horizon-academic-writing/skills/horizon-uni ~/.claude/skills/
cp -r horizon-academic-writing/skills/horizon-verse ~/.claude/skills/
```

Copy only the skill or skills you want. For a project-local installation, use the project's `.claude/skills/` directory instead.

Invoke a skill explicitly with `/horizon-uni` or `/horizon-verse`, or let Claude select it from the request. The optional `agents/openai.yaml` files supply OpenAI UI metadata; Claude Code uses the shared `SKILL.md` and bundled resources and does not require that metadata.

### Packaged-skill clients

For clients that accept a skill folder or ZIP archive, package only the selected directory under `skills/`. The archive should contain a single top-level skill directory with `SKILL.md` and its applicable `agents/`, `references/`, `resources/`, or `templates/` directories—not the entire repository.

The same skill directory can be installed in Codex and Claude Code; separate platform-specific copies are not required. All skills are pure Markdown with zero external runtime dependencies.

## Usage

Use ordinary task requests; no rigid command syntax is required.

```text
用 horizon-uni 起草模式，目标投 IEEE RA-L。附件是实验结果、核心公式/代码和几点中文思路，请先用中文整理 Storyline、符号术语表和段落大纲。
用 horizon-uni 润色/重铸模式将这篇中文草稿重构为地道 SCI/IEEE 英文 .tex，注意按英文母语段落结构重写过渡与立意，不要逐句死译。
用 horizon-uni 复查模式处理 paper.tex，重点核查公式与实验结论是否前后一致、主张强度与引文描述是否准确，不直接改原稿。
请按 horizon-verse 工作流协助我规划多章节系统性长文，每到一个阶段门禁请停下来等我确认。
全文目录和符号表已确定，请按阶段 5 将这篇单篇论文重构为全文的第 3 章，注意承接上一章输出并统一符号。
请用独立审查视角检查这章初稿，重点核对理论描述与实验结果是否对应、术语符号是否统一，先输出问题清单。
```

## How Uni works

```text
Align storyline, notation table & paragraph outline in Chinese [Gate 1]
    → Native English drafting or re-authoring (Methodology → Experiments → Intro → Abstract)
    → Independent Reviewer check (theory–experiment alignment, claims, TeX fidelity) → Seamless revision
```

Uni keeps high-level logic and claim boundaries in Chinese for low-friction author decisions while generating idiomatic English prose natively and auditing claims, numbers, citations, and TeX structure before delivery.

## How Verse works

```text
Inventory studies & lock mainline [Gate 1] → Three-level outline & chapter interfaces [Gate 2]
    → Freeze global notation & terms [Gate 3] → Argument-driven introduction [Gate 4]
    → Per-chapter refactoring + independent review → Full-manuscript synthesis & metric alignment
```

Verse enforces explicit author confirmation gates before drafting technical chapters and separates drafting from review so cross-chapter notation, causal transitions, and reported metrics remain aligned end to end.

## Repository layout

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

Each released skill lives directly under `skills/`, and its directory name matches the `name` in its `SKILL.md` frontmatter.

## Versioning

The repository uses skill-scoped semantic version tags:

```text
horizon-uni-v1.0.0
horizon-verse-v1.2.0
```

This keeps releases unambiguous as Horizon skills evolve.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

MIT. See [LICENSE](LICENSE).
