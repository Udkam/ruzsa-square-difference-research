# Ruzsa 无平方差集合增长指数问题的成稿约定

正式证明论文在取得原问题的完整证明或反例后撰写。工作稿采用英文 LaTeX，交付可编译的源文件、参考文献和 PDF。暂以 *Annals of Mathematics* 为写作参照，成稿及投稿前再核对届时拟投期刊的官方规则。研究原题见 [Ruzsa，第 208 页](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4)。

## 2026-11-27 的公开进展与独立成文范围

Ruzsa 第 4 节分开提出了增长指数极限和固定无限集的常数比例问题。Tao 的问题索引明确把指数极限列为开放，Shoal 的同题页面沿用该状态。另从 Ruzsa 原文及引文反查 arXiv、Hexagon 和公开 GitHub 仓库，重点补查 11 月下半月的预印本和公开修订，截至 11 月 27 日未定位到该极限的证明或反例。Fan、Lott、Magyar、Matolcsi 与 Ruzsa 合著的 11 月 3 日预印本在推论 1.2 之后提到原问题，并对立方差提出相应的极限问题。[Ruzsa 原文第 4 节](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4) · [Tao 索引第 4b 项](https://teorth.github.io/optimizationproblems/constants/4b.html) · [Shoal](https://shoal.club/shoal/square-difference-free-sets) · [立方差预印本第 1 节](https://arxiv.org/html/2611.05267v1#S1)

补查 arXiv 十一月的数论、组合与动力系统分类时，排除了两个近名结果。11 月 21 日 Farhangi 的定理针对特意构造的禁差集 \(R_s\)，度量的是保测系统中 \(\mu(A\cap T^rA)\) 与 \(\mu(A)^s\) 的关系。11 月 1 日 Campbell 的结果证明正整数二染色中同色乘积的密度结论。补查结论以已公开且能检索的原文和代码为限。[Farhangi 第 1 节](https://arxiv.org/html/2611.28496v1#S1) · [Campbell 原稿](https://arxiv.org/abs/2611.01480)

本次定位到的最强公开下界为 Naslund 十月稿定理 1.1 的 \(0.7580758318008816\)，其仓库给出完整 Lean 证书。Naslund 的十一月预印本定理 1.1 给出 \(D(N)\ll N^{1-1814179/141970826000}\)。上界仓库说明其 Lean 主定理为条件性的 \(0.99999\)，精确上界为预印本的纸面结论。两个仓库的近期公开提交分别处理论文版式和上传导航，README 所列定理未显示后续指数改进。OpenAI 九月定理先取得固定幂节省。这些定理留下上下极限相等性。Fan–Lott 十月修订稿还给出平方频率 van der Corput 见证最优量级 \(\exp[-\Theta(\sqrt{\log N\log\log N})]\)，因此仅优化这类归一化非负三角多项式无法取得固定幂节省。[Naslund 下界原稿](https://hexagonmath.org/2610.00151v1) · [下界 Lean](https://github.com/enaslund/sarkozy-lower-bound-0.758) · [Naslund 上界原稿](https://hexagonmath.org/2611.00293v1) · [上界 Lean 范围](https://github.com/enaslund/sarkozy-upper-bound-0.9999875#an-upper-bound-for-square-difference-free-sets) · [OpenAI 原稿](https://github.com/openai/math/tree/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026) · [Fan–Lott 定理 1.1 与 1.3](https://arxiv.org/html/2610.07765v2#S1)

适合另成专业组合或加法数论短文的是固定无限集的全尺度相对界 \(A(N)\gg D(N)/(\log N)^{1.180468966\ldots}\) 及同一宿主对所有固定合法模式的不交精确窗口计数。在本次定向检索中未找到相同的逐尺度相对界或模式计数。Ruzsa 的 1984 年原文已构造具有显式多项式增长的固定无限集，他的 intersectivity 结果则比较线性密度。Dean 等人的定理 2.1 也比较线性密度，对平方差集合该极限为零。他们在第 4 节计算了 \(N\le300\) 的 \(D(N)\)，可用作有限基准，第 5 节汇总渐近界。Candela、Chamizo 和 Córdoba 的第 2 节用 Følner 集建立有限禁距问题中的线性密度极限。已知 spacing shifts 的定性动力学允许合法模式反复出现，论文的区别在于每个充分大的前缀都有以真实 \(D(N)\) 表示的定量保证。两份无限定理的关键量词、同余条件和跨期损失已由两个分支独立重核。完整无限结论由纸笔证明，Lean 覆盖有序余类、词计数、平移冲突和窗口计数等有限引理。优先权仍待领域专家复查。OpenAlex 客户端受当前网络限制，补查以原论文、出版社和公开仓库为准。[固定无限集](../drafts/infinite-near-extremizer.md) · [模式定量重现](../drafts/recurrent-patterns.md) · [Ruzsa 的线性密度研究](https://link.springer.com/article/10.1007/BF01958030) · [Dean 等人的禁差综述](https://journals.calstate.edu/pump/article/download/6708/5334/23044) · [Candela 等人的密度极限](https://arxiv.org/html/2408.09301v4#S2) · [Spacing shifts 定性定理](https://doi.org/10.3934/dcds.2013.33.4207)

本项目的最新有理证书得到统一放大 \(D(XM)\gg X^{0.7580764250805}D(M)\)。它比此次检索所定位的公开下界指数高约 \(5.93\times10^{-7}\)。应定位为沿既有区间矩框架的计算改进，给出完整整数坐标及独立预算复算。其当前可复核范围与外部已形式化数值应分开表述。[整数证书和范围](../drafts/monotone-time-changes-for-joint-prime-alphabets.md)

独立短文需说明两个直接推论。Ruzsa 的模 \(65\) 数位表加前缀码即可得到任意大于 \(1.364112553\ldots\) 的对数损失指数。有序模 \(9\) 的六类与分期删点给出 \(1.226294385\ldots\)，可与本稿的 \(1.180468966\ldots\) 直接比较。另设单个合法模式 \(S\)，为每个非零差选一个赋值为奇数的素数，再选统一平方步长 \(Q\) 保留这些赋值。此时 \(S+QA\) 已可从单点定理得到该模式的全尺度重复。模式定理增加的量词是同一个 \(A_g\) 同时容纳所有固定模式，并控制不交的精确窗口数量。[数位基准的证明](../drafts/infinite-near-extremizer.md) · [单模式及所有模式](../drafts/recurrent-patterns.md)

## 数学叙述

若采用余类行的植入结果，须定位 AI 参与的随机双行选择、端点窗口的次序、不回删旧见证的计数，以及由此推出的近极值集和差覆盖。Lin 和 Li 的 AI 辅助 39 进制列构造是取材来源，Burgess 的字符和界是引用定理。近极值扰动、无限加法基、端点覆盖和匹配渐近式现有纸面论证。Lean 已证明整数对角线及反对角线上的精确余类计数、平方自由完整余类行避平方，以及一般多行配额的完整有限归纳。[端点覆盖](../drafts/complete-nonsquare-differences.md) · [随机行与原始启发](../drafts/near-extremal-sum-difference.md) · [有限余类定理](../../MathlibResearch/PlantedRows.lean) · [同时配额定理](../../MathlibResearch/RowPacking.lean)

有理函数重排的分母与次数归约、共用二次项的选取，以及抛物线多行拼接为本项目的 AI 辅助推导。拼接概率使用经典的 Landau–Ramanujan 两平方和定理。项目的 Lean 实现验证了固定输入差的精确平方判据与有关多项式恒等式，渐近的点数和概率估计在研究稿中给出。[推导与引用](../drafts/quadratic-row-gluing.md) · [Lean 模块](../../MathlibResearch/QuadraticRows.lean)

本轮使用上游 GitHub 证明时，应区分 Jones 团队的函数域码、整数问题的九月完整形式定理，以及十一月纸面显式上界的部分形式化。十码字的整数移植、三元有序码秩界在该整数模型的应用、逐素数纤维上界和向前平方路径由 Codex 在本项目中推导。循环三角形的低秩方法已有文献。十余类的整数重复定理及有序三元词的秩界均已在项目工具链内编译；其他上游仓库的核查依据信息来自源文件、给定证明或验证配置。投稿时须按最终实际使用的定理逐项归属，并保留形式证明覆盖的准确范围。[整数移植、信息论来源及适用条件](../drafts/ternary-integer-transfer.md) · [整数 Lean 证书](../../MathlibResearch/TernarySquareTransfer.lean)

四进制 \(\{0,3\}\) 的例子若进入成稿，AI 声明应标明 Codex 推导的双向二进局部容量、三列选词、固定首块规则的最优指数，以及四状态的 \(0.5628\) 下界和 97 个状态的 \(4/7\) 局部模型上界。三列拼接、四状态在 \(9/16\) 处使用的六个有理幂界与四行整数比较有 Lean 证明。窗口递归及渐近推导见研究稿。[证明及适用范围](../drafts/digit-position-density.md) · [Lean 三列引理](../../MathlibResearch/DigitPositionExample.lean)

摘要直接给出 \(D(N)\) 的定义、所证定理和使结论成立的核心想法。引言说明为什么已有的上下幂次界仍允许增长指数振荡，再指出证明中哪一步排除了振荡，或是哪一构造产生了振荡。已有一个容易定位的分界点：Lean 已证明全序列指数收敛等价于从 \(2^j\) 到 \(4^j\) 的归一化对数增益收敛。若最终证明采用这条路线，正文应突出决定该增益行为的新引理，完整写出它如何推出主定理。若采用其他路线，按最终证明实际需要取舍。写作可参照 Green 与 Tao 在同领域论文中怎样在摘要里交代已知输入、新原理及其作用。[本地等价定理](../../MathlibResearch/PowerScaleGrowth.lean) · [Green 与 Tao，*Annals of Mathematics* 167 (2008)](https://annals.math.princeton.edu/2008/167-2/p03)

正文给出专家能逐步复核的数学证明。每次调用外部定理都核对其假设和原文位置。若核心论证依赖有限计算，写明计算命题、穷尽性以及证书如何推出该命题。随稿给出相应的代码版本、Lean 定理名和复现命令。只作为说明的算例可放在例子中。文中对形式验证的陈述应与内核实际检查的命题一致。

## AI 使用和署名

若成稿使用本轮推导，贡献记录应逐项定位四点形状的较大筛抽取、变周期有序点对的 Fourier 加权上界，以及纪录尺度跨度不等式。Gallagher 较大筛和二次 Gauss 和属于已有工具。Lean 已核验余类跨度的有限计数和整数同余矩形的代数步骤；四点抽取、实数归一化及 Fourier 上界的证明记录在研究稿中。[四点抽取](../drafts/coprime-square-rectangles.md) · [变周期配对](../drafts/ranked-pair-period-budget.md) · [有限计数的 Lean 定理](../../MathlibResearch/SquareFibreSpans.lean#L62)

若使用递归余类抽取，还应定位 AI 参与推导的逐字母权重和纪录尺度上的终端计数。由纸笔证明给出局部权重和树上的乘积；从给定预算到终端点数上界的有限求和已通过 Lean 核验。[余类树的点数推导](../drafts/record-residue-trees.md) · [逐字母权重](../drafts/ranked-pair-prime-signs.md) · [一般终端求和定理](../../MathlibResearch/SquareFibreSpans.lean#L87)

以下规定核对于 **2026 年 11 月 24 日**。

本轮若进入最终证明，需在 AI 声明中定位逐端点的二次符号展开、带秩约束的远匹配，以及多组高位模板同步拼接。二次 Gauss 和、Weil 特征和估计、Hall 定理和局部引理各自保留其原始归属。两个模四余三素数的符号见证与模 21 的独立高位替换已有 Lean 证明。[符号与匹配推导](../drafts/quadratic-sign-matchings.md) · [逐组拼接](../drafts/simultaneous-high-fibre-gluing.md) · [模 21 的 Lean 证明](../../MathlibResearch/SquareSumMasks.lean#L208)

- **Annals of Mathematics** 要求每份稿件包含 **AI USE DECLARATION**。AI 对想法或证明有贡献时，应说明具体内容并指明它在稿件中的位置。由人类作者署名，并对正文正确性和引文的准确、诚信负责。初投稿为 PDF，需有自足、约 200 个英文单词以内的摘要及参考文献。期刊鼓励 LaTeX，作者可自行选择是否使用 `aomart`。[官方投稿指南](https://annals.math.princeton.edu/submission-guidelines)
- **Inventiones mathematicae** 要求在方法部分或其他合适位置记录 LLM 的使用。该刊对人类原稿的纯语言编辑设有豁免。本项目涉及 AI 参与数学推导、程序和草稿生成，应具体披露这些用途。该刊的摘要要求为 150–250 词。[官方作者指南](https://link.springer.com/journal/222/submission-guidelines)
- **Journal of the American Mathematical Society** 所属的 AMS 要求在方法或类似章节说明使用了哪种 AI 工具及其用途，适用于写作、图形制作和数据收集分析等。AI 工具不具备作者资格，人类作者对稿件负责。[AMS 官方政策](https://www.ams.org/publications/journals/policies/UseofArtificialIntelligence)

## 本项目已知的贡献记录

若使用本项目的 \(\alpha=0.758075831865\)，应把九个分量、原始有限数据、二进几何与有限块定理逐项归给 Naslund，并列明与原文定理 1.1 所列指数的比较。本项目中 Codex 构造两图的反链排程、计算九项预算、推导链流对偶及固定九分量矩判据的 \(0.758075831980\) 上限。区间排程的一般可行性、预算求和与放大步骤有 Lean 证明，各分量矩及对偶上界有独立运行的整数程序。任何署名作者仍需自行审查这些材料，并核对提交时的期刊政策。[有限块及来源](../drafts/repacked-interval-exponent.md) · [改进与最优性证书](../drafts/fixed-alphabet-optimality.md)

若采用本轮推导，AI 使用声明应具体定位固定倍增极值的双向比较、正下密度尺度的跨区间平方匹配，以及逐点实尺度和素数赋值尺度的筛选与其反例。Green–Tao 的低维覆盖、Dietmann–Elsholtz 的二维界、Stanley 的链多面体和 Naslund 的区间矩定理各自保留原始归属。平方步长窗口的起点计数已由 Lean 核验，其余论证的验证范围应分别说明。[小倍增定理](../drafts/small-doubling-square-differences.md) · [跨区间计数](../drafts/entropy-dimension-and-square-interfaces.md) · [逐点筛选与反例](../drafts/personal-square-root-scales.md) · [区间排程最优性](../drafts/fixed-alphabet-optimality.md)

Codex 已参与研究路线的提出和推导、Lean 证明编写、有限穷举程序以及研究笔记起草。现有例子包括平方尺度增益的等价判据，以及两个长 73 的满窗口最小间距为 125 的论证和枚举。成稿时逐项对照实际保留的结果，在声明中写明工具、贡献内容和最终章节或定理号。对后来修改或舍弃的想法依实际情况处理。人类作者的贡献、审读和责任声明由实际署名者确认。[推导与有限例子](../drafts/power-contacts-and-windows.md) · [穷举程序](../../research/record_window_check.py)

本轮由 Codex 推导并起草的内容还包括按中位点抽取相邻平方宽窗口、把 Chase 的平方和估计用于指定的两段区间，以及利用乘法大筛从指定极值集抽取可与多个反射像分别合并的子集。Chase 的 \(3/8\) 定理和乘法大筛各有原作者；若成稿采用这些推导，应在正文列出所引定理，并在 AI 声明中指出 Codex 在所用推论中的具体贡献。[窗口抽取](../drafts/quantile-square-windows.md) · [平方和估计的应用](../drafts/separated-window-square-sums.md) · [原位反射推导](../drafts/in-place-square-reflections.md)

Codex 进一步将短段上的二次指数和估计与 Chase 的加权模定理结合，推导出间距在 \(n^{4/3}\) 两侧时允许位置的极限分别为 \(3/8\) 和 \(1/2\)。如果最终文章使用这项中间命题，需说明该推导的来源，并区分所引用的模定理与本文证明的间距依赖。[间距临界幂次的研究稿](../drafts/square-window-spacing-threshold.md)

Codex 也参与了短周期平方根的中国剩余表示、模平方提升的 Lean 实现与有限核对、有理逼近计数，以及有不同平方模数的配对构造。成稿如采用其中任何一项，需定位到相应引理，并明确注明 Ruzsa 的模数字构造、Krachun 的有秩块和 Naslund 已发表为预印本的增长下界各自提供了什么。现有 Lean 定理从已经完全模分离的集合开始；截断周期内的抽取与一般极值集的研究另有纸笔推导。[短周期与文献对照](../drafts/short-period-root-orbits.md) · [有理逼近证明](../drafts/short-period-rational-arcs.md) · [配对构造](../drafts/ranked-type-homogenization.md) · [Lean 文件](../../MathlibResearch/ShortPeriodLift.lean)
