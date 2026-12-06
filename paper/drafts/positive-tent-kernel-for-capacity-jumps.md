# 把有符号通量写成真实容量跳点的正权计数

设 \(D(n)\) 是 \([0,n)\cap\mathbb Z\) 中无正平方差集合的最大基数，\(F(z)=\log D(\lfloor e^z\rfloor)\)，\(g(t)=e^{-t}F(e^t)\)。固定 \(0<h<1\)，记
\[
p=\frac{1-h}{2},\quad q=\frac{1+h}{2},\quad
\ell=-\log(1-h),\quad r=\log(1+h),\quad \mu=qr-p\ell>0.
\]
对有界可测函数 \(u\)，令
\[
\begin{split}
d_u(t)&=u(t)-p u(t-\ell)-q u(t+r),\\
J_u(t)&=q\int_t^{t+r}u(v)\,dv-p\int_{t-\ell}^t u(v)\,dv .
\end{split}
\]
其中 \(J'_u=-d_u\) 几乎处处成立。若 \(h=1/k\) 且 \(k\ge2\) 为整数，\(J_g(t)\) 有极限等价于 Ruzsa 增长指数存在。下面给出 \(J_g\) 的正核表达式、一次跨越上指数带必付的正亏损预算，以及保留任意有限个真实容量值的标量障碍。[固定比例的等价判据](a-fixed-proportional-midpoint-integral-criterion.md)

## 精确的正核恒等式

令
\[
\rho_h(s)=\frac12\bigl(h-|e^s-1|\bigr)_+,\qquad
A_u(t)=\int_{-\infty}^t e^{v-t}J_u(v)\,dv.
\]
则
\[
A_u(t)=\int_{-\ell}^{r}\rho_h(s)u(t+s)\,ds,\qquad
A'_u=J_u-A_u,\qquad
\int_{\mathbb R}\rho_h(s)\,ds=\mu.                             \tag{1}
\]
为核对正性，写 \(J_u=\int K(s)u(t+s)\,ds\)，其中 \(K=q\mathbf1_{[0,r]}-p\mathbf1_{[-\ell,0]}\)，端点取值无关紧要。用 \(e^{-r}=(1+h)^{-1}\)、\(e^\ell=(1-h)^{-1}\) 得
\[
\int e^{-s}K(s)\,ds
=q(1-e^{-r})-p(e^\ell-1)=0.
\]
对 \(A_u\) 换积分次序，\(u(t+x)\) 的系数为
\[
e^x\int_{\max(x,-\ell)}^r e^{-s}K(s)\,ds
\]
当 \(x>r\) 时按零取值。它在 \(x\le-\ell\) 为零，在 \(-\ell\le x\le0\) 为 \((e^x-(1-h))/2\)，在 \(0\le x\le r\) 为 \(((1+h)-e^x)/2\)。这便是 \(\rho_h\)。取 \(u\equiv1\) 验证总质量。\(J_u\) 连续，直接对过去的指数加权积分求导得 \(A'_u=J_u-A_u\)。

对 \(g\)，令 \(t_n=\log\log n\)。分布意义下
\[
g'+g=\sum_{n\ge2}\frac{\log(D(n)/D(n-1))}{\log n}\,\delta_{t_n}.
\]
由 (1) 可得对每个 \(t\) 的精确恒等式
\[
\boxed{\displaystyle
J_g(t)=\sum_{n\ge2}\rho_h(t_n-t)
                  \frac{\log(D(n)/D(n-1))}{\log n}.}          \tag{2}
\]
实际只有 \(|\log n/e^t-1|\le h\) 的有限个 \(n\) 可能贡献。一个逐项验证是将 \(g(t)=e^{-t}\sum_{t_n\le t}\log(D(n)/D(n-1))\) 代入 (1)。作用于单项 \(e^{-t}\mathbf1_{t_n\le t}\) 后再施以 \(1+\partial_t\)，结果是 \(e^{-t_n}\rho_h(t_n-t)\)。\(\rho_h\) 在两个端点取零，因此公式没有边界项或跳点取值约定。

若将 \(F\) 换成近似它的有斜率界包络，也有连续版本。取已知的全尺度放大指数 \(\gamma>0\)，定义
\[
\widetilde F(z)=\sup_{y\ge0}\bigl(F(y)+\gamma(z-y)_+-(y-z)_+\bigr).
\]
由区间分块与一致放大，对 \(x\le y\) 有
\(\gamma(y-x)-O(1)\le F(y)-F(x)\le y-x+O(1)\)。因此 \(0\le\widetilde F-F=O(1)\) 且 \(\gamma\le\widetilde F'\le1\) 几乎处处。写 \(\widetilde g(t)=e^{-t}\widetilde F(e^t)\)，则
\[
J_{\widetilde g}(t)=\int_{-\ell}^r\rho_h(s)\widetilde F'(e^{t+s})\,ds,
\qquad J_{\widetilde g}(t)-J_g(t)=O_h(e^{-t}).
\]
这给出同一通量的局部斜率解释，并给出 \(\mu\gamma\le J_{\widetilde g}\le\mu\)。有界性本身仍容许通量振荡。[任意起始尺度的一致放大](nested-interval-amplification.md)

## 每次从低处经过上指数带再回落的成本

设 \(a=\liminf g\)、\(b=\limsup g\)，假设 \(a<b\)。取 \(0<\nu<b-a\) 与 \(0<h\le\nu/32\)，令 \(u(t)=(g(t)-(b-\nu))_+\)。由正部函数的凸性，
\[
(d_u(t))_+\le
\mathbf1_{\{g(t)>b-\nu\}}(d_g(t))_+.                           \tag{3}
\]
具体地，若中心不在带内，\(u(t)=0\) 且 \(d_u(t)\le0\)。若中心在带内，正部函数在该点的次梯度为 \(1\)，给出 \(d_u(t)\le d_g(t)\)。

对任意充分大的 \(t\)，分块估计给出
\(\sup_{|s|\le2h}|g(t+s)-g(t)|\le2h+o(1)\)，而 \([-\ell,r]\subset[-2h,2h]\)。因此 \(|A_u(t)/\mu-u(t)|\le\nu/8\)。取任意充分大的 \(t_0<t_1<t_2\)，满足
\[
g(t_0),g(t_2)\le b-\nu,\qquad g(t_1)\ge b-\nu/4.
\]
由正核知 \(A_u(t_1)\ge5\mu\nu/8\)，且 \(A_u(t_0),A_u(t_2)\le\mu\nu/8\)。式 (1) 的常数变易公式为
\[
A_u(y)=e^{-(y-x)}A_u(x)+\int_x^y e^{-(y-v)}J_u(v)\,dv
\qquad (y\ge x).
\]
它先给出 \(s\in[t_0,t_1]\) 使 \(J_u(s)\ge A_u(t_1)\)，再给出 \(s'\in[t_1,t_2]\) 使 \(J_u(s')\le A_u(t_2)\)，否则相应积分严格朝相反方向不等。于是
\[
\int_{t_0}^{t_2}\mathbf1_{\{g(t)>b-\nu\}}(d_g(t))_+\,dt
\ge \int_s^{s'}d_u(t)\,dt
=J_u(s)-J_u(s')
\ge\frac{\mu\nu}{2}.                                           \tag{4}
\]
这给出了每次完整往返所必需的明确成本。若有无穷次这种往返，可取两两内部不交的时间窗累加。此处 \(dt=dz/z\)，\(d_g(t)=G_h(z)/(2z)\)。因此，证明整个上指数带的正亏损面积有限，或者给出小于 \(\mu\nu/2\) 的远尾预算，都足以排除这样的往返。较大固定 \(h=1/k\) 时仍可用原有凸截断等价判据，不要求 (4) 的定量常数。

## 可直接在真实整数容量上核验的限制

称 \(n\ge2\) 为跳点，若 \(D(n)>D(n-1)\)。此增量必为 \(1\)，且跳点处每份精确极值集都包含 \(0,n-1\)。反之，若 \(D(n)=D(n-1)\)，将 \(I_{n-1}\) 的一份极值集置入 \(I_n\) 即得不含右端点的极值集。特别地，\(n-1\) 为正平方时 \(n\) 不能在 (2) 中贡献。

只计这一条逐位置限制，能够省掉的总通量变差有限。事实上，给这些本来禁止的位置 \(n=k^2+1\) 各配一个假想单位跳点，按 (2) 的权重，其原子质量至多
\[
\frac{1}{D(k^2)\log(k^2+1)}\ll\frac{k^{-2\gamma}}{\log(k+1)} .
\]
这里使用已知 \(\gamma>1/2\)，故总质量可求和。正核 \(\rho_h\) 的总变差为 \(h\)，所以这批假想跳点对 \(J\) 的累计绝对变差至多 \(h\) 乘总质量。要从端点约束获得实质的远尾控制，还需使用真实跳点之间的耦合。

还可对每个合法非平方跨度给出有限图上的精确判定。设
\[
V_n=\{x\in\{1,\ldots,n-2\}:x\text{ 和 }n-1-x\text{ 都不是正平方}\}.
\]
记 \(\alpha(V_n)\) 为 \(V_n\) 的实际平方差图的独立数。若 \(n-1\) 不是正平方，则
\[
D(n)=\max\{D(n-1),\,2+\alpha(V_n)\}.
\]
所以跳点当且仅当 \(\alpha(V_n)=D(n-1)-1\)。含两端的集合恰可使用 \(V_n\)，漏去一个端点的集合可置入 \(I_{n-1}\)，两项都可达到。

对固定 \(n\)，考虑有限集合
\[
B_n=\{u:2\le u<n,\ D(u)>D(u-1),\ D(n)=D(u)+D(n-u)\}.
\]
若 \(u\in B_n\)，每一份 \(I_n\) 的极值集沿切口 \(u\) 截成两段时两段各自达到容量。沿切口 \(n-u\) 同理。因此它同时包含 \(0,u-1,n-u,n-1\)。这对所有 \(u\in B_n\) 作用于同一份全局极值集，给出如下联合测试。

- \(B_n\) 本身无正平方差，它在任意 \(L\) 个连续整数中至多有 \(D(L)\) 个元素。
- 对任意 \(u,v\in B_n\)，\(|u+v-(n+1)|\) 不能为正平方，且 \(n-u\) 不能为正平方。
- 若 \(u\) 和 \(n-u\) 同为跳点，两张相接的极值截面会强制占据相距 \(1\) 的两点，故该切口不能饱和。

这是一条同时涉及真实跳点、精确切接饱和及平方约束的检验。式 (2) 计算通量时还要计入不满足精确切接饱和的全部跳点。当前没有估计把这些跳点的权重控制到 (4) 所需的远尾预算。[跳点的有限端点枚举](first-capacity-increment-can-require-a-nonexact-old-host.md)

## 保留任意长真实前缀的标量障碍

单靠有限容量表、区间分块和一致幂放大，不能排除 (4) 中的无穷次往返。事实上，给定任意整数 \(M\ge1\) 及 \(\gamma\le a_*<b_*<1\)，可构造正整数序列 \(D_*\)，满足
\[
\begin{gathered}
D_*(n)=D(n)\quad(1\le n\le M),\qquad
1\le D_*(n)\le n,\quad D_*(n+1)-D_*(n)\in\{0,1\},\\
D_*(n+m)\le D_*(n)+D_*(m),\qquad
D_*(kn)\ge c_* k^\gamma D_*(n)\quad(k,n\ge1),
\end{gathered}
\]
而其下、上增长指数为 \(a_*,b_*\)，对每个固定 \(0<\nu<b_*-a_*\) 及 \(0<h<1\)，在靠近上指数的带上具有无穷的正中点亏损积分。

先令 \(f(M)=D(M)\)，在 \(z=\log x\ge\log M\) 上将 \(\log f(e^z)\) 连续延长，斜率依次在 \(a_*\) 与 \(b_*\) 之间交替。选相邻段端点 \(Z_j\) 满足 \(Z_{j+1}/Z_j\to\infty\)。这使 \(f(x)\) 非降、\(f(x)/x\) 非增且趋零，并使增长指数在相邻两种段末分别趋于 \(a_*,b_*\)。在正整数上置 \(c(n)=D(n)\) 若 \(n\le M\)，其后置 \(c(n)=\lceil f(n)\rceil\)。令
\[
D_*(n)=\min\left\{\sum_{i=1}^m c(n_i):
            m\ge1,\ n_i\ge1,\ \sum_i n_i=n\right\},\quad D_*(0)=0.
\]
这是 \(c\) 的次可加闭包。对 \(n\le M\)，真实 \(D\) 的次可加性给出 \(D_*(n)=D(n)\)。因 \(c\) 非降，任意分解缩去一个单位只会减小费用，故 \(D_*\) 非降。次可加性及 \(D_*(1)=1\) 再给出单位增量约束。

当 \(n\) 充分大使 \(f(n)/n\le\min_{1\le i\le M}D(i)/i\) 时，每个分量均满足 \(c(n_i)\ge n_i f(n)/n\)。若 \(n_i\le M\)，用上述固定极小值比较。若 \(n_i>M\)，用 \(f(x)/x\) 非增。于是 \(D_*(n)=\lceil f(n)\rceil\) 在尾部精确成立。对 \(kn\) 到达此尾部且 \(n\ge M\)，用 \(f(kn)\ge k^{a_*}f(n)\)、\(D_*(n)\le\lceil f(n)\rceil\le2f(n)\)。只有有限个小的 \(n<M\) 需要通过固定起点 \(M\) 比较，且 \(kn\) 落不到尾部只有有限个 \((k,n)\)。所以可选统一 \(c_*>0\)。

令 \(F_*(z)=\log D_*(\lfloor e^z\rfloor)\)，写 \(H(z)=\log f(e^z)\)。在大 \(z\) 上 \(F_*(z)=H(z)+O(1)\)。在每次 \(b_*\to a_*\) 的斜率接点 \(Z_j\)，两边相对长 \(hZ_j\) 的区间最终各完全落在对应相邻段内。因此
\[
2F_*(Z_j)-F_*((1-h)Z_j)-F_*((1+h)Z_j)
=h(b_*-a_*)Z_j+O(1).
\]
由 \(H\) 在这些区间的 Lipschitz 界，取足够小而固定的 \(\delta>0\)，在每个 \([(1-\delta)Z_j,(1+\delta)Z_j]\) 上仍有 \(G_{h,*}(z)\ge h(b_*-a_*)Z_j/2\) 及 \(F_*(z)/z>b_*-\nu\)。一组这种互不重叠的区间已经使积分发散。这只说明有限容量数据与全尺度标量规律的逻辑限制。构造没有为 \(D_*\) 指定一族整数无平方差集。[仅凭尺度放大规律的已有振荡模型](scalar-consequences-of-square-scale-copying.md)
