# 给定一个邻点颜色类后的真实平方冲突下尾

在 \(I_N=\{0,\ldots,N-1\}\) 上，两点相差正平方时连边。任意指定一批边 \(E_s\) 为软边，其他边严格禁止。对合法配置 \(A\) 赋权 \(z^{|A|}\lambda^{e_s(A)}\)，其中 \(z>0\) 固定，\(e_s(A)\) 数其同时占据的软边，\(0\le\lambda\le1\)。写 \(Z(\lambda)\) 为配分，\(F(\lambda)=\log Z(\lambda)\)，\(L=F(0)\) 为真实硬模型的对数配分。记 \(\mathbb E_\lambda\) 为该分布的期望，\(p_x=\Pr_\lambda(x\in A)\)。所有下述界都对整批软边的选择一致。

## 压强对软边权的导数

对每个 \(x\) 将其软邻域 \(\Gamma_s(x)\) 在**完整**平方差图中分成 \(\kappa_x\) 个独立颜色类；空邻域取零。可以用最少颜色，也可用任何给定的正确着色。置
\[
  k_N=1+16\max_{1\le h\le N}\tau(h)=N^{o(1)} .
\]
则总可以取 \(\kappa_x\le k_N\)。事实上，给定 \(y=x\pm r^2\)，与 \(y\) 且与 \(x\) 同时相邻的 \(y'=x\pm q^2\) 须满足由平方和或平方差表示 \(r^2\) 的方程；差由分解因式计数，和由两平方和表示数上界 \(4\tau(r^2)\) 计数。合并符号，得到上述邻域的最大度加一上界。此前硬模型的开关论证已用过这个算术估计。[真实平方邻域的着色证明](occupation-and-available-square-sites.md)

**定理 1。** 对 \(0<\lambda<1\)，
\[
  2\mathbb E_\lambda e_s(A)
  \le \frac{\lambda(1+z)}{1-\lambda}
       \sum_{x\in I_N}\kappa_x p_x\log\!\frac{z(1-p_x)}{p_x}.           \tag{1}
\]
端点 \(\lambda=0\) 的导数由右极限处理。于是若
\(K_N=C_z k_N\log(2N)\)，其中 \(C_z\) 是充分大的常数且 \(K_N\ge1\)，则
\[
       0\le\log\frac{F(\lambda)}{L}
        \le K_N[-\log(1-\lambda)] .                                    \tag{2}
\]

**证明。** 固定 \(x\) 及其一个软邻点颜色类 \(C\)，条件于 \(I_N\setminus(C\cup\{x\})\) 的全部占据状态。若 \(x\) 在此条件下不可占，则其对左侧没有贡献。其余情形写 \(P\) 为条件占据概率，\(a\le z\) 为只计外部相互作用时 \(x\) 的活动度。记 \(t_y\in[0,z]\) 为 \(y\in C\) 的外部活动度，已被硬边阻挡者取零。由于 \(C\) 内没有平方边，固定 \(x\) 后这些点可独立开关，故
\[
 \frac P{1-P}=a\prod_{y\in C}\frac{1+\lambda t_y}{1+t_y},\qquad
 \mathbb E_\lambda(|A\cap C|\mid x\in A,\text{外部})
     =\sum_{y\in C}\frac{\lambda t_y}{1+\lambda t_y}.
\]
由 \(\log((1+t)/(1+\lambda t))\ge (1-\lambda)t/(1+t)\) 可知后一个和至多为 \(\lambda(1+z)\log(z(1-P)/P)/(1-\lambda)\)。乘 \(P\) 再取期望。函数 \(p\mapsto p\log(z(1-p)/p)\) 在 \(0<p<1\) 上凹，在零处连续取零。条件概率及真实边际均不超过 \(z/(1+z)\)，所以求和项非负。对每个颜色类用 Jensen 不等式，再对 \(x\) 相加，每条软边被计两次，得到 (1)。

设 \(m=\sum_xp_x\)。颜色数用 \(k_N\) 代替，舍去 \(\log(1-p_x)\le0\)，由凹性得 (1) 的和至多为 \(k_N m\log(zN/m)\)。单点配置给 \(m\ge\Pr_\lambda(A\ne\varnothing)\ge Nz/(1+Nz)\)，故对数为 \(O_z(\log(2N))\)。固定 \(\lambda\) 考虑改变活动度。将每份占据配置的点独立染成两色，得到 \(Z(\lambda;2z)\le Z(\lambda;z)^2\)：去掉跨色相互作用后权重只会增加，且任意两份配置的乘积计数允许颜色间重合。对 \(\log z\) 的凸性给
\(m\log 2\le F(\lambda;2z)-F(\lambda;z)\le F(\lambda;z)\)。
利用 \(F'(\lambda)=\mathbb E_\lambda e_s/\lambda\)，对 \(\frac{d}{d\lambda}\log F(\lambda)\) 从零积分即得 (2)。

**同一惩罚覆盖所有前缀。** 任给 \(\epsilon>0\)，令 \(\lambda_N=N^{-\epsilon}\)。对所有 \(n\le N\)，以及每个前缀各自随意指定的软边，(2) 和 \(k_n\le k_N\) 同时给
\[
 0\le \sup_{1\le n\le N}\left(\frac{F_n(\lambda_N)}{L_n}-1\right)
       \le N^{-\epsilon+o(1)} .
\]
也可取 \(\lambda_N=K_N^{-2}\)（在 \(K_N>1\) 时），相对误差为 \(O(1/K_N)\)。这时每条边的惩罚 \(-\log\lambda_N=2\log K_N=o(\log N)\)。此前通过每个额外点至少收费一次得到的通用界需要 \((1-\gamma+\epsilon)\log N\)，其中 \(D(N)\gg N^\gamma\)。新估计利用了平方邻域算术及软模型的条件概率。[此前的图论与多区间比较](finite-penalties-for-real-square-edges.md)

**在同一份配置中修复全部前缀。** 令 \(A\) 在整个 \(I_N\) 中按软模型抽样。删去 \(A\) 中每个接触已占软边的点，所得 \(T\subseteq A\) 是一份真实无平方差集。写 \(m_W=\mathbb E_\lambda|A\cap W|\)。那么对每个非空的固定 \(W\subseteq I_N\)，
\[
 \mathbb E_\lambda |(A\setminus T)\cap W|
 \le \frac{\lambda(1+z)}{1-\lambda}\,k_N\, m_W\log(z|W|/m_W).         \tag{3a}
\]
确实，参与冲突的指示不超过该点的软边占据度。在 (1) 的逐点证明中只对 \(x\in W\) 相加，继而应用凹性即得。取 \(\lambda=N^{-\epsilon}\) 后，除去概率 \(N^{-\epsilon/2+o(1)}\) 的事件，同一个 \(T\) 对每个 \(1\le n\le N\) 均有
\[
 |(A\setminus T)\cap I_n|\le N^{-\epsilon/2}\max(1,m_{I_n}).
\]
将 \(m_{I_n}\) 分为 \(m_{I_n}<1\) 和 \(2^j\le m_{I_n}<2^{j+1}\) 各带，只对每个非空带的最后一个前缀应用 (3a) 与 Markov 不等式。第一带的 \(m\log(zN/m)\ll_z\log(2N)\)，这是因为 \(0\le m<1\) 时 \(m\log(1/m)\le 1/e\)。其余各带按该带下界归一化，带末的期望占据量不足此下界的两倍。最多 \(O(\log(2N))\) 次概率相加，而删除量对前缀包含关系单调，故得到全部前缀的结论。此处 \(m_{I_n}\) 是在同一个大宿主内的边际，外部点对其占据率的影响仍在。

## 允许少量平方冲突的真实配置比零冲突多多少

按软边数写 \(Z(\lambda)=\sum_{j\ge0}a_j\lambda^j\)。\(a_j\) 是满足全部硬边约束、恰有 \(j\) 条软冲突的实际配置的 \(z\)-权重，且 \(a_0=e^L\)。对每个整数 \(1\le s\le L\)，
\[
 1\le\frac{\sum_{j=0}^s a_j}{a_0}
       \le \left(\frac{4eK_N L}{s}\right)^s.                           \tag{3}
\]
事实上，对 \(\lambda\le1/(4K_N)\)，有 \(F(\lambda)-L\le 4K_N L\lambda\)，直接使用 (2)、\(-\log(1-\lambda)\le2\lambda\) 及 \(e^u-1\le2u\) 在 \(0\le u\le1\) 上的界。取 \(\lambda=s/(4K_N L)\)，利用正系数即可。

对任意不交区间分割，把跨块平方边指定为 \(E_s\)。在各块分别独立抽真实硬模型，令 \(V\) 为各块对数配分之和，\(J\) 为拼接后全部平方冲突数。于是
\[
  \Pr(J=0)=e^{L-V},\qquad
  e^{L-V}\le \Pr(J\le s)
  \le \exp\{L-V+s\log(4eK_N L/s)\}.                                   \tag{4}
\]
因此，若某个尺度上 \(V-L\ge\eta L\) 且 \(\eta>0\) 固定，则对充分大的 \(N\)，取 \(s=\lfloor c_\eta L/\log(eK_N)\rfloor\)，有 \(\Pr(J\le s)\le e^{-\eta L/2}\)。选 \(c_\eta>0\) 充分小即可，因为 \(\log(4eK_N\log(eK_N)/c_\eta)/\log(eK_N)\) 对大 \(N\) 有界，取整只会降低该误差。对二等分，上述缺额在一组正下密度的二进尺度上成立，这是由真实 \(D(N)\) 的固定幂上界及倍增望远镜得到的。[二进尺度缺额证明](entropy-dimension-and-square-interfaces.md)

只按“每条冲突至多需要删一个点”编码时，允许 \(s\) 条冲突的额外对数费用可达 \(s\log(eN/s)+O_z(s)\)。式 (3) 将它换成 \(s\log(4eK_N L/s)\)。对真实平方图有 \(L\le N^{1-c}\log(1+O_z(N))\) 对某固定 \(c>0\) 成立，而 \(K_N=N^{o(1)}\)，因此在 \(s\asymp L/\log N\) 时，新的额外费用为 \(o(L)\)。式 (4) 控制的是边数；许多边可能共用一个点。原问题还需要一个在全部大尺度上足以控制 \(V-L\) 的估计，当前界只从给定的缺额或者给定的少冲突概率出发进行换算。

## 零权端点的精确计数

在原硬模型中抽 \(C\)，记 \(T(C)\) 为所有未被选且没有任何已占平方邻点的位置。对每份可计入软配分的 \(A\)，删掉 \(A\) 中全部冲突边的所有端点，所得 \(C\) 唯一，其余点集 \(U=A\setminus C\) 属于 \(T(C)\)。在 \(U\) 诱导的完整平方图中，各点均非孤点，且所有内部边均为软边。反过来，给定 \(C\) 和满足上述条件的任意 \(U\subseteq T(C)\)，可唯一恢复 \(A\)。空集允许。因此
\[
 \frac{Z(\lambda)}{Z(0)}
  =\mathbb E_0\!\!\sum_{\substack{U\subseteq T(C)\\
       G[U]\ {\rm 无孤点},\, E(G[U])\subseteq E_s}}
            z^{|U|}\lambda^{e_s(U)},\qquad
 \frac{a_1}{a_0}=z^2\,\mathbb E_0 e_s(T(C)).
\]
最后一式与硬模型的单点交换相符；(1) 同时适用于插值中间的实际软样本。

## 有理数核验

在 \(I_{12}\) 中将两个相邻 \(I_6\) 的跨块平方边软化，取 \(z=1\)。完整的多项式为
\[
 Z(\lambda)=161+81\lambda+31\lambda^2+13\lambda^3+2\lambda^4+\lambda^5.
\]
此时所有软邻域在完整图里恰好各自独立或为空，故可取 \(\max_x\kappa_x=1\)。在 \(\lambda=1/2\)，平均软冲突数为 \(1969/6753\)。以下枚举同时从硬配置的共同可添加位置复核一次项。

```python
from fractions import Fraction
from collections import Counter
from math import isqrt

n = 12
edge = {(i, i+r*r) for i in range(n) for r in range(1,isqrt(n-1-i)+1)}
soft = {(i,j) for i,j in edge if i < 6 <= j}
def induced(A):
    return {e for e in edge if e[0] in A and e[1] in A}

coef = Counter()
one_from_hard = 0
for mask in range(1 << n):
    A = {i for i in range(n) if mask >> i & 1}
    E = induced(A)
    if not E <= soft:
        continue
    coef[len(E)] += 1
    if not E:
        free = {x for x in range(n) if x not in A and not induced(A | {x})}
        one_from_hard += len(induced(free) & soft)

assert [coef[j] for j in range(6)] == [161,81,31,13,2,1]
assert sum(coef.values()) == 17**2 and one_from_hard == coef[1]
half = Fraction(1,2)
assert (sum(j*c*half**j for j,c in coef.items()) /
        sum(c*half**j for j,c in coef.items())) == Fraction(1969,6753)
for x in range(n):
    neighbors = {v for v in range(n) if tuple(sorted((x,v))) in soft}
    assert not induced(neighbors)
```
