# 文献元数据核对与引用描述诚实度核验

文献问题分两类，须分别把关：**元数据错误**（标题、作者、卷期、页码、DOI 与正式版不符）与更隐蔽致命的**引用描述失真**（文献真实存在，但正文声称它“提出了 X / 无法处理 Y”，原文根本没这么说——一旦审稿人恰好是原作者，直接拒稿）。

---

## 一、 元数据权威来源优先级（以正式出版物 VoR 为准）

核对 `.bib` 字段（标题逐词、作者人数与顺序、年份、刊名全称、卷期、页码/文章号、DOI）时，严格按以下优先级采信：

1. **出版方正式出版页（Version of Record）**：有 DOI 的以 DOI 跳转的官方页面（IEEE Xplore, ACM DL, Elsevier ScienceDirect, SpringerLink, Optica）或 Crossref 接口 `https://api.crossref.org/works/<DOI>` 为唯一最高标准。
2. **会议官方论文集**：无 DOI 的会议以主办方官方论文集为准（如 RSS Proceedings, PMLR, NeurIPS/CoRL Proceedings）。
3. **DBLP 人工索引**：用于交叉检索与追踪正式版出处；与出版方页面冲突时以第 1 项为准。

> **特殊高频雷区**：
> - **Google Scholar / Semantic Scholar 导出条目及他人论文参考文献不可直接轻信**（极易混入错页码或把预印本年份当正式发表年份）。
> - **CVPR / ICCV 等双平台会议**：标题作者可对照 CVF Open Access，但**页码与 DOI 必须以 IEEE Xplore 正式论文集为准**，全篇保持统一来源格式。
> - **arXiv 预印本**：必须先检索是否已正式发表于期刊或会议；凡已正式发表的，一律更新为正式出版条目（除非专门讨论某特定历史预印本版本）。

---

## 二、 引用描述诚实度逐句核验（配合 `bib_audit.py`）

1. **生成核验底表**：
   运行 `python3 scripts/bib_audit.py refs.bib --tex paper.tex --table bib_check.md --claims cite_check.md`，离线排查重复 key、缺页码、页码颠倒、未定义 key，并将所有带 `\cite` 的句子抽成核验表。
2. **对照原文逐句定性**（优先由未参与写作的独立子 Agent 对照被引原文核查）：
   每句仅限标记以下六种结论之一：
   - **Supported（支持）**：原文明确包含该主张或做法；
   - **Overstated（动词/结论升级）**：如原文仅 *uses / adopts* 某滤波器，被写成了 *proposes*；原文写 *may / suggests*，被写成了确定性定理；
   - **Scope-expanded（范围扩大）**：原文仅在单一静态数据集测得的结果，被泛化为普适性质；
   - **Unsupported（无据/臆断别人做不到）**：最常见于 `Related Work` 写 *“X ignores Y / X fails under Y”*——原文未讨论动态场景不等于“完全失效”，无明确失效证据时必须改为可核实的客观事实（如 *“X formulates registration under static-scene assumptions”*）；
   - **Misattributed（张冠李戴）**：把综述文章 B 转述原始论文 A 的观点错引在了 B 头上，或引用挂错了分句位置；
   - **Unverifiable（未能核实）**：受付费墙限制仅能看到摘要且不足以核实细节时，如实注明，绝不猜测。
3. **安全交付**：不直接覆盖作者原 `.bib`；需修正元数据时输出新文件 `refs_checked.bib` 并附正式来源链接，所有非 `Supported` 的引用句连同原文摘录与贴合原意的改写建议一并列入《作者待定清单》。
