# Notation & Controlled Terminology Table (Lock Before Drafting)

> Confirm this table during the Storyline stage so mathematical symbols and English domain terms stay consistent across Abstract, Introduction, Methodology, Experiments, and Conclusion.

---

## 1. Global Math Conventions

- **Coordinate Frames & Rigid Transforms**: e.g., `${}^{A}\mathbf{T}_{B} = ({}^{A}\mathbf{R}_{B}, {}^{A}\mathbf{p}_{B}) \in \mathrm{SE}(3)$` transforms points from frame $\{B\}$ to $\{A\}$. Keep a single subscript/superscript convention throughout the paper.
- **Typography**: Scalars italic (`$x, \sigma$`); vectors bold lowercase (`$\mathbf{p}, \mathbf{v}$`); matrices bold uppercase (`$\mathbf{R}, \mathbf{H}$`); transpose consistently `^\top`.

---

## 2. Locked English Domain Terms

| Locked Term | Plain-Sense First-Use Definition | Synonyms to Avoid Mixing | First-Use Section |
| :--- | :--- | :--- | :--- |
| obstacle avoidance | collision-free trajectory generation around obstacles | collision avoidance, obstacle evasion | Sec. I |
| calibration target | planar fiducial board used for sensor calibration | - | Sec. III-A |
| loop closure | place recognition constraint bounding accumulated drift | cycle closure | Sec. II |

---

## 3. Core Mathematical Symbols

| Scope | LaTeX Symbol | Physical / Mathematical Meaning | Space / Unit |
| :--- | :--- | :--- | :--- |
| Global | $\{W\}, \{B\}, \{C\}$ | world frame, body frame, camera/sensor frame | 3D right-handed frames |
| Global | ${}^{W}\mathbf{R}_{B}, {}^{W}\mathbf{p}_{B}$ | body orientation and position in world frame $\{W\}$ | $\mathrm{SO}(3),\ \mathbb{R}^{3}\ (\mathrm{m})$ |
| Sec. III | `[Symbol]` | `[Meaning]` | `[Unit / Space]` |
