# 平方端点递推的扰动怎样传到全部后续长度

研究笔记，2026-11-26。这里固定活度 \(z=1\)。令 \(Z_N\) 为区间 \(I_N=[0,N)\cap\mathbb Z\) 上无正平方差子集的个数，\(D(N)\) 为最大基数，\(L_N=\log Z_N\)。在中段 \(\{1,\ldots,t-1\}\) 中均匀取一份合法集。若 \(t\) 非平方，令 \(K_t\) 为两端点 \(0,t\) 能同时加入的概率，若 \(t\) 为平方则取 \(K_t=0\)。容斥给出
\[
 K_t=\frac{Z_{t+1}-2Z_t+Z_{t-1}}{Z_{t-1}},\qquad 0\le K_t\le1
 \quad(t\ge1).
\]
定义 \(u_n=Z_{n+1}/Z_n-1\)，所以
\[
 u_0=1,\qquad
 u_t=\phi_{K_t}(u_{t-1}),\qquad
 \phi_k(x)=\frac{x+k}{1+x},\qquad
 L_N=\sum_{i=0}^{N-1}\log(1+u_i).                                      \tag{1}
\]
\(L_N\) 只用 \(K_1,\ldots,K_{N-1}\)。对任意另一组输入 \(\widetilde K_t\in[0,1]\)，用同一初值和 (1) 定义 \(\widetilde u_t,\widetilde L_N\)。后者是递推产生的数值，不自动代表另一张平方差图的配分函数。[端点容斥](square-endpoint-reciprocity-and-activity-crossings.md)

## 单点、多点及统一误差

**单点误差。** 若 \(1\le t<N\)，两组输入只在 \(t\) 不同，且 \(|K_t-\widetilde K_t|\le e\)，则
\[
 |L_N-\widetilde L_N|\le\log(1+(N-t)e).                               \tag{2}
\]
这一界包括从 \(t\) 起每一步重新计算后产生的变化。事实上，若同一输入 \(0\le k\le1\) 的两个非负初值相差 \(d\)，一步之后相差
\[
 \frac{(1-k)d}{(1+x)(1+y)}\le\frac d{1+d}.
\]
在 \(t\) 处的差值至多为 \(e/(1+u_{t-1})\le e\)，故 \(t+j\) 处至多为 \(e/(1+je)\)。相应的两个对数项相差至多 \(\log(1+e/(1+je))\)。从 \(j=0\) 到 \(N-t-1\) 求和正好望远镜消去，得到 (2)。

**混合误差。** 任给 \(B\subseteq\{1,\ldots,N-1\}\)。在 \(B\) 上允许误差 \(e_t=|K_t-\widetilde K_t|\)，其外若误差均不超过 \(\eta\le1\)，则
\[
 |L_N-\widetilde L_N|
   \le\sum_{t\in B}\log(1+(N-t)e_t)+2N\sqrt\eta .                     \tag{3}
\]
逐一替换 \(B\) 上的输入，用 (2) 控制总差。对其余位置的扰动，每步偏差满足 \(d'\le d/(1+d)+\eta\)。右端随 \(d\) 递增，其非负不动点为 \((\eta+\sqrt{\eta^2+4\eta})/2\le2\sqrt\eta\)。共同初值的误差为零，于是全部对数项的差至多 \(2\sqrt\eta\)。

对所有正平方 \(t<N\)，即使把真值 \(K_t=0\) 任意替换成 \([0,1]\) 中的数，并重算全部后续端点，也只有
\[
 |L_N-\widetilde L_N|\le \sqrt N\log(1+N).
\]
因 \(L_N\ge(\log2)D(N)\gg N^\gamma,\ \gamma=\log_{25}10>1/2\)，这项误差是 \(o(L_N)\)。更一般地，若全部坏位置距正平方至多 \(t^\theta\)，\(0\le\theta<\gamma-1/2\)，则坏位置数为 \(O(N^{1/2+\theta})\)，结论仍成立。此处其余位置保留的是原图的真实联合概率。若改变整张平方差图，非平方位置的 \(K_t\) 也可能随之改变，须把相应误差计入 (3)。[平方根邻域的原有未传播估计](square-endpoint-reciprocity-and-activity-crossings.md)

仅从输入属于 \([0,1]\) 而言，(2) 中最坏对数级损失确实可能出现。取抽象输入 \(K_i=0\) 对所有 \(i\)，则 \(\exp L_N=N+1\)。只把 \(K_t\) 改成 \(e\) 后，二阶递推给 \(\exp\widetilde L_N=N+1+t(N-t)e\)。当 \(t\asymp N\)、\(N-t\asymp N\)，且 \(Ne\to\infty\) 时，对数损失为 \(\log(1+\Theta(Ne))\)。该例只检验一般扰动引理的精度。

## 相对误差与一个足以确定指数的剖面

若 \(C\ge1\)，两组 \([0,1]\) 输入均满足 \(K_t/C\le\widetilde K_t\le C K_t\)，则
\[
 u_i/C\le\widetilde u_i\le Cu_i,\qquad L_N/C\le\widetilde L_N\le C L_N.
                                                                         \tag{4}
\]
对于 \(k\in[0,1]\)，\(\phi_k\) 关于初值单调。若 \(\widetilde u\le Cu\)，则
\(\phi_{\widetilde k}(\widetilde u)\le\phi_{\widetilde k}(Cu)\le C(u+k)/(1+Cu)\le C\phi_k(u)\)。交换两组输入得另一侧。对数界由 \(\log(1+Cx)\le C\log(1+x)\) 得出。

用 \(K_t^*=t^{-2\alpha}\) 作比较输入，其中 \(0<\alpha<1\)。则
\[
 u_t^*\sim t^{-\alpha},\qquad L_N^*\sim N^{1-\alpha}/(1-\alpha).
\]
因为 \(t^{-\alpha}\) 是 \(\phi_{t^{-2\alpha}}\) 的不动点，下界 \(u_t^*\ge t^{-\alpha}\) 由归纳得到。固定 \(0<\varepsilon<1\)，对最后 \(\varepsilon t+O(1)\) 步用常数 \(c^2=((1-\varepsilon)t)^{-2\alpha}\) 控制输入。在足够大的 \(t\) 上 \(c<1\)。常数递推若从 \(x\ge c\) 出发，超额 \(\phi_{c^2}(x)-c=(1-c)(x-c)/(1+x)\le(x-c)/(1+x-c)\)。若从 \(x<c\) 出发则始终不超过 \(c\)。这给 \(u_t^*\le c+O_\varepsilon(1/t)\)。先令 \(t\to\infty\)，再令 \(\varepsilon\downarrow0\)，随后求对数和即得。

**可检验的充分条件。** 设真实 \(K_t\) 满足下列两项。存在 \(0<\alpha<1,\ 0<\varepsilon<1-\alpha\) 及集合 \(B\) 使
\[
 \#(B\cap[1,N])=O(N^{1-\alpha-\varepsilon}),\qquad
 K_t=t^{-2\alpha+o(1)}\quad(t\to\infty,\ t\notin B).                    \tag{5}
\]
第二项要求这些 \(K_t\) 最终严格为正，且误差对坏集外所有充分大的长度成立。则原平方差问题满足
\[
 \lim_{N\to\infty}\frac{\log D(N)}{\log N}=1-\alpha .
\]
证明时可把有限个初始异常点加入 \(B\)。先在 \(B\) 上以 \(K_t^*\) 代替原值。修后的整个前缀与 \(K_t^*\) 之间的乘性误差至多 \(C_N=N^{o(1)}\)，这从 (5) 的统一尾部估计及有限前缀直接得到。故 (4) 给修后压力 \(N^{1-\alpha+o(1)}\)。把 \(B\) 改回原值，(3) 的额外误差至多 \(O(N^{1-\alpha-\varepsilon}\log N)\)，小于该压力。最后用 \(D(N)\log2\le L_N\le D(N)\log(N+1)\) 返回 \(D(N)\)。当 \(\alpha<1/2\) 时，正平方位置可以全部落进坏集预算。这里尚未证明真实非平方长度满足 (5)；先前所得正比例尺度带计数只覆盖其中一部分长度。[目前已证的双端概率下界](fixed-activity-simultaneous-square-neighborhood-voids.md)

Alpöge 与 Buckmaster 的无外力流体工作把近似剖面与把它修成精确解所需的证书条件分开。这里直接从 (1) 推出了可用于端点剖面的误差预算。流体论文的估计没有作为上面任何一条不等式的前提。[作者对剖面及证书定理的说明](https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/README.md) · [其带显式假设的 Lean 接口](https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/Solution.lean#L315-L335)

## 只要求短窗总和的充分条件

对任一 \(t\ge H\ge1\)，记 \(M=\sum_{j=t-H+1}^t K_j\)。由同一真实递推可得
\[
       \min\{(2H)^{-1}, \exp(-1)M\}\le u_t\le H^{-1}+M.            \tag{6}
\]
上界用 \(\phi_k(x)\le\phi_0(x)+k\) 和 \(\phi_0\) 的单调、\(1\)-Lipschitz 性，故 \(u_t\le\phi_0^H(u_{t-H})+M\)。无输入的 \(H\) 步迭代为 \(x/(1+Hx)\le1/H\)。若某个 \(i\in[t-H,t-1]\) 的 \(u_i\ge1/H\)，则从那里自由迭代，得到 \(u_t\ge1/(2H)\)。否则所有分母 \(1+u_{j-1}\le1+1/H\)，由 (1) 逐项展开即有 \(u_t\ge(1+1/H)^{-H}M\ge e^{-1}M\)。

因此只要存在 \(0<\alpha<1\)，且在每个足够大的 \(t\) 的以 \(t\) 结束、长 \(H=\lfloor t^\alpha\rfloor\) 的窗中，
\[
                     \sum_{j=t-H+1}^t K_j=t^{-\alpha+o(1)},          \tag{7}
\]
就能推出 \(u_t=t^{-\alpha+o(1)}\)、\(L_N=N^{1-\alpha+o(1)}\) 及原指数收敛于 \(1-\alpha\)。式 (7) 容许大量非平方输入远低于 \(t^{-2\alpha}\)，也容许在短窗中少量输入远高于该阈值。真正缺少的估计因而可以直接表为一个短窗和。现有倍长尺度带和峰值接触点的下界并没有覆盖这里每个 \(t\) 所需的双向估计。[当前有序接触尺度](ordered-fixed-activity-contacts-and-local-square-voids.md)

## 真实有限核验

在宽度 \(N=50\) 的真实图上有 \(Z_{50}=5\,751\,980\)。从各真实前缀的完整分区数恢复 \(K_t\)，把 \(1,4,9,16,25,36,49\) 处的零都改成一，其他输入仍用真值。重新推演到 \(50\) 后，配分值与原值之比严格在 \(76.50\) 和 \(76.51\) 之间，对数差约为 \(4.33739\)，而 (3) 第一项为 \(21.71449\) 以下。下面在前稿生成的真实整数前缀表之后运行，全程用有理数校验。[生成 \(Z_0,\ldots,Z_{51}\) 的可复跑代码](fixed-activity-simultaneous-square-neighborhood-voids.md)

```python
from fractions import Fraction
from math import isqrt, prod

N = 50
coeff = {t: Fraction(Z[t+1]-2*Z[t]+Z[t-1], Z[t-1])
         for t in range(1,N)}
def propagated(values):
    previous, current = Fraction(1), Fraction(2)
    for t in range(1,N):
        previous, current = current, 2*current + (values[t]-1)*previous
    return current

assert all(0 <= k <= 1 for k in coeff.values())
assert propagated(coeff) == Z[N] == 5751980
squares = [t for t in coeff if isqrt(t)**2 == t]
assert all(coeff[t] == 0 for t in squares)
changed = dict(coeff)
changed.update({t: Fraction(1) for t in squares})
ratio = propagated(changed) / Z[N]
assert Fraction(7650,100) < ratio < Fraction(7651,100)
assert ratio <= prod(1+N-t for t in squares)
print("propagated ratio", float(ratio))
for t in range(1, N):
    u = Fraction(Z[t+1], Z[t]) - 1
    for h in range(1, t+1):
        local_sum = sum(coeff[j] for j in range(t-h+1, t+1))
        assert min(Fraction(1, 2*h), local_sum / 3) <= u <= Fraction(1, h) + local_sum
print("short-window bounds", N*(N-1)//2)
```
