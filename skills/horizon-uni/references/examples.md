# 经典病灶改写前后对照集（Examples）

本文件展示如何将常见的问题文本改写为符合 `uni` 标准的顶刊英文，并示范在《作者待定清单》中如何标注需作者核对的语义边界。

---

## 1. 干瘪大白话 / AI 塑料词 $\longrightarrow$ 顶刊高阶学术叙事

- **病灶 A（口语大白话，拉低理论档次）**：
  > *Fast motion makes LiDAR points distorted, and simple linear interpolation cannot fix this well when the robot turns fast, which gives bad map results.*
- **病灶 B（AI 塑料吹捧词堆砌，空洞无物）**：
  > *Aggressive motion crucially induces intricate point cloud distortion, underscoring the paramount limitation of conventional linear interpolation and delving into degraded mapping quality.*
- **改写（精准高阶领域词 + 物理机理直述）**：
  > *Aggressive angular maneuvers induce intra-scan kinematic distortion across continuous LiDAR sweeps. Standard constant-velocity interpolation leaves uncompensated high-order rotational residuals, smearing structural edges in the reconstructed map.*
- **做了什么**：去掉口语 `makes / fix well / gives bad` 与塑料词 `crucially / paramount / delving`，换用精准物理表达 `intra-scan kinematic distortion`、`constant-velocity interpolation` 与具象后果动词 `smearing structural edges`。

---

## 2. 小节开头生硬报幕/空降符号 $\longrightarrow$ 两句自然因果桥

- **原文（生硬报幕 + 空降定义）**：
  > *III-B. Anisotropic Uncertainty Weighting. In this subsection, we introduce our anisotropic weighting module. Let $\mathbf{\Sigma}_i \in \mathbb{R}^{3\times 3}$ denote the covariance matrix of point $\mathbf{p}_i$, which is computed in three steps.*
- **改写（承接上节产出 + 点破退化矛盾 + 引出机制）**：
  > *III-B. Anisotropic Uncertainty Weighting. While the dual-frequency unwrapping in Sec. III-A recovers absolute phase across shiny surfaces, grazing-angle regions still exhibit amplified depth variance along the optical ray. Treating all reconstructed points with isotropic weights biases the pose Hessian toward noisy boundary observations; we therefore weight each correspondence by its directional ray-triangulation covariance $\mathbf{\Sigma}_i \in \mathbb{R}^{3\times 3}$.*
- **需核对风险**：确认 `grazing-angle regions` 与沿视线方向方差放大是否与作者 `Sec. III-A` 误差模型完全一致。

---

## 3. 过度细致的底层代码说明书 $\longrightarrow$ 原理机制留正文 + 工程管线下沉

- **原文（把循环、除零保护、缓冲出队全塞进方法正文）**：
  > *First, for each incoming frame, we call `extract_planes()` and push valid features into buffer `Q_feat`. If `Q_feat.size() > 50`, we pop the oldest frame. Next, we compute the eigenvalue ratio, add $10^{-8}$ to the denominator to avoid division by zero, and if the ratio is strictly less than $\tau = 0.05$ (breaking ties by smaller index), we set `is_degenerate = true`.*
- **改写（方法正文仅留状态与数学判据，其余下沉）**：
  > *A sliding window of recent keyframes is maintained to monitor local geometric conditioning. Directions whose minimum-to-maximum Hessian eigenvalue ratio falls below $\tau$ (Table II) are identified as ill-conditioned and projected out of the state update (Algorithm 1, Lines 5–9).*
- **记入《作者待定清单》**：`[PRUNE/SINK]` 已移除函数/变量名（`extract_planes()`, `Q_feat`, `is_degenerate`），将窗口容量 `50` 与阈值 `0.05` 移入参数表，将除零保护 $10^{-8}$ 与平局索引规则移出正文。请确认窗口上限 `50` 是否影响核心理论性质。

---

## 4. 审稿回复式补丁腔（Rebuttal Patch） $\longrightarrow$ 无痕内生融合

- **病灶原文（改稿时在段尾硬贴免责创可贴）**：
  > *The estimator updates the extrinsic rotation via Gauss-Newton iteration. To prevent degenerate pure-translation motions from causing unobservable rotation drift, it should be noted that we specifically add an angular excitation check before updating.*
- **改写（物理规律前置 + 规则内生直述，零补丁痕迹）**：
  > *Because pure translational motion renders rotational extrinsics unobservable, Gauss-Newton extrinsic updates are gated on rotational Fisher information exceeding the excitation threshold $\gamma_{\mathrm{rot}}$.*
- **做了什么**：彻底抹去 `To prevent... from causing... / it should be noted that we specifically add`，把物理可观性事实前置作原因从句，将门限规则直接熔铸进状态更新主句。

---

## 5. 防御性自贬与阴性结果找补 $\longrightarrow$ 正面物理边界阐述

- **原文（自我矮化与冗长辩解）**：
  > *Unfortunately, our calibration method fails when the scene has only a single flat wall, which is a limitation of targetless methods, although this is unfair because no method can work there.*
- **改写（客观陈述几何完备性充要条件）**：
  > *Full 6-DoF extrinsic observability requires surface normals spanning three independent axes; single-plane scenes constrain only the normal-aligned components and are automatically held out by the conditioning gate in Sec. III-B.*

---

## 6. 消除分号、句尾伴随分词 `thereby V-ing` 与中式情态套话

- **原文**：
  > *The proposed formulation leverages adaptive marginalization to prune redundant states; consequently, it can effectively improve computational efficiency, thereby enabling real-time onboard deployment.*
- **改写**：
  > *Adaptive marginalization prunes redundant landmark states while preserving pose-graph sparsity. On an onboard ARM processor, this formulation reduces mean solve time from 46.2 ms to 11.8 ms (Table IV), sustaining 50 Hz closed-loop control.*
- **做了什么**：删去塑料词 `leverages`、分号 `;`、自相矛盾的 `can effectively improve` 与句尾分词 `, thereby enabling...`，直接用实测毫秒数与帧率落地（在起草中标为 `\clm[C4: Tab.~IV]{...}`）。
