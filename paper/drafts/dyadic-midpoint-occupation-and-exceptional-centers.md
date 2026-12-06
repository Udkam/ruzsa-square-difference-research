# 二进长度上的收缩中点判据与例外中心

设 \(D(n)\) 为 \([0,n)\cap\mathbb Z\) 中无正平方差的最大点数，令
\[
d_j=\log D(2^j),\qquad g_j=\frac{d_j}{j\log 2},\qquad b=\limsup_j g_j .
\]
区间分块给 \(0\le d_{j+1}-d_j\le\log2\)。因此 \(g_j\) 的极限存在当且仅当 Ruzsa 原指数极限存在。以下只用二进长度的实际容量。这里使用允许宽度的整数抽样密度，可以按单个中心加权，并允许一批中心不满足常数比较。[Ruzsa 原问题](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4) · [连续坐标的收缩宽度判据](shrinking-width-midpoint-crossing-budget.md)

## 精确整数判据

固定 \(0<\kappa<1\)，记 \(K_j=j^{1-\kappa}\)，允许整数宽度
\[
{\cal K}_j=[K_j,2K_j]\cap\mathbb Z.
\]
设 \(0\le \xi\le1-\kappa\)。每个充分大的 \(j\) 可以独立选择 \({\cal K}_j\) 上的概率 \(\pi_j\)，但单项质量统一至多 \(C j^{-(1-\kappa-\xi)}\)。例如均匀选择至少 \(c j^{1-\kappa-\xi}\) 个事后选出的整数宽度。记
\[
A_j=\left[\sum_{k\in{\cal K}_j}\pi_j(k)
\log\frac{D(2^j)^2}{D(2^{j-k})D(2^{j+k})}\right]_+ .
\tag{1}
\]
若某固定 \(\nu>0\) 满足
\[
\sum_{\substack{j\ge j_0\\g_j>b-\nu}} j^{\,2\kappa+\xi-2}A_j<\infty,
\tag{2}
\]
则指数收敛。允许先对正负缺损取平均，再取正部。若只希望测试一种可直接比较整数的版本，可以把 (1) 换成对正对数缺损取均值。选择固定数目的最好宽度时，把同一中心的分数按交叉乘法排列即可。也可用 \([x-1]_+\) 逐项代替 \([\log x]_+\) 来给出更强的纯有理充分条件。

特别取 \(\xi=0\) 及 \(0<\kappa<1/2\)。若除例外中心 \(B\) 之外，每个上指数带中心均有固定正比例的宽度满足
\[
D(2^j)^2\le C_0D(2^{j-k})D(2^{j+k}),
\tag{3}
\]
而 \(\sum_{j\in B} j^{\kappa-1}<\infty\)，则指数收敛。在例外中心取均匀于全部宽度即可。这个结论甚至允许无穷多个例外。比如每个 \([J,2J]\) 段内有 \(O(J^{1-\kappa-\epsilon})\) 个例外便足够，其中 \(\epsilon>0\)。一般 \(\xi>0\) 时，相同论断成立，阈值是 \(2\kappa+\xi<1\) 及例外预算 \(\sum_{j\in B}j^{\kappa+\xi-1}<\infty\)。可用低到 \(j^{-\xi}\) 比例的好宽度换取较严格的中心误差预算。

## 有限跨谷下界

设 \(a=\liminf_j g_j<b\)。选任意 \(0<\nu<(b-a)/2\)。存在绝对小常数 \(\eta>0\)，以及依赖 \(\nu,\kappa,\xi\) 和概率上界常数的 \(c>0\)，使任意足够大的高值中心 \(x\) 和更晚的低值中心 \(Y\) 满足以下条件时，
\[
g_x\ge b-\nu/4,\qquad g_Y\le b-2\nu ,
\]
都有
\[
\sum_{\substack{\lfloor\eta^2\nu^2 x\rfloor\le j<Y\\g_j>b-\nu}}
       j^{2\kappa+\xi-2} A_j\ge c .
\tag{4}
\]
证明对所有允许的状态自适应选择一致。因此可在每个中心挑选最有利的足量宽度，仍得到同一个有限下界。若 \(\xi=0,\ \kappa<1/2\)，且非例外中心满足 (3)，沿任意这种晚期跨谷，例外中心必消费固定正量的 \(\sum j^{\kappa-1}\) 预算。可选择两两不交的跨谷窗口，所以不能由仅有限总权重的离散异常解释振荡。该下界是对真 \(D\) 的逆命题，低谷与高点均按实际容量定义。

还能同时指定单宽度的斜率差阈值。固定 \(\delta>0\)，令
\[
 \tau_j=\frac{j^{1-2\kappa-\xi}}{(\log j)^{1+\delta}},
 \qquad m_j=\bigl\lceil c_0j^{1-\kappa-\xi}\bigr\rceil,\quad 0<c_0<1/2 .
\]
把不足 \(m_j\) 个宽度有对数分数不超过 \(\tau_j\) 的中心称为例外。非例外中心取这些较好宽度的均匀分布，则其加权缺损至多 \(1/[j(\log j)^{1+\delta}]\)。故在 (4) 的每个足够晚跨谷内，例外中心的 \(\sum j^{\kappa+\xi-1}\) 至少为正常数。若 \(\xi>0\)，每个这类例外中心上，在除去 \(O(j^{-\xi})\) 比例之外的所有宽度中，都有
\[
 \frac{d_j-d_{j-k}}{k\log2}-\frac{d_{j+k}-d_j}{k\log2}
      \gg \frac{j^{-\kappa-\xi}}{(\log j)^{1+\delta}} .
\]
例如 \(\kappa=1/3,\ \xi=1/6\) 时，非收敛会迫使每次晚期跨谷付出正量的 \(\sum j^{-1/2}\)，且这些中心的几乎全部宽度都有至少上述量级的前后斜率差。这一版本明确量化了稀少可用宽度与稀少异常中心之间的交换条件。

## 整数局部占用与证明

给定 \(\pi_j\)，考虑整数状态链。从 \(j\) 抽 \(k\) 后，以概率 \((j-k)/(2j)\) 向 \(j-k\)，以概率 \((j+k)/(2j)\) 向 \(j+k\)。小状态可设为吸收态，下面仅在充分大状态间使用。称转移为 \(P\)。对每个整数 \(j\) 有一个精确恒等式
\[
g_j-Pg_j
=\frac1{2j\log2}
 \sum_k\pi_j(k)(2d_j-d_{j-k}-d_{j+k}).
\tag{5}
\]
令 \(W(j)=j^{-1/2}\)。因
\[
\frac{PW(j)}{W(j)}=
\sum_k\pi_j(k)\frac{\sqrt{1-k/j}+\sqrt{1+k/j}}2\le1,
\]
它是非负超鞅。停到低于 \(T\) 的概率至多 \(\sqrt{T/x}\)，其中 \(x\ge T\) 是起点。上行跨越 \(Y\) 的超越量为 \(O(K_Y)\)。理由是跨越前的 \(j<Y\) 有 \(j+k\le Y+2K_Y\)，其中 \(K_j\) 单调。此有限两侧停时几乎处处有限。在有限状态区间 \([T,Y)\) 内，每步向上的条件概率至少 \(1/2\) 且位移至少 \(1\)，故存在统一正概率在至多 \(Y-T+1\) 步退出。

固定目标整数 \(y\) 很大，令 \(K=K_y\)。一步能进入 \(y\) 的前态必在 \([y-4K,y+4K]\)。确实 \(k\le 2j^{1-\kappa}\le j/2\) 对大 \(j\) 成立，故 \(j\) 与 \(y\) 可比，进一步有 \(j/y=1+O(y^{-\kappa})\)，从而 \(k\le4K\)。在此区间以及其 \(K\) 级邻域，所有允许步长至少 \(K/2\)。对一个实折点 \(l\) 定义
\[
V_l(j)=\min\{1,\sqrt{l/j}\}.
\]
它仍是非负超鞅，因为分别以常数与 \(\sqrt l\,W\) 上界下一步。若 \(|j-l|\le K/16\)，且 \(j,l=y+O(K)\)，则
\[
 V_l(j)-PV_l(j)\gg K/y .
\tag{6}
\]
当 \(j\le l\)，每个允许的正步都到达 \(l+K/4\) 之外，此分支的值比 \(1\) 小至少 \(cK/y\)。当 \(j\ge l\)，每个负步都落到 \(l-K/4\) 以下。截成 \(1\) 使该分支比未截的 \(\sqrt l\,W\) 至少下降 \(cK/y\)。两种分支的概率均有绝对正下界。式 (6) 对每个允许 \(k\) 成立，故对混合亦成立。

用固定数目的折点邻域覆盖 \([y-4K,y+4K]\)。对每个折点的 (6) 从初始状态向后望远镜，因 \(0\le V_l\le1\)，得到该整段的预期总访问次数 \(\ll y/K\)。进入给定 \(y\) 时，从任何可能前态 \(j\) 只有一个宽度和一个符号能到达 \(y\)。单步概率至多 \(\sup_k\pi_j(k)\ll y^{-(1-\kappa-\xi)}\)，故
\[
\sup_x\mathbb E_x \sum_{n\ge1}\mathbf 1_{\{X_n=y\}}
  \ll (y/K)y^{-(1-\kappa-\xi)}
  =y^{2\kappa+\xi-1}.
\tag{7}
\]
这里从第一步起求和，避免了第零步的原子质量。该局部占用界是整数版本的关键。一致上界取决于宽度的单项概率，未使用平移不变性。

令 \(G_j=\max(g_j,b-\nu)\)，并设 \(e_j=\mathbf1_{\{g_j>b-\nu\}} A_j/(2j\log2)\)。凸截断和 (5) 给 \(G\le PG+e\)。在 \([T,Y)\) 上停止，按每步比较求和。用 (7) 支付总误差，从而得到
\[
G_x\le \max_{Y\le j\le Y+\lceil 2K_Y\rceil}G_j
 +\operatorname{osc}(G)\sqrt{T/x}+e_x
 +C\sum_{T\le j<Y} j^{2\kappa+\xi-1}e_j.
\tag{8}
\]
可先截断步数再取极限。终点项有界，误差非负，故分别用有界收敛和单调收敛。

在 (4) 的真低谷处，由分块，对 \(0\le l\le 2K_Y+1\) 有 \(g_{Y+l}\le g_Y+l/Y\)。故充分晚时 (8) 中的终点 \(G\) 恰为 \(b-\nu\)。高值处 \(G_x\ge b-\nu/4\)。取 \(T=\lfloor\eta^2\nu^2 x\rfloor\) 并选择 \(\eta\) 足够小，超鞅罚项小于 \(\nu/8\)。此外 \(e_x\le K_x/x\) 直接由 \(d_x-d_{x-k}\le k\log2\) 和 \(d_{x+k}\ge d_x\) 得到。于是 (8) 其余项支付固定正量，得到 (4)。同一说明给出充分条件 (2)。关于例外中心，只需在 \(B\) 之外从 (3) 取得 \(A_j=O(1)\)，在 \(B\) 内用通用 \(A_j\le 2K_j\log2\)。式 (7) 也可在每个 \(y\) 单独使用实际候选数的邻域最小值，若各中心的抽样密度不具有统一幂次。

这个判据仍需要从真实极值结构控制实际分数，或控制 (3) 的例外中心。它将可检验目标限制在 \(D(2^j)\)，同时允许定量稀疏异常。一般的标量规律不足以保证比较这件事，与真实前缀的反例兼容。[收缩宽度下的真实前缀反例](shrinking-width-midpoint-crossing-budget.md#误差的平方权重在真实前缀上可达到)

## 有限核验

用精确相容图搜索得到 \(D(2),D(4),D(8),D(16),D(32),D(64)=(1,2,4,7,10,16)\)。例如 \(j=3\) 在 \(k=1,2\) 的分数分别是 \(8/7,8/5\)，\(j=4\) 分别是 \(49/40,49/32\)。这说明小尺度上两档各自的缺损可以同时为正。另用 60 位十进制算术逐项核对 1,700 个整数折点的一步下降量。取 \(y=q^3\)、\(K=q^2\)，\(q=16,32,64,128,256\)，在 \(y+[-4K,4K]\) 选择 17 个折点及每个折点附近的 5 个整数，对每个状态测试允许宽度区间两端和三等分点，下降量均超过 \(K/(100y)\)。数值核验只覆盖这些有限参数，式 (6) 与占用界由上面的解析证明给出。[精确容量搜索实现](../../work/check_first_square_capacity_increment.py)

从项目根目录运行下列代码可复算。

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import sys

sys.path.insert(0, "work")
from check_first_square_capacity_increment import clique_search

getcontext().prec = 60


def cube_floor(n):
    lo, hi = 0, 1 << ((n.bit_length() + 2) // 3)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    return lo


checks = 0
for q in (16, 32, 64, 128, 256):
    y, width = q**3, q**2
    for position in range(-8, 9):
        point = y + position * width // 2

        def kink(j):
            return min(Decimal(1), (Decimal(point) / j).sqrt())

        for offset in range(-2, 3):
            j = point + offset * width // 32
            lo = cube_floor(j*j)
            lo += lo**3 < j*j
            hi = cube_floor(8*j*j)
            for k in {lo, (2*lo+hi)//3, (lo+2*hi)//3, hi}:
                moved = ((j-k)*kink(j-k)+(j+k)*kink(j+k))/(2*j)
                assert kink(j) - moved >= Decimal(width)/(100*y)
                checks += 1
assert checks == 1700

adj, _, exists = clique_search(64)
d = [0, 1]
for n in range(2, 65):
    allowed = ((1 << n) - 1) & adj[0] & adj[n-1]
    edge = bool(adj[0] & (1 << (n-1)))
    d.append(d[-1] + int(edge and exists(allowed, d[-1]-1)))
assert tuple(d[1 << j] for j in range(1, 7)) == (1, 2, 4, 7, 10, 16)
assert [Fraction(d[1 << j]**2, d[1 << (j-k)] * d[1 << (j+k)])
        for j in (3, 4) for k in (1, 2)] == [
    Fraction(8, 7), Fraction(8, 5), Fraction(49, 40), Fraction(49, 32)
]
```
