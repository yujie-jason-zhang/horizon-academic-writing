# Notation & Controlled Terminology Ledger (Lock Before Drafting)

> `python3 scripts/style_metrics.py paper.tex --terms <this_file>` automatically parses the two Markdown tables below to:
> 1. Verify every locked domain/conceptual term is defined upon first appearance and flag any **Blacklisted Synonyms** (`collision avoidance` vs `obstacle avoidance`, etc.);
> 2. Check math notation consistency (`^\top` vs `^T`, skew-symmetric operators, duplicate symbol collisions).

---

## 1. Global Math Conventions

- **Coordinate Frames & SE(3) Transforms**: `${}^{A}\mathbf{T}_{B} = ({}^{A}\mathbf{R}_{B}, {}^{A}\mathbf{p}_{B}) \in \mathrm{SE}(3)$` maps points from frame $\{B\}$ to $\{A\}$ (`${}^{A}\mathbf{p} = {}^{A}\mathbf{R}_{B}{}^{B}\mathbf{p} + {}^{A}\mathbf{p}_{B}$`). Never mix with `T_{BA}` or `T_{B->A}`.
- **Typography**: Scalars italic (`$x, \sigma$`); vectors bold lowercase (`$\mathbf{p}, \boldsymbol{\omega}$`); matrices bold uppercase (`$\mathbf{R}, \mathbf{H}$`); sets/manifolds calligraphic or upright (`$\mathcal{P}, \mathrm{SO}(3)$`).
- **Operators**: Transpose strictly `^\top` (forbid `^T`); skew-symmetric strictly `(\cdot)^\wedge` (forbid `\lfloor\cdot\rfloor_\times`).

---

## 2. Controlled English Terms & Blacklisted Synonyms

| Locked Term | Plain-Sense / First-Use Definition | Blacklisted Synonyms | First-Use Section |
| :--- | :--- | :--- | :--- |
| obstacle avoidance | collision-free trajectory generation around static/dynamic obstacles | collision avoidance, obstacle evasion | Sec. I |
| calibration target | planar checkerboard/fiducial board used for geometric calibration | coordinate reference board | Sec. III-A |
| loop closure | recognizing revisited places to bound accumulated drift | loop detection, cycle closure | Sec. II |
| hypothesis certification | sequential consistency test required before locking global pose | - | Sec. I (Core Concept) |

---

## 3. Core Mathematical Symbols

| Scope | LaTeX Symbol | Physical / Mathematical Meaning | Space / Unit |
| :--- | :--- | :--- | :--- |
| Global | {}^{W}\mathbf{R}_{B}, {}^{W}\mathbf{p}_{B} | body orientation and position in world frame $\{W\}$ | \mathrm{SO}(3),\ \mathbb{R}^{3}\ (\mathrm{m}) |
| Global | \mathbf{\Sigma}_{i} | anisotropic measurement covariance of feature $i$ | \mathbb{R}^{3\times 3} |
| Sec. III | \tau_{\mathrm{cert}} | log-likelihood margin threshold for hypothesis certification | - |
