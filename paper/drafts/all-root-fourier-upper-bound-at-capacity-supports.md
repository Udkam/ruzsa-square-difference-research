# 凹支撑尺度上，真实点与平方步长的平均占位有固定幂损失

记 \(I_N=\{0,\ldots,N-1\}\)，\(D(n)\) 为其中无正平方差集的最大基数，\(M=D(L)\)。令 \(E\subset I_N\) 为任意非空无平方差集，\(S=|E|\)。对独立均匀的 \(x\in E\) 及整数 \(Q\le q<2Q\)，记 \(T(x,q)\) 为包含 \(x\) 且完全在 \(I_N\) 中的 \(L\) 点、步长 \(q^2\) 窗口的最大占位数除以 \(M\)。若不存在这种窗，取零。这里的根带保留全部合数和素数。

**有限不等式。** 对 \(Q\ge2,\ 1\le R\le Q\) 有
\[
 \mathbb E_{x,q}T(x,q)\ \ll\
 \frac{1}{Q^2M}\sum_{m\le R} mD(\lceil N/m^2\rceil)
 +\frac{N+Q^4}{Q^2 R M}.                                             \tag{1}
\]

**证明。** 令 \(n_{q,c}=|E\cap(c+q^2\mathbb Z)|\)，并令 \(F(\alpha)=\sum_{x\in E}\exp(2\pi i x\alpha)\)。给每个点所在的整条同余纤维计数，包含它的任何窗口都不超过该数。离散 Parseval 恒等式给出
\[
 \mathbb E_{x,q} T(x,q)\le
 \frac{1}{QMS}\sum_{Q\le q<2Q}\sum_{c\bmod q^2} n_{q,c}^2
 =\frac{1}{QMS}\sum_{Q\le q<2Q}\frac1{q^2}
                  \sum_{h\bmod q^2}|F(h/q^2)|^2.                    \tag{2}
\]
把每个频率写为模一的既约分数，分母为 \(d\)，其中零频的分母为一。置
\[
 m(d)=\prod_{p^v\parallel d}p^{\lceil v/2\rceil}.
\]
因 \(d\mid q^2\) 等价于 \(m(d)\mid q\)，任一实际频率满足 \(m(d)<2Q\)，且在 (2) 的 \(q\) 中出现至多 \(2Q/m(d)\) 次。

若 \(m(d)=m\le R\)，该组频率全部见于分母 \(m^2\) 的完整表。再用 Parseval，由于此表对应的每条物理纤维约去平方倍率 \(m^2\) 后仍无平方差，有
\[
 \sum_{h\bmod m^2}|F(h/m^2)|^2
 \le m^2 S D(\lceil N/m^2\rceil).
\]
这一步保留了非本原频率的大重数。在 (2) 中给该表乘 \(2Q/m\)，用 \(q^{-2}\le Q^{-2}\)，即得 (1) 第一项。

若 \(m(d)>R\)，每个既约频率的重数至多 \(2Q/R\)。去重后的所有分数分母不超过 \(4Q^2\)，在单位圆上的相互距离至少为 \(\Delta=(16Q^4)^{-1}\)。在每一频率处取长 \(\Delta\) 的圆区间，这些区间内部不交。对 \(G=|F|^2\)，每个中心的 \(G\) 值至多为所在区间的平均值加上该区间的 \(\int |G'|\)。圆周上 \(\int|F|^2=S\)，\(\int|F'|^2\le(2\pi N)^2S\)，故
\[
 \sum_{\alpha\ {\rm distinct}} |F(\alpha)|^2
 \le \Delta^{-1}S+2\|F\|_2\|F'\|_2
 \ll(Q^4+N)S .
\]
把重数及 (2) 的归一化乘回，得 (1) 的第二项。

**单个中间尺度即可计量重复频率。** 设 \(N\asymp Q^2L\)，任选 \(1\le V\le N/R^2\)。当 \(m\le R\) 时，长度 \(\lceil N/m^2\rceil\) 的整数段可分为至多 \(O(N/(m^2V))\) 个长度至多 \(V\) 的段。因此 (1) 给出
\[
 \mathbb E_{x,q} T(x,q)\ll
 \frac{L D(V)}{VM}\log(2R)+\frac{L+Q^2}{R M}.                      \tag{4}
\]
它的首项比较 \(V,L\) 两个尺度的真实极值密度。

**所有规模的共同上支撑。** 设 \(b=\limsup\log D(n)/\log n<1\)，并有全尺度 \(D(n)\gg n^\gamma\)，其中 \(1/2<\gamma<1\)。固定 \(b<t<1\)。对 \(\lambda\downarrow0\)，在全部整数上最大化 \(D(n)-\lambda n^t\) 并取最大点 \(L\)。这些 \(L\) 趋于无穷。由 \(D(0)=0\) 有 \(\lambda L^t\le M\)，所以对 \(v\ge L\) 有
\[
 D(v)\le M-\lambda L^t+\lambda v^t\le M(v/L)^t.
\]
这使用原问题已有的凹支撑；本节只需要一个指数 \(\gamma>1/2\)。[凹支撑的存在](overlapping-nearly-saturated-intervals-at-supporting-scales.md) · [全尺度下界](nested-interval-amplification.md)

固定 \(1-\gamma<\theta<1/2\) 与 \(1-\gamma<s<\theta\)。令 \(Q\asymp L^\theta,\ N\asymp Q^2L,\ R\asymp L^s\)。对 \(m\le R\) 有 \(\lceil N/m^2\rceil\ge L\)，故 (1) 的第一项
\[
 \ll Q^{2t-2}\sum_{m\le R}m^{1-2t}
 \ll_t (R/Q)^{2(1-t)}.
\]
第二项因 \(Q^2\ll L\) 而至多 \(O(L^{1-\gamma}/R)\)。由此，沿每一列上述全局支撑尺度，对每一份非空无平方差集（包括每一份全局精确极值集）都有
\[
 \boxed{\quad \mathbb E_{x,q}T(x,q)\ll L^{-c},\qquad
 c=\min\{2(1-t)(\theta-s),\ s-1+\gamma\}>0.\quad}                    \tag{3}
\]
式 (3) 也上界固定正占位阈值的点与根的比例，隐常数依赖阈值。它允许先看到 \(E,x,q\) 再选择窗口。

**任意上指数峰值及有限支撑。** 对任意使 \(M=L^{b+o(1)}\) 的峰值序列，任选 \(1-b<s<\theta<1/2\)，并取 \(0<\eta<2(\theta-s)\)。在 (4) 中代 \(V=\lfloor L^{1+\eta}\rfloor\)，则 \(V\le N/R^2\) 对大 \(L\) 成立，且 \(D(V)\le V^{b+o(1)}\)。由此
\[
  \mathbb E T \ll L^{-\eta(1-b)+o(1)}
                     +L^{-(s-1+b)+o(1)}.                            \tag{5}
\]
所以固定幂损失发生在每一列趋于上指数的峰值上。若只掌握到 \(K\ge L^{1+\eta_0}\) 的有限支撑 \(D(v)\le M(v/L)^t\)（\(L\le v\le K,\ t<1\)），也可取 \(0<\eta<\min\{\eta_0,2(\theta-s)\}\)，在 (4) 中用 \(L D(V)/(VM)\ll L^{-\eta(1-t)}\)。这覆盖假设振荡时得到的有限支撑，只要 \(s>1-\gamma\)，且不要求 \(K\ge N\)。

**对中点充分条件的后果。** 在全局支撑 \(L\) 上取 \(\ell=\log L,\ u=(1-2\theta)\ell\)，并取 \(U=\lfloor e^u\rfloor,\ N=\lfloor e^{2\ell-u}\rfloor,\ Q=\lfloor\sqrt{N/L}/4\rfloor\)。于是 \(U,L,N\) 都趋于无穷，\(\ell-u=2\theta\ell\)，根带和 (3) 完全一致。对任意固定 \(A,\delta>0\)，这些三元组最终均满足 \(\ell-u\ge (4A+4)\ell/(\log\ell)^{1+\delta}\)，但即使在所有精确极值集里选取最有利的一份，其平均占位仍严格小于 \(\exp(-A\ell/(\log\ell)^{1+\delta})\)。故要求**一切**长跳步达到这个下限的充分条件，已被真实平方差图排除。只在具有特定中点超差的尺度提出下限、改变根分布，或先看点后集中抽取少数根，属于不同条件。本文没有判定原增长指数是否收敛。[所检验的中点条件，式 (6)](concentration-across-square-step-windows.md)

有限核验以每个分母的整表能量减去其真因数的既约能量，在整数上还原每个既约分母类。脚本对 160 组实际整数无平方差集与根带，用有理数核对分组前后的总能量完全相等，并逐一核对每个截断参数的粗细两部。渐近损失由式 (1)–(5) 证明。[整数与有理数核验](../../work/check_all_root_occupancy_energy.py)
