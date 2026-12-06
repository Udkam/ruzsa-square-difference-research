# 端点概率在空档后的损失，以及真实配置子族的反例

固定活度为一。对整数区间 \(I_n=[0,n)\cap\mathbb Z\)，用 \(Z_n,D(n),L_n=\log Z_n\) 表示避免正平方差的子集总数、最大基数和对数配分。令 \(u_n=Z_{n+1}/Z_n-1\)。在 \(\{1,\ldots,t-1\}\) 中均匀取合法集，记 \(K_t\) 为可以同时添加 \(0,t\) 的概率。于是
\[
 u_0=1,\qquad u_t=\frac{u_{t-1}+K_t}{1+u_{t-1}},\qquad
 0\le K_t\le u_{t-1}\le1,\qquad L_N=\sum_{i=0}^{N-1}\log(1+u_i).
\]
\(K_t/u_{t-1}\) 是已知能加左端时、还能加右端的条件概率。以下分别检验改变一段端点输入所能产生的永久损失，以及真实配置的端点计数和多纤维放大能否单独保证指数收敛。[端点的计数证明](fixed-activity-simultaneous-square-neighborhood-voids.md) · [三角加权窗口计数](triangular-window-packing-for-square-endpoint-pressure.md)

## 在指定位置清零的全部未来代价

给定任意 \(B\subseteq\mathbb Z_{>0}\)。置 \(y_0=1\)。当 \(t\in B\) 时，取 \(j_t=0\)。在其他位置取 \(j_t=\min(K_t,y_{t-1})\)，并令 \(y_t=(y_{t-1}+j_t)/(1+y_{t-1})\)，\(\widetilde L_N=\sum_{i<N,\,i\ge0}\log(1+y_i)\)。这种截断在清零造成状态下降时，仍然保证所有联合概率不超过新的单端概率。它定义的是一个比较过程。

**定理 1。** 对每个 \(0\le a<b\)，有
\[
 0\le (L_b-L_a)-(\widetilde L_b-\widetilde L_a)
 \le \log\frac{u_a}{y_a}-\log\frac{u_b}{y_b}
       +\sum_{\substack{a<t\le b\\t\in B}}\log(1+K_t/u_{t-1}).       \tag{1}
\]
特别地，对每个 \(N\ge1\)，
\[
 0\le L_N-\widetilde L_N
 \le\sum_{\substack{1\le t<N\\t\in B}}\log(1+K_t/u_{t-1})
 \le |B\cap[1,N)|\,\log2 .                                             \tag{2}
\]
所以清零同一批位置后，新的截断即便一直延续到任意远处，每个清零位置造成的总损失也至多为 \(\log2\)。若一个空档 \((a,b]\) 内全部清零，这段的预算恰为 \(\log(v_b/v_a)\)，其中 \(v_n=Z_{n+1}-Z_n\)，因为 \(v_t/v_{t-1}=1+K_t/u_{t-1}\)。

**证明。** 映射 \(x\mapsto(x+k)/(1+x)\) 对 \(0\le k\le1\) 单调。由 \(j_t\le K_t\) 得 \(0<y_t\le u_t\)。写 \(x=u_{t-1}\)、\(y=y_{t-1}\)。在未清零位置有 \(j_t/y=\min(K_t/y,1)\ge K_t/x\)，在清零位置该比为零。恒等式
\[
 \log\frac{1+x}{1+y}=
 \log\frac{x}{y}-\log\frac{u_t}{y_t}
 +\log\frac{1+K_t/x}{1+j_t/y}
\]
相加即为 (1)。获得 (2) 时只用至 \(N-1\) 的输入。(1) 取 \(a=0,b=N-1\)，再利用
\(\log((1+u_{N-1})/(1+y_{N-1}))\le\log(u_{N-1}/y_{N-1})\)。对于 \(N=1\) 两边都为零。对没有新清零的位置，若省去截断，直接使用原 \(K_t\)，比较压力只能增加，所以 (2) 对该做法也成立。

对一般满足上述概率上界的递推，单次常数不能降低。取所有 \(K_t=1\)，则 \(u_t=1\)、\(Z_N=2^N\)。只清零一个固定位置 \(s\) 后，在其他位置 \(j_t=y_{t-1}\)。故比较过程的 \(\widetilde v_t\) 仅在 \(s\) 少翻倍一次，对 \(t\ge s\) 有 \(\widetilde v_t=2^{t-1}\)。两列的 \(Z_N=1+\sum_{i<N}v_i\) 之比趋于 2。这一锐性例子为无边图。对真实平方差图，(2) 不要求实现这个比值。

## 同时保留有限菜单中每种独立拼接的振荡子族

一个可用的拼接由正平方 \(m\ge4\) 和 \(\mathcal R\subseteq\{0,\ldots,m-1\}\) 给出。要求 \(|\mathcal R|=k\ge2\)，且不同 \(r,r'\in\mathcal R\) 的余差 \(r-r'\bmod m\) 均非平方剩余，两个次序都计。任意为每个 \(r\) 选一份无平方差集 \(A_r\)，则 \(\bigcup_r(r+m A_r)\) 仍然无平方差。这里 \(m\) 为平方保证了每个纤维内部的断言。

给定一份非空有限菜单 \(\{(m_i,\mathcal R_i)\}\)，令
\[
 \rho=\max_i\log_{m_i}|\mathcal R_i|,\qquad
 b=\limsup_{N\to\infty}\frac{\log D(N)}{\log N}.
\]
允许一个种子为空。对达到 \(\rho\) 的菜单项重复拼接单点，得到 \(D(N)\gg N^\rho\)。所以若 \(b=\rho\)，原平方差指数已等于 \(\rho\)。以下定理针对 \(b>\rho\)。

**定理 2。** 任给整数 \(r_0\ge2,n_0\ge1\)，存在一族真实无平方差有限整数集 \(\mathcal H\)，其成员在取子集、平移、反射和向前乘正平方后仍是成员。该族具备以下性质。

1. 每个不超过 \(r_0\) 点的真实合法集均为成员。每个长度不超过 \(n_0\) 的区间里，所有真实合法配置均为成员。
2. 任意一项菜单都可应用任意次，每个纤维可独立选任一成员。因此 \(Z^\mathcal H_{m_i n}(z)\ge Z^\mathcal H_n(z)^{|\mathcal R_i|}\) 对一切 \(z>0,n\ge1\) 同时成立。
3. 令 \(d(n)\) 为成员在 \(I_n\) 中可达到的最大点数。则
\[
 \liminf\frac{\log d(n)}{\log n}=\rho,\qquad
 \limsup\frac{\log d(n)}{\log n}=b.                                   \tag{3}
\]
在固定活度一，该族实际均匀取样得到的双端联合添加概率只在正平方处为零。由此前的窗口定理，它的最多不交三角加权窗口数同样具有 (3) 的两个指数。

**构造。** 取 \(R=\max(r_0,n_0,2)\)。以所有至多 \(R\) 点的真实合法集作为第一类种子。另逐次选取种子 \(P_j=q_j^2 A_j\)，其中 \(A_j\subset I_{T_j}\) 是该长度的真实极值集。先将 \(\mathcal H\) 定义为所有种子在上述操作及全部菜单拼接下的闭包。每个元素均由有限次操作得到。每个操作都保持真实平方差合法性。以下递归选参数。

第 \(j\ge2\) 步开始时，所有以前的 \(P_i\) 已定。取
\(C_j\ge\max(2,\max_i m_i,R,\max_{i<j}|P_i|)\)，其中两个最大值分别在菜单及已有种子中取。选整数 \(H_j\) 大于此前峰值所在的全部长度及 \(H_{j-1}\)，且 \(\log C_j/\log H_j\le1/j\)。选整数 \(q_j\) 使 \(q_j^2\ge H_j\)。最后按上极限的定义选任意足够大的 \(T_j\)，使
\[
 D(T_j)\ge T_j^{b-1/j},\qquad 2\log q_j/\log T_j\le1/j .
\]
则 \(P_j\subset I_{q_j^2 T_j}\)，在这些长度上 (3) 的上极限至少为 \(b\)；所有成员都真实合法，又给出反向界。

固定一个谷值 \(H_j\)。对所有 \(1\le h\le H_j\)、每个长 \(h\) 区间 \(I\) 以及每个成员 \(A\)，有
\[
        |A\cap I|\le C_j\max(1,h-1)^\rho.                              \tag{4}
\]
就种子而言，第一类和较早的第二类基数至多为 \(C_j\)。较晚的第二类种子（含第 \(j\) 个）中两点间隔至少为 \(H_j\)，所以在 \(I\) 里至多有一点。对生成表达式归纳，取子集、等距变换和向前平方伸缩都保持界；后者的原像是一段长度至多 \(h\) 的整数区间。考察模 \(m\) 的拼接。如果 \(h\le \max_i m_i\)，直接按区间内总点数估计。当 \(h>\max_i m_i\) 时，每个纤维在原坐标上最多占据长 \(\lceil h/m\rceil\) 的区间。该上界至少为 2，且 \(m(\lceil h/m\rceil-1)\le h-1\)，所以按 \(k\le m^\rho\) 个纤维求和仍得 (4)。这一论证同时允许任意不同模数混合、任意深度的重复和不同纤维选不同种子。由 \(h=H_j\) 得下极限至多为 \(\rho\)。反复应用达到 \(\rho\) 的菜单项给出每个充分大长度上 \(d(n)\gg n^\rho\)。

对任何这种遗传、平移不变的有限集合族，\(Z^\mathcal H_{t+1}-2Z^\mathcal H_t+Z^\mathcal H_{t-1}\) 精确数出同时含两端的配置。分母为 \(Z^\mathcal H_{t-1}\) 时所得 \(K^\mathcal H_t\) 正是中段均匀取样后的联合添加概率。反射保证两端等价，遗传性保证 \(K^\mathcal H_t\le u^\mathcal H_{t-1}\)。真实合法的每个二点集都是种子，所以 \(K^\mathcal H_t>0\) 恰在 \(t\) 非平方时成立。此外 \(d(n)\log2\le L^\mathcal H_n\le d(n)\log(n+1)\)。这些是真实集合与真实概率，故此前由递推得到的窗口计数上下界直接适用。以 \(m=25\)、\(r\bmod5\in\{0,2\}\) 的十个余类为单项菜单，\(\rho=\log_{25}10\)；已有真实统一下界超过 \(0.75\)，所以这个实例的 (3) 严格分开。[真实统一放大界](nested-interval-amplification.md)

**能分辨此子族的运算。** 即便真实指数本身振荡，也可保证 \(\mathcal H\) 为真子族。为此，每一步在满足 \(D(H_j)\ge H_j^{b-1/j}\) 的无界整数序列中选取谷值 \(H_j\)，同时遵守前述大小条件。这样 (4) 便保证充分大 \(j\) 时有真实配置不属于此族。后续各步及峰值的选择不变。

从任何一个被排除的集合里，取按包含关系极小的被排除子集 \(C\)，其基数大于 \(R\)。令 \(l=\min C,r=\max C\)。中段 \(C\setminus\{l,r\}\) 可以在族内分别加入 \(l\) 或 \(r\)，而 \(r-l\) 非平方，两端合加却被族排除。原平方差图上这样的失败在每一份样本中都不可能发生，因为原图只检查点对。由此可以区分“同时添加”的实际计数与“两个单端各自可添加，且端点互不冲突”的事件。有限菜单及任意预定的有限阶裸配置检查连同端点递推，还不足以代替这一逐配置条件。构造仅要求向前平方伸缩，亦未给出对任意平方伸缩的逆向压缩封闭。

## 有限核验

从真实图的整数配分表 \(Z_0,\ldots,Z_{51}\) 出发，检查了 \(N\le12\) 所有 4,095 组“长度与清零子集”组合的 (2)，并用确切有理数逐前缀检查 (1) 在 \(a=0\) 时的更强界。在 \(N=50\) 取 \(B=\{2,3,5,6,7,8\}\)，全程配分比 \(Z_{50}/\exp(\widetilde L_{50})\) 在 \(10.3857\) 与 \(10.3859\) 之间，而 (2) 的条件概率乘积恰为 \(20\)。此例中清零处以外还确实触发了一次截断。以下代码接在真实前缀表生成代码之后。[原始计数代码](fixed-activity-simultaneous-square-neighborhood-voids.md)

```python
from fractions import Fraction as F

x = [F(Z[n+1], Z[n])-1 for n in range(50)]
k = {t: F(Z[t+1]-2*Z[t]+Z[t-1], Z[t-1]) for t in range(1, 50)}
def check(B, n):
    y = p = budget = F(1)
    clipped = 0
    for t in range(1, n):
        j = 0 if t in B else min(k[t], y)
        if t not in B and j < k[t]:
            clipped += 1
        if t in B:
            budget *= 1+k[t]/x[t-1]
        p *= 1+y
        y = (y+j)/(1+y)
        assert y <= x[t] and F(Z[t], p)*x[t]/y <= budget
    ratio = F(Z[n], p*(1+y))
    assert ratio <= budget
    return ratio, budget, clipped

for n in range(1, 13):
    for mask in range(1 << (n-1)):
        check({t for t in range(1, n) if mask & (1 << (t-1))}, n)
ratio, budget, clipped = check({2, 3, 5, 6, 7, 8}, 50)
assert F(103857, 10000) < ratio < F(103859, 10000)
assert (budget, clipped) == (20, 1)
```
