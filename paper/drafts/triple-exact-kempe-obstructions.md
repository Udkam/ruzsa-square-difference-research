# 三个精确极值集的换色障碍

记 \(I_n=[0,n)\cap\mathbb Z\)，两个不同整数相差正平方时连边，\(D(n)\) 为 \(I_n\) 上的独立数。给三份合法集 \(A_0,A_1,A_2\) 定义逐点重数 \(m(x)=\sum_i 1_{A_i}(x)\)。一次双集更新至多改变其中两份集合，并保持中间状态合法。以下先固定 \(m\)。同一宿主上的两份精确极值集，每个对称差分量的两色点数相等，允许独立换色。三个模板的共同重数纤维却可能分成多个不可互达的部分。[两个精确解的分量交换](incompatible-optimal-prefix-profiles.md)

## 整数三棱柱的换色不变量

取三棱柱的上、下三角形分别为
\[
 (u_0,u_1,u_2)=(0,9,25),\qquad (v_0,v_1,v_2)=(1,10,26).
\]
实际整数平方边在每个三角形内为 \(9,16,25\)，跨三角形的边恰为 \(u_i v_i\)，长度均为一。其余跨边长度为 \(8,10,15,17,24,26\)，皆非平方。

若六点皆有重数一，三份合法集在这六点给出一个真三着色。记 \(\pi\) 为把每个上三角形顶点送往同色下三角形顶点的指标置换。它无不动点，两种可能恰是 \(\pi(i)=i+1\) 和 \(\pi(i)=i-1\bmod 3\)。固定第三种颜色后，剩下四点总构成一条四点路径，故合法着色的其余两色一经选定首点便唯一。一次双集更新只可能保留这四点的颜色，或交换它们的两个颜色名。因此 \(\pi\) 在一切双集更新下保持。六点以外可以有任意原有边或重数。只要在更新前后六点均有重数一，且第三份集合完全固定，结论就成立。三棱柱的两种颜色类在图重构理论中已知。这里使用的是实际平方边及三份真实独立集的占用重数。[Feghali、Johnson、Paulusma，Lemma 1](https://arxiv.org/abs/1503.03430)

## 三个不同平移窗的全区间精确例

在 \(I_{31}\) 与 \(I_{33}\) 上，独立数均为 \(10\)。取
\[
\begin{aligned}
 E_0&=\{5,8,13,15,18,20,23,28\},\\
 E_1&=\{6,11,14,16,19,21,24,29\},\\
 E_2&=\{8,13,15,18,20,23,28,30\}.
\end{aligned}
\]
则 \(A_i^\pm=E_i\cup\{u_i,v_{i\pm1}\}\) 均由十个真实无平方差点组成。所有重数逐点相同，三棱柱上的 \(\pi\) 互逆。更具体地，颜色 \(i\) 的两份候选均落在宽 \(31\) 的窗口 \((i-1)+I_{31}\) 内。三个不同平移窗的并是宽 \(33\) 的共同真实容量平台。两端三元组各自的三份集合皆相对于自己窗口及大公共区间精确。

这排除了从两个模板的分量换色到三个模板重数纤维的连通性推论。即使允许一步替换两份集合的任意多点，中间允许超出各自原窗口，甚至放宽集合基数，只要六点重数保持为一，两种末态仍不可达。没有用某一对已选分量交换次序来定义障碍。

独立有限核验从最右点选入或选出的精确递推算出 \(D(31)=D(32)=D(33)=10\)，并直接核对六份合法集、各自平移窗、两种重数及十二份三棱柱着色。以下可用标准库独立复算。

~~~python
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import isqrt

def edge(a, b):
    d = abs(a-b)
    return d > 0 and isqrt(d)**2 == d

neighbors = [sum(1 << j for j in range(i) if edge(i, j)) for i in range(33)]

@cache
def capacity(mask):
    if not mask:
        return 0
    i = mask.bit_length()-1
    without = mask ^ (1 << i)
    return max(capacity(without), 1+capacity(without & ~neighbors[i]))

assert [capacity((1 << n)-1) for n in (31, 32, 33)] == [10, 10, 10]
u, v = (0, 9, 25), (1, 10, 26)
fixed = (
    (5, 8, 13, 15, 18, 20, 23, 28),
    (6, 11, 14, 16, 19, 21, 24, 29),
    (8, 13, 15, 18, 20, 23, 28, 30),
)
trios = []
for sign in (-1, 1):
    sets = [set(seed) | {u[i], v[(i+sign) % 3]} for i, seed in enumerate(fixed)]
    for i, occupied in enumerate(sets):
        assert len(occupied) == 10 and occupied <= set(range(i-1, i+30))
        assert all(not edge(x, y) for x, y in combinations(occupied, 2))
    trios.append(Counter(x for occupied in sets for x in occupied))
assert trios[0] == trios[1]
points = u + v
edges = [(i,j) for i,j in combinations(range(6),2) if edge(points[i],points[j])]
expected = set(combinations(range(3),2)) | set(combinations(range(3,6),2))
assert set(edges) == expected | {(i,i+3) for i in range(3)}
colors = [c for c in product(range(3), repeat=6) if all(c[i] != c[j] for i,j in edges)]
phase = {c: tuple(c[3:].index(c[i]) for i in range(3)) for c in colors}
assert len(colors) == 12 and set(phase.values()) == {(1,2,0),(2,0,1)}
for a,b in product(colors, repeat=2):
    if any(tuple(x==i for x in a) == tuple(x==i for x in b) for i in range(3)):
        assert phase[a] == phase[b]
~~~

## 接近任意全区间精确极值集的指数个障碍

给定 \(H=H(N)\to\infty\)、\(H\le N\) 及任意精确 \(A\subset I_N\)。存在一个真实整数位置集 \(Z\subset I_N\)，其独立数是 \((1-o(1))D(N)\)，并且包含 \(k=H^{\sigma-o(1)}\) 个各自可独立选择两种末态的三棱柱，其中
\[
 \sigma=\frac{\log 2460}{\log 42025}.
\]
三份 \(Z\) 中精确极值集的共同重数纤维至少有 \(2^k\) 个由双集更新定义的连通分支。每份初始和结束极值与指定 \(A\) 均只相差 \(o(D(N))+O(k)\) 个点。若 \(H=o(N)\)，可进一步用一致放大 \(D(H)=o(D(N))\) 将总编辑数写为 \(o(D(N))\)。[一致放大](square-parts-and-dilations.md)

取 \(P\) 为越来越多的不同奇素数乘积，且 \(P=H^{o(1)}\)。可取满足 \(P\le \exp(\sqrt{\log H})\) 的最长起始素数乘积。令 \(Q=42025^j\) 为满足 \(27P^2Q\le H\) 的最大此类幂。取大小 \(2460^j\) 的模 \(Q\) 平方差自由字母表 \(\mathcal A\subset I_Q\)，其不同字母的两种有向差均非模 \(Q\) 平方。这个字母表由模 \(205^2\) 的 rank-zero 数位逐位串接得到。[模 \(205^2\) 数位的 Lean 验证](../../MathlibResearch/Transfer205.lean)

设 \(S=N-H\)。每个 \(a\in\mathcal A\) 在最后 \(H\) 个位置中放置六点
\[
 S+t+P^2\bigl(a+Q\{0,1,9,10,25,26\}\bigr),\qquad 0\le t<P .
\]
同一个 \(a\) 的所有距离同时乘了平方 \(P^2Q\)，所以其实际平方边恰为三棱柱。不同 \(a\) 的距离若为平方，约掉公平方 \(P^2\) 后，模 \(Q\) 看到的便是两个不同字母间的模平方差，矛盾。不同 \(a\) 对应的物理点也不重合。

全部新点同属 \(S+t\bmod P\)。从 \(A\) 移去 \(x-(S+t)\) 或 \((S+t)-x\) 是模 \(P\) 平方的点，模零算平方。均匀选 \(t\) 时，每个旧点被删的概率至多 \(2\prod_{p\mid P}(p+1)/(2p)=o(1)\)。取一次平移，剩下的 \(A'\) 大小至少 \((1-o(1))D(N)\)，与全部新点没有相等或平方边。令 \(Z\) 为 \(A'\) 和全部三棱柱位置的并。每份精确极值集必须取 \(A'\) 全部及每个三棱柱的两个点。把同一个 \(A'\) 交给三份集合，在每个三棱柱独立选同色配对方向。每份集合均有 \(|A'|+2k=\alpha_\square(Z)\) 点。背景重数为三，其他点重数为一。每个三棱柱上的不变量独立，给出 \(2^k\) 个分支。由 \(Q=H^{1-o(1)}\)，有 \(k=|\mathcal A|=H^{\sigma-o(1)}\)。

**固定删点与逐次删点不同。** 在任意两份此类状态之间，若 \(k_0\) 个三棱柱要切换方向，每条只允许双集更新的路径，必须在这些三棱柱中分别有至少一个位置曾改变原始重数。否则在那个三棱柱上，整个路径始终满足不变量的假设。由此得到累计受影响坐标或一个统一删点表的下界 \(k_0\)。所构造的不交三棱柱上，这个下界达到。把上三角形染为 \(0,1,2\)，下三角形初始为 \(1,2,0\)，目标为 \(2,0,1\)。暂移去下三角形最后一个点，然后将下三角形的第二个点从 \(2\) 改为 \(0\)，再将第一个点从 \(1\) 改为 \(2\)，最后把移去的点染为 \(1\) 放回。两次换色均只改两份集合，过程中保持所有平方边合法。可一次处理一个三棱柱，任何单个中间时刻的重数亏损至多一。统一删点费用的下界不能用来声称同时亏损同样多。

当 \(H=\lfloor N^{3/4}\rfloor\) 时，若全部方向同时要求更换，固定删点成本为 \(N^{3\sigma/4-o(1)}\)，超出 \(D(N)(H/N)^2\le N^{1/2}\) 一个固定幂。大尺度结论针对容量与真全区间只相差 \(o(D(N))\) 的受限宿主 \(Z\)。绝对亏损尚未达到原增长指数路线的薄端预算。完整区间的结论是上述有限真实容量平台。若拟从三对精确模板的两两换色得到共同相容方案，需要直接控制全局三色障碍，或者允许真正的三集联合更新。
