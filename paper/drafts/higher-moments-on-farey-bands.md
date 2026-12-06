# 高阶矩排除一段小幂次分母

沿用[纪录尺度的有理频率估计](record-farey-restriction-by-gcd-slicing.md)的假设。这里改用任意固定整数阶的矩，允许一组分母之间有小的公因子。结论对每个 \(3/4<\alpha<1\) 都能排除一段正幂次范围。\(6/7\) 以下仍有中间范围的缺口。

## 定理

设 \(0<\alpha<1\)，\(I_X=\{0,\ldots,X-1\}\)，\(D(X)\) 是其中无非零平方差集合的最大点数。取纪录
\[
 M=D(N),\qquad C_N=M/N^\alpha=\max_{1\le X\le N}D(X)/X^\alpha,\qquad m_X=C_N X^\alpha,\quad\delta=1-\alpha .
\]
对整数 \(1\le X\le N\)、实数 \(1\le Q\le\sqrt X\)，取非空分母集合 \(E\subset[1,Q]\cap\mathbb N\)。写 \(e(u)=\exp(2\pi i u)\)。令 \(U(X,Q,E)\) 是下式左边在合法 \(A\subset I_X\) 和系数 \(\sum_\theta |f_\theta|^2=1\) 上的上确界，频率取模 1，最简分母 \(q_\theta\in E\)。
\[
 \frac1{m_X}\sum_{n\in A}\bigg|\sum_{\theta}f_\theta e(n\theta)\bigg|^2.
\]
对每个固定的正整数 \(K\)，记
\[
 B_K(Z,H)=\min\left\{H^2,\ \min_{1\le k\le K}
           \left(\frac{Z+H^{2k}}{m_Z}\right)^{1/k}\right\}.
\]
则一致有
\[
 U(X,Q,E)\le N^{o_K(1)}
 \max_{\substack{q\in E\\v\mid q}}
 v^{2\delta} B_K(\lceil X/v^2\rceil,Q/v).                 \tag{1}
\]
\(N^{o_K(1)}\) 的含义是对每个固定 \(\epsilon>0\) 可以取 \(O_{K,\epsilon}(N^\epsilon)\)。按对偶性，(1) 也控制点权重任意、频率有任意共同偏移时的能量，见前稿。

## 只保留公因子小的元组

固定 \(R=N^\eta\)，其中 \(\eta>0\) 稍后选取。令 \(F(n)=\sum_\theta f_\theta e(n\theta)\)，\(F_t\) 为其中只取 \(t\mid q_\theta\) 的和。对 \(1\le k\le K\)，从 \(F(n)^k\) 保留所有两两分母最大公因子不超过 \(R\) 的有序元组，得到三角和 \(P_k(n)\)。

给定和频率，产生它的保留元组数至多
\[
 N^{o_K(1)} R^{(k+1)\binom{k}{2}}.                          \tag{2}
\]
先选两两最大公因子列表，其最小公倍数 \(L\le R^{\binom{k}{2}}\)（空表时取 1）。将所有频率乘 \(L\) 后，分母两两互素，因为对每个素数至少消除了原指数列表中第二大的指数。这些新分母的乘积是新和频率的分母 \(u\le Q^k\)。给定 \(u\) 的有序互素拆分便唯一确定所有新频率，这是中国剩余定理。拆分数为 \(k^{\omega(u)}=N^{o_K(1)}\)。每个新频率至多有 \(L\) 个原像。再乘上列表数 \(R^{\binom{k}{2}}\) 即得 (2)。这里用到 \((\omega(u)+1)!\le u\)。

每个和频率的分母至多 \(Q^k\)，以 (2) 和 Cauchy–Schwarz 合并系数，再用间距大筛，得到
\[
 \sum_{n\in I_X}|P_k(n)|^2
 \ll (X+Q^{2k})N^{o_K(1)} R^{(k+1)\binom{k}{2}}.           \tag{3}
\]
所有元组上系数乘积的模平方之和是 1。间距大筛的短证明见前稿 (2)。

## 大公因子造成的误差

置
\[
 W(n)=\sum_{R<t\le Q}\tau(t)^{2K}|F_t(n)|^2 ,
\]
其中 \(\tau\) 是约数个数。逐点有
\[
 |F(n)^k-P_k(n)|\le
 \sum_{\mathcal G\ne\varnothing}|F(n)|^{k-j(\mathcal G)}
 W(n)^{j(\mathcal G)/2}.                                    \tag{4}
\]
这里取 \(k\) 个有标号顶点上的非空简单图，\(j\) 是非孤立顶点数。

为证 (4)，对每条边对应的坏条件用 Möbius 反演
\[
 {\bf1}_{g>R}=\sum_{t\mid g} c_t,\qquad
 c_t=\sum_{a\mid t,\ a>R}\mu(t/a).
\]
于是 \(c_t=0\) 对 \(t\le R\) 成立，且 \(|c_t|\le\tau(t)\)。对所有坏条件容斥得到上述各图。给边标号 \(t_e>R\) 后，孤立顶点给出 \(F\)，其余顶点给出 \(F_{L_i}\)，其中 \(L_i\) 是该顶点所接边标号的最小公倍数。将每个 \(|c_{t_e}|\) 的平方根分给两个端点。对所有标号求和，乘积的和至多为各非孤立顶点函数的二范数之积。理由是每个边变量恰好出现在两个函数中，可固定其他变量，对该变量作 Cauchy–Schwarz，并将两函数换为沿此变量的二范数，逐边重复。若顶点度为 \(r\)，其二范数的平方至多
\[
 \sum_{L>R}\tau(L)^{2r}|F_L(n)|^2\le W(n).
\]
这里一个 \(\tau(L)^r\) 计数可能的标号，另一个控制边权。\(L>Q\) 时 \(F_L=0\)。这就证明了逐点误差界。

选足够大的常数 \(A_K\)。在 \(|F(n)|^2>A_K W(n)\) 的点上，(4) 给出 \(|P_k(n)|\ge |F(n)|^k/2\)，同时适用于所有 \(1\le k\le K\)。对这部分点用 (3)、Hölder 和 \(|A|\le m_X\)。另外，频率总数 \(\le 2Q^2\) 给出逐点的平凡上界。于是
\[
 \frac1{m_X}\sum_{n\in A}|F(n)|^2
 \le N^{o_K(1)} R^{O(K^3)} B_K(X,Q)
       +\frac{A_K}{m_X}\sum_{n\in A}W(n).                     \tag{5}
\]

## 平方步长分组及有限次递推

令 \(X_t=\lceil X/t^2\rceil\)，\(E_t=\{q/(q,t^2):q\in E,\ t\mid q\}\)。把 \(n\) 写成 \(r+t^2 z\)，\(0\le r<t^2\)。每组的 \(z\) 构成合法集，长度不超过 \(X_t\)。\(F_t\) 在该组的频率为 \(t^2\theta\)，分母属于 \(E_t\)，至多 \(Q/t\le\sqrt{X_t}\)。合并同频率系数，利用对 \(r\) 求和的正交性，得到
\[
 \sum_{n\in A}|F_t(n)|^2\le
 t^2 m_{X_t} U(X_t,Q/t,E_t)\sum_{\theta:t\mid q_\theta}|f_\theta|^2 .
\]
每个 \(\theta\) 的约数权和 \(\sum_{t\mid q_\theta}\tau(t)^{2K}\le\tau(q_\theta)^{2K+1}=N^{o_K(1)}\)。故 (5) 的第二项至多
\[
 N^{o_K(1)}\max_{t>R,\ E_t\ne\varnothing}
     t^2 \frac{m_{X_t}}{m_X} U(X_t,Q/t,E_t)                  \tag{6}
\]
（空最大值为零）。这里用到标准的 \(\tau(n)\ll_\nu n^\nu\) 对任意固定 \(\nu>0\) 成立，可将满足 \(p^\nu<2\) 的有限多个素数单独用 \(\sup_{a\ge0}(a+1)p^{-a\nu}<\infty\) 估计。

每一步 \(Q\) 至少缩小 \(R\) 倍。固定 \(\eta\) 时深度至多 \(1/(2\eta)\)。沿任一路径设各 \(t\) 之积为 \(v\)。每次分母至少约去相应的 \(t\)，所以 \(v\) 整除某个原始 \(q\in E\)。末端参数恰为 \(Z=\lceil X/v^2\rceil,\ H=Q/v\)，尺度权重相乘为 \(v^2 m_Z/m_X\le2v^{2\delta}\)。关键是 \(R^{O(K^3)}\) 仅在 (5) 第一项终止时出现一次。累积其余误差为 \(N^{o_{K,\eta}(1)}\)。先选 \(\eta\) 足够小再让 \(N\) 足够大，即证明 (1)。

## 可排除的频率

假设 \(\alpha>3/4\)，取正整数 \(k_0\) 使
\[
 \sigma=\frac{2\delta(k_0+1)}{k_0+\delta}<\frac12
 \quad\Longleftrightarrow\quad k_0>\frac{3\delta}{1-4\delta}.
\]
则对所有 \(Q\le X^{1/(2k_0)}\) 都有
\[
 U(X,Q,E)\le N^{o_\alpha(1)} Q^\sigma.                    \tag{7}
\]
为证此式，对 (1) 中每个 \(v\) 均有 \(H\le Z^{1/(2k_0)}\)。若 \(1<H\) 且 \(\theta=\log H/\log Z\in[1/(2(k+1)),1/(2k)]\)，则 \(k\ge k_0\) 可选。取矩阶 \(k,k+1\) 分别估计，以 \(m_Z\ge Z^\alpha\) 得
\[
 B_K(Z,H)\le2H^{\min\{\delta/(k\theta),\,2-\alpha/((k+1)\theta)\}}
 \le 2H^{2\delta(k+1)/(k+\delta)}\le2H^\sigma
\]
只要 \(k+1\le K\)。中间幂在两式相等处最大。若 \(H\le Z^{1/(2K)}\)，用 \(H^2\le N^{1/K}\)。这也覆盖 \(H=1\) 和 \(Z=1\)。由于 \(2\delta\le\sigma\)，给定任意误差指数，先取固定的足够大 \(K\)，再用 (1)，即得 (7)。

特别地，在 \(X=N\) 上，取合法极值集的任意两子集 \(A_1,A_2\)，各有 \(\gg M\) 点。记 \(P_i(\xi)=|A_i|^{-1}\sum_{n\in A_i}e(n\xi)\)。对任意固定 \(0<\epsilon<1/(2k_0)\)，
\[
 \sum_{N^\epsilon\le q\le N^{1/(2k_0)}} q^{-1/2}
 \sum_{a\bmod q,\ (a,q)=1}|P_1(a/q+\beta)P_2(a/q+\beta)|=o(1)
\]
一致于共同偏移 \(\beta\)。这是对偶形式的 (7)、Cauchy–Schwarz 和几何级数求和的直接推论。因完全二次和模长至多 \(\sqrt{2q}\)，[相容盒所需抵消](rough-denominator-cancellation-on-compatible-boxes.md)中这段分母的贡献可略去。前稿平滑核在各 Farey 单元也有可积的偏移衰减，因此相同结论适用于这些单元上绝对值的积分。

素数分母另有更大的适用范围。若 \(X=N\)、\(E\) 只含 \((Q/2,Q]\) 中的素数，则 (1) 只有 \(v=1,q\) 两类。后一类满足 \(H\le2\)。故在每个固定正整数 \(k\) 对应的开区间
\[
 \frac{2\delta}{k}<\frac{\log Q}{\log N}<\frac{2\alpha}{3k}
\]
的任意闭子区间内，\(Q^{-1/2}U(N,Q,E)\) 都有幂次衰减（仍取 \(Q\le\sqrt N\)）。这些区间包含 \(1/(2k)\)。对一般合数，即便 \(\log Q/\log N=1/(2k)\)，\(\log(Q/v)/\log\lceil N/v^2\rceil\) 也可能落入更小的两个有利区间之间。式 (1) 保留了对约数逐个判定的可能性。

## 小分母范围内按素因子数再估计

固定上述 \(\alpha,k_0\)，记 \(a=1/(2k_0)\)，选 \(\sigma<s<1/2\)，并写 \(T=1+\log(N/M)\)。在 \(1\le Q\le X^a\) 范围内，只要求 \(q\in E\) 的不计重素因子数 \(\omega(q)\le l\)，便有
\[
 U(X,Q,E)\le Q^s [C_{\alpha,k_0,s}\max(1,T/l)]^l.          \tag{8}
\]
当 \(l=0\) 方括号的幂取 1。

首先，(7) 中可以用 \(X^{o_{\alpha,k_0}(1)}\) 代替 \(N^{o_\alpha(1)}\)，常数与纪录 \(N\) 无关。具体地，在证明 (1) 时把初始 \(X\) 暂记为 \(X_0\)，取 \(R=X_0^\eta\)。所有约数和及拆分数估计仅涉及不超过 \(X_0^K\) 的整数，递推深度仍至多 \(1/(2\eta)\)。保留原纪录给出的所有 \(m_Z\) 不变，各步所用的点数上界依然有效。在推导 (7) 的末端用 \(H^2\le X_0^{1/K}\)。若 \(X_0=1\)，平凡界已足够。因而在外层 \(X^{a/2}\le Q\le X^a\) 有统一上界 \(U(X,Q,E)\ll_{\alpha,k_0,s}Q^s\)。

令 \(V_l\) 为 \(Q^{-s}U(X,Q,E)\) 对 \(X\le N,\ Q\le X^a,\ \omega(q)\le l\) 的上确界。\(V_l\ge V_0=1\)，且间距大筛给出 \(V_l\ll N/M\)。在内层 \(Q\le X^{a/2}\)，用[前稿按一对分母的最大公因子分组](record-farey-restriction-by-gcd-slicing.md)中的精确分组。此时对每一对分母的最大公因子 \(t\) 都有
\[
 Q'=(Q/t)^2\le X^a/t^2\le \lceil X/t^2\rceil^a .
\]
从而总能调用当前范围的 \(V_{2l}\)，无需使用跨越 \(\sqrt{X'}\) 时的估计。具体地，余下的互素分母差频率至多有 \(2^{2l}\) 种拆分，其系数二范数至多损失 \(2^l\)。前稿的正交性计算给每个 \(t\mid q_\theta\) 的归一化尺度因子至多
\[
 Q^{-s}t^2(m_{\lceil X/t^2\rceil}/m_X)(Q/t)^s\sqrt{V_{2l}}
 \le 2t^{-h}\sqrt{V_{2l}},\qquad h=s-2\delta>0 .
\]
再计入 \(\tau(t)\) 的重复次数，结合外层界，便有
\[
 V_l\le C_{\alpha,k_0,s}2^l\exp(O_h(l^{1-h}))\sqrt{V_{2l}}
 \quad(l\ge1).
\]
这里用到 \(\sum_{t\mid q}\tau(t)t^{-h}\le\prod_{p\mid q}(1-p^{-h})^{-2}\)。取对数，迭代 \(\lceil\log_2\max(1,T/l)\rceil\) 次，末项用 \(V_j\ll N/M\)。与前稿相同，误差级数 \(\sum_i2^{-ih}\) 收敛，得到 (8)。

在 \(X=N\) 对上述 \(A_1,A_2\) 使用 (8)，以下两类分母各自给出趋于零的总加权绝对能量，一致于共同偏移。

1. \(1<q\le N^a\)，全部素因子都大于 \(Y\)，其中 \(Y\to\infty,\ Y\ge T^L\)，固定 \(L>1/(1/2-s)\)。在每个非空带 \(Q/2<q\le Q\le N^a\) 取 \(l=\lfloor\log Q/\log Y\rfloor\ge1\)。方括号的幂至多 \(Q^{1/L+o(1)}\)，且 \(Q>Y\)。乘上 \(Q^{s-1/2}\) 后求几何级数。给定任意 \(L>1/(2\alpha-3/2)\)，选足够大的 \(k_0\) 可使 \(\sigma\) 足够接近 \(2\delta\)，再选 \(s\) 即可。降低粗糙度门槛时，上限 \(N^a\) 也随之改变。
2. \(\exp((\log N)^\gamma)\le q\le N^a\)，固定 \(1/(3/2-s)<\gamma<1\)，不限制素因子。由 \((\omega(q)+1)!\le q\)，在每个带可统一取 \(l=(1+o(1))\log Q/\log\log Q\) 作为整数上界。因 \(T\le1+\log N\)，方括号的幂至多 \(Q^{1/\gamma-1+o(1)}\)。事实上其对数除以 \(\log Q\) 至多 \(\log\log N/\log\log Q-1+o(1)\)，其中 \(\log\log Q\ge\gamma\log\log N\) 且 \(Q\le\sqrt N\)。再次求几何级数即可。

两类结论都可用于相容盒的完全二次和抵消，也可用于前述平滑平方核积分。

当 \(k_0=1\) 可用时，恰有 \(\alpha>6/7\)，恢复前稿的全幂次范围。对一般 \(\alpha>3/4\)，目前仍不能排除较小的含小素因子的分母，以及 \(N^{1/(2k_0)}\) 与大筛起效的 \(N^{2\delta+o(1)}\) 之间的所有分母，也不能推出原增长指数收敛。
