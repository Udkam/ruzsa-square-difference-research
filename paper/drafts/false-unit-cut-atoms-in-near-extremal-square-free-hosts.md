# 近极值真集合上的单位点割假原子

设 \(D(n)\) 为 \(I_n=[0,n)\cap\mathbb Z\) 的真实无正平方差容量，\(\chi_n=D(n)-D(n-1)\)。在真独立集 \(A\subset I_n\) 上，单位压缩允许每个标签 \(x\) 保持原位或移动到 \(x-1\)。在其蕴涵图中，若 \(x-1\) 与 \(y\) 重合或成平方差，则有弧 \(x\to y\)。如果 \(A\) 含两端，且有从 \(n-1\) 到 \(0\) 的有向路径，单位点割 \(\kappa_A(1)\) 就是 1。在所有真实**精确**极值集中取最小值给出 \(\chi_n\)，故容量正核中的原子可由精确最小点割读取。[单位点割等式](endpoint-implications-in-square-capacity-compression.md#与跳点正核的精确连接) · [跳点正核](positive-tent-kernel-for-capacity-jumps.md)

下面给出实际整数反例。它们发生在真容量不跳的尺度，能从任意预先指定的精确极值集通过少量编辑得到，且即使保留两端后再删除多项式数量的内部标签，单位蕴涵仍可达。

## 四个平方根产生多条独立的错报路径

固定 \(\gamma=0.75807627\)，使用 \(D(n)\gg n^\gamma\) 及 \(\beta=\limsup_n\log D(n)/\log n<1\)。对每个充分大的 \(X\)，在 \([X,2X]\) 有 \(X^{1-o(1)}\) 个真实非跳点 \(n\) 满足下述结论。对**任意**指定的 \(I_n\) 精确极值集 \(A\)，及任意固定 \(0<\eta<\gamma-3/4\)，可以构造一份真无平方差集 \(A'\subset I_n\)，满足
\[
 |A\triangle A'|=O(X^{1/2+\eta})=o(D(n)n^{-1/4}),
\]
而 \(\kappa_{A'}(1)=1\)。更强地，\(A'\) 有至少 \(\lfloor X^\eta\rfloor\) 条内部顶点互异的同端点四弧路径。这里的有限预算与精确旧集相差小于自然增长阈值 \(D(n)n^{-1/4}\)。[全尺度放大](nested-interval-amplification.md) · [使用同一硬预算的双平台论证](plateau-translates-and-old-prefix-nonidentifiability.md)

**根和目标尺度。** 取每个根为偶数且模 73 余 2，限定于 \([\sqrt X/2,(21/20)\sqrt X/2]\)。给一个有序四元组 \((r_1,r_2,r_3,r_4)\)，令
\[
              x_j=\sum_{i\le j}(r_i^2+1),\qquad y=x_4,
              \qquad n=y+1 .
\]
这些位置的五个层次 \(0,x_1,x_2,x_3,y\) 各自处于彼此分开的整数区间。它们模 73 分别为 \(0,5,10,15,20\)。在模 73 下 \(-1,1,2,3,4\) 都是平方，\(5\) 是非剩余。因此不同层的任何差均非模平方，故不同层之间不会出现真平方冲突。另一方面每个 \(x_j-x_{j-1}=r_j^2+1\)，所以确有单位弧 \(x_j\to x_{j-1}\)。

一共有 \(\gg X^2\) 个根四元组。对每个给定 \(y\)，先固定前两根，再用两平方表示数的除数界处理另外两根，重数至多 \(X^{1+o(1)}\)。全部 \(y\) 处在长度 \(O(X)\) 的区间，故有 \(X^{1-o(1)}\) 个 \(y\) 各自拥有 \(\gg X\) 个根四元组。这里先以足够小的常数倍 \(X\) 为富集阈值，阈值以下的全部目标只能承担不到一半的四元组。除去真实跳点 \(n=y+1\) 至多删去 \(D(2X)\le X^{\beta+o(1)}\) 个目标。余下仍有 \(X^{1-o(1)}\) 个真实非跳点。

**固定中层与路径清理。** 固定这样的 \(y\)。所有候选中层 \(x_2\) 都落在 \(I_X\)。取 \(I_X\) 中的一份真极值集，均匀选择它的平移参数于 \([-(X-1),X-1]\)。任意指定 \(x_2\) 的命中概率恰为 \(D(X)/(2X-1)\)，故有一次平移保留 \(\gg D(X)\) 个四元组，它们的中层整体无平方差。

对任意固定初层位置 \(x_1\)，对应根 \(r_1\) 唯一，再选一根后由两平方和计数，含此位置的四元组至多 \(X^{1/2+o(1)}\)。末内部层 \(x_3=y-r_4^2-1\) 同理。固定 \(x_2\) 则前后各有一个给定的两平方和，故重数为 \(X^{o(1)}\)。初层是平方集平移，任一个初层位置至多与 \(X^{o(1)}\) 个同层位置有真平方边。一种符号由两平方和等于所固定的根平方计数，另一种符号由两平方差因数分解计数。末内部层是反射后的平方集平移，有相同结论。

现在贪心选择一个完整路径，删除与其内部位置重合或形成真平方差的候选。跨层已由模 73 排除，中层已取自真无平方差集。因此每一步总计至多排除 \(X^{1/2+o(1)}\) 个四元组，最终得到至少
\[
                         D(X)X^{-1/2-o(1)}
\]
条内部互不相交的真实路径，且其全部顶点的并仍无平方差。

**按硬绝对预算接入原极值集。** 仅取 \(\lfloor X^\eta\rfloor\) 条路径。删去指定原极值集 \(A\) 中与这批路径顶点有真平方边的点，再加入全部路径顶点。每个新增位置至多影响 \(2\sqrt{2X}\) 个原位置，故总编辑量 \(O(X^{1/2+\eta})\)。新集合法，含两端，且每条保留路径都给出真整数蕴涵。删除少于 \(\lfloor X^\eta\rfloor\) 个内部点仍不能阻断全部路径。因为 \(n\) 是非跳点，\(\chi_n=0\) 与新集的单位点割 1 确实不同。若只需一条路，还可直接用 \(\{0,r^2+1,r^2+s^2+2\}\) 和偶根 \(r,s\)，对 \(X^{1-o(1)}\) 个真实非跳点的编辑量为 \(O(\sqrt X)\)。

## 对正核代理的定量影响

固定 \(0<h<1\) 和 \(t=\log\log X\)。对任一 \(n\in[X,2X]\)，当 \(X\) 足够大时，正核 \(\rho_h(\log\log n-t)\ge h/4\)。若用逐尺度任选的近极值集的点割替代原子分子 \(\chi_n\)，上述选择仅在真实非跳位置便贡献至少
\[
                 \gg_h\frac{X^{1-\beta-o(1)}}{\log X} .
\]
这里继续使用真实分母 \(D(n-1)\)，因为失真来自错报的 0 或 1。完整真实通量保持有界，而这个替代和在一簇近乎相同的双对数尺度上已可发散。若改成对所有少一分的近极值集取最小值，结果恒为零，因为 \(I_{n-1}\) 的真极值集始终可原样放进 \(I_n\)。两种替代都不足以读取真实跳点。这里没有改变原先对**精确**极值集的最小点割公式。

若给出一串近极值点数 \(M(n)\ge1\)，可以对**同一串点数**取有符号对数增量。令 \(a_n=\rho_h(\log\log n-t)/\log n\)，并假设在其支撑及前一相邻位置有 \(|\log M(n)-\log D(n)|\le E\)。离散分部求和得
\[
 \left|\sum_n a_n\left[\log\frac{M(n)}{M(n-1)}-\log\frac{D(n)}{D(n-1)}\right]\right|
 \le E\sum_n|a_{n+1}-a_n|\le hEe^{-t}.
\]
最后一个界来自核权在中心左右分别单调，最高不超过 \(he^{-t}/2\)。因此允许近极值的点数误差，但必须使用同一串可望远镜相消的增量。这个稳定性还需独立的算术输入来约束该串点数的实际通量。

已有一份无限真独立集 \(E\) 满足 \(D(n)/\log^{O(1)}(2n)\ll |E\cap I_n|\le D(n)\)。取其前缀点数为 \(M(n)\)，正核中心 \(t\) 附近的 \(E\) 项误差为 \(O_h(t e^{-t})\)。同一结论可直接写到中点积分上。对 \(z\to\infty\)，\(G_h(z)\) 由 \(\log D(\lfloor e^z\rfloor)\) 及其两个固定比例点定义。将三项都换成 \(\log M\) 后，\(G_h\) 的误差至多 \(O_h(\log z)\)。正部是 1-Lipschitz，故按 \(dz/z^2\) 加权后误差在无穷远绝对可积。这使前缀点数可以保留整个正亏损预算的可积性，同时继续避开单位点割的假原子。仍需证明所选单一宿主的前缀轨迹具有这种可积性。[已有全尺度无限近极值集](infinite-near-extremizer.md) · [固定比例中点判据](a-fixed-proportional-midpoint-integral-criterion.md)

## 同一真实宿主上的多个近极值前缀

单一有限宿主也可以同时制造许多假点割，量词不同于上节的逐尺度选择。取 \(H=\lfloor X/\log X\rfloor\)，选择方根 \(r\asymp\sqrt X\) 且 \(r\equiv0\pmod{2P}\)，其中 \(P\) 是含五的、素因子数趋于无穷且 \(P=X^{o(1)}\) 的奇无平方因子数。限定 \(r^2\) 落在 \([X/16,X/9]\)。如上按邻度 \(X^{o(1)}\) 留下 \(X^{1/2-o(1)}\) 个两两无平方差的中介 \(x=r^2+1\)。对每个中介选 \(s\equiv4\pmod{2P}\)，使 \(y=x+s^2+1\) 位于 \([X-H,X-H/2]\)。每个 \(x\) 有 \(\gg H/(P\sqrt X)\) 种选择，按两平方表示数去重得到 \(X^{1-o(1)}\) 个目标 \(y\)。去掉真跳点并与适当平移的 \(I_X\) 真极值集相交，可留至少 \(D(X)X^{-o(1)}\) 个彼此独立的目标 \(y\)。全部中介模五余一，全部目标模五余三，因此不同层的差模五为 \(\pm2\)，没有真平方冲突。中介和目标到 0 的差分别是 \(r^2+1\) 和模四余二，也都合法。

所有辅助点模 \(P\) 落在 \(0,1,18\) 三类。把 \(I_{X-2H}\) 的任一真极值集作一次小于 \(P\) 的右移，再删去比这三类各多一个正或负模平方的点。抽平均只删 \(o(D(X))\) 个点，因为这些禁用类的密度至多 \(6\prod_{p\mid P}(p+1)/(2p)=o(1)\)。由一致放大及分块有 \(D(X-2H)\ge D(X)-D(2H)=(1-o(1))D(X)\)。剩余背景在所有所选 \(I_{y+1}\) 内，且与全部辅助点无冲突。它们的并给出一份实际宿主，其对应前缀均有 \((1-o(1))D(X)\) 点，并在所有所选的真实非跳点上读出单位点割 1。这个共宿主版本没有断言假原子的统一加权总量发散。

## 有限核验

下列代码复核 \(n=55\) 是一个真实非跳点，以及两步路径能装入一份真实独立集。它同时在四个模 73 根上核对路径的内部不交及层间安全。后一个小布局只检验路径几何，不需要穷举其整数区间的极值容量。

```python
from functools import cache
from itertools import combinations, permutations
from math import isqrt

def edge(x, y):
    d = abs(x - y)
    return d > 0 and isqrt(d) ** 2 == d

n = 55
masks = [sum(1 << j for j in range(n) if edge(i, j)) for i in range(n)]

@cache
def capacity(mask):
    if not mask:
        return 0
    i = max((j for j in range(n) if mask >> j & 1),
            key=lambda j: (mask & masks[j]).bit_count())
    rest = mask ^ (1 << i)
    return max(capacity(rest), 1 + capacity(rest & ~masks[i]))

assert capacity((1 << 54) - 1) == capacity((1 << 55) - 1) == 15
single = (0, 17, 54)
assert all(not edge(x, y) for x, y in combinations(single, 2))
assert all(edge(y - 1, x) for x, y in zip(single, single[1:]))

roots = (148, 294, 440, 586)
assert all(r % 73 == 2 and r % 2 == 0 for r in roots)
residue_squares = {r * r % 73 for r in range(73)}
assert all(k % 73 not in residue_squares for k in (5, 10, 15, 20, -5, -10, -15, -20))
target = sum(r * r + 1 for r in roots)
used = {0, target}
paths = []
for order in permutations(roots):
    path = [0]
    for r in order:
        path.append(path[-1] + r * r + 1)
    middle = path[1:-1]
    if any(x in used or any(edge(x, y) for y in used) for x in middle):
        continue
    assert all(not edge(x, y) for x, y in combinations(middle, 2))
    assert all(edge(y - 1, x) for x, y in zip(path, path[1:]))
    used.update(middle)
    paths.append(path)
assert len(paths) == 4
print(n, len(paths))
```
