# Ruzsa 无平方差增长指数研究交接

## 发给新对话

> 请阅读 `E:/Proj/Active/Math/mathlib-research/work/research-handoff-2026-11-25.md`，接续 Ruzsa 的无平方差集合增长指数问题。先核对已有的下界、反例和 Lean 覆盖范围，再从一个能约束真实 $D(N)$ 上、下指数的全局判据做一轮。优先检查峰值尺度的平均拼接损失，允许重新选两轴输入。也可从上界侧改道，但须说明怎样适用于任意真实极值集。每轮记录最强反例、量词和剩余不等式。沿用截至 2026-11-23 的文献范围，完整证明或反例出现后再完成原题论文。

## 目标与现状

在 `E:/Proj/Active/Math/mathlib-research` 研究 $D(N)=\max\{|A|: A\subset[0,N)\cap\mathbb Z,\ (A-A)\cap\{1^2,2^2,\ldots\}=\varnothing\}$。目标是证明或反驳 $\lim_{N\to\infty}\log D(N)/\log N$ 存在。原对话的 Goal 已按用户指示暂停，累计 **22 小时 10 分 02 秒**。交接整理期间原题仍开放。记 $a,b$ 为该比值的下、上极限。

截至文献截止日，本地证书与 Naslund 显式上界预印本给出 $0.75807627\le a\le b\le 1-1814179/141970826000=0.999987221466\ldots$。两端相距约 $0.241910951466$，实际 $b-a$ 未知。九月 OpenAI 预印本的某个固定正幂次节省有 Lean 验证。十一月 Naslund 的较强显式上界来自其论文，配套 Lean 仅覆盖部分工作。[Ruzsa 原题，第 208 页](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4) · [九月预印本](https://github.com/openai/math/tree/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026) · [十一月上界](https://hexagonmath.org/pdf/2611.00293v1#page=9) · [形式化范围](https://github.com/enaslund/sarkozy-upper-bound-0.9999875)

## 最值得延续的成果

1. **全尺度下界提高到 $0.75807627$。** 有统一常数 $c>0$，使所有正整数 $X,M$ 满足 $D(XM)\ge cX^{0.75807627}D(M)$。沿用 Naslund 的区间矩判据、九分量及公开附件，替换 $19,23$ 分量的三个低位字，再串接两层。真实有向约束下，$3645^2=13286025$ 个区间的精确最长加权路径占原跨度约 $99.881\%$，因此全部区间可统一放大。Python 与 C++ 得出相同的最长路。九项精确预算超过目标 $817517/10^{13}$。相比已核对的 Naslund 公开下界 $0.7580758318008816$，提高 $4.381991184\times10^{-7}$。新数字和全部九项由整数与有理数验证，一般有限放大已有 Lean 定理，新的九项组合尚未端到端形式化。[证明、数值表与命令](../paper/drafts/nested-interval-amplification.md) · [公开下界与形式化](https://hexagonmath.org/2610.00151v1)
2. **Ruzsa 另一问的定量部分答案。** 存在一个固定无限无平方差集 $A$，对每个充分大的 $N$ 有
   $$
   cD(N)/(\log N)^\tau\le |A\cap[0,N)|\le D(N),\qquad
   \tau=\log4/\log(1+\sqrt5)=1.180468966\ldots .
   $$
   因此同一个 $A$ 实现有限极值的两个对数增长指数。还可另造一个固定无限集，使每个固定有限合法图案从其自己的阈值起，在每个充分大的起始区间 $[0,N)$ 中有至少 $cD(N)/[(\log N)^\tau g(N)]$ 个不相交的完整平移拷贝，$g(N)\to\infty$ 可任意慢。无限结论有纸面证明和已形式化的有限引理，可作为独立论文候选复审。Ruzsa 所问的常数比例和原来的收敛仍待证，文献优先性也待专项确认。[单一无限集](../paper/drafts/infinite-near-extremizer.md) · [完整图案反复出现](../paper/drafts/recurrent-patterns.md)
3. **每个精确极值集附近都有几乎完整的和差集。** 对每个充分大的 $N$ 及每个精确极值集 $A_0\subset[0,N)$，可作 $O(D(N)\exp[-c\log N/\log\log N])$ 个对称差改动，得到真实无平方差集，实现到 $N-G_0$ 的全部非平方差及从 $G_0$ 到 $2N-2-G_0$ 的全部和。固定 $G_0$ 留出确有冲突的端点。同一个 $N^{1/2+o(1)}$ 点子集见证全部目标。因而仅凭差值出现与否无法推断多少点承担了跨行冲突。它还给出避平方差的无限二阶渐近加法基。这是独立论文候选，全文为纸面论证，有限余类计数及编码有 Lean 和整数核验，外部优先性待复核。[定理、证明与验证范围](../paper/drafts/complete-nonsquare-differences.md)
4. **实际平方边的平均损失给出收敛的充分条件。** $P_K(n)$ 在合法低集、高集、平方根及受度数限制的极大边集上优化，满足 $D(n)\le P_K(n)\le D(3Kn)$。令 $h_K(n)=\log(D(n)D(K)/P_K(n))$。若沿某列峰值 $K$ 可把 $h_K(n)$ 的上对数平均压到 $o(\log K)$，则 $a=b$。反向已证明：若 $a<\beta<b$，沿任何下指数低谷序列，忽略常数边界后，有正对数比例的 $n$ 对其后直到低谷的所有整数宽度同时慢增长。平均损失估计仍未证明。这是直接面向原题的首选切入点。[平均不等式与反向定理](../paper/drafts/logarithmic-frequency-of-square-packing-deficits.md) · [Lean 有限边数界](../MathlibResearch/BoundedSquarePacking.lean#L217)
5. **整个二进区间模型已有收敛定理。** 对模 $4^m$ 上任意选余类并安排实区间，设最佳 $f$ 次矩为 $Z_m(f)$。所有 $m,n\ge1,f>0$ 满足 $Z_mZ_n\le Z_{m+n}\le2Z_mZ_n$。归一化对数与极限之差至多 $(\log 2)/m$。这是覆盖所有二进布局的纸面定理。固定词典的二进数值上下界是另一条范围更窄的有理证书。尚无把任意整数极值集压到这些布局的定理。两素数的简单包络上界可以有指数损失。[全模型证明](../paper/drafts/unrestricted-binary-interval-moments.md) · [固定词典证书](../paper/drafts/binary-first-return-intervals.md) · [两素数反例](../paper/drafts/two-prime-interval-envelope.md)

## 反例和仍缺的步骤

- 已在完整三阶矩阵中保留同列二点、三点行和六点十种拆分的一致性。六阶阶乘矩下界有 Lean 证明。实际整数支撑上存在满足完整矩约束的严格容量间隙，3744 个点的真实容量为 1836，矩目标可取 $7345/4$。还有加入全部短窗容量约束后的近极值支撑反例。这排除了逐支撑无损恢复。整个区间的 $T_3(N)$ 与 $D(N)$ 是否有指数分离未知，用小 $D(U)$ 控制全局上指数的目标也未证。[完整矩阵与失败的局部不等式](../paper/drafts/six-point-repartition-and-capacity.md#完整矩阵能否逐个支撑恢复真实容量) · [真实整数支撑](../paper/drafts/subdivided-cut-moment-gap.md)
- 真实平方边的**整窗并集**有有理范数判据。经共同平方放缩 $L^2$，$d=a^2-hb^2$ 的有理解等价于自然根窗内某个 $q$ 满足 $r^2-hq^2=L^2d$。此处 $h$ 是高差，$0<|d|\le N$ 是有号低差。各边的 $q$ 可以不同。统一分母在高轴增长时也有算术下界。因此并集描述本身尚不能估计某一个根上能同时保留多少点。[根窗范数](../paper/drafts/rational-norms-in-natural-root-windows.md) · [分母代价](../paper/drafts/quantitative-norm-denominators.md)
- 保留固定数量位置上的全部合法图案，以及平移、双向平方伸缩、所有平方步长窗口的本族容量，仍可构造容量指数振荡的受限族。它的每个成员都是真实无平方差集，族定义另施加高阶窗口限制。它排除了仅从这批局部性质推出收敛的推理，真实 $D$ 是否振荡仍是原问题。[窗口反模型](../paper/drafts/oscillation-under-square-window-capacities.md)
- Lean 已核验 $D(3)=2,D(18)=8,D(54)=15$，从而精确超乘性失败。另有全序列增长指数收敛与从 $2^j$ 到 $4^j$ 的归一化增益收敛等价的 Lean 定理。若从上界侧改道，可以直接对这个增益提出可证伪的算术估计。[有限反例](../MathlibResearch/ScaleCounterexample.lean#L214) · [跨平方尺度等价式](../MathlibResearch/PowerScaleGrowth.lean#L195)

## 接手和复现

- 先读[研究总稿](../paper/drafts/square-difference-exponent.md)顶部及[暂停记录](goal-checkpoint.md)。项目固定 Lean 和 mathlib `v4.36.0`。截至本次交接核验，`lake build` 成功，共 6178 项。整个本地项目文件在当前 Git 状态中显示为未跟踪。新对话应选择同一个本地目录。若换机器或隔离工作树，须显式带走项目文件与附件。
- 在项目根运行 `python -B research/nested_interval_bound.py work/naslund-5a83f417.tex`。交接时已复算通过，输出 `alpha 75807627/100000000 budget slack 817517/10000000000000`。附件内嵌数据由脚本验 SHA-256。小图逐边校验为 `python -B work/check_nested_span_small.py work/naslund-5a83f417.tex`，此前通过 32 组。可从[固定版本作者附件](https://raw.githubusercontent.com/enaslund/sarkozy-lower-bound-0.758/5a83f4174578c242ff3ea9373c2d4b9e406a9ffb/papers/square-difference-free-sets-of-exponent-0.7580758318.tex)恢复输入。[九分量验证器](../research/nested_interval_bound.py) · [压缩最长路实现](../research/nested_path_span.py) · [小图检查](check_nested_span_small.py)
- 用户要求每轮复盘。新研究优先尝试沿高位峰值 $K$ 构造真实 $P_K(n)\ge D(n)D(K)K^{-o(1)}$ 的矩形，覆盖接近全部对数权重的 $n$，或直接控制平均损失。处理同一根上的平方边，允许重新选择输入和极大匹配，明确量词顺序。若卡住，记录使所提不等式失败的真实整数支撑，检查它能否推广到每个候选极值输入。若改走全局上界，明确在哪一步用到原问题的平方差充分性。继续抬固定下界可以成独立任务，正面回答收敛仍需跨尺度估计。
- 另一条已证明的反证入口是最后一次达到阈值的尺度。若 $a<\alpha<\beta<b$，存在任意大的 $L$ 使 $D(L)\ge L^\beta$，但全部 $L<W\le L^{\beta/\alpha}$ 都低于 $W^\beta$。在这样的 $L$ 后，只要构造一个处于这段内的真无平方差集达到 $W^\beta$，就能否定这个假定的下穿。现有周期抽取界未达到该目标。[阈值区间与周期界](../paper/drafts/periods-at-a-downcrossing.md)
- 完成主定理后按用户要求写英文 LaTeX 证明稿、参考文献、PDF 及复现附件，届时核对拟投期刊官方政策。记录 Codex 对具体推导、数位替换、串接排程和证书的贡献，以及 Naslund 已有的九分量、附件与推广定理。论文候选的外部优先权和人类审读须另行确认。[成稿与 AI 披露约定](../paper/submission/manuscript-brief.md)
