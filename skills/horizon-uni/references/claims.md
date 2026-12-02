# 主张（`\clm`）与机理解释（`\why`）：强度刻度与标记规范

论文句子分为两类：一类陈述系统数学规则、实验设置与定义，按 [writing_model.md](./writing_model.md) 写；另一类断言**结果意味着什么、比基线强在哪、某模块起了什么作用、为什么会呈现这一规律**，由本文件专门管控。

---

## 一、 为什么要单独标记主张与解释？

大模型写英文结论极易犯两头失准的毛病：要么在措辞里层层叠 `may, can, potentially, to some extent` 替自己免责；要么脱离测试范围扔一句空洞无数字的 `"demonstrates the remarkable effectiveness of the proposed method"`。

本工作流将“不确定性”从正文措辞中剥离：**正文一律按已有证据写到最直接、最干脆的程度；任何拿不准的强度或缺失的依据，通过源码中的红/青色显式标记交给作者拍板。**

---

## 二、 标记范围：标什么、不标什么

1. **用 `\clm` 标主张（编译 PDF 显示为红色）**：
   - 定量结果概括（`reduces, outperforms, accelerates, bounds drift within...`）；
   - 与前人方法的优劣对比（`unlike [x], outperforms [x], the first to...`）；
   - 消融实验隔离出的模块作用；
   - 摘要、引言导语与全文结论中的结果总结句；
   - 涉及 `first, only, novel, state-of-the-art, guarantees, ensures, zero-drift` 等强断言（每次必标，由作者重点确认）；
   - 超出实测范围的外推判断。
2. **用 `\why` 标机理解释（编译 PDF 显示为青色）**：
   - 解释实验结果**为什么**会如此的句子或从句（信号词：`because, due to, we attribute, this indicates, confirming that`）。
   - **最高危越界预警**：大模型极擅长顺着数字编造一段听起来很顺、但作者从未测量验证过的物理原因！`\why` 内容**只能来自作者笔记、消融证据或原稿**；材料中没有解释时，严禁脑补，直接写 `\why[AUTHOR]{[AUTHOR: why does error drop most on night sequences?]}` 交作者填写，Agent 只负责打磨英文表达。
3. **不标**：纯粹的数学定义、算法状态规则、实验参数设置、带 `\cite` 描述他人工作的背景句（后者走 [citations.md](./citations.md) 核验）。同一句前半是观察结果、后半是原因时，分开包住：`\clm[...]{...}, \why[...]{likely because ...}.`。

---

## 三、 主张强度八条校准刻度（说弱了和说强了一样算不准）

1. **实测结果用现在时 + 具体范围 + 精确数字，零情态词**：
   - *写*：`On the 17 real sequences, the method commits correctly in 15 and withholds 2, with no wrong commits.`
   - *不写*：`The method can achieve reliable commitment in most cases.`
2. **多序列有赢有输，照实全报（诚实比含糊更有力）**：
   - *写*：`The estimator achieves lower ATE than the strongest baseline on 9 of the 11 sequences and trails by 0.05 m and 0.12 m on sequences 01 and 08 (Table II).`
   - *不写*：`The proposed estimator generally outperforms existing baselines.`
3. **消融隔离出的净效应，在测试范围内直接写因果**：
   - *写*：`Removing anisotropic weighting raises the mean ATE from 0.14 m to 0.39 m (Table III), confirming that covariance scaling suppresses far-range noisy landmarks.`
4. **未经直接测量的物理推断，最多挂一个适度推断词**：
   - 观察部分照实写，仅在原因从句挂一个 `likely because / we attribute this to / consistent with`，严禁叠加 `may potentially suggest`。
5. **严禁用程度副词顶替数字（洗掉中式 `can effectively` 套话）**：
   - 中文初稿常见的“可以有效提高 / 能够显著降低”绝不可直译为 `can effectively improve`（`can` 往弱里缩，`effectively` 往强里吹，信息量为零），直接换成数据集规模与误差下降数值。**`significantly` 一词仅在做过统计显著性检验（如 $p < 0.01$）时才允许使用！**
6. **主语交给系统、方程或数据**：少写主观色彩浓的 `We believe / It is believed that`。
7. **摘要与结论绝不缩水**：实验节测到的核心代表性数字，在 `Abstract`、`Introduction` 导语与 `Conclusion` 中保持完全一致的数字与范围，严禁退化为空话 `"Experiments validate the effectiveness and robustness of our method"`。
8. **起草 vs. 润色的权限边界**：
   - **起草 / 中文初稿重铸时**：直接按上述刻度写出最干脆版本；凡是 Agent 从表里新归纳的统计（如“11 条中赢 9 条”）或改动了作者明确限定的地方，在证据末尾加问号 `?`（如 `\clm[C2: Tab.~III?]{...}`）并在待定清单附上作者原话。
   - **润色已有英文稿时**：严格遵守强度守恒（删掉 `may potentially` 中重复的 `potentially` 可直接改；去掉 `may` 或把副词换数字属于改强度，保留原文并在待定清单给建议句）。

---

## 四、 标记语法与脚本联动

在主 `.tex` 的 `\begin{document}` 前加 `\input{claimmarks}`（配套 [claimmarks.tex](../templates/claimmarks.tex)，支持含下划线的证据路径，句末标点放在花括号外面）：

```latex
\clm[C1: Tab.~II]{Across 12 high-reflectivity metal specimens, the proposed estimator reduces phase RMSE from 0.084~rad to 0.029~rad at 14.2~ms per frame},
\why[Sec.~III-C]{as dual-stage residual decoupling eliminates cross-talk between tangential distortion and extrinsic rotation}.
```

- **跨节同号追踪**：摘要、引言、实验、结论复述同一结论时沿用相同编号（如 `C1`），运行 `python3 scripts/claims_sheet.py paper.tex --sheet claim_sheet.md --check-numbers` 自动聚合并横向核对各处数字与强度是否漂移。
- **投稿前一键隐身或剥离**：将 `claimmarks.tex` 中 `\claimmarkstrue` 改为 `\claimmarksfalse`，或运行 `claims_sheet.py paper.tex --strip paper_clean.tex`。
