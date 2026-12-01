# Changelog

All notable public changes to the Horizon academic-writing skills are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and each skill is versioned independently.

## [Unreleased]

### Added

- Added **Horizon-Verse 1.0.0**, a six-stage author-gated workflow skill for structuring, refactoring, and reviewing long-form, multi-chapter technical manuscripts in academic Chinese, with upfront global notation/terminology locking and Writer–Reviewer role separation.
- Added **Horizon-Aurora 1.0.0** for manuscript-level polishing, cross-section claim alignment, section-aware guidance, and focused consistency review, with six editing and review modes.
- Added final-artifact fidelity verification, independent source/candidate project handling, and explicit full/partial coverage reporting.
- Added Aurora checker protection for preambles and supported table alignment, required traversal for included files, citation/reference-only reordering, advisory style findings, custom macro registration, and translation-aware quantity checks with documented manual-review boundaries.
- Added 36 CLI regression tests covering preservation, project traversal, translation, and custom macro handling.

### Removed

- Retired **Horizon-Ember**, **Horizon-Afterglow**, **Horizon-Aegis**, and **Horizon-Journal-Recommender** from the active `skills/` lineup (historical release tags remain preserved).

## [Horizon-Aegis 1.0.0] — 2026-09-17

### Added

- Released **Horizon-Aegis**, the read-only scientific-defensibility auditor in the Horizon family, with full and fast audit modes.
- Added novelty verification, method and reported-number consistency checks, claim-evidence mapping, baseline and ablation review, and statistical-rigor guidance.
- Added conditional implementation-fidelity review with AUTO / ON / OFF modes, including hidden mechanisms, baseline fairness, and the result-generating path; missing artifacts remain an audit limitation rather than a manuscript defect.
- Added claim-specific S0-S4 severity and E0-E5 evidence calibration, reviewer objections, and minimum decisive repair recommendations.
- Added portable inspection instructions, traceable findings, UI metadata, and English/Chinese installation and usage documentation.

### Publication review

- Aligned the initial public version to 1.0.0 and the directory name to `horizon-aegis`.
- Corrected uncertainty guidance to assess between-method differences rather than infer significance from separate error-bar overlap.
- Removed forced rating distributions and evidence-score quotas; retained independent replication as meaningful support and tied severity to the affected scientific claim.

## [Horizon-Afterglow 1.1.0] — Cinderella — 2026-08-30

### Added

- Added claim-forward framing to state supported points more directly while preserving claim strength, uncertainty, scope, limitations, and boundary conditions.
- Added claim-forward checks to unified diagnosis, the integrated rewrite, fidelity verification, the global reader pass, and final quality control.
- Added contents navigation to the longer Afterglow reference guides and direct links from `SKILL.md` to bundled resources.

### Changed

- Reframed the scope example from an author-centered disclaimer to an evidence-centered statement that retains the original generalizability limitation.

## [Horizon-Journal-Recommender 1.0.0] — 2026-08-30

### Added

- Released **Horizon-Journal-Recommender**, the evidence-backed target-journal selection profile in the Horizon family.
- Added recommendation, supplied-shortlist verification, and single-journal fit modes.
- Added live verification of official scope, required indexing, OA/APC constraints, recent related papers, review-speed signals, and journal legitimacy concerns.
- Added Reach/Core/Backup tiering, source-confidence labels, China-context screening, and explicit handling of unresolved journal facts.

## [Horizon-Ember 1.0.0] — 2026-08-24

### Added

- Released **Horizon-Ember**, the focused paragraph-polishing profile in the Horizon family.
- Added reader-oriented, strict/minimal-diff, Chinese-to-English translation, and verification modes for one target paragraph.
- Added local-cohesion, lexical-precision, cognitive-load, rhythm, parallelism, and high-value AI-pattern guidance.
- Added LaTeX/TeX fidelity guidance and a dependency-free preservation checker for claims, numerical bindings, citations, cross-references, mathematics, and protected structures.

## [Horizon-Afterglow 1.0.0] — 2026-08-24

### Added

- Released **Horizon-Afterglow**, the balanced manuscript-polishing profile in the Horizon family.
- Added manuscript understanding, meaning locking, unified diagnosis, one integrated rewrite, fidelity verification, a global reader pass, targeted repair, and an optional consistency audit.
- Added LaTeX/TeX preservation guidance for protected structures, mathematics, numerical bindings, citations, and cross-references.
- Added a dependency-free Python preservation checker with strict, reader-oriented, project, structural-reordering, and advisory style modes.

[Unreleased]: https://github.com/yujie-jason-zhang/horizon-academic-writing/compare/horizon-aegis-v1.0.0...HEAD
[Horizon-Aegis 1.0.0]: https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/horizon-aegis-v1.0.0
[Horizon-Afterglow 1.1.0]: https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/horizon-afterglow-v1.1.0
[Horizon-Journal-Recommender 1.0.0]: https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/horizon-journal-recommender-v1.0.0
[Horizon-Ember 1.0.0]: https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/horizon-ember-v1.0.0
[Horizon-Afterglow 1.0.0]: https://github.com/yujie-jason-zhang/horizon-academic-writing/tree/horizon-afterglow-v1.0.0
