# 固定活度下占据点与可加入点的二阶比较

取 \(V\subseteq I_N=[0,N)\cap\mathbb Z\) 上的诱导平方差图，活度 \(z>0\) 固定。以概率 \(z^{|A|}/Z_V\) 抽独立集 \(A\)。令
\[
 F(A)=\{y\in V\setminus A:\Gamma(y)\cap A=\varnothing\}
\]
为可以直接加进 \(A\) 的位置，\(p_x=\Pr(x\in A)\)，以及
\(\xi_x=1_{x\in A}-z\,1_{x\in F(A)}\)。\(F(A)\) 内可以有平方边。以下对每个事先指定的诱导宿主成立，也可先强制占据任意合法核心 \(C\)，再在 \(V\setminus(C\cup\Gamma(C))\) 上应用。

## 二阶矩只在真实平方边上有交叉项

单点开关给出 \(\Pr(x\in A)=z\Pr(x\in F(A))\)，故 \(\mathbb E\xi_x=0\)。对异点 \(x,y\) 若无平方边，同一其余配置上可独立打开两个点。全空且均可加入、仅占据一端且另一端可加入、两端均占据的四种概率按 \(1:z:z:z^2\) 排列。于是 \(\mathbb E[\xi_x\xi_y]=0\)。若有平方边，则只有两点均可加入会产生非零交叉项。因此对任意事先指定的实数权重 \(w_x\)，有精确恒等式
\[
 \mathbb E\left(\sum_{x\in V}w_x\xi_x\right)^2
 =(1+z)\sum_{x\in V}w_x^2p_x+
      2z^2\!\!\sum_{\{x,y\}\in E(V)} w_xw_y\,\Pr(x,y\in F(A)).
 \tag{1}
\]
这里的期望来自同一份硬核样本。尤其对 \(W\subseteq V\)，末项除 \(2z^2\) 后恰是 \(F(A)\cap W\) 的期望平方边数。

## 唯一旧卫点的算术界

令 \(\tau_*(N)=\max_{1\le n\le N}\tau(n)\)、\(k_N=1+16\tau_*(N)=N^{o(1)}\)。固定 \(x\in V\)，其平方邻域 \(\Gamma(x)\) 中由真实平方边形成的图，度数至多 \(k_N-1\)。事实上固定邻点 \(y=x+\sigma r^2\)，另一邻点 \(y'=x+\sigma' q^2\) 与之相连时有 \(\sigma r^2=\sigma' q^2\pm d^2\)，右侧按符号分成平方差和平方和。前者分解为 \((q-d)(q+d)\)，后者的有序带符号解数至多为 \(4\tau(r^2)\)。合计至多 \(16\tau(r^2)\) 个可能邻点。由此 \(\Gamma(x)\) 有至多 \(k_N\) 种颜色。给定任意 \(\epsilon>0\)，对充分大的素数 \(p\) 有 \(a+1\le p^{\epsilon a}\) 对所有 \(a\ge1\) 成立。把其余有限个素数的常数因子相乘，即得 \(\tau_*(N)\ll_\epsilon N^\epsilon\)。

在 \(A\) 含 \(x\) 时，记 \(J_x(A)=\{y\in\Gamma(x):\Gamma(y)\cap A=\{x\}\}\)。对 \(\Gamma(x)\) 的任一独立颜色类 \(C\)，删去 \(x\) 后可以从 \(J_x(A)\cap C\) 任取一批一起加入。原 \(A\) 与所加子集能由新配置唯一恢复，因为原 \(A\) 在 \(C\) 中没有点。对权重求和给出
\[
   \mathbb E\!\left[(1+z)^{|J_x(A)\cap C|}\mid x\in A\right]
      \le z/p_x .
\]
取对数后用 Jensen 并对颜色相加，得到
\[
    \mathbb E\bigl[|J_x(A)|\mid x\in A\bigr]
      \le \frac{k_N}{\log(1+z)}\log(z/p_x).
 \tag{2}
\]
对有边的 \(x,y\)，从两点均可加入的配置打开 \(x\)，恰好得到 \(x\) 是 \(y\) 唯一旧邻点的配置。因此
\[
                z\Pr(x,y\in F(A))=\Pr(x\in A,\ y\in J_x(A)).
\]
结合 (1)、(2) 和 \(2w_xw_y\le w_x^2+w_y^2\)，对任意实权重都可得
\[
    \mathbb E\left(\sum_x w_x\xi_x\right)^2\le\sum_x w_x^2\,v_x,\qquad
    v_x=p_x\left(1+z+\frac{zk_N}{\log(1+z)}\log(z/p_x)\right).
 \tag{3}
\]
这给协方差二次型一个非负对角上界。权重可以带符号，且界对一切已给定权重使用同一份 \(v_x\)。大于单点核心的多根联合 Hall 界使用相同的交换思想，目标是每份样本的例外根数。[多根概率定理](gibbs-square-shifts-with-simultaneous-hall-matchings.md)

## 短平方步长窗口、可加入集合与总占据量

### 同一份样本的自由平方边度数

交换计数直接给出比期望更强的结果。若 \(x\in A\) 且 \(|J_x(A)|\ge k_N t\)，某个颜色类中至少有 \(t\) 个只由 \(x\) 阻挡的点，故无条件的事件概率至多 \(z k_N(1+z)^{-t}\)。每个 \(x\in F(A)\) 可打开成 \(A'=A\cup\{x\}\)，且 \(\deg_{F(A)}(x)=|J_x(A')|\)。打开 \(x\) 使样本权重乘 \(z\)，所以对任意整数 \(t\ge1\)，
\[
         \Pr(\Delta(F(A))\ge k_N t)\le |V|\,k_N(1+z)^{-t}.
\]
故对任意固定 \(P>0\)，以 \(1-O_z(N^{-P})\) 的概率，同一份样本的 \(F(A)\) 的最大平方边度数为 \(O_{z,P}(k_N\log(2N))\)。在该事件上对所有 \(W\subseteq V\)，包括知道样本后再选的 \(W\)，均可在 \(F(A)\cap W\) 内同时加入至少 \(|F(A)\cap W|/(1+O_{z,P}(k_N\log(2N)))\) 个点。

### 窗口平均误差

记 \(m_W=\sum_{x\in W}p_x\)，\(m=m_V\)。由单点开关，\(\mathbb E|F\cap W|=m_W/z\)。由对数凹性，
\[
    v_W:=\sum_{x\in W}v_x
 \le (1+z)m_W+\frac{zk_N}{\log(1+z)}m_W\log(z|W|/m_W),
 \tag{4}
\]
空窗口取零。因此
\[
 \mathbb E e(F\cap W)\le \frac{k_N}{2z\log(1+z)}m_W\log(z|W|/m_W).
\]
有限图的随机顺序取点给 \(\alpha(G)\ge |G|^2/(|G|+2e(G))\)。将其用于 \(F\cap W\)，再以 Cauchy–Schwarz 对样本求期望，得到
\[
 \mathbb E\alpha(F\cap W)\ge
 \frac{m_W}{z\bigl(1+(k_N/\log(1+z))\log(z|W|/m_W)\bigr)} .
\]
故在平均意义下，可同时加入的点数只比 \(m_W\) 少次幂因子，只要 \(m_W/|W|\) 至少为某个固定负幂。

取平方步长 \(q^2\) 和点数 \(H\)，满足 \(q^2(H-1)\le N/2\)。在所有整个平方步长窗口落入 \(I_N\) 的起点中均匀选 \(a\)，令 \(W=(a+q^2 I_H)\cap V\)。每个位置属于至多 \(H\) 个候选窗口，故由 (3)、(4)
\[
 \mathbb E_{a,A}\bigl(|A\cap W|-z|F(A)\cap W|\bigr)^2
      \le \frac{2H}{N}v_V
      \ll_z \frac{H m}{N}\, k_N\bigl(1+\log(1+N/m)\bigr).
 \tag{5}
\]
在完整区间上，以 \(m/N\) 作统一全局密度，其量级也就是 \(D(N)/N\) 至多损失一个对数。事实是熵链式法则给 \(\log Z_V=\mathcal H(A)+m\log z\le m\log(ez|V|/m)\)，并有 \(\log Z_V\ge D(V)\log(1+z)\) 及 \(m\le D(V)\)。因此对任意固定 \(\epsilon>0\)，若 \(H m/N\ge N^\epsilon\)，以 \(N^{-\epsilon/4}Hm/N\) 作绝对误差，失败概率至多 \(N^{-\epsilon/2+o(1)}\)，对允许的 \(q,H\) 统一。该概率针对共同独立采样的起点与硬核样本。

若进一步 \(q^2(H-1)\le N^{1-\epsilon}\) 且 \(V=I_N\)，则随机起点下 \(\mathbb E|A\cap W|=(1+o(1))Hm/N\)。除端部宽 \(q^2(H-1)\) 的两段外，每个点恰被计 \(H\) 次。两端的期望占据点数之和至多 \(2D(\lceil N^{1-\epsilon}\rceil)\ll N^{-\gamma\epsilon}D(N)=o(m)\)，这里 \(\gamma>0\) 来自已知一致平方放大。[全尺度容量比较](nested-interval-amplification.md)

### 同一份样本的高阶矩和全窗口偏差

设 \(d_W\) 是 \(W\) 的真实独立数，\(r\ge1\) 为固定整数。对每个非空的预定 \(W\)，有
\[
 \mathbb E\left|\sum_{x\in W}\xi_x\right|^{2r}
 \ll_{z,r} d_W^r\bigl(k_N\log(2N)\bigr)^{2r}.
 \tag{6}
\]
将左侧展开为 \(2r\) 个具名位置的有序元组。若某个位置只出现一次，且与元组其他位置均无平方边，先条件于其他所有点的占据情况，该点的 \(\xi\) 的条件均值为零，其他因子均固定。故该元组的期望为零。余下元组对应一个 \(2r\) 个标签的图，同位置或有平方边时连边。每个连通分量都至少有两个标签，因而分量数 \(c\le r\)。

在一份样本中，只有 \(A\cup F(A)\) 中的位置具有非零因子。该支撑诱导图的边全部在 \(F(A)\) 内。若自由图最大度至多 \(J\)，那么在 \(W\) 中的整个支撑至多 \((J+2)d_W\) 个点，因为 \(A\cap W\) 合法，且 \(F(A)\cap W\) 可用至多 \(J+1\) 色着色。固定标签分量及各分量的一棵生成树后，每个分量的首位置至多有 \((J+2)d_W\) 种选择。其余每个位置必须与树上的父位置相同或相邻，至多有 \(J+1\) 种选择。因此总数至多 \(C_r[(J+2)d_W]^c(J+1)^{2r-c}\le C_rd_W^r(J+2)^{2r}\)。每项绝对值至多 \(\max(1,z)^{2r}\)。取 \(J=O_{z,r}(k_N\log(2N))\) 使异常概率为 \(O(N^{-2r-1})\)，异常事件下直接用 \(N^{2r}\max(1,z)^{2r}\) 界定所有绝对项。结合前面的零期望消去即得 (6)。

由 (6) 和联合界，对任意固定 \(\eta,P>0\)，以至少 \(1-O_{z,\eta,P}(N^{-P})\) 的概率，以下式子同时覆盖同一份样本的每个落在 \(I_N\) 中的平方步长窗口 \(W=(a+q^2 I_H)\cap V\)：
\[
         \big||A\cap W|-z|F(A)\cap W|\big|
            \ \le\ N^\eta \sqrt{D(H)} .
 \tag{7}
\]
确实 \(d_W\le D(H)\)，\(k_N=N^{o(1)}\)，不同位置窗口不到 \(N^3\) 个，取 \(2r\eta>P+4\) 即可。这个结论允许在看到样本后再选 \(a,q,H\)。它与 (5) 的不同之处在于所有窗口同时控制，误差使用 \(\sqrt{D(H)}\)。

### 固定活度样本的极值赤字

在完整区间，Gibbs 样本通常还有一个与 \(D(N)\) 同幂阶的极值赤字。具体地，固定 \(z>0\)，令 \(d=D(N)\)。对任意固定 \(P>0\)，以至少 \(1-O_{z,P}(N^{-P})\) 的概率，
\[
       d-|A|\ \gg_{z,P}\ \frac{d}{\,k_N(\log(2N))^2\,}.
 \tag{8}
\]
先用 \(Z_N\ge(1+z)^d\) 和小集合的计数上界 \(\sum_{k\le s}\binom Nk z^k\le (N+1)^{s+1}\max(1,z)^s\)，得 \(\Pr(|A|<c_z d/\log(2N))\le\exp(-c'_z d)\)，对足够小的 \(c_z>0\) 及大 \(N\) 成立。式 (7) 取全区间，利用已知 \(d\gg N^\gamma\) 及任一 \(\eta<\gamma/2\)，得到 \(|F(A)|\gg_z d/\log(2N)\)。在最大度事件上从 \(F(A)\) 贪心抽取可同时加入的独立集，即得 (8)。因此直接把确定性 Hall 亏损界中的 \(D(N)-|A|\) 代入固定活度样本，不能预期得到次幂量的赤字预算。概率交换计数避开了这项损失。

### 与原指数的关系

式 (5) 到达平均占据数从常数开始增长的窗口尺度 \(H\asymp N/m\) 附近。它说明在略长的真实窗口里，已占点和可加入点的计数差具有平方根量级的上界。直接用这一估计还不能把固定宿主 \(I_N\) 的普通位置替换为变化宿主 \((0,t)\) 的双端概率 \(K_t\)。

在压力增加至多对数级时，可以对这一宿主切换做单侧控制。设 \(T\subseteq V\)，\(\Lambda=V\setminus T\)，\(\Delta=\log Z_V-\log Z_\Lambda\)，先在 \(\Lambda\) 按活度 \(z\) 抽 \(A\)，记 \(F_T=\{y\in T:\Gamma(y)\cap A=\varnothing\}\)。先选旧点再选新点给出精确等式
\[
                     \exp(\Delta)=\mathbb E_\Lambda Z_{F_T}.
\]
所以 \(\mathbb E_\Lambda\alpha(F_T)\le\Delta/\log(1+z)\)，由 \(Z_{F_T}\ge(1+z)^{\alpha(F_T)}\) 和 Jensen 得到。另一方面，\(\Lambda\) 的硬核测度恰是全宿主条件于 \(A\cap T=\varnothing\)，条件的概率为 \(\exp(-\Delta)\)。若 \(\Delta\le C\log(2N)\)，将同一样本的可加入图最大度界放到这个条件下，只需在原来的尾概率中多预留 \(N^{-C}\)。在该条件下 \(F_T=F(A)\cap T\)。因此对任意固定 \(P>0\) 有
\[
             \mathbb E_\Lambda |F_T|
       \ \ll_{z,C,P}\ k_N\log(2N)\,\Delta+N^{-P}.                  \tag{9}
\]
这在 \(\exp(\Delta)\) 较大时优于直接的 \(\mathbb E_\Lambda|F_T|\le(\exp(\Delta)-1)/z\)。它对已经去掉左端平方邻域的宿主和任一右尾窗同样成立。当前仍缺反向估计，即何时可从真实压力或先前端点空缺推出右尾窗内足够多的可加入点，以及这些点如何在三角加权窗口所要求的长度上分布。[三角窗口与原指数](triangular-window-packing-for-square-endpoint-pressure.md)

有限核验在宽度 1 至 16 的完整诱导区间、钉端点后剩余宿主和删部分余类后的宿主上分别取 \(z=1/2,1,2\)。888 项单点比例、846 项颜色类交换矩和 3,651 项二点恒等式均通过精确有理数复算。另在宽度 1 至 12 的完整区间上精确验证了 2,239 项活度一的四次消去。Lean 核验了相容双点的四权重消去和非负对称核的行和对角控制。[复算程序](../../work/check_available_square_site_variance.py) · [Lean 源码](../../MathlibResearch/AvailableSquareSiteVariance.lean)
