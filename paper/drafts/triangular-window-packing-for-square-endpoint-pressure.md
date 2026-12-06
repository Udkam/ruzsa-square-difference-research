# 双端平方空缺的三角加权窗口与压强

固定活度 \(z=1\)。写 \(Z_n\) 为 \(I_n=[0,n)\cap\mathbb Z\) 中无正平方差子集总数，\(L_n=\log Z_n\)，\(v_n=Z_{n+1}-Z_n\)，\(u_n=v_n/Z_n\)。在 \(t\ge1\) 时，\(K_t\) 是对中段 \(\{1,\ldots,t-1\}\) 均匀取合法集后能同时加入 \(0,t\) 的概率。特别地 \(K_t=0\) 当且仅当 \(t\) 是正平方。真实量满足
\[
 Z_0=v_0=1,\qquad
 Z_{n+1}=Z_n+v_n,\quad v_{n+1}=v_n+K_{n+1}Z_n,\qquad
 0\le K_t\le u_{t-1}\le1.                                                \tag{1}
\]
以下先由真实联合概率构造一类可在全部长度直接计数的窗口，再检验只保留每个双倍区间总和会丢掉多少信息。[端点容斥与扰动估计](stability-of-propagated-square-endpoint-errors.md)

## 全部尺度上不含未知阈值的窗口计数

对整数 \(0\le a<b\)，记
\[
 W(a,b)=\sum_{a<t<b}(b-t)K_t .
\]
令 \(M_N\) 为 \([0,N]\) 中内部两两不交且 \(W(a,b)\ge1\) 的最多整数端点窗口数。相邻窗口允许共用端点。对每个 \(N\ge1\) 有
\[
 M_N\log2\ \le\ L_N\ \le\
 (M_N+1)\left[3+\log\left(1+\frac{N}{M_N+1}\right)\right].              \tag{2}
\]
\(M_N\) 只读真实 \(K_t\)，阈值 1 与窗口数均不依赖未知增长指数。给定 \(K_1,\ldots,K_{N-1}\)，从 0 起每次取达到阈值的最早右端，然后从该端重开，得到恰好 \(M_N\) 个窗口。维护 \(\sum K_t\) 及 \(W(a,b)\) 即可单次线性扫描。

**证明。** 对 (1) 连续累加给出
\[
 Z_b=Z_a+(b-a)v_a+\sum_{a<t<b}(b-t)K_t Z_{t-1}.                       \tag{3}
\]
\(Z_n\) 单调，因此每个合格窗口都有 \(Z_b\ge2Z_a\)，不交窗口的这些比值可相乘。若某个可行方案的首个窗口是 \([c,d]\)，且 \(c\ge a\)，则 \(W(a,d)\ge W(c,d)\ge1\)。贪心的右端至迟是 \(d\)，替换首窗且保留后续窗口仍可行。归纳得贪心最优。

每个完整贪心块有 \(W(a,b-1)<1\)。向右推进一格时，新增量 \(\sum_{a<t<b}K_t\) 至多为 \(W(a,b-1)+K_{b-1}<2\)，所以 \(W(a,b)<3\)。余下未完成的尾块有 \(W<1\)。固定一个块，令 \(A=Z_a+(b-a)v_a\)，以它同时控制 (3) 对各 \(c\le b\) 的前两项。再把其余非负权重上界为 \((b-t)K_t\)。对 \(c\) 归纳，得
\[
 Z_b\le A\prod_{a<t<b}(1+(b-t)K_t)\le A e^3.
\]
这也可由乘积恒等式 \(\prod(1+s_t)=1+\sum_t s_t\prod_{j<t}(1+s_j)\) 直接验证。由 \(u_a\le1\)，一个长 \(h\) 的块至多贡献 \(3+\log(1+h)\) 的对数增长。把所有块相加，尾块必要时记为长度零，再用对数凹性得 (2)。

由 \(D(N)\log2\le L_N\le D(N)\log(N+1)\)，两个真实几何量 \(M_N+1\) 和 \(D(N)\) 至多相差 \(O(\log(2N))\) 的乘性因子。因而
\[
 \frac{\log(M_N+1)}{\log N}
 =\frac{\log D(N)}{\log N}
   +O\!\left(\frac{\log\log(2N)}{\log N}\right).
\]
这给出原指数的另一种表示。证明其收敛还需要约束实际 \(K_t\) 怎样分布在这些窗口内。

## 采用指定平滑长度的充分条件

取整数 \(H\ge1\)，用长度介于 \(H\) 与 \(2H\) 的相邻块分割一个整数区间 \((A,B]\)。在一个块 \(J=(a,b]\) 写 \(S_J=\sum_{t\in J}K_t\)，置 \(F_n(d)=Z_n+d v_n\)（\(d>0\)）。则每个块有
\[
 \log(1+\min\{1,H S_J\})
 \ \le\ \log\frac{F_b(H)}{F_a(H)}
 \ \le\ 4(1+\sqrt{H S_J}).                                               \tag{4}
\]
对全部块求和，中间项直接望远镜消去。把两个边界的 \(F(H)\) 换回 \(Z\)，总误差至多为 \(\log(1+H)\)。

对下界，由 (1) 得
\(F_b(H)-F_a(H)\ge H v_a+H S_J Z_a\ge\min(1,H S_J)F_a(H)\)。
对上界，取 \(d=H/\sqrt{\max(1,H S_J)}\)。每步有
\[
 F_t(d)\le F_{t-1}(d)(1+dK_t+1/d),
\]
因为增量为 \(v_{t-1}+dK_tZ_{t-1}\)。于是
\(\log(F_b(H)/F_a(H))\le\log(H/d)+dS_J+2H/d\)，这至多为 (4) 右端。

**推论。** 对每个充分大的 \(X=2^j\)，令 \(H=\lfloor X^\alpha\rfloor\)，其中 \(0<\alpha<1\)。把长度 \(X\) 分成 \(m\asymp X/H\) 个上述块。当下列条件对某些绝对长度无关的正常数 \(c,C\) 成立时，
\[
 \frac1m\sum_J\min(1,HS_J)\ge c,\qquad
 \frac1m\sum_J\sqrt{HS_J}\le C,                                         \tag{5}
\]
有 \(L_{2X}-L_X\asymp X^{1-\alpha}\)，从而对所有充分大的整数 \(N\) 有 \(D(N)=N^{1-\alpha+o(1)}\)。第一项只要求足够多的短块积累了联合概率，这些块中可以只有少数长度有明显贡献。第二项允许个别块的 \(H S_J\) 很大。证明是对 (4) 求和，使用 \(\log(1+x)\ge x\log2\)（\(0\le x\le1\)）并吸收 \(O(\log H)\)，再沿倍增尺度求和及用单调性补满中间整数。这里尚未建立真实 (5)。

## 仅控制整个双倍区间的总量会允许指数振荡

下面构造抽象输入 \(k_t\)，以 (1) 的相同初值生成 \(\mathcal Z_n,\mathcal L_n,w_n\)，其中 \(w_n=(\mathcal Z_{n+1}-\mathcal Z_n)/\mathcal Z_n\)。对任意 \(0<\alpha<1/4\)，这些量可以同时满足
\[
 \begin{gathered}
 k_t=0\ \Longleftrightarrow\ t\text{ 是正平方},\qquad
 0\le k_t\le w_{t-1}\le1,\qquad
 \sum_{X<t\le2X}k_t\asymp X^{1-2\alpha},\\
 \liminf\frac{\log\mathcal L_N}{\log N}=1-2\alpha,\qquad
 \limsup\frac{\log\mathcal L_N}{\log N}=1-\alpha .
 \end{gathered}                                                          \tag{6}
\]
第一行的总量对所有充分大的实数 \(X\) 都成立。这个输入检验哪些推论只用了显式递推、单端概率上界、平方零点和粗平均。它没有被实现成真实平方差图。

**构造。** 按 \((X,2X]\)、\(X=2^j\) 分壳。在每壳置 \(H=\lfloor X^\alpha\rfloor,\ G=\lfloor X^{2\alpha}\rfloor\)。在所有平方位置强制 \(k_t=0\)；下述指令均针对非平方。\(w_0=1\)，有限个初始壳可对非平方取 \(k_t=w_{t-1}\)。由 \(k_t\ge0\) 一直有 \(w_t\ge1/(1+t)\)。

第一种壳令 \(k_t=\min(w_{t-1},X^{-2\alpha})\)。在连续非平方段上，若 \(w_{t-1}<X^{-2\alpha}<1/4\)，则 \(w_t=2w_{t-1}/(1+w_{t-1})\ge(8/5)w_{t-1}\)，故最多 \(O(\log X)\) 步便超过阈值。其后一旦达到阈值，在碰到下一个平方以前保持在阈值以上，因为 \(x\mapsto (x+X^{-2\alpha})/(1+x)\) 单调且在 \(x=X^{-2\alpha}\) 时不小于 \(X^{-2\alpha}\)。每个长 \(H\) 至 \(2H\) 的窗口至多含一个平方，对充分大的 \(X\)，即使两段非平方的前 \(O(\log X)\) 步均被舍去，仍有 \(HS_J\asymp1\)。因此第一种壳的 \(\mathcal L\) 增量为 \(\asymp X^{1-\alpha}\)。

第二种壳分成长 \(G\) 的完整块，最后不足 \(G\) 的位置均置为静段。每个完整块开始时，在最初至多 \(C\log X\) 个位置中，非平方取 \(k_t=w_{t-1}\) 直到首次达到 \(w_t\ge1/4\)；若开始时已达标则立即停止。这之后的所有非平方位置取 \(k_t=t^{-4}\)。静段也取此值，严格正且不超过 \(w_{t-1}\)。取足够大的绝对常数 \(C\)，上述阈值一定达到，因为这一小段至多含一个平方，其降幅至多一半，而阈值以下的其他每一步将状态放大至少 \(8/5\)。有放大步骤时，最后一步输入至少为 \(1/7\)。将这些步按这个可能的平方分成两段，各段输入按至少 \(8/5\) 的比例增长，故全部输入之和及这部分对数压力都是 \(O(1)\)。

静段从 \(w\in[1/4,1]\) 开始，若令输入全为零，之后 \(\ell\) 步的压力增量恰为 \(\log(1+\ell w)\)，最终状态至多 \(1/\ell\)。恢复非平方处的 \(t^{-4}\) 时，由单步扰动及一致误差界，前者至多增 \(O(G^2X^{-4})\)，后者至多增 \(2X^{-2}\)。这些界也适用于从任意相同状态 \(w\in[0,1]\) 开始的比较，因为原证明只使用初始差为零。因静段长 \(G-O(\log X)\)，每一完整块贡献 \(\asymp\log G\) 压力，且下一块开始时一定低于 \(1/4\)。除每壳首块外，每一完整块的 \(\sum k_t\) 均在两个正常数之间。残余尾段的压力至多 \(O(\log(1+G)+G^2X^{-4})\)。从而第二种壳的压力增量为 \(\asymp X^{1-2\alpha}\log X\)。[单点与一致误差的传播证明](stability-of-propagated-square-endpoint-errors.md)

两种壳在任一占壳宽固定正比例的子区间上都给 \(\sum k_t\asymp X^{1-2\alpha}\)；对于第二种壳只须舍去两端未覆盖的完整块。任一形式为 \((Y,2Y]\) 的区间与至多两个壳相交，其中一个交段长度至少为 \(Y/2\)，而参与的各壳尺度均与 \(Y\) 可比。因此总量界对全部 \(Y\) 成立。

最后取整数 \(j_1<j_2<\cdots\) 使 \(j_{i+1}/j_i\to\infty\)，在 \(j_i\le j<j_{i+1}\) 的连续壳上只用一种规则，两种逐段交替。每壳增长从下、上分别受 \(cX^{1-2\alpha}\) 与 \(CX^{1-\alpha}\) 控制，任意长度的指数都在 (6) 的两端之间取极限。到每一长带末端时，以前各带的总压力至多在 \(2^{O(j_i)}\) 量级，相对于末壳的固定幂增长可忽略。各末端因此分别实现 (6) 的两个指数。取 \(\alpha=1/10\)，两个数为 \(0.8\) 与 \(0.9\)。这定位了粗平均的缺口：壳内联合概率集中在少数短段时，同一总量可以对应较小的压力增长。

## 真实有限检验

对 \(N=50\)，原平方差图的 \(Z_{50}=5751980\)。阈值为一时，完整贪心窗口的依次右端为
\[
 4,\ 8,\ 13,\ 18,\ 23,\ 30,\ 36,\ 42,\ 48 .
\]
尾段 \([48,50]\) 的三角和为零，因为它唯一的内部长度是 \(49\)。最大数 \(M_{50}=9\)，实际 \(L_{50}\approx15.56505\)。以下代码在前稿的精确计数表之后运行，并用遍历一切左端点的动态规划独立验证每个前缀的贪心最优性。[生成真实 \(Z_n\) 的代码](fixed-activity-simultaneous-square-neighborhood-voids.md)

```python
from fractions import Fraction

N = 50
K = [Fraction(0)] + [
    Fraction(Z[t+1]-2*Z[t]+Z[t-1], Z[t-1]) for t in range(1,N)
]
def triangular(a,b):
    return sum(((b-t)*K[t] for t in range(a+1,b)), Fraction(0))

for a in range(N):
    for b in range(a+1,N+1):
        drift = (b-a)*(Z[a+1]-Z[a])
        force = sum((b-t)*K[t]*Z[t-1] for t in range(a+1,b))
        assert Z[b] == Z[a] + drift + force

best = [0]*(N+1)
ends = []
a = 0
mass = weight = Fraction(0)
for b in range(1,N+1):
    options = [best[c]+1 for c in range(b) if triangular(c,b) >= 1]
    best[b] = max([best[b-1]] + options)
    if b-1 > a:
        mass += K[b-1]
    weight += mass
    assert weight == triangular(a,b)
    if weight >= 1:
        assert weight < 3
        ends.append(b)
        a = b
        mass = weight = Fraction(0)
    assert len(ends) == best[b]
assert ends == [4,8,13,18,23,30,36,42,48] and triangular(48,50) == 0
print("M_50", best[N], "Z_50", Z[N])
```
