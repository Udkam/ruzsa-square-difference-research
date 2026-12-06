# 两个指定平方根的加权碰撞与真实修补

记 \(D(N)\) 为 \(I_N=[0,N)\cap\mathbb Z\) 的无正平方差容量。取 \(N\asymp Q^2 L\)、\(U=\lceil N/Q^4\rceil\)、\(M=D(L)\)。以下估计把实际交纤维与公共余类质量合在同一次计数里。它还给出一个只需**每个尺度选两个根**的联合占位充分条件。

## 按公因子分组的二阶界

令 \(a_x\ge0\)、\(A=\sum_{x\in I_N}a_x>0\)，并假定对每个平方步长 \(s^2\)，每条完整模 \(s^2\) 纤维的权重至多为 \(D(\lceil N/s^2\rceil)\)。真独立集的指示权重满足此条件。若对任意候选图的每个点赋权 \(a_x=1/(1+\deg x)\)，同样满足，因为权重是随机优先次序所取真独立集的边际概率。[局部优先次序修补](averaged-midpoint-defect-and-weighted-window-repair.md#无需先找到独立候选集)

定义
\[
 m_s(x)=\sum_{y\equiv x\ (s^2)}a_y,\qquad
 Z_s=A^{-1}\sum_x a_xm_s(x),\qquad
 Z=Q^{-1}\sum_{Q\le q<2Q} Z_q.
\]
对 \(q,r\ge1\)，置 \(d=\gcd(q,r)\)、\(v=\operatorname{lcm}(q,r)\)。有
\[
 A^{-1}\sum_x a_xm_q(x)m_r(x)
             \le D(\lceil N/v^2\rceil)Z_d.                    \tag{1}
\]
证明将左边按 \((x\bmod q^2,x\bmod r^2)\) 分组。每对相容余类的交质量至多是 \(D(\lceil N/v^2\rceil)\)，因为交集是实际模 \(v^2\) 的一类。求和时只保留模 \(d^2\) 相同的行列。相容行列的边缘质量乘积之和恰是 \(\sum_{c\bmod d^2}(\sum_{x\equiv c}a_x)^2=A Z_d\)。由此得到 (1)。

对 \(q,r\in[Q,2Q)\) 且 \(q\ne r\)，第一因子至多为 \(D(d^2U)\le d^2D(U)\)。第二因子至多为 \(D(\lceil N/d^2\rceil)\ll d^{-2\gamma}D(N)\)，用到[一致放大](nested-interval-amplification.md)及 \(d^2\le N\)（当 \(L\) 足够大），其中 \(\gamma=0.75807627>1/2\)。根对中 \(\gcd(q,r)=d\) 的比例为 \(O(d^{-2})\)，故非对角平均至多 \(C D(N)D(U)\sum_{d\ge1}d^{-2\gamma}\)。对角项用 \(m_q(x)^2\le C M m_q(x)\)。按权 \(a_x/A\) 使用 Jensen，得到
\[
 Z^2\le C M Z/Q+C D(N)D(U),\qquad
 Z/M\ll Q^{-1}+\frac{\sqrt{D(N)D(U)}}{D(L)} .                \tag{2}
\]
结论对所有上述权重成立。旧的阈值交窗计数给 \(Q^{-1/2}\) 和四次方根。公共余类的真实质量进入 (1) 后，对角误差和容量商分别改善到一次及二次方根。[旧交窗估计](concentration-across-square-step-windows.md#大根的交窗用小尺度-du-计量)

## 两个可指定的互素根已经足以给出三尺度比较

对任意互素 \(q,r\asymp Q\)，定义
\[
 H_{q,r}(a)=\frac{\sum_x a_xm_q(x)m_r(x)}{A M^2}.
\]
取 \(a=1_E\) 为某份非空真实独立集时，由 (1) 有
\[
 H_{q,r}(1_E)\le\frac{D(N)D(\lceil N/(qr)^2\rceil)}{D(L)^2}.              \tag{3}
\]
因此在几何中点 \(N\asymp L^2/U\) 上，若可在两个根中先选一对互素根，再找一份真独立集使 \(H_{q,r}\) 达到 \(e^{-B}\)，则有 \(\log(D(L)^2/(D(N)D(U)))\le B+O(1)\)。常数尺度差由区间分块吸收。根对可以依赖整个尺度，但在计算一份见证的联合矩之前应固定。这个条件无须对完整根带指定同一占位阈值，因而不同于[被高阶矩排除的均匀根带条件](high-moment-obstruction-to-short-jump-square-occupancy.md)。

对任意非空候选集 \(B_0\subset I_N\)，允许平方冲突。令 \(a_x=1/(1+\deg_{B_0}x)\) 在 \(B_0\) 上，在其补集取零。用 (3) 的真实加权三元组归一化，记 \(H_{q,r}^{\mathrm{ok}}(a)\) 为只计三个位置两两无冲突的版本，允许重复点。则存在某份真独立集 \(E\subset B_0\) 满足
\[
 H_{q,r}(1_E)\ge H_{q,r}^{\mathrm{ok}}(a).                     \tag{4}
\]
证明给 \(B_0\) 的点赋独立均匀优先数并保留各自邻域内优先数最小者。给定参与的不同点各自优先数 \(u_i\)，一个共有邻点须超过的最大值为 \(\max_i u_i\)，成功概率 \(1-\max_i u_i\ge\prod_i(1-u_i)\)。把所有共同或私有邻点的贡献乘起，再对各 \(u_i\) 积分，得到三点同时保留概率至少为 \(a_xa_ya_z\)。重复点使用 \(a_x\ge a_x^j\)。故保留三元组数的期望至少为 \(H_{q,r}^{\mathrm{ok}}(a) A M^2\)，保留点数的期望为 \(A\)。按保留点数加权平均，得 (4)。

若再取 \(r\) 为奇素数，还可先计**全部**三元组，允许运算 \(H_{q,r}(a)\) 中有冲突，只付
\[
 H_{q,r}^{\mathrm{ok}}(a)\ \ge\ H_{q,r}(a)-O(\sqrt L/M).       \tag{5}
\]
事实上，\(x,y\) 同属模 \(q^2\) 的纤维，若冲突，其根必被 \(q\) 整除，故每个 \(x\) 至多有 \(O(\sqrt L)\) 个候选 \(y\)。\(x,z\) 同理。对 \(y,z\) 冲突，固定 \(x,y\)，同时要求 \(z\equiv x\bmod r^2\)，则平方根满足 \(s^2\equiv\pm(y-x)\bmod r^2\)。如果右边被 \(r^2\) 整除，则 \(r\mid s\)，至多 \(O(\sqrt N/r)=O(\sqrt L)\) 个根。如果右边被 \(r\) 整除而不被 \(r^2\) 整除，则无根。若右边不被 \(r\) 整除，则模 \(r^2\) 至多两个根：任意两解的差与和不能同时被奇素数 \(r\) 整除，其中一个须被 \(r^2\) 整除。因此有 \(O(1+\sqrt N/r^2)=O(\sqrt L)\) 个根。每种冲突先按该上界求和，再以 \(m_q,m_r\le C M\) 控制尚未固定的一侧，得到总损失 \(O(A\sqrt L M)\)。

式 (2) 对均匀根带给出上界。式 (3)–(5) 留下一个不同的可检验目标：在[固定比例积分判据](a-fixed-proportional-midpoint-integral-criterion.md)的一批有正亏损尺度上，找到一份候选和两个互素根，使 \(H_{q,r}(a)\) 大到足以积分累计误差。这里的显式冲突误差 \(O(L^{1/2-\gamma})\) 是幂次小量。若只用精确极值集的总大小和每个根的纤维数，Jensen 下界只有 \(D(N)^2/(M^2q^2r^2)\)：以 \(x\) 均匀分布于 \(E\)，各 \(\mathbb E\log m_q(x)=\log |E|-H_{\mathrm{ent}}(x\bmod q^2)\ge\log|E|-\log q^2\)。这个下界仍可损失固定幂。

## 少数平方纤维的拼接存在固定幂损失

若全部权重只支撑在模 \(s^2\) 的一类，则在根 \(q\) 的纤维上，非空交质量至多 \(D(\lceil N/\operatorname{lcm}(q,s)^2\rceil)\ll 1+M(\gcd(q,s)/s)^{2\gamma}\)。后半步是从较短尺度到 \(L\) 的一致放大，常数项支付取整。又
\[
 Q^{-1}\sum_{Q\le q<2Q}\gcd(q,s)^{2\gamma}
 \le C\sum_{d\mid s}d^{2\gamma-1}\le Cs^{2\gamma-1}\tau(s).
\]
所以 \(Z/M\ll M^{-1}+\tau(s)/s\)。对由 \(K\) 条这类纤维组成的支撑，任意分配重叠点给其中一条。若第 \(j\) 份权重的总和、归一二阶能量分别为 \(A_j,Z^{(j)}\)，按所有 \((q,r\bmod q^2)\) 的坐标使用平方和三角不等式，得到 \(\sqrt{A Z}\le\sum_j\sqrt{A_j Z^{(j)}}\)。再用 Cauchy–Schwarz 即有 \(Z\le\sum_j Z^{(j)}\)。这不要求各条载体的平移独立，也不要求先定好选中的真子集。

若所有 \(s\) 还和 \(Q\) 相当，且每个根至多 \(K_0\) 条载体，可再用矩阵 \(K_{q,s}=(\gcd(q,s)/q)^\gamma\) 的行列和。交纤维上限为 \(O(MK_{q,s}^2)\)，当 \(Q\ll\sqrt L\) 时常数取整已可吸收。第 \(s\) 组令 \(b_s=\sum_{j:s_j=s}\sqrt{A_j/A}\)，则 \(\sum_s b_s^2\le K_0\)，并有 \(Z/M\ll Q^{-1}\|K b\|_2^2\)。各行列和均为 \(Q^{1-\gamma+o(1)}\)，由 \(\sum_{d\mid s}d^{\gamma-1}\le\tau(s)\) 及对另一坐标的同样计数得出。于是 \(Z/M\ll K_0 Q^{1-2\gamma+o(1)}\)。此结论包括每个根都先安排一条满长平方载体，再从并集中选点的构造。

有限程序用 48 组真实整数候选和 192 个有理数根对计数，复核共同余类的边缘质量恒等式、式 (1) 的实际交纤维上界和式 (4) 的修补见证。其间识别并排除了 3,192 个含真实平方边的有序三元组。[有限有理数复核](../../work/check_weighted_two_root_collisions.py)
