# 可比互素平方步长的整数网格

令 \(I_n=\{0,\ldots,n-1\}\)，\(G_n\) 为 \(I_n\) 上的正平方差图，\(D(n)=\alpha(G_n)\)。给定 \((p,q)\)，把矩形格点 \((x,y)\in I_n\times I_m\) 编码为
\[
 \Phi(x,y)=p^2x+q^2y.
\]
混合差是两个坐标都改变时产生的整数差。已有的单轴伸缩可取 \(p=1\)，另有任意维数的可比伸缩。在二维情形，可比且互素的两个步长可以用更小的根实现。 [单轴及任意维数的构造](polynomial-cartesian-dilation.md)

## 可比根的多项式上界

**定理。** 设 \(n,m\ge2\)，记 \(S=\sqrt{n+4m}\)。对每个素数 \(p>60mS\)，令 \(H=\lceil56mS\rceil\)。在 \(p+1,\ldots,p+H\) 中至少一半的 \(q\) 满足
\[
 |ap^2+bq^2|\text{ 既非零也非平方}
 \qquad(0<|a|<n,\ 0<|b|<m).
 \tag{1}
\]
这些 \(q\) 都满足 \(p<q<2p\) 且 \(\gcd(p,q)=1\)。由 Bertrand 定理可取 \(p,q\ll m\sqrt{n+m}\)。交换两轴后，可将这里的 \(m\) 换为 \(\min(n,m)\)。相应整数像在宽度 \(O((n+m)^2\min(n,m)^2)\) 的区间内。对于 \(n=m\)，两个根均可取 \(O(m^{3/2})\)，占用的区间宽度至多 \(O(m^4)\)。

**证明。** 若 (1) 失败，必要时同时改变 \(a,b\) 的符号，写成
\[
 r^2=ap^2+bq^2,\qquad r\ge0.
\]
此时 \(r<pS\)。因 \(q\) 模 \(p^2\) 可逆，且 \(p\nmid b\)，有
\[
 r\equiv s q\pmod{p^2},\qquad s^2\equiv b\pmod{p^2}.
 \tag{2}
\]
每个 \(b\) 至多有两个这样的根 \(s\)。事实上，若 \(s_0\) 为一个根，则 \(p^2\mid(s-s_0)(s+s_0)\)。因 \(p\) 为奇素数且 \(p\nmid s_0\)，两个因子不能均被 \(p\) 整除，故 \(s\equiv\pm s_0\pmod{p^2}\)。

若 \(b=t^2>0\)，模根只能为 \(\pm t\)。由 \(r<pS\)、\(q<2p\) 及 \(t<\sqrt m\)，有 \(|r\mp tq|<2pS<p^2\)。与 (2) 合用强制 \(r=\pm tq\)，从而 \(a=0\)，与混合差的要求矛盾。

若 \(b<0\)，或 \(b>0\) 但不是平方，固定一个可用根 \(s\)。对 \((q,r)\) 应用下列二维格：
\[
 \Lambda_s=\{(u,v/S):u,v\in\mathbb Z,\ v\equiv su\pmod{p^2}\},
 \qquad \Delta=\det\Lambda_s=p^2/S.
\]
格中任一非零向量满足 \(p^2\mid v^2-bu^2\)。当 \(b<0\) 时，此整数严格为正。当 \(b\) 是正非平方时，\(v^2=bu^2\) 只有零整数解。两种情形均有
\[
 p^2\le |v^2-bu^2|
          \le v^2+|b|u^2
          \le S^2\|(u,v/S)\|^2.
\]
故最短非零格向量的长度 \(\lambda\) 至少为 \(p/S\)。

所有候选 \((q,r/S)\) 落在边长 \(p\) 的矩形内，其直径 \(L\le\sqrt2\,p\)。若矩形内只有至多一个格点，计数已足够。否则 \(\lambda\le L\)。最短向量是本原的，可扩成格的一组基。因此沿它方向的一条格线上，相邻格点距离为 \(\lambda\)，相邻平行格线距离为 \(\Delta/\lambda\)。矩形内格点数至多
\[
 (1+L/\lambda)(1+L\lambda/\Delta)
 \le 1+(\sqrt2+4)S
 \le 7S.
\]
每个 \(b\) 至多两个格，非零 \(b\) 有 \(2(m-1)\) 个，故坏 \(q\) 数小于 \(28mS\)。这里按格点计数可能重复计到某个 \(q\)，用作坏 \(q\) 数的上界正合适。由 \(H\ge56mS\) 和 \(p>H\)，至少一半所选 \(q\) 合格。证毕。

## Cartesian 图与选点密度

式 (1) 排除混合重像及混合平方边。只有一轴改变时，差乘以 \(p^2\) 或 \(q^2\)，平方差条件与该轴原图完全等价。因此 \(\Phi\) 给出 \(G_n\square G_m\) 到整数像的精确平方差图同构。

这个图总有比独立乘积更多的一般选点保证。假设 \(n\ge m\)，令 \(B\subseteq I_n\) 为极值集，\(L=2n-1\)。取
\[
 C_t=\{(x,y)\in I_n\times I_m:x+y-t\bmod L\in B\}.
\]
同一行或列中两点的有符号坐标差，与对应两点在 \(B\) 中的有符号差同余模 \(L\)，且都属于 \([-(n-1),n-1]\)，所以两差相等。每条轴平行格线上的选择无平方差，而不同轴同时改变时已经由 (1) 排除平方差。对全部 \(t\bmod L\) 取平均得某个 \(t\) 满足
\[
 |\Phi(C_t)|=|C_t|\ge \frac{nmD(n)}{2n-1}.
\]
在方形网格上，这个值是 \(\Omega(mD(m))\)。因此即使两根互素且可比，一律要求实际网格独立数至多 \(m^{o(1)}D(m)^2\) 也会失败，已知 \(D(m)\ll m^{1-\kappa}\) 给出固定幂的差距。这个结论针对具体的稀疏整数网格。证明选取的两根为 \(m^{3/2}\) 量级，使 \(m^2\) 个格点散布在 \(m^4\) 量级的区间内。两根约为 \(\sqrt m\) 时，编码宽度约为 \(m^2\)，这时上述坏根计数尚无法判定混合边约束有多强。 [固定幂节省的正式声明](https://github.com/openai/math/blob/main/lean/docs/182.md) · [区间行列切片的局限](fibre-upper-bound.md)

## 有限证书

取 \(m=n=8\)、\(p=11\)、\(q=15\)。遍历 \(a,b\in\{-7,\ldots,-1,1,\ldots,7\}\) 的全部 \(196\) 个有向混合差，绝对值有 \(98\) 种，最小 \(17\)、最大 \(2422\)，无零或平方。对应 \(64\) 个格点全部是不同的整数，真平方边恰为 \(176\) 条轴平行边。四个互不相交的相邻点对给出 \(D(8)\le4\)，而 \(B=\{0,2,5,7\}\) 达到这个界。上面的平移取 \(t=5\) 得到 \(22>D(8)^2\) 个无平方差点。可用下列整数穷举复核：

```python
from itertools import combinations, product
from math import isqrt

m, p, q = 8, 11, 15
steps = [d for d in range(1 - m, m) if d]
values = [abs(p*p*a + q*q*b) for a, b in product(steps, repeat=2)]
assert (len(values), len(set(values)), min(values), max(values)) == (196, 98, 17, 2422)
assert all(isqrt(value)**2 != value for value in values)

points = [(x, y, p*p*x + q*q*y) for x, y in product(range(m), repeat=2)]
assert len({z for _, _, z in points}) == 64
edge_count = 0
for (x, y, z), (u, v, w) in combinations(points, 2):
    delta = abs(z-w)
    axis = (x == u and abs(y-v) in {1, 4}) or (y == v and abs(x-u) in {1, 4})
    assert (isqrt(delta)**2 == delta) == axis
    edge_count += axis
assert edge_count == 176

B = {0, 2, 5, 7}
selected = [z for x, y, z in points if (x+y-5) % 15 in B]
assert len(selected) == 22
assert all(isqrt(abs(z-w))**2 != abs(z-w) for z, w in combinations(selected, 2))
```
