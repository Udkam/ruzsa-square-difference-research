# 单档平方宽度、例外中心的间隙与跨谷预算

记 \(D(n)\) 为 \([0,n)\cap\mathbb Z\) 的无非零平方差最大容量，\(F(j)=\log_2 D(2^j)\)，\(b=\limsup_{j\to\infty}F(j)/j\)。区间二分给出 \(0\le F(j+1)-F(j)\le1\)。固定 \(0<\kappa<1/2\)，令 \(r_j=\lfloor j^{1-\kappa}\rfloor\)，并令 \(K_j=2\mathbb Z\cap[r_j,2r_j]\)。以下只在充分大的 \(j\) 使用该菜单，此时 \(2r_j<j\)。偶数宽度使物理倍率 \(2^k\) 是平方。

已有的[单档中点判据](shrinking-width-midpoint-crossing-budget.md)使用尺度段的误差上确界。[逐点占用判据](dyadic-site-occupation-and-local-midpoint-menus.md)通过随机选取足够多的宽度，按例外中心的个数支付误差。这里利用真容量的相邻斜率界控制最优亏损，允许同时使用单档选择和坏中心。

## 有限不等式

给 \(\nu>0\)，取 \(c=\max(0,b-\nu)\)，定义
\[
 H(j)=\max(F(j),cj),\quad G(j)=H(j)/j,\quad
 A_j=\min_{k\in K_j}[2H(j)-H(j-k)-H(j+k)]_+.
\]
\(H\) 非降且是 \(1\)-Lipschitz 的。若 \(F(j)\le cj\)，则 \(A_j=0\)。若 \(F(j)>cj\)，则 \(A_j\) 至多为未截断真容量上对应的最小正亏损。

对每个足够大的二进指标 \(J=2^v\)，将整数区间 \([J,2J)\) 连续分为长度 \(\lfloor r_J/8\rfloor\) 的块 \(I\)，末块允许较短。记块族为 \(\mathcal I_J\)。对任意大整数 \(T<x<Y\)，有
\[
 G(x)\le \max_{Y\le j\le Y+2r_Y}G(j)+\frac{T}{x}
  + C_\kappa \sum_{J=2^v}\frac1{r_J}
      \sum_{I\in\mathcal I_J}\max_{j\in I\cap[T,Y)} A_j.                    \tag{1}
\]
空交集的最大值计为零。这个预算只看每小块的最高亏损，且完全允许随实际容量为每个中心确定性地选一个偶数宽度。

在每个 \(j\) 选择达到 \(A_j\) 的 \(k\)。取随机一步向 \(j-k,j+k\) 转移，概率分别为 \((j-k)/(2j),(j+k)/(2j)\)。则 \(G(j)\le PG(j)+A_j/(2j)\)。停在第一次降至 \(T\) 以下或到达 \(Y\) 以上时。在有限活动区间，向右概率每步至少 \(1/2\)，故停止几乎处处有限。函数 \(1/j\) 对每档宽度准确调和，故向左停止的概率至多 \(T/x\)。向右停止在 \([Y,Y+2r_Y]\) 内。

固定块 \(I\)，中点为 \(z\)，用势 \(V_z(j)=\min(1,z/j)\)。对任意宽度有 \(V_z(j)-P_kV_z(j)=(k-|j-z|)_+/(2j)\)，见[折点恒等式](dyadic-site-occupation-and-local-midpoint-menus.md#单点占用与有限跨谷不等式)。在 \(j\in I\) 上，\(|j-z|\le r_J/16\) 且 \(k\ge r_j\ge r_J\)，所以每访该块势下降至少 \(r_J/(8J)\)。从任意起点的期望访问数至多 \(8J/r_J\)，由非负势望远镜求和得出，包括第零步。支付每次至多 \(\max_{I\cap[T,Y)} A_j/(2J)\) 后得到 (1)。

## 单档宽度容许坏中心

优化后的亏损满足
\[
 0\le A_j\le2r_j,\qquad |A_{j+1}-A_j|\le6.                                 \tag{2}
\]
第一式由 \(H\) 的单调及斜率界。两个相邻 \(K_j\) 的两端分别为最小允许偶数和 \(2r_j\)，各自改变至多二。任意旧宽度可在新菜单中找到距离至多二的宽度，反向也成立。对中心移一格、宽度移动 \(s\) 格的亏损差，其绝对值至多 \(2+|1-s|+|1+s|\le6\)。取正部和最小值保留该界。

设 \(C_0\ge0\)，设 \(B\) 包含全部 \(A_j>C_0\) 的充分大中心。把块 \(I\) 两端各扩张 \(r_J\)，得 \(I^+\)。对每个块成立
\[
 \max_{j\in I} A_j\le C_0+12|B\cap I^+|.                                    \tag{3}
\]
若左端超出 \(C_0\) 的量为 \(t>0\)，取达到最大值的 \(m\)。由 (2)，所有距 \(m\) 至多 \(\lfloor t/12\rfloor\) 的整数均有 \(A_j>C_0\)。在 \([J,2J)\) 上有 \(t\le4r_J+2\)，故它们都在 \(I^+\) 中，且至少有 \(t/12\) 个。只需从足够晚的 \(J\) 起求和。

同一 \(J\) 的块扩张后重叠数一致有界。一个中心也只会落入常数个 \([J-r_J,2J+r_J]\)，在里面 \(r_j\asymp r_J\)。因此 (1) 的全程误差尾部由
\[
 O_\kappa\!\left(C_0\sum_{J\ge T/2,\ J=2^v}\frac{J}{r_J^2}
                     +\sum_{j\in B,\ j\ge T/4}\frac1{r_j}\right)             \tag{4}
\]
控制。第一项在 \(\kappa<1/2\) 时趋零。若 \(C_0=0\)，则对全部 \(0<\kappa<1\) 都没有第一项。

所以**只需在上指数带的每个非例外中心找到一个偶数宽度**，使
\[
  D(2^j)^2\le C D(2^{j-k})D(2^{j+k}),\qquad C\ge1,                           \tag{5}
\]
而例外中心满足 \(\sum_{j\in B}j^{\kappa-1}<\infty\)，即可推出原指数收敛。在 (4) 中用 \(C_0=\log_2 C\)。例如每个 \([J,2J)\) 有 \(O(J^{1-\kappa-\epsilon})\) 个例外便足够。证明只需在任意晚的高点 \(x\) 后选低谷 \(Y\gg x\)，使 \([Y,Y+2r_Y]\) 全部偏低，再令 \(T\) 足够大且 \(T/x\) 足够小。若上下指数不同，这种低区间存在，因为相邻斜率界给 \(|F(i)/i-F(j)/j|\le|i-j|/\max(i,j)\)。此时 (1) 与 (4) 矛盾。二进尺度与原全尺度之间用单调夹逼。

## 允许好中心的密度趋零

设 \(\mathcal G\) 是一张无界的中心表。在这些中心内，只需处于上指数带者有一档 (5)。令 \(d(j,\mathcal G)=\min_{i\in\mathcal G}|j-i|\)，所有指标均从充分晚处开始。式 (2) 给 \(A_j\le C_0+6d(j,\mathcal G)\)。另有 \(A_j\le2r_j\)，所以 (1) 证明另一个充分条件
\[
 \sum_{J=2^v}\ \,\sum_{I\in\mathcal I_J}
    \min\!\left(1,\frac{\max_{j\in I} d(j,\mathcal G)}{r_J}\right)<\infty .  \tag{6}
\]
若每个 \(j\) 到 \(\mathcal G\) 的距离是 \(O(j^{1-2\kappa}/(\log j)^{1+\delta})\)，其中 \(\delta>0\)，则第 \(J\) 壳的费用为 \(O((\log J)^{-1-\delta})\)，故 (6) 成立。好中心可取零密度的表，且不必为任何一个中心准备大量宽度。对不规则表，(6) 也允许个别壳的局部大洞，只要累计费用有限。

该结论把均匀占位证据的需求改成在这类较稀疏的中心表上构造实际整数比较。目前尚未在真 \(D\) 的上指数带证明 (5) 所要求的中心间距或例外预算。检验数据只能验证有限不等式及其算术接口，渐近结论仍依赖上述充分条件。

若真指数振荡，则对任何固定 \(C\ge1\) 和上指数带，令 \(B\) 为其中所有偶数宽度都不满足 (5) 的中心，必有 \(\sum_{j\in B} j^{\kappa-1}=\infty\)。每段从充分晚的高点到其后低值区间的跨谷，都会在 (4) 的对应有限壳中耗用一个有正下界的坏中心加权数。取 \(T\) 为 \(x\) 的一个充分小固定比例，就能使退出误差小于高低差。常数费用项随 \(x\to\infty\) 消失。

## 有限复算

实际 \((D(2),D(4),\ldots,D(64))=(1,2,4,7,10,16)\)。在 \(j=3,4\) 的可用偶数宽度 \(k=2\)，未截断乘法比值分别为 \(8/5,49/32\)。在截断斜率 \(c=3/5\) 下，两比值的五次方为 \(4096/3125,282475249/67108864\)。两个有限中心都无法达到常数 \(C=1\)。另以整数斜率样本检查 1,196 项相邻菜单与亏损、688 项坏点扩张计价、22,016 项折点降量、688 项有限访问上界。整数斜率样本只用于核验估计。

在项目根目录将以下代码送入 `python -B -`。容量递推检查两端点的新补图团，采用 [现有精确团搜索](../../work/check_first_square_capacity_increment.py)。

```python
import sys
from collections import Counter
from fractions import Fraction as Q

sys.path.insert(0, "work")
from check_first_square_capacity_increment import clique_search

def radius(j):
    return max(k for k in range(j + 1) if k**3 <= j*j)

def widths(j):
    r = radius(j)
    return range(r + r % 2, 2*r + 1, 2)

def deficit5(h, j, k):
    return max(0, 2*h[j] - h[j-k] - h[j+k])

def potential(z, j):
    return min(1, z / j)

adj, _, extendable = clique_search(64)
d = [0, 1]
for n in range(2, 65):
    common = ((1 << n) - 1) & adj[0] & adj[n-1]
    rise = bool(adj[0] & (1 << (n-1))) and extendable(common, d[-1] - 1)
    d.append(d[-1] + int(rise))
true_d = [d[1 << j] for j in range(1, 7)]
assert true_d == [1, 2, 4, 7, 10, 16]
w = {j: max(d[1 << j]**5, 2**(3*j)) for j in range(1, 7)}
test = {j: Q(w[j]**2, w[j-2]*w[j+2]) for j in (3, 4)}
assert test == {3: Q(4096, 3125), 4: Q(282475249, 67108864)}
assert [Q(d[1 << j]**2, d[1 << (j-2)]*d[1 << (j+2)]) for j in (3, 4)] == [Q(8, 5), Q(49, 32)]

# Synthetic integer slope profiles are used only for testing the deterministic estimates.
J = 128
r = radius(J)
ell = r // 8
blocks = [range(lo, min(lo + ell, 2*J)) for lo in range(J, 2*J, ell)]
hinges = visits_checked = charges = transitions_checked = 0
for stride in (9, 17, 38, 71):
    f = [0]
    for j in range(1, 510):
        f.append(f[-1] + int((j // stride + j % 7) % 7 >= 2 + j // (2*stride) % 4))
    h = [max(5*y, 3*j) for j, y in enumerate(f)]
    winner = {j: min(widths(j), key=lambda k: (deficit5(h, j, k), k)) for j in range(60, 360)}
    a = {j: Q(deficit5(h, j, k), 5) for j, k in winner.items()}
    for j in range(60, 359):
        assert abs(a[j+1] - a[j]) <= 6
        assert a[j] <= 2*radius(j)
        assert max(min(abs(k-l) for l in widths(j+1)) for k in widths(j)) <= 2
        assert max(min(abs(k-l) for l in widths(j)) for k in widths(j+1)) <= 2
        transitions_checked += 1
    for I in blocks:
        peak = max(a[j] for j in I)
        for baseline in (0, Q(1, 5), Q(6, 5), 3):
            ext = range(I.start-r, I.stop+r)
            assert peak <= baseline + 12*sum(a[j] > baseline for j in ext)
            charges += 1
        z = Q(I.start + I.stop - 1, 2)
        for j in range(J, 2*J):
            k = winner[j]
            p, q = Q(j-k, 2*j), Q(j+k, 2*j)
            drop = potential(z, j) - p*potential(z, j-k) - q*potential(z, j+k)
            assert drop == max(0, k - abs(j-z)) / (2*j)
            if j in I:
                assert drop >= Q(r, 8*J)
            hinges += 1
    for source in (129, 171, 220, 250):
        mass = Counter({source: Q(1)})
        visits = Counter()
        for _ in range(36):
            visits.update(mass)
            next_mass = Counter()
            for j, weight in mass.items():
                k = winner[j]
                for v in (j-k, j+k):
                    if J <= v < 2*J:
                        next_mass[v] += weight * Q(v, 2*j)
            mass = next_mass
        for I in blocks:
            assert sum(visits[j] for j in I) <= Q(8*J, r)
            visits_checked += 1
print(true_d, test)
print(transitions_checked, charges, hinges, visits_checked)
```
