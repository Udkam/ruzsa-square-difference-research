# 如果指数振荡，从最后一次达到阈值的尺度检验周期复制

写 \(a=\liminf_N\log_N D(N),\ b=\limsup_N\log_N D(N)\)。对 \(m,K\ge1\)，记 \(C_m(K)\) 为最大一期点数，使点集按整数周期 \(m\) 重复后避开距离 \(1\le r^2\le Km\)。取前 \(K\) 期便有 \(K C_m(K)\le D(Km)\)。

## 一段完整的低于阈值的区间

若 \(a<\alpha<\beta<b\)，存在无穷大的整数 \(L\) 使
\[
 L^\beta\le D(L)<(L+1)^\beta,\qquad
       D(W)<W^\beta\quad(L<W\le L^{\beta/\alpha},\ W\in\mathbb Z).
\]
事实上先取高于 \(\beta\) 的任意大尺度，再找其后一个 \(D(V)\le V^\alpha\) 的尺度。令 \(L\) 为 \(V\) 以前最后一个满足 \(D(L)\ge L^\beta\) 的整数。由单调性，\(L^\beta\le D(L)\le D(V)\le V^\alpha\)，故 \(V\ge L^{\beta/\alpha}\)；由 \(L+1\) 已低于阈值得第一个严格不等式。这也说明 \(D(L)/L^\beta=1+O_\beta(1/L)\)。

若使用一致相对放大 \(D(V)\ge c(V/L)^\gamma D(L)\)，同一真实最后高点的窗口可以保证到 \(c^{1/(\alpha-\gamma)}L^{(\beta-\gamma)/(\alpha-\gamma)}\)。这也给出接近最短下穿时整段容量曲线的约束。[下穿长度与相对放大](last-downcrossing-length-from-uniform-amplification.md)

在这些同一个 \(L\) 上，**每个** \(L\le m\le2L\) 及每个 \(K\) 只要满足 \(L<Km\le V\)，都服从
\[
            \frac{C_m(K)}{D(L)}
               < (m/L)^\beta K^{\beta-1}.                         \tag{1}
\]
这也可以用来检验趋于无穷的亚幂 \(K\)。要排除振荡，只须在每个假设存在的此类阈值末端，找到一个 \(K,m\) 使 \(K C_m(K)\ge (Km)^\beta\)。更强的充分条件是在每个大的 \(D(N)\ge N^\beta\) 处都找一次这样的后继，满足 \(Km>N,\ \log(Km)/\log N\to1\)。从任一高点反复选后继便可达任意远的尺度，两次后继间的指数下界由 \(D\) 单调性补齐。对每个 \(\beta<b\) 达到这一条件即足够。

## 怎样累加很多次亚幂宽度的增长

对任一充分大的 \(N\)，令 \(s_N=\log_N D(N)\)，任选依赖 \(N\) 的 \(m,K\)，写 \(W=Km>N\)。假设 \(\log W/\log N\to1\)，并且对某个固定 \(\epsilon>0,\ C<\infty\) 总有
\[
    \log(K C_m(K))\ge s_N\log W
               -C\,\frac{\log(W/N)}{(\log\log N)^{1+\epsilon}} .  \tag{2}
\]
则原极限存在。事实上 \(D(W)\ge K C_m(K)\)。沿 \(N_{j+1}=W(N_j)\)，令 \(y_j=\log\log N_j\)，有 \(\log(W/N)/\log W\le y_{j+1}-y_j\)。因此 \(s_{N_j}-s_{N_{j+1}}\le C(y_{j+1}-y_j)/y_j^{1+\epsilon}\)。因网格最大增量从任一充分大的起点起都至多一，且 \(y_j\to\infty\)，求和用 \(\int_{y_0}^\infty y^{-1-\epsilon}dy\) 比较，得到之后任何节点的指数均至少为 \(s_{N_0}-O_\epsilon(y_0^{-\epsilon})\)。任一两节点之间用 \(D(n)\ge D(N_j)\) 并用 \(\log N_{j+1}/\log N_j\to1\)。最后取逼近 \(b\) 的起点 \(N_0\)，即得 \(a=b\)。允许每一步选择不同极值集。

## 现有保留率在哪一项不足

用两个固定幂尺度也可以控制迭代。若两个倍率的对数比为无理数，一条路线的归一化损失具有上述可求和性，另一条路线只需有趋零的单步损失，就足以排除振荡。只掌握一个精确倍率时，对数尺度的周期性振荡仍可能存在。[两种倍率的证明、周期容量门槛与反向模型](two-power-scale-criterion.md)

对 \(m\in[N,2N)\)，(2) 对一期点数的要求为
\[
 \frac{C_m(K)}{D(N)}
 \ \ge\ (m/N)^{s_N}\,K^{s_N-1}
   \exp\!\left(-C\,\frac{\log(Km/N)}{(\log\log N)^{1+\epsilon}}\right).
\]
已有的多数素数和整数周期结果给出 \(C_m(K)\ge D(N)/Q\)，其中 \(\log Q\ll\log(2K)\log\log N\) 在整数周期版本中成立。这保证了指数在单次转移中的绝对误差趋零，和上述可累加的误差仍有差距。

还有与具体模数无关的平均上限。若一套模 \(q\) 的输入余类 \(C\) 仅靠排除 \(c-c'+km\bmod q\) 的所有平方来处理每个 \(1\le k\le K\)，则 \(C,C+m,\ldots,C+Km\) 在 \(\mathbb Z/q\mathbb Z\) 内必两两不交，否则产生零这个模平方。于是 \(|C|/q\le1/(K+1)\)。即使这个上界取满，按均匀平移取平均也只能保证 \(K|E|/(K+1)\) 个输出点。在 (1) 的阈值末端，所需的输出约为 \(K^\beta D(L)\)。利用方案按真实点分布择类、跨层采用不同点集，或直接判断整数差，都可能超出均匀平均。**归一化指数在每一步只差 \(o(1)\)，不能单独保证连续许多步的总损失也为 \(o(1)\)。** [多数素数的共同输入](prime-period-hosts.md) · [整数周期分类](integer-period-exceptions.md) · [局部余类偏差](local-residue-major-arc-dichotomy.md)
