# 二进尺度上的中点宽度菜单与单点占用上界

记 \(F(m)=\log D(2^m)\)、\(g(m)=F(m)/(m\log 2)\)，其中 \(m\ge1\) 为整数。令 \(b=\limsup_{m\to\infty}g(m)\)。区间分块给出
\[
0\le F(m+1)-F(m)\le \log 2 .
\]
因此 \(g\) 的相对尺度变动至多为 \(|y-x|/\max(x,y)\)。原函数的上、下指数可直接由 \(g(m)\) 求出。固定 \(0<\kappa<1\)，取 \(r_m=m^{1-\kappa}\)。以下只在二进真实尺度上核验端点，且异常中心可按其实际稀疏程度收费。[原收缩宽度的连续判据](shrinking-width-midpoint-crossing-budget.md)

## 单点占用与有限跨谷不等式

对每个充分大的整数 \(m\)，任取非空有限整数宽度菜单
\[
K_m\subseteq [r_m,2r_m]\cap\mathbb Z,\qquad B_m=|K_m|.
\]
允许看过真实容量再选菜单。设
\[
B_{\mathrm{loc}}(m)=\min_{\substack{|v-m|\le4r_m\\v\text{ 整数}}} B_v .
\]
在足够晚的区域内可定义转移 \(P\)。先均匀取 \(k\in K_m\)，再以概率 \((m-k)/(2m),(m+k)/(2m)\) 分别到 \(m-k,m+k\)。

对任意有界实函数 \(G\)，若在 \([T,Y)\) 上有 \(G(m)\le PG(m)+e_m\)，其中 \(e_m\ge0\)，则对其中的起点 \(x>T\) 有
\[
 G(x)\le \max_{Y\le v\le Y+2r_Y} G(v)
      +\operatorname{osc}(G)\frac{T}{x}
      +e_x+C_\kappa\sum_{T\le m<Y}\frac{m e_m}{r_m B_{\mathrm{loc}}(m)} .
\tag{1}
\]
上端最大值取整数。若菜单不是均匀分布，仍可将 \(1/B_m\) 解释为选中任一指定宽度的最大概率的上界。

**证明。** 在早期状态用固定合法宽度补上核，可以在 \(m=1\) 停留。对任一固定 \(z>0\)，定义 \(V_z(m)=\min(1,z/m)\)。函数 \(z/m\) 在每一种宽度下都满足准确的调和等式
\[
\frac{m-k}{2m}\frac z{m-k}+\frac{m+k}{2m}\frac z{m+k}=\frac zm.
\]
在一个宽度的转移下，折点处的损失还可精确写成
\[
V_z(m)-P_kV_z(m)=\frac{(k-|z-m|)_+}{2m}.
\tag{2}
\]
当 \(m\le z\) 时，只需计从 \(m+k\) 越过折点的损失。\(m\ge z\) 时，用调和等式后只需计 \(m-k\) 越回折点的损失。这也检验了折点和等号边界。

固定大整数 \(i\)。整个区间 \([i-4r_i,i+4r_i]\) 内有 \(m\asymp i\) 和 \(r_m\asymp r_i\)。用绝对常数个长 \(r_i/8\) 的区间覆盖，并在每个区间中点选一个 \(z\)。式 (2) 给出该小区间每次访问的势损失 \(\gg_\kappa r_i/i\)。由于 \(0\le V_z\le1\)，对访问时间望远镜求和，每个小区间的期望访问次数至多 \(O_\kappa(i/r_i)\)。从任意起点出发这一界都成立，也允许停止后不再计数。

若一步可从 \(v\) 到 \(i\)，则 \(|v-i|\le 2r_v\)。当 \(i\) 充分大时，这给 \(v/i\to1\) 一致成立，并给 \(|v-i|\le4r_i\)。每个前驱 \(v\) 只有一种宽度和一个符号可走到 \(i\)，故其概率至多 \(1/B_{\mathrm{loc}}(i)\)。按所有时间对前驱访问求和，得到
\[
\sum_{\ell\ge1}\mathbb P_x(X_\ell=i)
     \ll_\kappa \frac{i}{r_i B_{\mathrm{loc}}(i)} .
\tag{3}
\]

现在在第一次降到 \(T\) 以下或达到 \(Y\) 时停。有限集合 \([T,Y)\) 中，每个状态都有至少 \(1/2\) 的概率选择正位移，每个正位移至少是一个整数。故停止几乎处处有限。调和函数 \(1/m\) 给出跌破 \(T\) 的概率至多 \(T/x\)。向上越过 \(Y\) 的超出量至多 \(2r_Y\)，因为 \(r_m\) 递增。逐步应用 \(G\le PG+e\)，在停止时间取期望，再用 (3) 支付第零步之外的各项，得 (1)。

## 只用真实整数容量的求和条件

定义每个中心的平均带符号缺损及其上指数带截断
\[
 \Delta_m=
 \mathbf1_{\{g(m)>b-\nu\}}\left[
 \frac1{B_m}\sum_{k\in K_m}
   \log\!\left(\frac{D(2^m)^2}{D(2^{m-k})D(2^{m+k})}\right)
                         \right]_+,\qquad \nu>0.
\]
**定理。** 如果
\[
             \sum_{m\gg1}\frac{\Delta_m}{r_m B_{\mathrm{loc}}(m)}<\infty ,
\tag{4}
\]
则原增长指数存在。

对 \(G=\max(g,b-\nu)\)，转移概率的因子 \(m\pm k\) 与端点 \(g(m\pm k)\) 的分母抵消，故可用 \(e_m=\Delta_m/(2m\log 2)\)。假设 \(g\) 振荡。每个任意晚的高点或低点都有一段长度可比于其指标的高值区间或低值区间，这是 \(F\) 的相邻斜率界给出的。式 (4) 允许从晚期高值区间内选 \(x\) 使 \(e_x\) 很小。否则该区间 \(\asymp x\) 项均有 \(\Delta_m\gg m\)，而 \(B_{\mathrm{loc}}(m)\le 2r_m+1\)，对应尾和至少为 \(\gg x^{2\kappa}\)。先选 \(T\) 使式 (4) 尾部很小，再取 \(x/T\) 很大的高点，最后取更晚的低值区间开端 \(Y\)。因为 \(r_Y=o(Y)\)，式 (1) 中全部向上终点均落进低值区间。这与 (1) 矛盾。对截断 \(G\) 的收敛推出 \(g\) 收敛，因为两者的上极限均为 \(b>b-\nu\)。再由相邻二进尺度之间的单调性，得到原整数区间上的极限。

式 (4) 尤其给出以下两种可用形式。

- 取 \(0<\kappa<1/2\) 和 \(\kappa<\tau<1-\kappa\)。若每个高中心能找到至少 \(m^\tau\) 个整数宽度，各自的容量分式均不超过一个统一常数，而其他中心用完整菜单，则 (4) 成立。所需宽度的比例 \(m^{\tau-(1-\kappa)}\) 可以趋于零，无需公共宽度。
- 若菜单大小仍至少为 \(m^\tau\)，则允许某些高中心的 \(\Delta_m\) 无界。例如，若坏中心在每个指标区间 \([2^j,2^{j+1})\) 中至多 \(O(2^{\sigma j})\) 个，在其上只有 \(\Delta_m=O(m^\eta)\)，其余中心的 \(\Delta_m=O(1)\)，当 \(\sigma+\eta<1+\tau-\kappa\) 时仍可推出收敛。证明按上述指标区间对式 (4) 的坏项求和。

这些形式只涉及实际整数容量。平均带符号缺损可以用统一底数的整数乘积比较，避免每项先取正部。与逐点控制的收缩宽度判据不同，这里允许少量中心有很大正缺损，代价是每个中心须有一张足够大的候选宽度菜单。尚未证明真实 \(D\) 有这样的可求和预算。

## 有限算术接口

若 \(k\) 为偶数，以 \(R=2^k\) 切分 \(I_{2^m}\) 的一份真极值集 \(A\)。模 \(R\) 的纤维占位记为 \(f_j\)，令 \(S=|A|\) 和 \(Z_k=S^{-1}\sum_j f_j^2\)。因为 \(R\) 是平方，逐纤维除去 \(R\) 后仍无平方差，故
\[
        D(2^{m-k})\ge Z_k.
\]
若另有对所有输入统一有效的整数放大因子 \(C_k\)，即 \(D(2^k N)\ge C_k D(N)\)，则对真实缺损分式有
\[
             \frac{D(2^m)^2}{D(2^{m-k})D(2^{m+k})}
                    \le \frac{S}{C_k Z_k}.
\tag{5}
\]
可以用真实同一极值集上多个模 \(2^k\) 的碰撞量与已知放大证书去检验菜单条件。这里的 \(Z_k\) 是实际碰撞量，单靠粗分块只能给 \(Z_k\ge S/2^k\)，这一粗界不足以应用判据。

## 有限复算

在项目根目录提取下段送入 \(\texttt{python -B -}\)。折点恒等式、活跃转移和所有容量分式均使用有理数。有限复算通过 4,610 个折点恒等式、180 个占用预算及 3 个真实整数碰撞比较。容量计算至 \(D(64)=16\)。渐近结论来自上面的证明。

```python
import sys
from collections import Counter
from fractions import Fraction as Q
from math import isqrt

sys.path.insert(0, "work")
from check_first_square_capacity_increment import clique_search


def potential(z, m):
    return min(1, z / m)


checked_kinks = 0
for m in range(4, 36):
    for k in range(1, m // 3 + 1):
        for twice_z in range(2 * (m - k - 1), 2 * (m + k + 2)):
            if twice_z <= 0:
                continue
            z = Q(twice_z, 2)
            drop = (potential(z, m)
                    - Q(m - k, 2 * m) * potential(z, m - k)
                    - Q(m + k, 2 * m) * potential(z, m + k))
            assert drop == max(0, k - abs(z - m)) / (2 * m)
            checked_kinks += 1


def transitions(m):
    r = isqrt(m)
    menu = [k for k in range(r, 2 * r + 1) if (k + m) % 3]
    result = {}
    for k in menu:
        result[m - k] = Q(m - k, 2 * m * len(menu))
        result[m + k] = Q(m + k, 2 * m * len(menu))
    assert sum(result.values()) == 1
    return result


active = range(20, 50)
trans = {m: transitions(m) for m in active}
checked_occupations = 0
for source in (21, 26, 31, 36, 41, 46):
    dist = Counter({source: Q(1)})
    visits = Counter()
    arrivals = Counter()
    for _ in range(64):
        visits.update(dist)
        following = Counter()
        for m, weight in dist.items():
            for j, probability in trans[m].items():
                if j in active:
                    following[j] += weight * probability
        arrivals.update(following)
        dist = following
    for j in active:
        z = Q(j)
        budget = sum(
            visits[m] * (potential(z, m)
                         - sum(q * potential(z, v) for v, q in trans[m].items()))
            for m in active
        )
        assert 0 <= budget <= potential(z, source)
        predecessors = [m for m in active if j in trans[m]]
        upper = sum(
            trans[m][j] / (1 - sum(q * potential(Q(m), v) for v, q in trans[m].items()))
            for m in predecessors
        )
        assert arrivals[j] <= upper
        checked_occupations += 1

adj, cliques, exists = clique_search(64)
d = [0, 1]
for n in range(2, 65):
    mask = (1 << n) - 1
    compatible = bool(adj[0] & (1 << (n - 1)))
    d.append(d[-1] + int(compatible and exists(mask & adj[0] & adj[n - 1], d[-1] - 1)))

for n in (4, 8, 16):
    k = 2
    ratio = 1 << k
    packed = next(cliques((1 << n) - 1, d[n]))
    points = [x for x in range(n) if packed & (1 << x)]
    fibres = Counter(x % ratio for x in points)
    collision = Q(sum(size * size for size in fibres.values()), len(points))
    assert collision <= d[n // ratio]
    assert d[n * ratio] >= 2 * d[n]
    assert Q(d[n] ** 2, d[n // ratio] * d[n * ratio]) <= Q(d[n], 2 * collision)

print(checked_kinks, checked_occupations, [d[1 << m] for m in range(7)])
```
