# 四个区间的容量差与真实平方边的交替路径

研究笔记，2026-11-26。设 \(I_t=[0,t)\cap\mathbb Z\)，\(D(t)\) 是 \(I_t\) 中不含正平方差的最大点数，\(D(0)=0\)。先考虑相邻的三个整数区间 \(L,I,R\)，长度依次为 \(\ell,n,r\)，其中 \(\ell,r\ge1,\ n\ge0\)。把前两段或后两段的并写作 \(LI,IR\)，全部区间写作 \(LIR\)。在 \(LIR\) 上以 \(|x-y|=q^2,\ q\ge1\) 为边。给两类有序独立集对规定支持范围

\[
 \Omega_+=\{(A,B): A\subseteq LIR,\ B\subseteq I\},\qquad
 \Omega_-=\{(A,B): A\subseteq LI,\ B\subseteq IR\}.
\]

这里和下文的 \(A,B\) 各自独立，共同点同时计入两份基数。两类的最大总基数分别为
\[
 S_+=D(n+\ell+r)+D(n),\quad S_-=D(n+\ell)+D(n+r),\quad
 \Delta=S_+-S_- .                                                     \tag{1}
\]

## 每一对真集合的点割不等式

在对称差 \(A\triangle B\) 上保留全部平方边，称一条从 \(L\) 连到 \(R\) 的路径为跨翼路径。令 \(\kappa(A,B)\) 为截断所有跨翼路径的最小删点数，允许删除端点。令 \(d_\sigma=S_\sigma-|A|-|B|\) 为所在类的容量亏损，\(\sigma\in\{+,-\}\)。则对每一对 \((A,B)\in\Omega_\sigma\) 都有

\[
 \kappa(A,B)\ge S_\sigma-S_{-\sigma}-d_\sigma.                        \tag{2}
\]

若 \(\Delta>0\)，在 \(\Omega_+\) 任取一对精确极值集，至少有 \(\Delta\) 条顶点互不相交的**偶长**跨翼路径。若 \(\Delta<0\)，在 \(\Omega_-\) 任取一对精确极值集，至少有 \(-\Delta\) 条顶点互不相交的**奇长**跨翼路径。长度按边数计算。亏损为 \(d_\sigma\) 时，保证的条数相应减去 \(d_\sigma\)。

**证明。** 把 \(A\setminus B\) 染红，\(B\setminus A\) 染蓝。共同点在两份独立集中都出现，因此与对称差及其他共同点之间均无边。对称差的每条边都连接两色。取截断跨翼路径的点集 \(C\subseteq A\triangle B\)。把删去 \(C\) 后所有接触 \(R\) 的连通分量互换红蓝两色。在 \(L\) 上的点都未变色，在 \(R\) 上的点全都变色。每个保留分量依然正确着色，共同点仍属于两份集合。所得集合对属于 \(\Omega_{-\sigma}\)，总基数为 \(|A|+|B|-|C|\)。用 \(S_{-\sigma}\) 作上界得 (2)。顶点版 Menger 定理给出 \(\kappa(A,B)\) 条顶点不交路径，允许删端点的版本也可由每顶点分成入、出两个结点并在其间置容量一的流网络得到。\(\Omega_+\) 中两翼都只能为红色，\(\Omega_-\) 中左翼只能为红色、右翼只能为蓝色。这决定了所有跨翼路径的奇偶性。以上证明对任意有限简单图及三个不交顶点区都成立。由给定分隔切口把 \(\Omega_+\) 的总点数压到 \(S_-+|C|\) 的步骤已在 Lean 中核验。[Lean 分隔切口与精确区间容量](../../MathlibResearch/IntervalSymmetricExchange.lean)

上述每条路径还可取成原平方差图的诱导路径，且内部点全在 \(I\)。只需在每条已选路径的顶点集上重新取一条最短跨翼路径。如果有弦，或者内部点碰到某一翼，就可再缩短。这个操作保留不同路径的顶点不交性。

一个边界特例取 \(\ell=1,n=U,r=N-U,\ 0<U<N\)。若 \(D(N+1)-D(N)\) 与 \(D(U+1)-D(U)\) 不同，左侧唯一端点必须经真实交替路径连到距离至少 \(U+1\) 的右翼。较大尺度的增量较大时取 \(\Omega_+\) 的精确集对，得到偶长路径。较小尺度的增量较大时取 \(\Omega_-\)，得到奇长路径。

## 无跨翼路径时的精确计数

令 \(C_\sigma(z)\) 是对 \(\Omega_\sigma\) 中没有跨翼路径的集合对累加 \(z^{|A|+|B|}\) 得到的多项式。在上面的证明中取 \(C=\varnothing\)。换色保留对称差、共同点和跨翼路径的有无，且再换一次就复原。因此
\[
 C_+(z)=C_-(z)=C(z).                                                   \tag{3}
\]
令 \(m=\deg C\)。在两类中分别取最大值，均有
\[
 m=\max_{(A,B)\in\Omega_\sigma}\bigl(|A|+|B|-\kappa(A,B)\bigr),\qquad
 S_\sigma-m=\min_{(A,B)\in\Omega_\sigma}\bigl(d_\sigma+\kappa(A,B)\bigr).
                                                                         \tag{4}
\]
第一式的上界由删去一个最小点割得到，下界由任一总基数为 \(m\) 的无跨翼路径集合对达到。两类的最小代价之差恰为 \(\Delta\)。共同多项式的最高次系数还记录没有跨翼路径时达到该基数的配置数。

具体地，在区间 \(J\) 上取带权独立集配分函数 \(Z_J(z)=\sum_{A\subseteq J,\ A\ \mathrm{independent}}z^{|A|}\)。当 \(z>0\) 时，以相应乘积分布独立抽两份集合，记 \(p_\sigma\) 为出现跨翼路径的概率。于是
\[
 Z_{LIR}(z)Z_I(z)(1-p_+)=C(z)=Z_{LI}(z)Z_{IR}(z)(1-p_-).              \tag{5}
\]
这给出精确的有限尺度恒等式，无需假定极值集唯一、典型或能在不同尺度嵌套。Bencs 在独立多项式的两顶点恒等式中已用过分量换色，使不连通项两两抵消，并以路径奇偶辨别余项。Trinks 也研究过删去两个顶点集时的独立集计数乘积差与诱导路径奇偶。这里把分量换色与可删两翼端点的最小点割结合，以控制每对指定极值集，再用于平方差图的物理尺度。[Bencs，原文第 4 页](https://arxiv.org/pdf/1409.2527#page=4) · [Trinks，顶点集与诱导路径](https://arxiv.org/pdf/1401.1596)

## 在达到上增长指数的尺度上

令 \(b=\limsup\log D(n)/\log n\)，使用 \(0<b<1\)。固定幂上界给出严格上界，幂接触子列的选择使 \(n_j\to\infty\)、\(\log D(n_j)/\log n_j\to b\)，且对每个正紧区间中的 \(t\) 一致有 \(D(\lfloor t n_j\rfloor)/D(n_j)\le t^b+o(1)\)。[幂接触子列的证明](power-contacts-and-windows.md) · [固定幂上界的原始形式化声明](https://github.com/openai/math/blob/main/lean/docs/182.md)

取 \(K\subset(0,1)\) 为任意非空紧集。在同一个子列上，取任何满足 \(H/n_j\in K\) 的整数 \(H\)。以 \(N=n_j\)、\(M=D(N)\) 记，取两翼各长 \(H\)，中间长 \(N-H\)。此时
\[
 2D(N)-D(N-H)-D(N+H)
 \ \ge\ \bigl[2-(1-H/N)^b-(1+H/N)^b-o(1)\bigr]M.                    \tag{6}
\]
误差对上述全部 \(H\) 一致。因 \(t^b\) 严格凹，\(c_K=\min_{\rho\in K}\{2-(1-\rho)^b-(1+\rho)^b\}>0\)。特别地，对固定 \(0<\rho<1\)，\(H=\lfloor\rho N\rfloor\) 时可在包含 \(\rho\) 的紧子区间内应用此式。

**推论。** 对充分大的 \(j\)，任取 \(I_N\) 和 \(H+I_N\) 中的两份精确极值集 \(A,B\)，它们的对称差至少含 \(c_K M/2\) 条顶点互不相交的奇长跨翼路径。至少 \(c_K M/4\) 条各有至多 \(8/c_K\) 条边。在这些短路径中各挑一条最长边，得到同样多条顶点互不相交的平方边，各边的物理长度至少为
\[
 \frac{(1-\max K)c_K}{8}\,N.                                          \tag{7}
\]
事实上，不交路径合计至多用 \(2M\) 个顶点。边数超过 \(8/c_K\) 的路径条数至多为 \(c_K M/4\)。两翼之间的物理距离至少是 \(N-H+1\)，即使路径在整数线上来回走动，最大的边长仍至少为总位移除以边数。若 \(A,B\) 的总亏损为 \(o(M)\)，(2) 和 (6) 仍给出同阶下界。

特别可事先指定 \(B=A+H\)。当 \(H\) 不是平方时，将选中的宏观边的蓝端减去 \(H\)，投回同一个 \(A\)。一条物理边的两个原标签相异，因为同标签的两个物理点的差恰为 \(H\)。原标签多重图的最大度至多二，每个标签在每一色中至多使用一次。按贪心法，每选一边至多删去三条边，计入选中边本身。于是 \(A\) 内有至少 \(c_KM/12\) 对原标签 \((x,y)\)，各对之间也不共用元素，使 \(|x-(y+H)|\) 是满足 (7) 的实际平方。该结论对同一 \(A\) 及每个满足条件的 \(H\) 均成立，各个 \(H\) 选出的配对可以不同。

因此可从任意指定的这份精确 \(A\) 里，抽出**一份共同样本** \(T\subset A\)，同时认证 \(K\) 中的所有非平方位移。按概率 \(p=C_K\sqrt{\log(2N)/M}\) 独立取每个标签。对一个 \(H\)，上述原标签匹配的双端命中相互独立，期望至少 \(c_KMp^2/12\)。取 \(C_K\) 足够大，Chernoff 下尾和至多 \(N\) 个位移的并集界，给出每个位移同时保留 \(\gg\log N\) 条不交的宏观平方边。样本大小 \(|T|\ll_K\sqrt{M\log(2N)}\) 也同时可达。所有见证边来自同一个未经预编辑的真正极值集。

此前的幂接触论证已给出使 \(A\) 与其平移副本相容所需的删点数。这里还指定了两翼之间路径的数目、奇偶和物理跨度。它给原问题带来的限制发生在幂接触子列。原问题的固定比例中点判据涉及全部充分大对数尺度上的有符号累积。(2) 控制一个容量差需要多少跨翼路径，尚缺反向估计去限制满足这些路径条件的尺度如何分布。[原删点估计](power-contacts-and-windows.md) · [固定比例中点判据](a-fixed-proportional-midpoint-integral-criterion.md)

## 四组实际平方差图的精确检验

下表取同长窗口 \(I_N,H+I_N\)，用 (1) 的有利类，遍历其中所有达到最大总基数的有序集合对。两项范围分别在全部这些对上记录最小点割和最短跨翼路径的边数。

| \(N,H\) | \(D(N-H),D(N),D(N+H)\) | \(\Delta\) | 有序极值对数 | 最小点割范围 | 最短路径长度范围 |
|---|---|---:|---:|---|---|
| \(5,2\) | \(2,2,3\) | \(1\) | 5 | \(1\) | \(2\) 到 \(4\) |
| \(22,1\) | \(9,9,10\) | \(1\) | 2 | \(1\) | \(4\) |
| \(18,8\) | \(4,8,10\) | \(-2\) | 1 | \(3\) | \(1\) |
| \(23,6\) | \(7,10,10\) | \(-3\) | 1 | \(3\) | \(3\) |

最后一行的唯一 \(I_{23}\) 极值集是 \(A=\{0,2,5,7,10,12,15,17,20,22\}\)。与 \(A+6\) 配对时，以下三条路径可以同时取用
\[
 (0,16,7,23),\qquad(2,6,10,26),\qquad(5,21,12,28).
\]
各边长均为 \(4,9,16\) 中的一个，三个左翼端点构成点割。\(N=18,H=8\) 时点割严格大于 \(|\Delta|\)，所以将 (2) 对每个极值对直接改写成等式会失败。

式 (3) 也可按每一基数分别检验。当 \(N=3,H=1\) 时，两侧分别计算得到 \(C(z)=1+6z+11z^2+6z^3\)。\(N=5,H=2\) 时得到 \(1+10z+34z^2+46z^3+21z^4\)。下面的 Python 代码只使用标准库。它从最后一个点选入或不选入的递推生成全部独立集，以逐层扩展求最短路，并依次枚举删点数和删点位置求最小点割。

```python
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import isqrt

@cache
def independent(n):
    if n == 0:
        return (0,)
    old = independent(n - 1)
    bit = 1 << (n - 1)
    blocked = sum(bit >> (q*q) for q in range(1, isqrt(n - 1) + 1))
    return old + tuple(mask | bit for mask in old if not mask & blocked)

@cache
def opt(n):
    masks = independent(n)
    size = max(mask.bit_count() for mask in masks)
    return tuple(mask for mask in masks if mask.bit_count() == size)

def positions(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit

def bridge_length(mask, n, h):
    left = (1 << h) - 1
    right = left << n
    front = mask & left
    seen = front
    distance = 0
    while front:
        if front & right:
            return distance
        adj = 0
        for q in range(1, isqrt(n+h-1) + 1):
            adj |= (front << (q*q)) | (front >> (q*q))
        front = adj & mask & ~seen
        seen |= front
        distance += 1
    return None

def min_cut(mask, n, h):
    active = tuple(positions(mask))
    for k in range(len(active) + 1):
        for cut in combinations(active, k):
            remaining = mask ^ sum(1 << v for v in cut)
            if bridge_length(remaining, n, h) is None:
                return k

for n, h in [(5,2),(22,1),(18,8),(23,6)]:
    caps = [opt(i)[0].bit_count() for i in (n-h,n,n+h)]
    delta = caps[0] + caps[2] - 2*caps[1]
    red, blue = (opt(n+h),opt(n-h)) if delta > 0 else (opt(n),opt(n))
    masks = [a ^ (b << h) for a,b in product(red,blue)]
    cuts = [min_cut(m,n,h) for m in masks]
    lens = [bridge_length(m,n,h) for m in masks]
    print(n,h,caps,delta,len(masks),(min(cuts),max(cuts)),(min(lens),max(lens)))

for n,h in [(3,1),(5,2)]:
    for u,v in ((n+h,n-h),(n,n)):
        count = Counter()
        for a,b in product(independent(u), independent(v)):
            if bridge_length(a ^ (b << h), n, h) is None:
                count[a.bit_count()+b.bit_count()] += 1
        print(n,h,u,v, [count[i] for i in range(max(count)+1)])
```
