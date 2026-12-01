# Horizon Academic Writing

[![中文](https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E4%B8%AD%E6%96%87-red.svg)](README.zh-CN.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent-Skills-4B5563.svg)](https://agentskills.io)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/downloads/)

A growing family of agent skills for rigorous, context-aware academic writing, scientific auditing, and long-form technical manuscript workflows.

Horizon treats scholarly writing as technical communication rather than generic prose generation. Its skills are designed to improve readability, structural coherence, and workflow quality while preserving claims, evidence, uncertainty, numerical relationships, citations, mathematics, and protected LaTeX.

## Skills

| Skill | Status | Focus |
|---|---|---|
| **Horizon-Aurora** | Available | Manuscript-level polishing, cross-section claim alignment, and final fidelity checks |
| **Horizon-Aegis** | Available | Scientific defensibility, evidence, and implementation audits |
| **Horizon-Verse** | Available | Gated workflow for long-form, multi-chapter Chinese technical manuscripts |

The `skills/` directory contains implemented skills; planned skills do not have placeholder directories.

## Horizon-Aurora

Horizon-Aurora is the manuscript-level polishing profile in the Horizon family. It polishes English academic manuscripts, translates Chinese academic text into English, and works directly with LaTeX/TeX projects.

It addresses two manuscript-level failure modes:

1. **Isolated local edits** that improve individual passages while terminology, claim strength, or scope drifts across sections.
2. **Incomplete final verification** that checks an intermediate revision but leaves later repairs or included files unverified.

Aurora uses one integrated rewrite followed by fidelity verification, a global reader and claim-alignment pass, targeted repair, a focused consistency audit, and final verification. It preserves scientific meaning and does not assess novelty, redesign contributions, or repair a scientifically unstable argument.

Version 1.0.0 includes section-specific guidance, independent source and candidate project handling, and explicit full/partial coverage reporting. Its checker supports preamble and table protection, registered custom macros, and translation-aware quantity checks with documented manual-review boundaries.

### Modes

| Mode | Use case |
|---|---|
| **Reader-oriented** | Manuscript polishing with paragraph progression and cross-section claim alignment |
| **Strict token-preservation** | Minimal-diff editing with stronger mechanical preservation |
| **Translation + polishing** | Chinese academic source to natural English without semantic strengthening |
| **Verification** | Compare an original and revision without rewriting |
| **Consistency audit** | Check terminology, notation, numerical relationships, and recurring claims |
| **Diagnosis only** | Identify high-impact readability and fidelity problems without rewriting |

## Horizon-Aegis

Horizon-Aegis is the read-only scientific-audit profile in the Horizon family. It reviews technical papers before submission or major revision, checking novelty, methods, reported numbers, evidence, and supplied implementation artifacts.

It addresses two common failure modes:

1. **Inconsistent methods**: prose, equations, settings, results, or code describe different versions of the method.
2. **Unproven attribution**: the full method works, but the evidence does not establish that the claimed contribution caused the gain or was needed.

Aegis builds a claim-evidence matrix, tests credible alternative explanations, and recommends minimum decisive evidence, claim narrowing, or contribution reframing. It reports findings without editing the manuscript. Missing code limits the audit; it is not itself a manuscript defect.

Version **1.0.0** is the first public release. See the [Aegis guide](skills/horizon-aegis/README.md) for installation, prompts, report details, and the full workflow.

### Modes

| Mode | Use case |
|---|---|
| **Full audit** | Scientific defensibility review with a claim-evidence matrix and prioritized repairs |
| **Fast audit** | Brief judgment of the largest risk, strongest alternative explanation, and minimum repair |
| **Implementation AUTO / ON / OFF** | Check supplied artifacts automatically, explicitly request implementation review, or audit the manuscript only |

## Horizon-Verse

Horizon-Verse is the long-form, multi-chapter workflow profile in the Horizon family, designed for engineering and robotics manuscripts written in academic Chinese. It helps authors integrate staged sub-studies and modular research into a unified, chapter-interlocked manuscript with consistent notation and mutually supporting theory and experiments.

It addresses two common long-form failure modes:

1. **Patchwork assembly**: standalone studies are placed side by side without explicit upstream–downstream interfaces, problem-to-chapter mapping, or trade-off-driven literature synthesis.
2. **Cross-chapter drift and translationese**: separate sub-studies carry conflicting coordinate frames, transform conventions, or synonymous terms, while adapting English drafts introduces rigid passive syntax and inconsistent metrics across chapters.

Verse pairs a **six-stage author-gated workflow** with **Writer–Reviewer role separation**. It pauses at explicit confirmation gates to lock the system mainline, three-level outline, and global notation/terminology table before drafting core chapters, then performs chapter-by-chapter de-shelling, causal-transition building, and independent review. It never overwrites source files or fabricates data and citations, surfacing unresolved items as explicit `[TODO]`, `[CITE]`, and `[VERIFY]` checklists. See the [skill entrypoint](skills/horizon-verse/SKILL.md) and [Chinese usage guide](skills/horizon-verse/使用须知.md).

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
$skill-installer https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/main/skills/horizon-aurora
$skill-installer https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/main/skills/horizon-aegis
$skill-installer https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/main/skills/horizon-verse
```

After installation, Codex can select the appropriate skill automatically when a request matches its description. You can also invoke one explicitly:

```text
$horizon-aurora
$horizon-aegis
$horizon-verse
```

### Claude Code

Clone the repository and copy the skill directory into your personal skills directory:

```bash
git clone https://github.com/yujie-jason-zhang/horizon-academic-writing.git
cp -r horizon-academic-writing/skills/horizon-aurora ~/.claude/skills/
cp -r horizon-academic-writing/skills/horizon-aegis ~/.claude/skills/
cp -r horizon-academic-writing/skills/horizon-verse ~/.claude/skills/
```

Copy only the skill or skills you want. For a project-local installation, use the project's `.claude/skills/` directory instead.

Invoke a skill explicitly with `/horizon-aurora`, `/horizon-aegis`, or `/horizon-verse`, or let Claude select it from the request. The optional `agents/openai.yaml` files supply OpenAI UI metadata; Claude Code uses the shared `SKILL.md` and bundled resources and does not require that metadata.

### Packaged-skill clients

For clients that accept a skill folder or ZIP archive, package only the selected directory under `skills/`. The archive should contain a single top-level skill directory with `SKILL.md` and its applicable `agents/`, `references/`, `resources/`, or `scripts/` resources—not the entire repository.

The same skill directory can be installed in Codex and Claude Code; separate platform-specific copies are not required.

The skills themselves are Markdown. Aurora's optional preservation checker requires Python 3.9 or later and has no third-party dependencies.

## Usage

Use ordinary task requests; no rigid command syntax is required.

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
Give me a fast scientific audit without rewriting the manuscript.
请按 horizon-verse 工作流协助我规划多章节系统性长文，每到一个阶段门禁请停下来等我确认。
全文目录和符号表已确定，请按阶段 5 将这篇单篇论文重构为全文的第 3 章，注意承接上一章输出并统一符号。
请用独立审查视角检查这章初稿，重点核对理论描述与实验结果是否对应、术语符号是否统一，先输出问题清单。
```

## Preservation checker

Aurora's `check_preservation.py` compares an original with a candidate and reports changes in the protected layer. It catches mechanical loss; it does not prove semantic fidelity or replace a careful diff review.

```bash
# Reader-oriented polishing
python3 skills/horizon-aurora/scripts/check_preservation.py \
  original.tex polished.tex --reader-oriented

# Strict token preservation
python3 skills/horizon-aurora/scripts/check_preservation.py \
  original.tex polished.tex

# Multi-file LaTeX project with independent source/candidate copies
python3 skills/horizon-aurora/scripts/check_preservation.py \
  original/main.tex candidate/main.tex --project --reader-oriented
```

The checker compares protected TeX structures, citation and reference keys, mathematics, and recognized numerical tokens. Semantic numerical bindings still require manual review. Aurora reports placeholder keys, hard-coded numbering, and reference-name style as advisories; it also provides `--protect-command NAME=N` and `--translation` with explicit manual-review boundaries. Run `--help` for all modes and flags.

Run Aurora's bundled regression tests with `python3 skills/horizon-aurora/scripts/test_check_preservation.py`.

## How Aurora works

```text
Understand globally → Lock meaning → Diagnose → One integrated rewrite
    → Verify fidelity → Global reader and claim-alignment pass
    → Targeted repair → Focused consistency audit → Final verification
```

Aurora carries manuscript context across sections and verifies the final delivery after all repairs. It reports full or partial coverage according to the material actually reviewed, edited, and verified.

## How Aegis works

```text
Inventory manuscript and artifacts → Extract core claims → Verify prior work
    → Check methods and numbers → Inspect implementation when supplied
    → Map claims to evidence → Calibrate risks → Recommend minimum repairs
```

The audit distinguishes observed defects from unchecked material and tests only the evidence requirements implied by each claim. Its report prioritizes major scientific risks; it does not treat additional experiments as the only path to repair.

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

Each released skill lives directly under `skills/`, and its directory name matches the `name` in its `SKILL.md` frontmatter.

## Versioning

The repository uses skill-scoped semantic version tags:

```text
horizon-aurora-v1.0.0
horizon-aegis-v1.0.0
horizon-verse-v1.0.0
```

This keeps releases unambiguous as Horizon skills evolve.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

MIT. See [LICENSE](LICENSE).
