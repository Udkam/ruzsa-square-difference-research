# 一个固定比例的中点积分足以判定无平方差增长指数

记 \(D(n)\) 为 \(\{0,\ldots,n-1\}\) 中无正平方差集合的最大大小，令
\[
F(z)=\log D(\lfloor e^z\rfloor),\qquad z\ge0.
\]
选任意固定整数 \(k\ge2\)，置 \(h=1/k\)。以下判据只取相对中点跳幅 \(h\)。取大的 \(k\) 即可把它限制到任意指定的短跳区域。[原问题及已有结论](square-difference-exponent.md) · [逐点的局部中点判据](local-midpoint-criterion-after-the-occupancy-obstruction.md)

## 固定比例判据

定义
\[
G_h(z)=2F(z)-F((1-h)z)-F((1+h)z).
\]
若存在 \(z_0>0\) 使
\[
\int_{z_0}^{\infty}[G_h(z)]_+\,\frac{dz}{z^2}<\infty,                 \tag{1}
\]
则 \(\lim_{n\to\infty}\log D(n)/\log n\) 存在。这里 \([v]_+=\max(v,0)\)。更精确地说，增长指数存在当且仅当带符号积分
\[
\lim_{Z\to\infty}\int_{z_0}^{Z}G_h(z)\,\frac{dz}{z^2}              \tag{2}
\]
存在。该带符号积分的截断值总是有界。证明收敛或证明 (1) 仍需要无平方差问题的算术输入。

### 分块给出的正则性

由单调性与区间分块，\(0\le F(x)\le x\)，并且对 \(y\ge x\ge\log 2\)，
\[
0\le F(y)-F(x)
\le\log\left\lceil\frac{\lfloor e^y\rfloor}{\lfloor e^x\rfloor}\right\rceil
\le y-x+\log4.
\]
由此
\[
\left|\frac{F(y)}{y}-\frac{F(x)}{x}\right|
\le\frac{y-x+\log4}{y}.                                          \tag{3}
\]
令 \(g(t)=e^{-t}F(e^t)\)，所以 \(0\le g\le1\)。若 \(s\le t\) 且 \(e^s\ge\log2\)，则
\[
|g(t)-g(s)|\le 1-e^{s-t}+(\log4)e^{-t}.
\]
因此，每列 \(t_j\to\infty\) 都有子列，使 \(g(t_j+\cdot)\) 在每个紧区间一致收敛到连续函数 \(f:\mathbb R\to[0,1]\)。可以先在有理点作对角抽取，再用上式及紧区间上的有限网得到一致收敛。这个论证适用于阶梯函数 \(F\)。

### 边界积分与平移极限

写
\[
p=\frac{1-h}{2},\quad q=\frac{1+h}{2},\quad
\ell=-\log(1-h),\quad r=\log(1+h)
\]
及
\[
d(t)=g(t)-p\,g(t-\ell)-q\,g(t+r)
     =\frac{G_h(e^t)}{2e^t}.
\]
定义有限区间上的带符号平均
\[
J(t)=q\int_t^{t+r}g(s)\,ds-p\int_{t-\ell}^{t}g(s)\,ds.
\]
\(J\) 有界且局部绝对连续，几乎处处有 \(J'=-d\)。因而对 \(T=\log z_0\)，
\[
\int_T^t d(s)\,ds=J(T)-J(t)
=\frac12\int_{z_0}^{e^t}G_h(z)\,\frac{dz}{z^2}.                  \tag{4}
\]
若 (1) 成立，则 \(\int_T^\infty[d]_+<\infty\)。式 (4) 与 \(J\) 有界给出 \(\int_T^\infty[-d]_+<\infty\)，因此 \(J\) 收敛。

如果 \(g(t)\to c\)，直接有 \(J(t)\to \mu c\)，其中
\[
\mu=qr-p\ell
=\frac{(1+h)\log(1+h)+(1-h)\log(1-h)}{2}>0
\]
由 \(x\log x\) 的严格凸性得到。反过来，假定 \(J(t)\to J_\infty\)。对任意 \(t_j\to\infty\) 取上述平移收敛子列。对每个 \(s\in\mathbb R\) 用紧区间一致收敛取极限，可知
\[
q\int_s^{s+r} f(u)\,du-p\int_{s-\ell}^{s}f(u)\,du
=J_\infty.
\]
左侧对 \(s\) 可微，由此得到
\[
f(s)=p f(s-\ell)+qf(s+r),\qquad s\in\mathbb R.                  \tag{5}
\]

设 \(P=\ell+r\)。迭代 (5) 得
\[
f(s)=\mathbb E f(s+nr-PB_n),\qquad B_n\sim \operatorname{Bin}(n,p).
\]
把 \(s\) 平移 \(P\)，右边两次期望的权重相差一次概率质量函数的平移。若 \(b_{n,j}=\Pr(B_n=j)\) 在支撑外取零，由单峰性，
\[
|f(s+P)-f(s)|
\le\|f\|_\infty\sum_{j\in\mathbb Z}|b_{n,j+1}-b_{n,j}|
=2\|f\|_\infty\max_j b_{n,j}\longrightarrow0.
\]
最后一步用固定 \(0<p<1\) 时的二项峰值估计 \(O_p(n^{-1/2})\)，可由相邻概率的比值定位峰，再用 Stirling 公式。故 \(P\) 是 \(f\) 的周期。由 \(f(s-\ell)=f(s+r)\) 和 (5)，\(r\) 也是周期。若两者周期之比有理，则 \(mr=n\ell\) 对某些正整数 \(m,n\) 成立，也即
\[
(k+1)^m(k-1)^n=k^{m+n}.
\]
左边与 \(k\) 互素，矛盾。连续性和两个不可公度的周期使 \(f\) 为常数，且该常数必为 \(J_\infty/\mu\)。所有平移子列的极限相同，故 \(g(t)\to J_\infty/\mu\)。这等价于原整数增长指数收敛，因为 \(g(\log\log n)=\log D(n)/\log n\)，且对一般 \(z\to\infty\)，\(\log\lfloor e^z\rfloor/z\to1\)。

## 只控制靠近上指数的尺度

令 \(b=\limsup_{t\to\infty}g(t)\)。任取固定 \(\nu>0\)，条件 (1) 可以进一步缩减为
\[
    \int_{\{z\ge z_0:\ F(z)/z>b-\nu\}}[G_h(z)]_+\,\frac{dz}{z^2}<\infty .
\]
为证此言，记 \(\mathcal P g(t)=p\,g(t-\ell)+q\,g(t+r)\)，取截断 \(u=(g-(b-\nu))_+\)。在 \(g>b-\nu\) 处，\(\mathcal P u\ge\mathcal P g-(b-\nu)\)，因而 \(u-\mathcal P u\le d\)。其余位置有 \(u=0\) 且 \(\mathcal P u\ge0\)。于是
\[
 [(I-\mathcal P)u]_+\le {\bf1}_{\{g>b-\nu\}}[d]_+.
\]
截断保留有界性和尾部等度连续性。上面的边界积分与二项平移证明对这两个性质直接适用，所以所述条件使 \(u\) 收敛。其上极限恰为 \(\nu\)，故最终 \(u>0\) 且 \(g\to b\)。逆否地，若原指数不收敛，则每一个这样的上指数带都承载无穷的正亏损积分。

与之相对，[短跳高阶矩](high-moment-obstruction-to-short-jump-square-occupancy.md#选取参数和整段峰值尺度)在一个固定的上指数带内统一排除了亚幂损失的平均根占位。取 \(h=1/k\) 足够小使该高阶矩适用，则在假设指数振荡时，即使只对上指数带内具有正亏损的尺度要求该占位下界，也不能覆盖积分中的无穷正亏损。

## 离散检验与带宽平均

对 \(z\in[\log n,\log(n+1))\)，中项 \(F(z)\) 恒定，两个移位项由 (3) 前的分块估计可知各改变 \(O(1)\)。取正部只增添 \(O(1)\) 误差，其 \(dz/z^2\) 加权误差可积。又因
\[
\int_{\log n}^{\log(n+1)}\frac{dz}{z^2}\asymp\frac{1}{n(\log n)^2},
\]
条件 (1) 等价于下列离散正项级数收敛。
\[
\sum_{n\ge3}\frac{
\left[
2\log D(n)-\log D(\lfloor n^{1-1/k}\rfloor)
                 -\log D(\lfloor n^{1+1/k}\rfloor)
\right]_+}{n(\log n)^2}<\infty.                                  \tag{6}
\]
枚举浮点幂时可改用整数 \(k\) 次根。一个足够的检验是在每个 \(z\) 壳 \([2^j,2^{j+1}]\) 中，除 \(dz/z\) 测度至多 \(\epsilon_j\) 的集合外有 \(G_h(z)\le \delta_j z\)，其中 \(\delta_j,\epsilon_j\ge0\) 且 \(\sum_j(\delta_j+\epsilon_j)<\infty\)。在例外集上直接用 \(G_h(z)\le hz+\log4\)。

还可在取正部前先平均尺度。固定 \(0<a<1\)，令
\[
S_a(z)=\frac1{1-a}\int_a^1F(uz)\,du.
\]
\(S_a\) 保留上面用到的单调和分块增长界，因而 (1) 可改为
\[
\int_{z_0}^{\infty}
\left[\int_a^1G_h(uz)\,du\right]_+\frac{dz}{z^2}<\infty.           \tag{7}
\]
由此先得 \(S_a(z)/z\to s_*\)。写 \(H(z)=\int_0^zF(u)\,du\)。将其按 \([a^{j+1}z,a^jz]\) 分层，得到
\[
\frac{H(z)}{z^2}=(1-a)\sum_{j\ge0}a^{2j}
                 \frac{S_a(a^jz)}{a^jz}
\longrightarrow\frac{s_*}{1+a}.
\]
因 \(F(u)\le u\)，可以用有界的几何尾取极限。由单调性，
\[
\frac{H(z)-H((1-\varepsilon)z)}{\varepsilon z}
\le F(z)\le
\frac{H((1+\varepsilon)z)-H(z)}{\varepsilon z}
\quad(0<\varepsilon<1).
\]
除以 \(z\)，先令 \(z\to\infty\)，再令 \(\varepsilon\downarrow0\)，给出 \(F(z)/z\to 2s_* /(1+a)\)。所以 (7) 也足以推出增长指数收敛。

## 两条适用边界

**接近可积阈值的慢振荡。** 对已记录的慢振荡标量例子，可在大 \(t\) 上写 \(g(t)=c+\varepsilon\sin(\log t)\)。此时
\[
d(t)=-\mu\,\varepsilon\frac{\cos(\log t)}{t}+O_h(t^{-2}).
\]
故 \(G_h(z)=O_h(z/\log z)\)，而 \(\int[d]_+=\infty\)。这是将既有标量反例应用于本判据。\(O(z/\log z)\) 的逐点亏损和 (2) 的统一有界均不能排除此类振荡。[既有慢振荡例子](power-defect-criterion.md#满足区间增长基本约束的两个反例)

**只有联合余数纤维容量的全阶模型。** 取固定 \(h\in(0,1)\)，设 \(N\asymp L^{1+h}\)，\(Q=\lfloor\sqrt{N/L}/4\rfloor\)。以下模型强制每批根对应的共同余数纤维满足真实容量数字，但标签没有共同的整数坐标。

取素数 \(p\in[Q^2/2,Q^2]\)，置 \(R=\lceil\log_p N\rceil=O_h(1)\)、\(M_0=\lfloor8^{-R}D(N)\rfloor\)。对足够大的 \(L\)，取 \(r=\lceil\log_p M_0\rceil\)、\(m=\lfloor M_0/p^{r-1}\rfloor\)、\(M=m p^{r-1}\)，则 \(r\le R\)、\(1\le m\le p\)，且 \(M\asymp_h D(N)\)。这里 \(r\ge2\) 可由最大度不超过 \(2\sqrt N\) 的平方差图的贪心独立集下界 \(D(N)\ge N/(2\sqrt N+1)\) 得到。

样本由 \(\mathbb F_p\) 上次数小于 \(r\) 的多项式组成，最高次系数限制在一个固定的 \(m\) 元集合，其余系数任意。给每个 \(q\in[Q,2Q)\) 选互异的评价点，取对应评价值为余数标签，借 \([p]\subseteq[q^2]\) 看作模 \(q^2\) 的标签。对任意 \(j<r\) 个根的任意有支持标签值，先固定最高次系数，由 Vandermonde 满秩知联合纤维恰有 \(M/p^j\) 个样本。若 \(j\ge r\)，插值给纤维至多一点。对前一情形，设 \(A=\operatorname{lcm}(q_1^2,\ldots,q_j^2)\)，则
\[
\frac{M}{p^j}\le\frac{D(N)}{(4Q^2)^j}
\le\frac{D(N)}{A}
\le D(\lceil N/A\rceil).
\]
最后一步用区间分块。当 \(j\ge r\) 时纤维的容量界同样显然。因此任意阶的共同余数纤维均通过真实 \(D\) 的数字上界。

每个单根的纤维相同大，归一质量 \(M/(pD(L))\ll_h D(N)/(Q^2D(L))\)。若 \(L\) 取上指数 \(b=\limsup_n\log D(n)/\log n<1\) 的峰值尺度，该比值至多 \(L^{-(1-b)h+o(1)}\)。在这个松弛中，即便用上所有根的交纤维容量与由这些有限随机变量产生的全部熵不等式，仍可出现固定幂的单根占位损失。若只取互异的素根，每组标签都可由中国剩余定理对应到一个整数余类，仍没有代表点落在 \(I_N\) 的保证。实际坐标必须来自同一个 \(I_N\) 并遵守平方差禁边，这些额外条件都未被模型假定。
