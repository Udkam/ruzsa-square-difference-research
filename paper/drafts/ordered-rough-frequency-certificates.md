# 有序相容盒上的共同三角多项式

若增长指数不收敛，则由[有序相容盒定理](ordered-local-square-boxes-and-joint-rough-cancellation.md)，在相应纪录尺度上有很多盒以及一个范数很小的上三角分块算子。以下从该算子构造能在许多盒上同时逼近常数 1 的三角多项式。第一种构造至多需要两个多项式。第二种构造用盒的次序把大部分系数预算限制在实部严格为负的完全二次和上。两种构造的全部最简分母都与事先指定的素数乘积互素。

## 有限形式

令 \(X_1<\cdots<X_m\) 为 \([0,N)\) 中非空的有序整数点集，\(\mu_i\) 为各自的均匀概率，\(\mu=\sum_i\mu_i\)（总质量为 \(m\)）。设 \(P\) 是给定素数列表 \(S\) 的乘积。记 \(\mathcal F\) 为最简分母 \(1<q\le Q_0\le\sqrt N,\ (q,P)=1\) 的有理频率，模 1 取值。允许从中删掉任意关于 \(\theta\mapsto-\theta\) 对称的一族频率，只要下述算子假设仍成立。写
\[
 G_\theta=q^{-1}\sum_{r\bmod q} e(\theta r^2),\qquad
 e(u)=\exp(2\pi i u),\qquad
 K(x,y)=1+\sum_{\theta\in\mathcal F}G_\theta e(\theta(x-y)).
\]
假设以计数测度计算，分块矩阵
\[
 T_{ij}(x,y)=\begin{cases}
 K(x,y)/\sqrt{|X_i||X_j|}&i<j,\\
 0&i\ge j
 \end{cases}
\]
满足 \(\|T\|_{2\to2}\le\epsilon\)，其中 \(\epsilon>0\)。在不删除频率的情形，按分母求和正是有序相容盒定理的核。该定理在假定 \(\liminf\log_N D(N)<s<\limsup\log_N D(N),\ s>3/4\) 下，给出 \(m\to\infty,\ m=N^{o(1)},\ |X_i|\ge D(N)N^{-o(1)}\) 和 \(\epsilon=N^{-c}\)（固定 \(c>0\)）。其 \(Q_0=N^\nu,\ 2(1-s)<\nu\le1/2\)。对素数列表的增长条件见该定理。

给非负对称权重 \(w_\theta\) 和 \(\epsilon'>0\)，说区间 \(I\subset\{1,\ldots,m\}\) 有下述逼近，指存在实值多项式 \(F(n)=\sum_{\theta\in\mathcal F}c_\theta e(n\theta)\) 满足
\[
 \sum_{\theta\in\mathcal F}\frac{|c_\theta|^2}{w_\theta}
  +\frac1{\epsilon'}\sum_{i\in I}\int|1-F|^2\,d\mu_i\le1.               \tag{1}
\]
零权重频率的系数须为零，求和时略去。特别地，这里控制的是各盒均方误差的**总和**。

1. 取 \(w_\theta=|G_\theta|,\ \epsilon'=\epsilon\)。删去至多一个盒，其余盒的下标可分成至多两个区间，每个区间都有 (1)。
2. 对任意 \(2\le t\le m\)，令
\[
 H_t=\sum_{d=1}^{t-1}\frac{1-d/t}{d},\qquad
 \epsilon'=(1+1/H_t)\epsilon,
\]
\[
 w_\theta=(1+1/H_t)(-\Re G_\theta)_+
    +\frac{\log2}{H_t}(\Re G_\theta)_+
    +\frac{\pi}{2H_t}|\Im G_\theta|.
\]
删去少于 \(t\) 个盒，其余下标可分成至多 \(t\) 个区间，每个区间都有 (1)。

例如 \(t=\lfloor\sqrt m\rfloor\) 对充分大的 \(m\) 可用。此时舍去的盒数占比趋于零，且每个多项式都满足
\[
 \sum_{\Re G_\theta\ge0,\ G_\theta\ne0}
       |c_\theta|^2/|G_\theta|\ll(\log m)^{-1}.                    \tag{2}
\]
这是系数预算的上界。在盒上删去这些系数可能改变函数值，(2) 本身没有控制删去后的逼近误差。

## 对偶性与区间分割

对实函数 \(h\in L^2(\mu)\)，记
\[
 z_\theta(h)=\int h(x)e(\theta x)d\mu(x),\qquad
 \|h\|_*^2=\sum_\theta w_\theta |z_\theta(h)|^2+\epsilon'\|h\|_{L^2(\mu)}^2 .
\]
设 \(I\) 是盒的连续下标区间。若 \(|\int h\,d\mu|\le\|h\|_*\) 对所有支撑于这些盒的 \(h\) 成立，则有 (1)。事实上将 \(h\) 映入
\[
 \big((\sqrt{w_\theta}z_\theta(h))_\theta,\ \sqrt{\epsilon'}h\big).
\]
在复数坐标上以实部内积作为实内积。像上的积分泛函范数至多 1，故由二范数至多 1 的向量表示。频率部分将系数乘 \(\sqrt{w_\theta}\) 并作共轭对称化，即得 \(F\)，剩余部分在各盒上等于 \((1-F)/\sqrt{\epsilon'}\)。共轭对称化不增大范数。反方向由 Cauchy–Schwarz 直接得到。

若 (1) 不成立，称 \(I\) 为坏区间。上面的等价性给出一个实函数 \(h\)，支撑于其盒上，满足 \(\int h\,d\mu=1,\ \|h\|_*<1\)。若不能找到 \(t\) 个互不相交的坏区间，就从下标 1 起取第一个坏前缀。去掉前缀的最后一个盒，前面保留的区间有 (1)。从下一个盒重新开始。遇到没有坏前缀的后缀时，整段保留。所有触发删除的前缀互不相交，故删除少于 \(t\) 次，得到至多 \(t\) 个非空保留区间。

对支撑于两个有序不交区间的实函数 \(h_i,h_j\)（前者在先），用计数向量 \(h_i(x)/\sqrt{|X_l|}\)（\(x\in X_l\)）等测试 \(T\)，得到
\[
 \left|\int h_i\,d\mu\int h_j\,d\mu
    +\Re\sum_\theta G_\theta z_\theta(h_i)\overline{z_\theta(h_j)}\right|
 \le\epsilon\|h_i\|_{L^2(\mu)}\|h_j\|_{L^2(\mu)}.                \tag{3}
\]
在第一种权重下，(3) 和 Cauchy–Schwarz 给出
\[
 \left|\int h_i\,d\mu\int h_j\,d\mu\right|\le\|h_i\|_*\|h_j\|_*.
\]
故不可能有两个不交坏区间，证明第一项。

## 调和权重对次序的利用

对任意 \(z_1,\ldots,z_t\in\mathbb C\)，记
\[
 L(z)=\sum_{i<j}z_i\overline z_j/(j-i),\quad
 B(z)=\sum_i|z_i|^2,\quad H'=\sum_{1\le d<t}1/d .
\]
有
\[
 -(\log2)B(z)\le\Re L(z)\le H'B(z),\qquad
 |\Im L(z)|\le(\pi/2)B(z).                                      \tag{4}
\]
右侧实部界用 \(2|z_i z_j|\le|z_i|^2+|z_j|^2\)。其余两式可将 \(L\) 的各项先乘 \(\rho^{j-i}\)，\(0<\rho<1\)。此和是 \(|\sum_i z_i e(iu)|^2\) 对 \(-\log(1-\rho e(u))\) 的积分，积分域取一周期。后者实部至少为 \(-\log2\)，虚部绝对值至多 \(\pi/2\)，因为 \(1-\rho e(u)\) 在右半平面。用 Parseval，再让 \(\rho\uparrow1\)。

现假设有 \(t\) 个不交坏区间，按次序取对应的函数 \(h_1,\ldots,h_t\)。将 (3) 乘以 \(1/(j-i)\) 对所有 \(i<j\) 求和，积分常数项合计为 \(tH_t\)。按频率应用 (4)，有
\[
 \begin{split}
 tH_t\le{}& \epsilon H'\sum_i\|h_i\|_{L^2(\mu)}^2\\
 &+\sum_\theta\left[H'(-\Re G_\theta)_++(\log2)(\Re G_\theta)_+
       +(\pi/2)|\Im G_\theta|\right]\sum_i|z_\theta(h_i)|^2.
 \end{split}
\]
因为 \(H'=H_t+(t-1)/t<H_t+1\)，右边不超过 \(H_t\sum_i\|h_i\|_*^2<tH_t\)，矛盾。区间分割即给出第二项。

## 在整个纪录集合上分段使用

有序相容盒定理还给出互不相交且等大的多批分组，组的大小相同，每批组数相同，覆盖至少 \(1-e^{-\rho H}\) 比例的纪录点。每批分别用上述第二种构造，取 \(t=\lfloor\sqrt m\rfloor\)。额外损失的点数占比小于 \(1/\sqrt m\)。在剩余点上使用分段多项式，按整个极值集的均匀概率计算，逼近 1 的均方误差至多 \(t\epsilon'/m\)。这是因为每批至多有 \(t\) 个区间，每个区间对各组的误差之和至多为 \(\epsilon'\)。所用的不同多项式总数上界为 \(e^{(1+\eta)H}t/m=N^{o(1)}\)。式 (2) 对每一个多项式都成立。不同批次的频率系数可以不同。

## 互素条件的作用与限制

若 \(S\) 包括所有不超过 \(Y\) 的素数，则所有分母都大于 \(Y\)。完全二次和满足 \(|G_\theta|\le\sqrt{2/q}\)，在上述两种权重下均有 \(\sum_\theta\sqrt q\,|c_\theta|^2\ll1\)。因此
\[
 \frac1N\sum_{0\le n<N}|F(n)|^2\ll Y^{-1/2}.
\]
事实上对任意整数 \(a\) 和仅含 \(S\) 内素因子的正整数 \(u\)，在 \(L\ge1\) 个连续整数参数上还有
\[
 \sum_{0\le j<L}|F(a+uj)|^2\ll L Y^{-1/2}+Q_0^{3/2}.             \tag{5}
\]
因为乘以 \(u\) 在每个分母的全部最简频率中是置换，不产生频率合并或分母下降。在带 \(Q/2<q\le Q\) 上用大筛得二范数上界 \(O((L+Q^2)^{1/2}Q^{-1/4})(\sum_{\rm band}\sqrt q\,|c_\theta|^2)^{1/2}\)。在各带间用三角不等式和 Cauchy–Schwarz，所需的 \(\sum_Q(L+Q^2)Q^{-1/2}\) 是两端分别控制的几何级数。取 \(L=N\) 时有 \(Q_0\le\sqrt N\)，若 \(Y\le Q_0\) 即给出整段上界，空频率族也显然成立。若 \(u\) 是平方数，变量置换还保持 \(G_{u\theta}=G_\theta\)。于是平方步长取子集后可追踪相同的希尔伯特空间权重及正负号。

[已有的共同负频率结果](common-negative-frequency-witness-on-record-points.md)在几乎整个极值集上给出同一测试，频率允许连续偏移，负号判据包含实变量权重的 Fourier 变换。该结果可让分母有一个列表外因子。这里控制的点限于提取出的有序盒，所占极值集比例可能趋于零。新增条件是无偏移、整个分母都与列表互素、共同多项式逼近常数，以及 (2) 中直接按完全二次和实部区分的系数预算。式 (5) 和平方步长下的权重不变性使同一多项式可在步长由列表内素数生成的多种等差数列上检验。

在纪录尺度，盒的密度可能只有 \(N^{s-1-o(1)}\)。(5) 的上界仍允许在这样的稀疏点集上逼近 1。对 \(\Re G_\theta\ge0\) 的小预算也没有足够强的限制估计来保证盒上的贡献小。故这些必要条件尚未排除指数振荡。
