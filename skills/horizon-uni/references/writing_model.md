# 英文顶刊写作模型：认知流、高阶学术修辞与无痕融合

本文件是 **写作角色（Writer）与重铸润色的核心生成引擎**，每次动笔前必读。[review_and_fidelity.md](./review_and_fidelity.md) 中的检查单仅用于成稿后抓错，绝不能替代本模型的正向生成逻辑。

---

## 一、 底层原则：管理审稿人的“已知账本”

审稿人从读第一句起，脑中维护着一份逐步增长的“已知账本”（已交代的物理背景、术语、数学符号、前节结论）。好读的顶刊论文，每一段只做一件事：**稳稳接住审稿人此刻已知的信息或刚浮现的疑问，用高密度的逻辑推进给出唯一的新要点。**

段落内部遵循 **接（Hook）— 点（Point）— 撑（Support）— 引（Bridge，可选）**：
- **接 + 点（段首第 1～2 句内一气呵成）**：句首用旧信息（前段结论、已定义量或前节遗留矛盾）自然承接，紧接着亮出本段核心论断（英文学术段落严禁像中文散文那样先铺垫大半段最后才点题！）。
  > *示例*：*“Because a raw vote margin alone cannot distinguish symmetric corridor aliases, the nominated alignment is frozen and subjected to sequential competition over subsequent submaps.”*（前半句从句接住上段痛点，主句直接亮出本段核心机制。）
- **撑**：只放支撑该要点必需的数学机理、物理推演或代表性数字，剥离旁枝末节。
- **清除假连接词**：段首的 `Moreover, / Furthermore, / Additionally, / Notably,` 只表示“我还要再堆一段”，掩盖了段落间缺乏真实逻辑的硬伤。相邻两段必须具备真实的**因果、转折、尺度细化、反例排除或机理印证**关系；写完一节后用反向提纲（每段一句）自检，接不上的段落必须重排或剪枝。

---

## 二、 两级自然因果切入（彻底根治章节生硬开头）

ChatGPT 等模型最典型的败笔是在大节或小节开头写报幕废话（`In this subsection, we introduce the X module, which has three steps.`）或毫无铺垫空降符号（`Let P = {p_i} denote...`）。必须执行以下两级切入法：

1. **大节导语（如 `Sec. III Methodology` 开头）—— 讲闭环耦合，不报流水目录**
   严禁写成 `Sec. III-A describes X. Sec. III-B presents Y.` 的机械路标。应结合系统总框图（System Overview），用 3～4 句富有逻辑张力的话交代：**输入观测流经哪几个核心变换环节、为什么前一个环节的产出天然需要下一个环节来闭合**（在句中自然带出 `(Sec. III-A)` 等括号指引即可）。
2. **小节首句（`Sec. III-B`, `Sec. IV-C` 等）—— 两句因果桥 / 量级反差搭桥**
   - **方法小节开头**：第 1～2 句必须完成 **“回指上节已解出的量或建立的基准 $\to$ 点破直接往下走会撞上什么退化/复杂度/噪声瓶颈 $\to$ 顺势亮出本节引入的数学机制”**。
   - **实验小节开头**：靠**“实测量级反差”**或**“审稿人顺理成章的追问”**搭桥（例如：`Sec. IV-B` 证实了整体定位精度最优，审稿人必然追问增益究竟来自前端特征筛选还是后端自适应加权 $\to$ 自然引出 `Sec. IV-C` 的消融解耦；前表显示静态误差仅毫米级而高速机动下分叉明显 $\to$ 自然迫使下一小节剖析动态时延补偿特性）。

---

## 三、 分区分层学术修辞美学（既有顶刊华彩气场，又零塑料 AI 腔）

**核心认知：干瘪的口语大白话（`put / keep / give / make / look normal`）发不出好论文，但堆砌空洞吹捧词（`pivotal / groundbreaking / delve into / tapestry`）同样令人反感。** 真正的顶刊好文笔（如 *T-RO, IJRR, Science Robotics*）源于**高信息密度的精准学术词汇、鲜明的二元机理张力与错落有致的句式韵律**。

### 1. 三档格调校准对照（认准第 3 档！）
- **平庸大白话（禁——拉低理论档次）**：*Repeated corridors give several alignments high scores, so fixed-length methods can put the robot in the wrong room while local motion still looks normal.*
- **廉价 AI 塑料华丽（禁——假大空无信息量）**：*Intricate symmetrical corridor environments crucially induce severe ambiguity, underscoring the paramount necessity of delving into a holistic localization paradigm.*
- **顶刊高阶学术叙事（目标标杆——精准、锋利、有美感）**：*Architectural symmetries in repetitive corridors induce multimodal alignment hypotheses with nearly indistinguishable geometric residuals. Committing prematurely over a fixed observation horizon risks locking the estimator onto an aliased room while local odometry remains deceptively self-consistent.*

### 2. 按论文分区精准调控修辞浓度
- **黄金门面区（Abstract, Introduction, Method Overview）—— 概念升维与张力拉满**
  1. **高阶精准动词与领域名词驱动**：用 `induce, decouple, marginalize, regularize, disambiguate, alias, degenerate, ill-conditioned, intractable` 替代苍白的万能小词（`make, separate, remove, fix, hard`）。
  2. **构建立意反转与二元张力**：善用极具锋芒的学术对比句式立住高度——例如 *“Rather than discarding saturated fringes as corrupted outliers, our formulation exploits saturation boundaries as informative geometric constraints.”* 或 *“Whereas conventional solvers couple X and Y at cubic cost, we analytically marginalize...”*（注：有实质机理对比的 `Rather than / Whereas` 是顶刊上品笔法；无信息量的口癖绕弯 `This is not merely X, but rather Y` 才需清除）。
  3. **洞见先行，赋形于理**：在推公式前，先用一两句凝练优雅的物理/几何判断揭示问题的内在结构（流形对称性、可观性子空间、误差正交分解），并为本文 1～2 个核心原创机制赋予精准响亮的学术名称。
- **核心推导与实验区（Method Subsections & Experiments）—— 冷静、克制、刀刀见肉**
  进入具体公式推导与实验对比时，收起修辞渲染，用严谨简洁的主动陈述句直击数学规则与实测数字，与前文的宏大张力形成松紧呼吸感。

### 3. 英文句子节奏与呼吸感控制（破除匀速节拍器）
按 Gopen & Swan 读者预期原则排布句子（旧信息作主语且主谓紧邻，新信息与重点压在句尾）：
- **长短句交错**：连续四五句全卡在 25～32 词会让段落变成催眠节拍器。用 25～38 词的严密复合句交代完整耦合机理后，果断接一句 **10～16 词的脆短句（Crisp Punchline）** 一锤定音（如 *“Scale observability along the camera axis nevertheless vanishes.”*）。单句超过 42 词时主动按因果拆句。
- **清零 AI 标点与句法口癖**：
  - **清零分号 `;`、破折号 `---`、正文揭晓式冒号 `:` 与局部加粗 `\textbf`**（重点靠句首句尾位置凸显，表格最优值加粗除外）；
  - **清零句尾现在分词伴随点评（Trailing Participles）**：严禁写 `..., thereby enabling / demonstrating / highlighting / ensuring ...`，需要说结果时直接打句号另起干练新句；
  - **清零塑料拔高词**：禁用 `pivotal, paramount, vital, delve, tapestry, holistic, meticulously, leveraging/utilizing`（直接用 `use` 或具体动作动词 `exploit / harness / incorporate`）；
  - **克制使用括号**：不在句中用长括号塞入大段解释或免责说明（仅保留标准缩写首次定义、公式图表引用 `(Fig. 3)`、子图 `(a)` 与简短符号同位语）。

---

## 四、 零正文防御性自贬与阴性/次优结果的正面科学转化

预想审稿人挑刺而在正文中到处写免责声明（`We do not claim...`, `unfortunately fails to...`, `suffers from limitations...`）会严重打断论证、自毁论文底气。

1. **适用条件只说一次**：将实验范围与基准假设集中在 `Experimental Setup` 或文末边界段客观陈述一次；其余段落问自己*“删掉这句免责，读者会得出什么具体的错误结论？”*——答不出就直接删掉，答得出就改为正面陈述系统实际遵循的规则。
2. **次优或阴性实验结果的正面机理转化范式**：

| 常见科研场景 | 防御性自贬/找补写法（严禁） | 顶刊客观正面科学阐述（标准范式） |
| :--- | :--- | :--- |
| **某序列微逊于最强基线** | *Unfortunately, our method fails to beat X on Seq. 02 due to lack of features.* | *On the planar corridor Seq. 02, point-feature abundance favors X by 0.02 m, complementing our formulation's primary gain regime under non-Manhattan structural degeneracy.* |
| **某传感器通道无显著响应** | *High-frequency AE features completely failed to detect any defect.* | *All seven high-frequency AE features remain invariant after correction, confirming spectrally that blind-mounting imbalance propagates predominantly through low-frequency rotor modes.* |
| **多数正常波动未触发报警** | *The test failed to detect differences in 71 pairs, showing low sensitivity.* | *Across 105 pairwise comparisons, 71 pairs within the natural random-phase envelope remain bounded inside the reference threshold, suppressing installation-induced false alarms.* |

---

## 五、 中文母语作者原生英文重铸要点（严禁逐句对译！）

当输入材料是中文提纲或已写好的中文初稿时，**绝不可顺着中文句号逐句硬译**：
1. **反转结论位置**：把中文“先铺垫原因条件、最后半句点题”的段落，反转为英文 **Topic Sentence 领衔段**。
2. **补齐显式逻辑连词**：中文靠意合连接的分句，英文必须用精准的 `because, whereas, while, consequently` 显化逻辑，杜绝 comma splice。
3. **拆解中文连环前置定语**：中文习惯 `一种基于A和B的面向C场景的D方法`，硬译成左分支名词堆砌（`a C-scenario-oriented A-and-B-based D method`）极难阅读；必须重铸为**核心名词在前 + 动词分词/介词短语后置**（`a D method for C scenarios that couples A with B`）。
4. **洗掉中式情态套话**：中文里的口头禅“可以有效提高 / 能够显著降低”绝不直译为自相矛盾的 `can effectively improve`（见 [claims.md](./claims.md)）。

---

## 六、 无痕内生融合协议（严禁把正文改成 Rebuttal 审稿回复腔！）

当根据独立审查意见（Reviewer）或作者反馈修改初稿漏洞时，**最灾难的做法是在段落末尾贴创可贴**：
- **绝对封杀补丁句式**：严禁在正文出现 `To prevent [issue A] from occurring, we specifically introduce...`、`It should be noted / emphasized that we do not ignore...`、`To avoid potential misunderstanding by readers...`。
- **两条无痕内生路径**：
  1. **物理事实前置 + 系统规则直述**：先用一句客观陈述句点明该物理现象或退化条件，下一句直接把它作为系统状态更新方程或判据的自然组成部分写出来；
  2. **工程兜底直接下沉**：若审查指出的是空集返零、缓冲上限、平局截断等底层实现细节，直接补入 `Algorithm` 伪代码对应行或参数表，正文一字不添。
- **终极盲测标准**：通读修改后的段落，**一个没看过审稿意见的外部审稿人，绝不能看出一丝“这里曾经被挑过刺、打过补丁”的缝合痕迹**。
