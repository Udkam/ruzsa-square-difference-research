# 小平方模数与大素数筛选下的仿射乘积保留界

令 \(I_U=\{0,\ldots,U-1\}\)，\(D(U)\) 为其真实的无平方差最大容量。取固定 \(\gamma=0.758076425>3/4\)，使用[全尺度放大](nested-interval-amplification.md)给出的 \(D(W)\gg_\gamma (W/v)^\gamma D(v)\)（\(W\ge v\ge1\)）。记 \(\Delta=2\gamma-3/2>0\)。

## 平移后的两集计数

设 \(X,Y\subseteq I_W\) 都无平方差，大小为 \(s,t\)。设 \(M\) 为奇无平方因子整数，\(M^2\le W\)。写 \(L_M(z)\) 为 \(z\) 在每个 \(p\mid M\) 上都是非零平方的指示函数，\(\rho(M)=\prod_{p\mid M}(p-1)/(2p)\)。取任意整数 \(\tau\) 及任何模 \(M\) 的单位 \(\lambda,\mu\)。则
\[
\left|\sum_{x\in X,y\in Y} L_M(\lambda x-\mu y+\tau)-\rho(M)st\right|
\le \rho(M)\sqrt{st}\,E_W^\ast(M),                                    \tag{1}
\]
其中
\[
E_W^\ast(M)=\sum_{\substack{d\mid M\\d>1}}
d^2 D(\lceil W/d^2\rceil)\prod_{p\mid d}\frac1{\sqrt p-1}
\ll_\gamma D(W)\left(\prod_{p\mid M}(1+3p^{-\Delta})-1\right).          \tag{2}
\]
空素因子积取 \(1\)，故 \(M=1\) 时 \(L_M=\rho(M)=1\)，误差为零。

证明 (1) 时可设 \(s,t>0\)。模奇素数 \(p\) 的单位平方指示函数，其归一化傅里叶系数在零频为 \((p-1)/(2p)\)，非零频的绝对值由二次 Gauss 和估计为至多 \((\sqrt p+1)/(2p)\)。频率分母约分后为 \(d\) 时，CRT 给出整体系数相对零频的绝对值至多 \(\prod_{p\mid d}1/(\sqrt p-1)\)。

对 \(X\) 的任一模 \(d\) 纤维，再分成 \(d\) 个模 \(d^2\) 纤维。各纤维除以平方步长 \(d^2\) 后仍无平方差，长度至多 \(\lceil W/d^2\rceil\)。因此模 \(d\) 的最大占用至多 \(dD(\lceil W/d^2\rceil)\)。对 \(X\) 上的均匀概率测度 \(\nu_X\)，Parseval 给出
\[
\sum_{a\bmod d}|\widehat{\nu_X}(a/d)|^2
\le d^2D(\lceil W/d^2\rceil)/s .
\]
\(Y\) 同理。对约分分母等于 \(d\) 的频率作 Cauchy–Schwarz。单位乘因子重排这些频率，\(\tau\) 的指数因子模长为 \(1\)，于是得到 (1)。由全尺度放大，\(d^2 D(\lceil W/d^2\rceil)\ll_\gamma D(W)d^{2-2\gamma}\)。再用 \((\sqrt p-1)^{-1}\le3/\sqrt p\) 展开乘积，即得 (2)。共同根基上一个集合的有序计数见[先前的素因子估计](ordered-square-conflicts-on-common-radicals.md)。

## 每对高行自选模数时的保留界

取实际无平方差高标签 \(B\subseteq I_V\)，整数平方步长 \(m=q^2\ge U\)，以及任意无平方差的保留行 \(A_b\subseteq I_U\)，\(b\in B\)。行可从同一份精确低位极值集各自删点得出。保留点的物理坐标为 \(a+mb\)。取固定平方模数 \(Q\)。对每个 \(b<c\) 可分别选任意奇数 \(T_{bc}\)，满足
\[
\gcd(Q,T_{bc})=1,\qquad Q\operatorname{rad}(T_{bc})^2\le U .
\]
把 \(M_{bc}=\operatorname{rad}(T_{bc})\) 及 \(W=\lceil U/Q\rceil\) 固定下来。考虑这种局部证书：对每个 \(b<c\) 及每个 \(a\in A_b,\ a'\in A_c,\ a\ne a'\)，要求有向物理差 \(m(c-b)+a'-a\) 在模 \(QT_{bc}\) 下为非平方。同行及相同低位标签的组合已经由原集合排除整数平方差。尾模数可以先看到全部保留行再选，每对的素因子与指数均可不同。

令
\[
H=\max_{b<c}\left(2E_W^\ast(M_{bc})+\frac4{\rho(M_{bc})}\right).
\]
当 \(|B|\le1\) 时取 \(H=0\)。每种满足该局部证书的选法均有
\[
\sum_{b\in B}|A_b|\le |B|QH+Q^2D(W).                               \tag{3}
\]

把各行按低位余类 \(u\bmod Q\) 分组，给它们标上 \((b\bmod Q,u)\)。设两个不同行的同标组都超过 \(H\)。将两组中的低坐标写作 \(u+Qx,u+Qy\)，则 \(X,Y\subseteq I_W\) 都是真实无平方差集。两组间的物理差为
\[
Q\big(m(c-b)/Q+y-x\big).
\]
括号中的平移是整数。由 (1)，至少 \(\rho(M_{bc})|X||Y|/2\) 对使括号内的整数在每个尾素数上为非零平方。其中同低坐标的对至多 \(\min(|X|,|Y|)\)，小于前述下界。余下一对在模 \(Q\) 下为零平方，在每个尾素数模下为单位平方。因为 \(Q\) 本身是与尾素数互素的平方，各尾素数均为奇数，所以单位平方逐次提升到 \(T_{bc}\) 的任意指定素数幂。CRT 给出模 \(QT_{bc}\) 的平方，和证书的要求矛盾。于是 \(Q^2\) 种标记中每种至多有一个超过 \(H\) 的组。每组的容量至多 \(D(W)\)，所有其余组各贡献不超过 \(H\)，即得 (3)。

设 \(E_{\max}=\max_{b<c}\bigl(\prod_{p\mid M_{bc}}(1+3p^{-\Delta})-1\bigr)\)，\(\rho_{\min}=\min_{b<c}\rho(M_{bc})\)。当 \(|B|\ge2\) 时，结合全尺度放大，(3) 给出
\[
\frac{\sum_b|A_b|}{|B|D(U)}
\ll_\gamma Q^{1-\gamma}E_{\max}
       +\frac{Q}{\rho_{\min}D(U)}
       +\frac{Q^{2-\gamma}}{|B|}.                                     \tag{4}
\]
例如 \(Q=U^{o(1)}\)，尾模数各自含至多固定数量 \(k\) 的素因子且都至少为 \(U^\eta\)，以及 \(|B|\ge U^\beta\)，其中 \(\eta,\beta>0\) 固定时，(4) 是
\[
O_{\gamma,k}\!\left(U^{-\eta\Delta+o(1)}
                   +U^{-\gamma+o(1)}+U^{-\beta+o(1)}\right).
\]
因此这种模数范围内的筛选证书，对两份真实极值输入也只能保留乘积规模的一个负幂比例。若允许 \(Q\le U^\alpha\)，只要 \(\alpha(1-\gamma)<\eta\Delta\)、\(\alpha<\gamma\) 且 \(\alpha(2-\gamma)<\beta\)，同样得到负幂损失。

对预先指定的合法模数，把通过其全部局部平方检验的混合点对连边，得到一张局部平方图。若原低、高标签都取真实极值集，(4) 给出该图的独立数上界，因此任何极大匹配未覆盖的点数也至多为此上界。局部平方对可能是整数非平方，故该匹配没有给出真实平方差图的修复成本。若共同平方模数超出上述尺度，或尾根基的平方超过 \(U/Q\)，(4) 也未给出负幂损失。原仿射乘积的真实缺损和原增长指数问题仍开放。

有限核验见 [Python 检查器](../../work/check_affine_guards_with_a_small_core.py)。它在真实有限极值输入上检查 5,232 个带平移与单位乘因子的两集计数，并逐对复算了 1,092 个通过模 \(4\cdot3^3\) 检验的混合点对，其中 167 对是整数平方差。
