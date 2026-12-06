# 按旧点可用次数计权的外窗匹配及统一低度归约

令 \(I_L=[0,L)\cap\mathbb Z\)，\(J=[L,L+H)\cap\mathbb Z\)，\(W=L+H\)，并固定无平方差的旧集 \(A\subset I_L\)，\(M=|A|\)。所有二部边都是真实边 \(y-a=r^2\)，\(y\in J,a\in A,r\ge1\)。给每个有边的旧点定义
\[
 d_J(a)=|\{y\in J:y-a\text{ 为正平方}\}|,\qquad
 w(y)=\sum_{\substack{a\in A\\y-a\in\square_{>0}}}\frac1{d_J(a)} .
\]
旧点总共只能提供一单位权重。若 \(H\ge4\sqrt W\)，每个旧点都有外邻点，故 \(\sum_{y\in J}w(y)=M\)。靠近边界而能挡住更多外点的旧点，在每条边上提供的权重较少。用 \(w(y)\) 作筛查，不先选固定的旧点深度分界。

## 可以同时保留高权重匹配和低权重匹配

对任意删边子图 \(G\)，令 \(w_G(y)\) 为只保留其实际边、使用原来的分母 \(d_J(a)\) 所得的权重。对任意 \(S\subset J\) 有
\[
                     |N_G(S)|\ge\sum_{y\in S}w_G(y),                    \tag{1}
\]
因为同一旧点在左边的总权重不超过一。设 \(q\ge1\)，对任意预给 \(Y\subset J\) 划分 \(Y_+=\{y\in Y:w_G(y)\ge q\}\) 与 \(Y_-=Y\setminus Y_+\)。记 \(\nu_G\) 为可用旧点上的最大匹配秩，令 \(r=\nu_G(Y_-)\)。则
\[
 \boxed{\quad
  |Y_+|+r-\lfloor r/q\rfloor\ \le\ \nu_G(Y)\ \le\ |Y_+|+r .
 \quad}                                                                \tag{2}
\]

固定 \(Y_-\) 的任一份最大匹配，禁止其 \(r\) 个旧端点被再次使用。于是任意 \(S\subseteq Y_+\) 的余邻点数至少为 \(\max(0,q|S|-r)\)。对每个实数 \(s\ge0\)，有 \(s-\max(0,qs-r)\le r/q\)。Hall 亏损公式给出至少 \(|Y_+|-\lfloor r/q\rfloor\) 个同时可匹配的高点，并可与整份低点匹配合用。上界由限制到两部分立即得出。[Hall 原文](https://doi.org/10.1112/jlms/s1-10.37.26) · [有限权重计数与删点界的 Lean 证明](../../MathlibResearch/WeightedExteriorHall.lean)

还可把误差中的 \(\lfloor r/q\rfloor\) 改为以下实际量。将 \(Y_+\) 的权重从小到大排为 \(c_1,\ldots,c_s\)。取最大的 \(k\in[0,s]\) 使 \(\sum_{i\le k}c_i\le r\)。若某 \(S\subseteq Y_+\) 在禁止旧端点后出现整数亏损 \(e\)，则 \(|S|\ge e\)，并且
\[
 r\ge \sum_{y\in S}w_G(y)-|S|+e\ge\sum_{i\le e}c_i ,
\]
后一式用到每个权重至少为一。所以只须扣掉至多 \(k\) 个高点。该式允许高部分的权重并不均匀。

当 \(Y\) 本身无平方差时，给定候选 \(Y\) 的真实最优净增 \(\Phi_A(Y)\) 等于 \(|Y|-\nu(Y)\)，因为每个候选子集都能按其真实邻域收费。若 \(Z_q=\{y\in J:w(y)<q\}\)，取遍合法的 \(Y\)，得到一个对任意旧集合成立的归约
\[
 0\le\Phi_A(J)-\Phi_A(Z_q)\le\frac{\alpha_\square(Z_q)}q
                              \le\frac{D(H)}q .                         \tag{3}
\]
这里允许事后选择全部外点，也允许删去任意多旧点。对于指定 \(Y\)，要控制的误差是低权重部分可匹配的点数除以 \(q\)，无需对删除整个旧集的点数另设门槛。

## 同一个低权重点集控制所有大素数的自适应匹配

对素数 \(p\)，从完整跨窗图中删去端点同余模 \(p^2\) 的边，记所得匹配秩为 \(\nu_p\)。这种边等价于 \(p\mid r\)。若 \(H\ge4\sqrt W\)，对固定旧点 \(a\)，根区间
\[
       [\sqrt{L-a},\sqrt{L+H-a})
\]
的实长度至少 \(H/(2\sqrt W)\)，故 \(d_J(a)\ge H/(4\sqrt W)\)。每个外点至多有 \(\sqrt W/p\) 条同纤维边，因为一个根唯一确定旧坐标。于是对每个 \(y\) 以及每个 \(p\)，有一致点态界
\[
                      0\le w(y)-w_p(y)\le\frac{4W}{pH}.                \tag{4}
\]

固定 \(P\ge2\)，选择 \(q\ge 2\) 且 \(4W/(PH)\le q/2\)。预先按**完整图**的权重切分 \(Y=Y_+\sqcup Y_-\)，切点为 \(q\)。对全部 \(p\ge P\)，删边图的 \(Y_+\) 权重仍至少 \(q/2\)。应用 (2) 两次可得
\[
 \boxed{\quad
 \left|[\nu(Y)-\nu_p(Y)]-[\nu(Y_-)-\nu_p(Y_-)]\right|
             \le\frac{2|Y_-|}{q}. \quad}                                \tag{5}
\]
式 (5) 对**每个** \(Y\) 同时成立，与 \(Y\) 是否在看到 \(p\) 后才选择无关。它把逐素数自适应的误差问题限制到同一张低权重点表。此前固定候选上的平均秩预算可继续施加于该表；仍不能把固定候选与见到素数后选候选这两个量词互换。[固定候选的跨素数秩预算](private-guards-in-large-prime-square-fibres.md#同一候选集只需大部分素数的跨纤维边)

## 和下穿时的容量增量比较

在最后达标尺度写 \(M=D(L)=L^{\beta+o(1)}\)、\(g_0=MH/L\)，\(H=\lfloor L^\theta\rfloor\)，\(1/2<\theta\le3/4\)，并取 \(P\asymp L^{1/4}\)。令
\[
          q=(M/H)L^{-\eta},\qquad 0<\eta<\beta-\tfrac34 .
\]
则 \(q\to\infty\)，且 (4) 丢失的权重相对切点为 \(O(L^{3/4-\beta+\eta+o(1)})=o(1)\)。使用既有的一致放大 \(D(H)\ll M(H/L)^\gamma\)，其中 \(\gamma>3/4\)，(3) 和 (5) 的最坏误差满足
\[
  \frac{D(H)/q}{g_0}
   = \frac{LD(H)}{M^2}L^\eta
   \ll L^{1-\beta-\gamma(1-\theta)+\eta+o(1)} .
\]
因此只要 \(\beta+\gamma(1-\theta)>1\)，误差就是目标量级的固定负幂。特别地，\(\theta=2/3\) 时对所有 \(\beta\ge\gamma>3/4\) 均可选这样的 \(\eta\)。在 \(\theta=3/4\) 时，需要 \(\beta>1-\gamma/4\)，或对实际低权重表的独立容量 \(\alpha_\square(Z_q)\) 给出比 \(D(H)\) 更好的界。即使误差可忽略，低权重位置仍可能有许多互相竞争的真正长增广，因此此归约尚未估出 \(\Phi_A(Z_q)\) 或真实区间的增长指数。[一致放大](nested-interval-amplification.md) · [最后达标的量词与绝对增量](periods-at-a-downcrossing.md)

有限程序在多份 \(6\le L\le36\) 的精确旧集，以及 \(L=250000,H=2600\) 的真实数位旧集上核对了临界匹配和删边估计。直接用整数平方根建图、用有理数计算权重，共通过 72,778 次检查，其中原图检查有 3,474 次确实存在高权重外点。[可复跑程序](../../work/check_weighted_exterior_hall.py)
