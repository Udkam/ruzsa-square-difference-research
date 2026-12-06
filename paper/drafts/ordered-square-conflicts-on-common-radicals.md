# 大素数模数的有序平方冲突下界

记 \(D(N)\) 为真实无平方差容量。固定 \(3/4<\gamma<0.758076425\)，写 \(\sigma=2\gamma-1>1/2\)。使用已经建立的[一致放大](nested-interval-amplification.md)，即 \(D(XM)\gg_\gamma X^\gamma D(M)\)。对任意真合法子集 \(Z\subset[0,N)\) 写 \(S=|Z|\)。这里研究同一份 \(Z\) 的物理次序和模平方关系，适用于[变周期分位截取](ordered-variable-period-renewal-and-quantile-cuts.md)的跨行实际冲突。

## 沿物理区间的三角算子估计

设 \(q\le\sqrt N\) 是平方自由的正整数，\(K\) 为模 \(q\) 上任意复值核，其卷积算子在非归一化 \(\ell^2(\mathbb Z/q\mathbb Z)\) 上的范数至多 \(B\)。则
\[
 \left|\sum_{\substack{x,y\in Z\\x<y}} K(y-x\bmod q)\right|
 \ll_\gamma B\, S D(N) q^{-\sigma}.                                    \tag{1}
\]
把物理区间补到第一个不小于 \(N\) 的二次幂，将其反复对半切分。任意 \(x<y\) 仅在一个节点分属左右子区间。固定一层，设 \(u,v\) 为每对左右子区间各自的模 \(q\) 占位向量。相应的卷积双线性型至多 \(B\|u\|_2\|v\|_2\le B(\|u\|_2^2+\|v\|_2^2)/2\)。若子区间宽为 \(H\)，则每类占位至多
\[
 C_q(H)=\min\!\left(\left\lceil H/q\right\rceil,\
                           qD\left(\left\lceil H/q^2\right\rceil\right)\right).
\]
第二项把真模 \(q\) 类拆成 \(q\) 条真模 \(q^2\) 纤维。因此同层所有区间的占位平方和至多 \(S C_q(H)\)。在 \(H\ge q^2\) 的各层，一致放大给出
\[
 C_q(H)\ll_\gamma D(N)q^{-\sigma}(H/N)^\gamma .
\]
该层贡献可以按几何级数求和。在 \(H<q^2\) 的各层，\(\lceil H/q\rceil\) 之和为 \(O(q+\log(2q))=O(q)\)，而 \(D(N)q^{-\sigma}\gg_\gamma q\) 来自 \(q^2\le N\) 和 \(D(N)\gg_\gamma N^\gamma\)。两区间合计得到 (1)。这里对半切分使用物理长度，容量衰减免去逐层统一估计带来的对数损失。

## 多素数的实际模平方点对

取奇平方自由 \(1<P\le\sqrt N\)，令 \(\mathcal P\) 为其素因子集，\(r=|\mathcal P|\)。记 \(V_P(Z)\) 为 \(x<y\) 且 \(y-x\) 在每个 \(\ell\mid P\) 上都是非零平方的实际点对数。则
\[
 \left|2^r V_P(Z)-\binom S2\right|
 \ll_\gamma S D(N)\left[
    \prod_{\ell\mid P}(1+\ell^{1/2-\sigma}+\ell^{-\sigma})-1\right].       \tag{2}
\]
用于计数的核每个素因子贡献 \(1+\chi_\ell-\mathbf 1_{\ell\mid \cdot}\)，再除以二。展开后用互不相交的 \(A,B\subseteq\mathcal P\) 表示选择二次特征或零类指示的素数。若不都为空，对应核定义于 \(q=\prod_{\ell\in A\cup B}\ell\) 上。中国剩余定理和相应卷积特征值表明，其算子范数至多 \(\prod_{\ell\in A}\sqrt\ell\)。每个指示核的卷积是恒等，每个二次特征核的特征值是二次 Gauss 和。零频为零，非零频的绝对值为 \(\sqrt\ell\)。对每项应用 (1)，再乘开所示 Euler 乘积。空选择的常数核给出 \(\binom S2\)。[Gauss 和的经典计算](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/13.0_pp_282_325_Primitive_characters_and_Gauss_sums.pdf)

## 对分位截取判据的限制

考虑把 \(Z\) 分成实际余类行 \(Z_i\subseteq c_i+m_i\mathbb Z\)。假设有至少两行，且任意 \(i\ne j\) 的 \(\gcd(m_i,m_j)\) 的不同素因子之积都等于同一个 \(P\)。于是 \(P\mid m_i\) 对每行成立。\(V_P(Z)\) 中每对均来自不同的行，并由奇素数单位平方的 Hensel 提升成为该两行最大公因数上的模平方差。因此该判据的实际冲突计数 \(U\) 满足 \(U\ge V_P(Z)\)。

若 \(N^\eta\le P\le\sqrt N\) 且 \(P\) 的每个素因子均至少为 \(N^{\eta'}\)，其中 \(\eta,\eta'>0\) 固定，而 \(S\ge D(N)N^{-o(1)}\)，则 (2) 的相对误差趋零，因为 \(r=O_{\eta'}(1)\) 且 \(\sigma>1/2\)。特别地
\[
                     U\ge c_{\gamma,\eta'}S^2.
\]
每行的点数又至多 \(P D(\lceil N/P^2\rceil)\ll_\gamma D(N)P^{-\sigma}\)。因此 \(U/(S M_{\min})\gg P^\sigma N^{-o(1)}\)，超过[充分判据](ordered-variable-period-renewal-and-quantile-cuts.md#峰值判据和反向预算)容许的 \(N^{o(1)}\) 一个固定幂。这排除了用同一大素数幂或同一组大素数作为全部行的共同平方检验来满足该条件，即使允许事后改选各行及物理次序后的截取比例。

## 各行使用不同大素数时仍有固定比例冲突

同一结论可去掉共同模数的假设。固定 \(\eta>0\)，假设每行 \(Z_i\) 的模数 \(m_i\ge2\)，所有素因子至少为 \(N^\eta\)，且 \(M_i=|Z_i|>\operatorname{sf}(m_i)\)。则对 \(S\ge D(N)N^{-o(1)}\) 有
\[
                            U\gg_{\gamma,\eta} S^2.                    \tag{3}
\]
为证明 (3)，记 \(Q_i=m_i\operatorname{sf}(m_i)\) 为最小平方倍数。若 \(Q_i\ge N\)，每个模 \(Q_i\) 类在 \(I_N\) 中至多有一点，故 \(M_i\le\operatorname{sf}(m_i)\)，矛盾。所以每个 \(m_i\) 的不同素因子之积小于 \(\sqrt N\)，其素因子数至多 \(k=\lfloor 1/(2\eta)\rfloor\)。

始于全部行和 \(P=1\)。任一步保留一些行，点数为 \(T\gg_{\gamma,\eta} S\)，这些行的模数均含一个共同平方自由因子 \(P\)。若 \(P>1\)，由 (2)，在充分大的 \(N\) 上有 \(V_P\ge c_k T^2\)，例如可取 \(c_k=2^{-k-3}\)。确实，误差除以 \(T^2\) 由 \(D(N)/T\le N^{o(1)}\) 及每个素数至少 \(N^\eta\) 控制。若 \(P=1\)，直接令 \(V_1=\binom T2\)。

若 \(U\ge c_k T^2/2\) 即已完成。否则至少 \(c_k T^2/2\) 个这样的点对的行模数共享某个不整除 \(P\) 的额外素数。因为在没有额外素数时，互异两行的最大公因数的根基恰为 \(P\)，点对由 Hensel 提升计入 \(U\)。当 \(P>1\) 时，来自同一行的点对不符合单位条件；当 \(P=1\) 时，同一行的任何点对也自动共享额外素数。于是可选一个点 \(x\)，与至少 \(c_k T\) 个这样的点配对。这些附加素数都在 \(x\) 所在行的至多 \(k\) 个素因子中，故其中某个素数出现在至少 \(c_k T/k\) 个配对点的行模数中。把这些行所在的全子族留下，并把该素数乘入 \(P\)。

每一步只损失固定比例点数，却严格增加共同素因子数。至多 \(k\) 步后再无可加素因子，因而必须出现 \(U\ge c_k T^2/2\)。这证明 (3)。由于每个 \(m_i\) 都含某个 \(\ell\ge N^\eta\)，统一有 \(M_i\ll_\gamma D(N)\ell^{-\sigma}\)，故 \(U/(S M_{\min})\gg N^{\eta\sigma-o(1)}\)。变周期分位截取若要满足原充分判据，必须利用小素数或超出该判据的相容性。这里对各行的具体大素数组合和事后选择没有限制。

## 亚幂模数上的量化

后续的[逐点对 CRT 展开](small-part-cost-in-mixed-ordered-renewal.md#接近纪录时的小因子下界)给出更强的 \(\theta>1/2\) 阈值。本节保留逐素数抽取法及其可独立核算的费用。

上述抽取也容许 \(k\) 随 \(N\) 增长。记 \(p_*\) 为全部行模数的最小素因子，\(\Delta=\sigma-1/2>0\)，\(c_k=2^{-k-3}\)、\(a_k=c_k/k\)。在 \(2k p_*^{-\Delta}\le 1\) 下，(2) 的乘积减一至多 \(4k p_*^{-\Delta}\)。若
\[
 a_k^k S\ \ge\ \max\{\,2,\ C_\gamma D(N)k p_*^{-\Delta}\,\},
\]
其中 \(C_\gamma\) 足够大，则第 \(r\le k\) 次抽取的实际点数至少 \(a_k^k S\)，每次仍有 \(V_P\ge c_k T^2\)。同一论证给
\[
 U\ge \tfrac12 c_k a_k^{2k} S^2 \ \ge\ S^2\exp(-O(k^2)).
\]
令 \(j=\log N\)，取 \(p_*\ge\exp(j^\theta)\)、\(2/3<\theta<1\)，且 \(S\ge D(N)\exp(-o(j^\theta))\)。因为每行的根基至多 \(\sqrt N\)，有 \(k=O(j^{1-\theta})\)，所以全部抽取损失 \(\exp(-O(j^{2-2\theta}))\) 均可吸收。再用 \(M_{\min}\ll_\gamma D(N)p_*^{-\sigma}\)，得到
\[
 \frac{U}{S M_{\min}}\ \ge\ \exp\big((\sigma-o(1))j^\theta\big).
\]
特别地，在收缩宽度接触 \(\theta=1-\kappa\)、\(0<\kappa<1/3\) 的尺度上，若只使用这一档以上的素数，实际冲突费用的对数远超 \(j^{1-2\kappa}\)。因此将原先的多项式模数换为相关的亚幂模数，仍不能使这一类分组达到接触点所需的精度。

核验程序用真实区间极值和真实平方自由提升检验三角分解、逐节点的二次型估计和复合模数的逐项展开。[整数复算](../../work/check_ordered_square_conflicts.py)
