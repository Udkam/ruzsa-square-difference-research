# 平方伸缩三元组的全根打包

设 \(I_N=\{0,\ldots,N-1\}\)，\(N\ge2\)，\(A\subseteq I_N\)，\(M=|A|\)。记
\[
 L=\max_{1\le d<N}\tau(d),
\]
其中 \(\tau(d)\) 是正约数个数。以下界对任意实际整数集成立，因而也适用于无正平方差集。先保留所有可以出现的正根，再看跨根窗口之间的重叠。 

## 固定一个间距的有向图

对固定正整数 \(a\)，令两份 \(A\) 分别表示低端和高端。若 \(y-x=a r^2\) 对某个整数 \(r\ge1\) 成立，则从低端 \(x\) 向高端 \(y\) 连边。任意两个不同的高端 \(y<z\) 若有共同低端 \(x\)，就有
\[
 y-x=a r^2,\qquad z-x=a s^2,\qquad
 \frac{z-y}{a}=(s-r)(s+r).
\]
共同点存在时右端是正整数。每对正因子确定 \(r,s\)，继而确定 \(x\)，所以共同低端至多 \(L\) 个。交换高低端有同样结论。其中关键是从相同方向使用同一个间距系数 \(a\)。

设 \(d_a(x)\) 为低端度数，\(E_a=\sum_x d_a(x)\)。双计数高端点对，再用 Cauchy–Schwarz，得到
\[
 \sum_x d_a(x)^2\le E_a+L M(M-1),\qquad
 E_a^2\le M\bigl(E_a+LM(M-1)\bigr).
\]
因此
\[
 E_a\le M+\sqrt L\,M^{3/2},\qquad
 \sum_x d_a(x)^2\le B:=LM(M-1)+M+\sqrt L\,M^{3/2}.
 \tag{1}
\]
同样的平方和界适用于高端度数。标准约数估计给 \(L=N^{o(1)}\)：对固定 \(\varepsilon>0\)，充分大的素数 \(\ell\) 满足 \(j+1\le \ell^{\varepsilon j}\) 对每个 \(j\ge0\) 成立，其余有限多个素数各吸收一个常数，再乘起来即可。

## 所有根与固定相对位移的六点统计

令 \(F=\{0,a,b\}\)，其中 \(0<a<b\)。记
\[
 Y_F(r,x)=1_A(x)1_A(x+ar^2)1_A(x+br^2),\qquad
 t_F(x)=\sum_{r\ge1}Y_F(r,x).
\]
只要 \(Y_F(r,x)=1\)，前两点 \((x,x+ar^2)\) 唯一确定根与平移，且 \(br^2\le N-1\)。所以该形状的**全部**平方伸缩次数满足
\[
 \sum_x t_F(x)\le E_a,\qquad
 \sum_x t_F(x)^2\le B.                                      \tag{2}
\]
这里不要求根来自一个短区间。对 \(\{0,2,5\}\) 只用间距 \(2r^2\) 即足够。对二点形状，次数恰为 \(E_a\)，由 (1) 得到相同的次二次界。

给定另一个固定形状 \(G=\{0,a',b'\}\) 及任意固定整数位移 \(c\)，在区间外补零。两组根可以独立变化，由 (2) 及 Cauchy–Schwarz 得
\[
 \boxed{\quad
 \sum_{r,s\ge1}\sum_{x\in\mathbb Z}Y_F(r,x)Y_G(s,x+c)
 =\sum_x t_F(x)t_G(x+c)
 \le LM(M-1)+M+\sqrt L\,M^{3/2}.
 \quad}                                                       \tag{3}
\]
允许各形状单独限制根、平移或所在窗口，因为相应的计数逐点下降。只保留根不同、模板不同或六点互异的项，仍适用 (3)。六点互异时每项确实是六个不同占用指标的乘积。若分别固定两个形状中用来指定相对位移的点，那么对每个形状任选另一个点，按其方向使用 (1) 的低端或高端度数，得到同样的界。因而 (3) 也可用于任意两个指定位置重合的模板，而不局限于两个最左点。

对 \(F=G=\{0,2,5\}\)，不同模板至多共用一个点。若共用两点，其间距同时是 \(u r^2\) 和 \(v s^2\)，其中 \(u,v\in\{2,3,5\}\)。这三个数的平方类互异，故 \(u=v\)、\(r=s\)；而形状中实现这个间距的点对唯一，故平移也相同。对九对可能的重合位置分别应用 (3) 的位置版，得到所有不同模板的有序重叠对数至多 \(9B\)。将完全不限制相对位移的所有六点对计在一起，则由 (2) 直接得至多 \((M+\sqrt L\,M^{3/2})^2\) 对。

这给出了对真实无平方差集的定量约束。例如有 \(M\ll N^{1-\kappa}\) 时，单形状总次数 \(O(N^{o(1)}M^{3/2})\) 比只按每点至多 \(O(\sqrt N)\) 个根得到的上界节省一个固定幂。固定相对位移时，(3) 的 \(O(N^{o(1)}M^2)\) 也比逐点使用两个根的 \(O(MN)\) 上界节省固定幂。要由此约束 \(D(N)\) 的指数，仍需对真近极值集给出单个形状或可控形状族的次数下界。窗口里有许多三元组，单凭这一事实并不能保证一个固定形状有足够多的平方伸缩。 [固定幂上界的形式化范围](https://github.com/openai/math/blob/main/lean/docs/182.md) · [原问题的换尺度目标](conditioned-square-moments.md)

## 两个有限检验

在 \(I_{21}\) 内，\(A_1=\{0,2,5,8,20\}\) 恰有两份 \(\{0,2,5\}\) 的平方伸缩，根分别为 \(1,2\)，共有左端 \(0\)。\(A_2=\{0,8,13,15,18,20\}\) 的两份模板则互不相交，分别是 \((r,x)=(2,0),(1,13)\)，给 \(c=13\) 的六点项。两个整数集都无正平方差。以下复核遍历每个点对及全部允许的根、起点：

```python
from itertools import combinations
from math import isqrt

examples = [
    ({0, 2, 5, 8, 20}, {(1, 0), (2, 0)}, 0, {0}),
    ({0, 8, 13, 15, 18, 20}, {(2, 0), (1, 13)}, 13, set()),
]
for points, expected, shift, overlap in examples:
    assert all(
        isqrt(y - x)**2 != y - x for x, y in combinations(sorted(points), 2)
    )
    instances = {
        (r, x)
        for x in points
        for r in range(1, isqrt((20 - x) // 5) + 1)
        if {x + 2*r*r, x + 5*r*r} <= points
    }
    assert instances == expected
    pairs = [
        (r, s, x)
        for r, x in instances
        for s, y in instances
        if r != s and y - x == shift
    ]
    assert len(pairs) == (2 if shift == 0 else 1)
    for r, s, x in pairs:
        first = {x + j*r*r for j in (0, 2, 5)}
        second = {x + shift + j*s*s for j in (0, 2, 5)}
        assert first & second == overlap
```
