# 固定活度下两个端点的平方邻域能在哪些长度同时为空

研究笔记，2026-11-26。设 \(Z_n=Z_n(z)\) 是 \(I_n=[0,n)\cap\mathbb Z\) 上真实平方差图的独立多项式在固定 \(z>0\) 的值，写 \(L_n=\log Z_n,\ u_n=Z_{n+1}/Z_n-1\)。下文所有概率均取该 \(z\) 的硬核测度，各独立集的权重为 \(z^{|A|}\)。

对 \(t\ge1\)，在中段 \(J_t=\{1,\ldots,t-1\}\) 中抽一个独立集。记 \(E_t,F_t\) 分别为其避开左端点 \(0\)、右端点 \(t\) 全部平方邻点的事件。若 \(t\) 非平方，这两个事件同时发生恰好允许原样加入两个端点。记
\[
 K_t=z^2\mathbf1_{t\ \mathrm{非平方}}\Pr(E_t\cap F_t).
\]
两端对称，且 \(z\Pr(E_t)=u_{t-1}\)。按同时占据两端点的独立集计数得
\[
 u_t=(u_{t-1}+K_t)/(1+u_{t-1}),\qquad
 0\le K_t\le z u_{t-1},\qquad 0<u_t\le z.                             \tag{1}
\]
上界 \(K_t\le z u_{t-1}\) 用到联合空缺事件包含于单端空缺事件。[平方端点的准确递推](square-endpoint-reciprocity-and-activity-crossings.md)

## 每个大尺度中至少有多少长度能同时接受两个端点

**定理。** 存在只依赖 \(z\) 的正常数 \(c_z\)。对每个充分大的整数 \(X\)，在 \(X<t\le25X\) 至少有 \(c_zL_X\) 个非平方整数 \(t\)，每个都同时满足
\[
 \Pr(E_t\cap F_t)\ge c_z(L_X/X)^2,\qquad
 \Pr(F_t\mid E_t)\ge c_z L_X/X.                                        \tag{2}
\]
这里的长度计数与公共阈值均由同一个固定活度给出。特别地 \((1+z)^{D(X)}\le Z_X\)，所以长度个数也至少为常数乘 \(D(X)\)。

**任意长度段的有限估计。** 给定 \(0\le a<b,\ \delta>0\)，令 \(r\) 为 \(a<t\le b\) 中满足 \(K_t>\delta(u_{t-1}+\delta)\) 的整数个数。则
\[
 r\log(1+z+\delta)\ \ge\
 L_b-L_a-(b-a)\log(1+2\delta)-\log(1+z/\delta).                       \tag{3}
\]
在 (1) 的分子、分母中保留同一个 \(\delta\)，有精确等式
\[
 \log(1+u_{t-1})+\log\frac{u_t+\delta}{u_{t-1}+\delta}
 =\log\left(1+\frac{K_t+\delta u_{t-1}}{u_{t-1}+\delta}\right).
\]
在未计入 \(r\) 的位置，右端至多 \(\log(1+2\delta)\)。在全部位置用 \(K_t\le zu_{t-1}\)，右端至多 \(\log(1+z+\delta)\)。求和并用 \(0<u_t\le z\) 即得 (3)。

为应用 (3)，在模 25 取模 5 为 \(0,2\) 的十个剩余类。在不同类间，非零余差模 5 为 \(\pm2\)，或在模 25 上恰被 5 整除一次，因此两个方向均不可能是平方。每类内部乘 25 再平移保持平方差条件。独立选十份 \(I_X\) 中的任意独立集，得到 \(I_{25X}\) 中可由余类唯一还原的独立集，并保持权重乘积。因此对所有 \(z>0\) 及 \(X\ge1\) 有
\[
 Z_{25X}\ge Z_X^{10},\qquad L_{25X}\ge10L_X .
\]
迭代并用单调性得 \(L_X\gg_z X^\gamma\)，其中 \(\gamma=\log_{25}10>1/2\)。取 \(a=X,b=25X,\ \delta=L_X/(100X)\)。由 \(L_X\le X\log(1+z)\)，式 (3) 左侧的系数有界。右侧的时间长度项至多 \(48L_X/100\)，末项为 \(O_z(\log(2X))\)。故 \(r\gg_z L_X\)。这些位置同时满足 \(K_t>\delta^2\) 与 \(K_t/u_{t-1}>\delta\)，故 (2) 成立。

**固定左端点的共同宿主。** 还可用实际平方邻域给出所有前缀统一的对数误差。写 \(H=\{1,2,\ldots\}\setminus\{1,4,9,\ldots\}\)，令 \(\widehat Z_N\) 为 \(H\cap[1,N]\) 的独立配分函数。在两端反射后，固定长 \(N+1\) 窗口的左端点，计数即得
\[
 \widehat Z_N=Z_Nu_N/z,\qquad
 L_N-\log(1+Nz)\le\log\widehat Z_N\le L_N.                              \tag{4}
\]
下界来自 (1) 给出的 \(1/u_t\le1/u_{t-1}+1,\ u_0=z\)。逐项地，若 \(c_t=\mathbf1_{t\ \mathrm{非平方}}\Pr(F_t\mid E_t)\)，则
\(\widehat Z_t/\widehat Z_{t-1}=1+zc_t\)。由此 (4) 同时控制同一去平方宿主上全部条件端点概率乘积。因 \(L_N\gg_z N^\gamma\)，取第二次对数的误差为 \(O_z(N^{-\gamma}\log(2N))\)。

## 对所有预指定位置同时成立的平均对数损失

令 \(S\subset\mathbb Z\) 是至多 \(k\) 个要求保持平方邻域为空的位置，\(A\) 按 \(I_n\) 内的硬核测度取样。定义
\[
 V_n(S)=-\log\Pr\{\,|a-s|\ne q^2\text{ for all }a\in A,\ s\in S,\ q\ge1\,\}.
\]
这里可以令 \(S\) 位于窗口外侧，也可令它包含不能同时占据的两个位置，定义只要求避开指定邻域。对 \(1\le H'\le n/2\) 有
\[
 V_n(S)\le L_n-L_{n-H'}+CkL_n\bigl((H')^{-1}+n^{-1/2}\bigr).           \tag{5}
\]
常数 \(C\) 可取绝对常数。对全部 \(X\ge4,\ k\ge1\)，取 \(H'=\lfloor\sqrt X\rfloor\)，得到
\[
 \frac1X\sum_{X\le n<2X}\ \sup_{|S|\le k} V_n(S)
 \ \ll\ \frac{k L_X}{\sqrt X}.                                         \tag{6}
\]
上确界置于求和号之内，每个长度允许分别指定一组最不利位置。

**证明。** 对 \(m=n-H'\) 的硬核测度，把点的占用指示按从左到右的顺序记为 \(X_i\)。用自然对数熵定义
\[
 w_i=\mathcal H(X_i\mid X_0,\ldots,X_{i-1})+(\log z)\Pr(X_i=1).
\]
则 \(\sum w_i=L_m\)。对于给定前缀，其下一点的条件占用率 \(p\) 至多为 \(z/(1+z)\)。这是因为条件固定的已占邻点会将它排除，而在其余情形的剩余诱导图中仍有此上界。因此
\(-p\log p-(1-p)\log(1-p)+p\log z
=-\log(1-p)+p\log(z(1-p)/p)\ge0\)，用连续延拓处理 \(p=0\)。于是所有 \(w_i\ge0\)，包括 \(z<1\) 时。

对任意 \(W\subseteq I_m\)，熵链式法则及有限 Gibbs 变分公式给出
\(\sum_{i\in W}w_i\le\mathcal H(X_W)+(\log z)\mathbb E|A\cap W|\le\log Z_W\)。
末不等式可由边际分布与 \(W\) 上硬核测度之间的相对熵非负直接得到。取 \(W=I_m\setminus T\) 可知删去 \(T\) 所损失的 \(L_m\) 至多为 \(\sum_{i\in T}w_i\)。取长度 \(d\) 的区间，则其收费至多为 \(L_d\)，而 \(L_d\ll(d/m)^\gamma L_m\) 对 \(1\le d\le m\) 成立。这从 \(25\) 倍复制迭代至 \(25^jd\le m<25^{j+1}d\) 得到。

将整个 \(I_m\) 平移均匀的 \(h\in\{0,\ldots,H'-1\}\)，保持各点的原费用。固定 \(s\)，并写 \(d=|i-s|\)。对 \(d\le2H'\) 的点，\(|i+h-s|\) 为正平方的概率为 \(O((H')^{-1/2})\)。这些点集中在一个长 \(O(H')\) 的区间中，贡献至多 \(O(L_m(H'/n)^\gamma(H')^{-1/2})=O(L_m/\sqrt n)\)。对 \(d>2H'\) 的点，平方间距给出概率 \(O(1/H'+1/\sqrt d)\)。第一项求和为 \(O(L_m/H')\)。对 \(H'<u\le 2n\) 取二进环 \(u<d\le2u\)，第二项的贡献至多 \(O(L_m n^{-\gamma}u^{\gamma-1/2})\)。因 \(\gamma>1/2\)，这些项之和为 \(O(L_m/\sqrt n)\)。距离超过 \(2n\) 的点可直接用总费用 \(L_m\) 及 \(d^{-1/2}\le n^{-1/2}\) 处理。区间宽度超过 \(m\) 时同样直接截断为总费用。

对 \(s\in S\) 相加，存在一个平移，删去全部禁位损失的自由能至多为 (5) 最后一项。剩余位置全部在 \(I_n\)，其每个独立集都满足所求空缺，由 (5) 的自由能差定式即得结论。此处把保留指定点的极值集证明中的点计数换成了硬核熵费用。[指定位置的原极值集延拓界](fixed-pattern-extension.md)

最后，\(\sum_{X\le n<2X}(L_n-L_{n-H'})\le H'L_{2X}\)，分成两段并忽略跨段约束给 \(L_{2X}\le2L_X\)，从而得 (6)。应用于两个端点时，(6) 控制的是 \(-\log\Pr(E_t\cap F_t)\) 的平均。已知固定幂上界 \(D(X)\ll X^{1-c}\) 及 \(L_X\le D(X)\log(1+X\max(1,z))\) 给出 \(L_X/\sqrt X\ll_z X^{1/2-c}\log(2X)\)，小于逐一删去所有平方邻点所得 \(O_z(\sqrt X)\) 界。[固定幂上界的形式化声明](https://github.com/openai/math/blob/main/lean/docs/182.md)

两个统计量的精度仍不同。(2) 在 \(\gg_z L_X\) 个长度给出仅为幂次的概率代价。(6) 可以同时容许每个长度最不利的给定位置，但它给出的对数代价仍可为 \(X\) 的正幂。事实上，在 \(X\le t<2X\) 上对 \(\Pr(E_t\cap F_t)\le u_{t-1}/z\) 使用 Jensen 不等式，并用 \(u_{t-1}\ll_z\log(1+u_{t-1})\)，该平均对数代价又至少为 \(\log(X/L_X)-O_z(1)\)。目前两侧之间的差距仍容许 \(\log L_X/\log X\) 随尺度振荡。[带符号中点判据](a-fixed-proportional-midpoint-integral-criterion.md)

## 真实有限检验

取 \(z=1,\ a=2,\ b=50,\ \delta=1/16\)。精确独立集计数给 \(Z_2=3,\ Z_{50}=5751980\)。式 (3) 的实数下界大于 8，因而保证至少 9 个长度。实际对 \(3\le t\le50\) 的全部 48 个长度检查 \(K_t>\delta(u_{t-1}+\delta)\)，恰有 42 个达标，余下的是 \(4,9,16,25,36,49\)。用标准库递归校验如下。

```python
from fractions import Fraction
from functools import cache
from math import isqrt

width = 51
neighbors = [
    sum(1 << j for j in range(width)
        if j != i and isqrt(abs(i-j))**2 == abs(i-j))
    for i in range(width)
]

@cache
def partition(mask):
    if not mask:
        return 1
    pivot = max((i for i in range(width) if mask & (1 << i)),
                key=lambda i: (mask & neighbors[i]).bit_count())
    without = mask ^ (1 << pivot)
    return partition(without) + partition(without & ~neighbors[pivot])

Z = [partition((1 << n)-1) for n in range(width+1)]
delta = Fraction(1, 16)
good = []
for t in range(3, 51):
    u = Fraction(Z[t]-Z[t-1], Z[t-1])
    joint = Fraction(Z[t+1]-2*Z[t]+Z[t-1], Z[t-1])
    if joint > delta*(u+delta):
        good.append(t)
assert (Z[2], Z[50]) == (3, 5751980)
assert Fraction(Z[50], Z[2]) > Fraction(9,8)**48 * 17 * Fraction(33,16)**8
assert good == [t for t in range(3,51) if isqrt(t)**2 != t]
print(len(good))
```
