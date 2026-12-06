# 漏根倒数和可任意小，平方差集的上增长指数仍可达到 1

令 \(I_N=\{0,\ldots,N-1\}\)，\(D(N)\) 为其中无正平方差集的最大基数。若 \(E\subseteq\mathbb N_{>0}\)，则 \(D_E(N)\) 只禁止根 \(r\notin E\) 的差 \(r^2\)。记 \(a=\liminf_{N\to\infty}\log D(N)/\log N\)，\(b=\limsup_{N\to\infty}\log D(N)/\log N\)。Ruzsa 问的是 \(E=\varnothing\) 时 \(a=b\) 是否成立。[Ruzsa，1984，第 208 页](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4)

**定理。** 给定 \(\varepsilon>0\)，存在同一个漏根集 \(E\)，使
\[
 \sum_{r\in E}\frac1r<\varepsilon,\qquad
 \liminf_{N\to\infty}\frac{\log D_E(N)}{\log N}=a,\qquad
 \limsup_{N\to\infty}\frac{\log D_E(N)}{\log N}=1.                    \tag{1}
\]
而且可以预先指定任意有限素数集 \(P_0\)。其元素生成的每个正整数 \(d\) 都满足 \(1_E(dr)=1_E(r)\) 对所有 \(r\) 成立。对每个其余的固定正整数 \(d\)，也有
\[
 \#\{r\le R:1_E(dr)\ne1_E(r)\}\ll_{d,E}(1+\log(2R))^{C_{d,E}}.      \tag{2}
\]
式 (1) 的两个等号独立于任何外部指数估计。两个指数严格分离只需 \(a<1\)，等价地，只需存在 \(\kappa>0\) 与无穷多个整数 \(N\) 使 \(D(N)\le N^{1-\kappa}\)。现有固定幂上界对每个 \(N\) 给出 \(D(N)\le C N^{1-c}\)，因而还可断言新上指数 \(1\) 严格大于原上指数 \(b\)。[《A power saving for square-difference-free sets》原文](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/paper.pdf) · [作者公布的 Lean 定理范围](https://github.com/openai/math/blob/main/lean/docs/182.md)

## 有限区间的稳定界

写 \(E(R)=\#(E\cap[1,R])\)，\(R_N=\lfloor\sqrt{N-1}\rfloor\)。对任意 \(E\) 和 \(N\) 有
\[
 D(N)\le D_E(N)\le (2E(R_N)+1)D(N).                                  \tag{3}
\]
给定一个 \(D_E\) 的候选集，以根落入 \(E\) 的平方差连边。每个点在每个可能的根处至多有两个邻点，故贪心着色至多用 \(2E(R_N)+1\) 色。每个色类避开全部平方差，由此得 (3)。特别地，若 \(\log(1+E(R))/\log R\to0\)，则两个容量之比为 \(N^{o(1)}\)，上下增长指数分别保持。更定量地，
\[
 \limsup_{N\to\infty}\frac{\log D_E(N)}{\log N}
 \le b+\frac12\limsup_{R\to\infty}\frac{\log(1+E(R))}{\log R}.
\]
这是对全尺度漏根数的要求。有限倒数和只保证 \(E(R)=o(R)\)：对任意 \(T<R\)，有 \(E(R)/R\le E(T)/R+\sum_{r\in E,\ r>T}1/r\)。

还有一个更强的计数门槛，能解释上指数为何可以恰好达到 \(1\)。任取 \(A\subset I_N\)，令 \(S=|A|\)，令 \(\mathcal R(A)\) 为在 \(A\) 中出现的所有不同正平方差的根。则
\[
 \sum_{\substack{p\ {\rm prime},\,p\le\sqrt N\\
                 p^2D(\lceil N/p^2\rceil)<S}}\log p
 \ \le\ \sum_{r\in\mathcal R(A)}\log r .                              \tag{4}
\]
若没有实际根被 \(p\) 整除，则按模 \(p^2\) 分成至多 \(p^2\) 个纤维。每个纤维减去余数后除以 \(p^2\)，都是真无平方差集，且所在区间长至多 \(\lceil N/p^2\rceil\)。于是 \(S\le p^2D(\lceil N/p^2\rceil)\)。因此左侧的每个素数都整除右侧至少一个根，对互异素数的乘积取对数就有 (4)。

具体地，设 \(m=E(R_N)\)、\(N\ge3\)。存在一个素数 \(p\ll(m+1)\log(2N)\)，不整除任何一个漏根 \(r\le R_N\)。否则将所有 \(p\le X\) 的素数相乘所得整数整除这些漏根的乘积，故 \(\sum_{p\le X}\log p\le m\log R_N\)。由切比雪夫估计 \(\sum_{p\le X}\log p\gg X\)，取 \(X=C(m+1)\log(2N)\) 即矛盾。设 \(0\le\gamma<1\)，若沿某列 \(N\to\infty\) 有 \(m\le N^{\gamma/2+o(1)}\)，则可取 \(p^2\le N^{\gamma+o(1)}\)。上述纤维估计和 \(D(v)\le v^{b+o(1)}\) 给出沿该列的上界
\[
       D_E(N)\ \le\ N^{\,b+(1-b)\gamma+o(1)}.                        \tag{5}
\]
特别地，在 \(b<1\) 下，任意 \(D_E(N)=N^{1-o(1)}\) 的峰值序列都必须满足 \(E(R_N)=R_N^{1-o(1)}\)。更强地，任意具有 \(N^{1-o(1)}\) 个点的实际集合，都必须产生 \(R_N^{1-o(1)}\) 个**不同的**正平方差根。对后一结论，逐个 \(N\) 取 \(E=\mathcal R(A)\) 即可，(5) 的纤维估计对 \(E\) 一致。故本稿构造在峰值处支付的漏根数由算术条件强制，尽管全体漏根的倒数和可以任意小。

## 构造与证明

置 \(V_0=2\)。第 \(j\) 阶段取 \(P_j=P_0\cup\{p:p\text{ 是素数且 }p\le j\}\)。记 \(\mathcal S_j\) 为仅含 \(P_j\) 中素因子的正整数全体，含 \(1\)，并记
\[
 B_j=\sum_{u\in\mathcal S_j}u^{-1}=\prod_{p\in P_j}(1-p^{-1})^{-1}.
\]
先选素数 \(q_j>\max(P_j\cup\{V_{j-1},2\})\)，充分大使
\[
        \frac{B_j(1+j\log q_j)}{q_j}< 2^{-j}\varepsilon .
\]
这一步可行，因为 \(P_j\) 已固定。置 \(H_j=q_j^j\)，定义
\[
 E_j=\{q_j h u:1\le h\le H_j/q_j,\quad u\in\mathcal S_j\},
 \qquad E=\bigcup_{j\ge1}E_j .
\]
不同表示的重复计数仅增大倒数和，故
\[
 \sum_{r\in E_j}\frac1r
   \le \frac{B_j}{q_j}\sum_{h\le H_j/q_j}\frac1h
   \le \frac{B_j(1+j\log q_j)}{q_j}<2^{-j}\varepsilon .
\]
求和即得严格小于 \(\varepsilon\)。

在 \(I_{H_j^2}\) 中取全部 \(q_j\) 的倍数。两点之差若为正平方 \(r^2\)，素性给出 \(q_j\mid r\)，而 \(r<H_j\)。这些根已全部列入 \(E_j\)。所得集合有 \(H_j^2/q_j\) 个点，故
\[
 \frac{\log D_E(H_j^2)}{\log H_j^2}\ge 1-\frac1{2j}.
\]
此式与 \(D_E(N)\le N\) 给出 (1) 的上极限。

现在选本阶段的低谷 \(V_j>H_j^2\)。对已定义的 \(F_j=\bigcup_{i\le j}E_i\)，存在有限常数 \(A_j,C_j\) 使 \(F_j(R)\le C_j(1+\log(2R))^{A_j}\)。事实上，每一阶段的 \(h\) 仅有有限种取值，而对 \(u\le R\) 的每个素因子，其指数至多为 \(\log_2 R\)。因此可沿趋近 \(a\) 的任意充分靠后的子序列，选取 \(V_j\) 满足
\[
  D(V_j)\le V_j^{a+1/j},\qquad
  1+2F_j(R_{V_j})\le V_j^{1/j}.
\]
未来的漏根全都大于 \(V_j\)。由 (3)，\(D_E(V_j)\le V_j^{a+2/j}\)。同时对所有 \(N\) 都有 \(D_E(N)\ge D(N)\)，这给出 (1) 的下极限。该构造的漏根数本身在低谷 \(R_{V_j}\) 为亚幂，在高峰 \(H_j\) 至少为 \(H_j^{1-1/j}\)。

最后，从 \(n\) 中除去所有属于 \(P_j\) 的素因子及其重数，记所得整数为 \(n^\circ\)。则 \(r\in E_j\) 当且仅当 \(r^\circ=q_j t\)，其中 \(1\le t\le H_j/q_j\)，且 \(t\) 与 \(P_j\) 中的每个素数互素。这给出 \(P_j\) 所支持的乘数在 \(E_j\) 上的双向不变性。对固定 \(d\)，从某一阶段起 \(P_j\) 已含 \(d\) 的所有素因子，故并集的失配只能来自有限个早期阶段。这些阶段在 \([1,dR]\) 中合计只有多对数个根，且映射 \(r\mapsto dr\) 为单射，得到 (2)。对 \(P_0\) 支持的 \(d\)，双向不变性从第一阶段起成立。证毕。

## 与原平方问题的关系

先前的固定 \(\eta>0\) 构造给出全尺度 \(E(R)\le R^{1-\eta}\) 和至少 \(1-\eta/2\) 的上指数。它已蕴含倒数和收敛。这里让同一个 \(E\) 在第 \(j\) 个高峰包含直至 \(q_j^j\) 的全部 \(q_j\) 倍数，从而在可预设的倒数和预算内得到端点 \(1\)，并保留固定伸缩的控制。代价在高峰可直接计量：该 \(E\) 对任何固定 \(\eta>0\) 都不满足 \(E(R)\ll R^{1-\eta}\)。[原有稀疏删根构造](sparse-root-spectral-stability.md)

还可以在多起点区间上直接观测到这个障碍。令 \(\delta_R^E\) 为整数上只禁止 \(r\le R,\ r\notin E\) 的平方差时的最大上密度，取 \(K_j=\lfloor\sqrt{H_j}\rfloor\)。完整数列 \(q_j\mathbb Z\) 对截断 \(H_j\) 合法，所以 \(\delta_{H_j}^E\ge1/q_j\)。由单调性及 \(\delta_{K_j}^E\le1\) 得
\[
 0\le\frac{\log(\delta_{K_j}^E/\delta_{H_j}^E)}{\log(H_j/K_j)}
       \le\frac{\log q_j}{\log(H_j/K_j)}\le\frac{2}{j}.
\]
若嵌套族的密度 \(p_R\) 满足 \(c\,\delta_R^E/(1+\log R)^C\le p_R\le\delta_R^E\)，把 \(\delta^E\) 换成 \(p\) 后，上式右端只需增加 \(O(\log\log H_j/\log H_j)\)。这是一个跨越平方尺度 \(K_j\) 至约 \(K_j^2\) 的实质损失估计。

另一种平方齐次构造通过加入非平方禁差保留所有平方伸缩。这里始终只在正平方中选禁差，但在第 \(j\) 个高峰，步长模数 \(q_j\) 随尺度变化。真实平方图在这个模数的倍数中仍禁止根 \(q_j,2q_j,\ldots\) 对应的平方差。利用各阶段的记账恒等式来研究 Ruzsa 原题时，需要使用能识别这一差别的全根约束。[平方齐次构造](homogeneous-counterexample.md) · [有限尺度上集中漏根与随机漏根的比较](root-deletion-multiscale.md)
