# 两份硬核样本的换色与尾窗压力

设 \(V\subseteq I_N=[0,N)\cap\mathbb Z\)，取其真实平方差图。固定活度 \(z>0\)，选一批拟添加位置 \(T\subseteq V\)，令 \(\Lambda=V\setminus T\)。记 \(\mu_U\) 为宿主 \(U\) 的硬核测度，并设
\[
 \Delta=\log Z_V-\log Z_\Lambda,\qquad
 p_k=\Pr_{\mu_V}(|A\cap T|=k),\qquad p_0=e^{-\Delta}.
\]
在旧样本 \(B\sim\mu_\Lambda\) 下，写 \(F_T(B)=\{y\in T:\Gamma(y)\cap B=\varnothing\}\)。因此 \(p_1/p_0=z\mathbb E_\Lambda|F_T|\)。为了检验尾窗压力能否由许多只能一起改变的点承担，以下同时比较一份完整样本与一份旧样本。[单样本压力上界](occupation-and-available-square-sites.md#与原指数的关系)

## 两份样本的精确多项式换色

独立抽取 \(B\sim\mu_\Lambda\) 和 \(A\sim\mu_V\)。在真实图上取 \(A\triangle B\) 的诱导连通分量，令 \(\mathcal C_T\) 为其中接触 \(T\) 的分量。记 \(k_C=|C\cap T|\) 以及 \(M_j=\#\{C\in\mathcal C_T:k_C=j\}\)。由于 \(B\cap T=\varnothing\)，每个 \(k_C\) 都是该分量中原属于 \(A\) 的尾点数。

在另一边独立抽取 \(A_0,A_1\sim\mu_V\) 两份完整样本。事件 \(\mathcal E\) 要求 \(A_0\cap A_1\cap T=\varnothing\)，且 \(A_0\triangle A_1\) 的每个分量与 \(T\) 的交集只占一种颜色。则有精确的系数恒等式
\[
 p_0\,\mathbb E_{\Lambda,V}
       \prod_{C\in\mathcal C_T}(1+x^{k_C})
 =
 \mathbb E_{V,V}\!\left[1_{\mathcal E}\,x^{|A_0\cap T|}\right].
 \tag{1}
\]
在左端用 \((B,A)\) 位次。给定一组要交换的分量，把每个选中分量的两种颜色互换。共同点与对称差无边，各分量彼此无边，故所得两份集合仍合法。总权重 \(z^{|A|+|B|}\) 不变，且输出第一份集合的尾点数是所选分量的 \(k_C\) 之和。反向从 \(\mathcal E\) 的任意有序对出发，翻转所有第一份集合在尾窗有点的分量，便唯一还原第一份为空尾的原对和全部所选分量。两边的归一化因子相差 \(p_0\)，即得 (1)。这延续了独立集多项式中的换色证明，这里保留每个分量的尾点数及完整生成多项式。[单点和两翼换色](bipartite-pressure-curvature-and-nested-budgets.md)

### 反向估计等价的具体障碍

取 \(x=1\)，并分别取 \(x^1\) 系数，得到
\[
 \mathbb E_{\Lambda,V}2^{|\mathcal C_T|}\le e^\Delta,\qquad
 \mathbb E_{\Lambda,V}|\mathcal C_T|\le\Delta/\log 2,\qquad
 \mathbb E_{\Lambda,V}M_1\le \frac{p_1}{p_0}
       =z\,\mathbb E_\Lambda|F_T|.
 \tag{2}
\]
进一步 \(M_j\le [x^j]\prod_C(1+x^{k_C})\)，故
\(\mathbb E_{\Lambda,V}M_j\le p_j/p_0\) 对所有 \(j\ge1\) 成立。

设 \(B_{\ge2}=\{\exists C\in\mathcal C_T:k_C\ge2\}\)。若完整样本在尾窗非空且未发生 \(B_{\ge2}\)，则至少有一个单尾点分量。因此
\[
 z\,\mathbb E_\Lambda|F_T|
 \ge (1-e^{-\Delta})-\Pr_{\Lambda,V}(B_{\ge2}).
 \tag{3}
\]
也可以保留尾部期望占据量，得到
\[
 z\,\mathbb E_\Lambda|F_T|
 \ge \mathbb E_{\mu_V}|A\cap T|
        -2\mathbb E_{\Lambda,V}\sum_{C\in\mathcal C_T}\binom{k_C}{2}.
 \tag{4}
\]
点态理由是 \(k\le2\binom{k}{2}\) 对 \(k\ge2\) 成立。特别地，当 \(\Delta\) 为常数量级时，如果旧样本几乎从无可加点，完整样本非空尾的配置便必须多半由含至少两个尾点的同一个可换色分量解释。即使尾窗有许多点，(2) 也只容许有常数阶的分量数。

更量化地，设 \(\epsilon=\Pr_\Lambda(F_T\ne\varnothing)\)，\(H=|T|\)。逐一固定加入的 \(j\) 元子集，给出 \(p_j/p_0=z^j\mathbb E_\Lambda i_j(F_T)\le z^j\binom Hj\epsilon\)，其中 \(i_j\) 是独立 \(j\) 元子集数。因此任取整数 \(R\ge1\)，
\[
 \Pr_{\Lambda,V}(\exists C:\ 1\le k_C\le R)
       \le \epsilon\sum_{j=1}^{R} z^j\binom Hj .                   \tag{5}
\]
如果 \(\epsilon\le\exp(-cN^\theta)\)、\(\Delta\) 有正的常数下界并有常数上界，那么 \(R=\lfloor c' N^\theta/\log(2N)\rfloor\) 对足够小的 \(c'\) 给出指数小的右端。在完整样本尾窗非空时，几乎每个接触尾窗的分量都必有超过 \(R\) 个尾点。配分函数的稀有分支因而变成两份实际样本中可观察的大分量事件。

这个事件的确能出现在真实平方差图上。另一份构造给出完整连续尾窗 \(J\) 的一个连续前缀 \(T\)，在只从旧区间删 \(O(H\sqrt N)\) 个位置后有 \(1\le\Delta\le1+\log(1+z)\) 及 \(\epsilon\le H(1+z)^{-\lceil H^\kappa\rceil}\)，其中 \(H=|J|\) 且当前可取固定 \(0<\kappa<0.00410\)。代入 (5)，取 \(R=\lfloor c_zH^\kappa/\log(2H)\rfloor\)。于是当完整样本尾窗非空时，除 \(\exp(-\Omega_z(H^\kappa))\) 的异常概率外，每个接触尾窗的换色分量都有超过 \(R\) 个尾点。与此同时 (2) 给出分量数一致有界的指数矩。对 \(H=N^\beta\)、\(0<\beta<0.25807\)，旧宿主仍保留完整旧区间独立数、总对数压力和点密度的 \(1-o(1)\)。因此总体容量或压力的相对稳定不足以把完整区间约化到这种裁剪。 [连续尾窗的实际构造](rare-old-configurations-and-contiguous-square-tail-pressure.md)

## 两个尾点没有共同旧邻居仍可相连

如果 \(T\) 全在旧域右边，两个不同尾点 \(y<y'\) 的共同旧卫点 \(x\) 需要
\[
       y'-y=s^2-r^2=(s-r)(s+r),\qquad r,s\ge1 .
\]
所以一切这样的共同卫点离 \(y'\) 至多 \((y'-y)^2\)。当尾点差等于 \(2\) 时，平方差模四排除任意共同旧邻点。这个约束只控制路径长二，无法推出 (3) 所需的全部分量上界。

事实上，对任意偶数 \(r\ge2\)，取旧域 \(\Lambda=\{0,(r-1)^2,r^2\}\)，尾域 \(T=\{2r^2,2r^2+2\}\)。这五个位置的真实诱导平方差图恰是路径
\[
      2r^2\ --\ r^2\ --\ 0\ --\ (r-1)^2\ --\ (2r^2+2).
\]
四条边的差分别是 \(r^2,r^2,(r-1)^2,(r+1)^2\)。非边差中 \(2,\ r^2+2,\ 2r^2+2\) 模四为二，\(2r-1,\ (r+1)^2-2\) 模四为三。余下一项 \(2r^2\) 由于 \(\sqrt 2\) 无理也非平方。取两次实际样本 \(B=\{r^2,(r-1)^2\}\)、\(A=\{0,2r^2,2r^2+2\}\) 时，两个尾点属于同一个四边分量。二者只隔两格，旧邻点却可随着 \(r\) 任意远离尾窗。对 \(z=1\)，这两份指定样本同时出现的概率是 \(1/(5\cdot13)=1/65\)，整个混合双样本实验恰有这一对产生双尾点分量。

此例属于真实诱导宿主。即使在完整几何区间填回其他位置，这一对占据配置仍合法且可出现，但它的权重比例会变化。要推进原指数问题，需对完整前缀或删三角公式所需左端平方邻域后的前缀，估计混合双样本出现多尾点分量的概率。计数单个共同守卫在原样本中发生的频率，无法自动处理四步及更长的同色连接。

在宽度 2 至 12 的完整区间上，程序用连续尾和隔点尾分别核验了 132 种尾域。式 (1) 的 2,541 个非零二元多项式系数逐项一致，因此有限检验不依赖选取固定活度。程序还穷举核验了 \(2\le r\le1024\) 的 512 个偶数根四步路径。对 \(r=4a+2\) 的全部六个非边差，Lean 可直接按模十六排除。 [复算](../../work/check_tail_disagreement_switching.py) · [Lean](../../MathlibResearch/TailDisagreement.lean)
