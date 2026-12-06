# 把真实平方边改为有限惩罚后，所有前缀上的压强与共同样本

固定 \(z>0\)。在 \(I_N=\{0,\ldots,N-1\}\) 上以正平方差为边，\(D(N)\) 是独立数，\(Z_N(z)\) 是独立集配分，\(L_N(z)=\log Z_N(z)\)。对每份任意点集 \(A\)，写 \(e(A)\) 为其中的无向平方边数。给定 \(\beta>0\)，定义
\[
 {\cal Z}_{N,\beta}(z)=\sum_{A\subseteq I_N}z^{|A|}e^{-\beta e(A)},
 \qquad {\cal F}_{N,\beta}(z)=\log{\cal Z}_{N,\beta}(z).
\]
该模型只对每条真实平方边付一次代价，所有有限点集均有正概率。以下比较逐长度成立，并给出跨多个区间拼接时的真实平方边下界。

## 固定惩罚保留两个增长指数

**定理 1。** 令 \(N\ge1,\ L=L_N(z),\ \Lambda=1+\log(Nz/L)\)。则
\[
 L\le {\cal F}_{N,\beta}(z)
 \le\sum_{j\ge0}L_N(ze^{-j\beta})
 \le L(1+\Lambda/\beta),\qquad
 {\cal F}_{N,\beta}(z)-L\le N\log(1+ze^{-\beta}).                     \tag{1}
\]
也可任选一部分平方边继续严格禁止，只把余下部分改为有限惩罚，两项上界仍成立。

**证明。** 对被计入的 \(A\)，按预先固定的排序，在其中先取一个极大独立集 \(I_0\)，从余下点中再取 \(I_1\)，依次至空。每个 \(I_j\) 的点在每个 \(I_i,\ i<j\) 中都有一个邻点；否则当时的 \(I_i\) 并非极大。所得见证边互异，因此 \(e(A)\ge\sum_j j|I_j|\)。严格禁止的边在 \(A\) 中本来就没有出现。完整列表唯一恢复 \(A\)，对列表放宽为各层独立任取合法集给出乘积上界。再用
\(L_N(ze^{-\beta s})\le\min(L,Nz e^{-\beta s})\)。此函数递减，且 \(L\le Nz\)，所以 \(j\ge1\) 的和至多为该上界从零到无穷的积分 \(L\Lambda/\beta\)。

只留下 \(I_0\) 时，每个 \(A\setminus I_0\) 点至少给出一条边。因此先对 \(I_0\) 按硬配分计数，再允许剩余的 \(N-|I_0|\) 个位置任意开关、每个付 \(e^{-\beta}\)，即得 (1) 最后一项。

对给定 \(z,\beta>0\)，从 \(D(N)\log(1+z)\le L_N(z)\le D(N)\log(1+N\max(1,z))\)、\(L_N(z)\ge\log(1+z)\)，可得
\[
 \log{\cal F}_{N,\beta}(z)=\log D(N)+O_{z,\beta}(\log\log(3N)).
\]
允许 \(\beta=\beta_N\) 随长度改变，只要 \(\log^+(1/\beta_N)=o(\log N)\)，仍在每个充分大的 \(N\) 上保住同一对指数。若需要比较压强的数值本身，已知任意 \(D(n)\gg n^\gamma\) 的统一下界即可用另一项：取 \(\beta_N=(1-\gamma+\epsilon)\log N,\ \epsilon>0\)，则
\[
 \sup_{1\le n\le N}
 \frac{{\cal F}_{n,\beta_N}(z)-L_n(z)}{L_n(z)}
 \ll_z N^{-\epsilon}.
\]
常数也可依赖该幂下界及 \(\epsilon,\gamma\)。这里所有前缀用同一个由最大长度选取的惩罚，利用 \(n/L_n(z)\ll_z n^{1-\gamma}\)。

## 任意多个局部配分超过全局压强要付多少平方边

将 \(I_N\) 分成若干互不交的区间，各自在真实硬模型中按 \(z^{|A|}\) 独立抽取，令 \(V\) 为这些区间的 \(L\) 之和。设 \(p_x\) 是点 \(x\) 在其本区间的占据率。原样拼起来产生的平方冲突期望恰为
\[
 B=\sum_{\substack{x<y,\ y-x\ {\rm 为平方}\\x,y\ {\rm 在不同区间}}}p_xp_y .
\]
无论区间大小能否相比，每个区间均重新取其实际边际。此时
\[
                    V\le L+2\sqrt{L\Lambda B}.                          \tag{2}
\]
特别地，若在一列分割上 \(B/V=N^{o(1)}\) 或更小，即 \(B/V\le N^{o(1)}\)，则 \(L\ge V N^{-o(1)}\)。相反，一旦完全忽略交界得到的 \(V\) 明显大于 \(L\)，(2) 给出全部真实交界平方边的最低期望数。

**证明。** 保持块内严格合法，只对跨块平方边设有限惩罚。其配分等于 \(e^V\mathbb E e^{-\beta e(A)}\)。由 Jensen 不等式和 (1)，
\[
 V-\beta B\le \log(e^V\mathbb E e^{-\beta e(A)})
       \le L+L\Lambda/\beta.
\]
在 \(B>0\) 时取 \(\beta=\sqrt{L\Lambda/B}\)；若 \(B=0\) 则让 \(\beta\to\infty\)。为看清“或更小”的推论，写 \(v=L/V\)，则 \(1\le v+2\sqrt{v\Lambda B/V}\)。若 \(v<1/2\)，则 \(v\ge V/(16\Lambda B)\)。故上述假设足够。

从同一证明还得到一个不依赖区间选择的版本。任给 \(2^{I_N}\) 上的分布 \(\nu\)，令 \(V=\mathsf H(\nu)+(\log z)\mathbb E_\nu|A|\)，\(B=\mathbb E_\nu e(A)\)。有限 Gibbs 变分不等式用相对熵非负直接给出 \(V-\beta B\le{\cal F}_{N,\beta}\)，仍有 (2)。区间乘积分布的特长是 \(B\) 能完全由各旧窗口自己的单点边际算出。已知倍增拼接中高冲突概率与不交匹配的结论使用不同统计量。[倍增拼接的熵与平方匹配](entropy-dimension-and-square-interfaces.md)

**位移窗口内实际发生的损失。** 取 \(I_U\) 中两份独立硬核样本，将第二份移至 \(t+I_U\)，写 \(E_t\) 为两份之间的平方边数，\(B_t=\mathbb E E_t\)，\(m_U\) 为单块期望点数。对整数 \(2U\le t_0\le4U,\ C\sqrt U\le H\le U\)，其中 \(C\) 为充分大的绝对常数，有
\[
 \frac1H\sum_{t=t_0}^{t_0+H-1} B_t\asymp\frac{m_U^2}{\sqrt U}.
\]
事实上对任意 \(x,y\in I_U\)，\(t+y-x\) 遍历一个位于 \([U,6U]\) 的长 \(H\) 整数区间。其所含平方数为 \(\asymp H/\sqrt U\)，由两端的平方根相减及一个单位的取整误差直接得到。对 \(x,y\) 按实际单点边际 \(p_xp_y\) 求和即证。

由熵的次可加性，\(L_U(z)\le m_U\log(eUz/m_U)\)。这是对单点的二元熵上界求和并用凹性得到的；且 \(m_U\ge\Pr(A\ne\varnothing)\ge Uz/(1+Uz)\)。于是 \(m_U\gg_z L_U(z)/\log(2U)\)。另一方面，任意位移上第一块恰好为空的概率是 \(\exp(-L_U(z))\)，所以
\[
       -\log\mathbb E e^{-\beta E_t}\le L_U(z)
\]
甚至在完全禁止跨块平方边时也成立。对于固定 \(\beta>0\)，在上述**每一个**位移窗口都至少有一个 \(t\) 满足
\[
 \frac{\beta B_t}{L_U(z)}
       \gg_{z,\beta}\frac{D(U)}{\sqrt U(\log(2U))^2}.
\]
已知 \(D(U)\gg U^\gamma\) 对某个 \(\gamma>3/4\) 成立，故右侧按固定正幂增长。这展示了直接在真实平方图上用 Jensen 将交界指数矩替换成平均冲突数的代价。在这些位移，平均冲突数乘固定惩罚比实际对数配分损失大至少一个固定幂因子。上述均值结论保证每窗至少一个这样的位移，尚未确定所有位移的下尾概率。[超四分之三的真实构造](nested-interval-amplification.md)

## 从一份软样本同时保留所有足够充实的窗口

给 \(2^{I_N}\) 赋予上面有限惩罚的概率。对 \(x\in A\) 令 \(\deg_A(x)\) 为它在 \(A\) 中的平方邻点数。任意整数 \(d\ge1\) 有
\[
 \Pr\bigl(\exists x\in A:\deg_A(x)\ge d\bigr)\le Nz e^{-\beta d}.       \tag{3}
\]
因为给定除 \(x\) 外所有开关，若它有 \(s\) 个被占据的邻点，则其开与关的概率比为 \(ze^{-\beta s}\)。

更具体地，给定一个最大度至多 \(d\) 的实际样本 \(A\)，给其所有点独立赋连续均匀优先级，保留在自身及邻点中优先级最低的点，得到**同一份**无平方差集 \(T\subseteq A\)。任给预先指定的一族窗口 \(\mathcal W\)，对 \(\mathcal W\) 中的每个 \(W\)，有
\[
 \Pr\!\left(|T\cap W|<\frac{|A\cap W|}{2(d+1)}\ \middle|\ A\right)
 \le \exp\!\left[-\frac{(1/2-e^{-1})|A\cap W|}{(d+1)(d^2+1)}\right].   \tag{4}
\]
窗口也可以在固定 \(A\) 后、随机优先级产生前指定。若 \(|\mathcal W|\le N^c\)，\(z,\beta,c,P>0\) 固定，则联合两次抽样，以至少 \(1-O_{z,\beta,c,P}(N^{-P})\) 的概率，对所有 \(|A\cap W|\ge C_{z,\beta,c,P}(\log(2N))^4\) 的窗口同时有
\[
                     |T\cap W|\gg_{z,\beta,P}|A\cap W|/\log(2N).
\]
因此可以选择所有前缀、全部普通整数区间以及所有完全落在 \(I_N\) 的平方步长等差数列。不同单点数列仅需按其支撑各计一次，非退化数列的起点、步长和长度各只有 \(O(N)\) 种可能。

**证明 (4)。** 固定 \(A\)。每个 \(x\in A\cap W\) 被保留的概率为 \(1/(1+\deg_A(x))\)，令其和为 \(\mu\)。把 \(A\) 中图距离至多二的异点相连，最大度至多 \(d^2\)。用 \(k=d^2+1\) 色贪心着色。同色保留指示由互不相交的闭邻域内的优先级决定，因此相互独立。令 \(S_i\) 为第 \(i\) 色在 \(W\) 内的保留点数。Hölder 不等式给出
\[
 \mathbb E\exp(-\textstyle\sum_i S_i/k)
 \le\prod_i(\mathbb E e^{-S_i})^{1/k}
 \le \exp[-(1-e^{-1})\mu/k].
\]
对 \(\sum_i S_i<\mu/2\) 应用 Markov 不等式，且 \(\mu\ge |A\cap W|/(d+1)\)。在 (3) 中取 \(d\asymp_{z,\beta,P}\log(2N)\)，再对达到样本内点数阈值的窗口取并集，即得统一概率。

这里的窗口保留比例是相对于同一份软样本。大区间的软样本在给定短前缀中的占据量仍受该前缀之外的真实平方边影响，不能直接拿另一次独立抽样获得的小尺度压强替换。(2) 则明确列出这种替换需要控制的跨块平方边期望。它未给出对全部大尺度的 \(B/V\le N^{o(1)}\)。

## 真实平方图的有理数复核

以 \(z=1,\ \beta=\log2\)，将 \(I_{12}\) 分成两个长 6 的区间。间内共有 \(17^2=289\) 个有序合法配置对，完全无平方冲突的有 \(161\) 对。只软化交界的配分为 \(6753/32\)，软化所有平方边的配分为 \(2116356641/4194304\)。独立抽两块后的交界冲突期望为 \(195/289\)，用两块的单点边际相乘求和得到同一有理数。

```python
from fractions import Fraction
from itertools import product
from math import isqrt

def edges(n):
    return [(x,x+r*r) for x in range(n)
            for r in range(1,isqrt(n-1-x)+1)]

def records(n):
    E = edges(n)
    for mask in range(1 << n):
        yield mask, sum((mask >> x) & (mask >> y) & 1 for x,y in E)

one = [a for a,e in records(6) if e == 0]
full = [a for a,e in records(12) if e == 0]
all_soft = sum(Fraction(1, 2**e) for a,e in records(12))
cross = [(x,y-6) for x,y in edges(12) if x < 6 <= y]
def cross_count(a,b):
    return sum((a >> x) & (b >> y) & 1 for x,y in cross)

pair_edges = [cross_count(a,b) for a,b in product(one, repeat=2)]
interface = sum(Fraction(1, 2**e) for e in pair_edges)
mean = Fraction(sum(pair_edges), len(pair_edges))
p = [Fraction(sum((a >> x) & 1 for a in one), len(one)) for x in range(6)]
assert len(one) == 17 and len(full) == pair_edges.count(0) == 161
assert mean == sum(p[x]*p[y] for x,y in cross) == Fraction(195,289)
assert interface == Fraction(6753,32)
assert all_soft == Fraction(2116356641,4194304)
```
