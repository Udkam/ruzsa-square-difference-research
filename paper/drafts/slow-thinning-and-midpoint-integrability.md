# 真实无平方差前缀的慢删薄与中点积分的稳定阈值

记 \(D(N)\) 为 \(I_N=[0,N)\cap\mathbb Z\) 内无正平方差集的容量。对无限无平方差集 \(C\)，令 \(C(N)=|C\cap I_N|\)，并对充分大的 \(z,t\) 定义
\[
 F_C(z)=\log C(\lfloor e^z\rfloor),\qquad
 g_C(t)=e^{-t}F_C(e^t).
\]
对固定 \(h=1/k\)、整数 \(k\ge2\)，设
\[
 \ell=-\log(1-h),\quad r=\log(1+h),\quad
 p=\tfrac{1-h}{2},\quad q=\tfrac{1+h}{2},\qquad
 L_h g(t)=g(t)-p\,g(t-\ell)-q\,g(t+r).
\]
由 \(z=e^t\)，原中点正亏损积分恰为 \(2\int [L_hg_C(t)]_+\,dt\)。下面确定按前缀计数误差比较这类积分时的一个尖锐阈值，且阈值反例由真正的无平方差子集实现。[固定比例中点判据](a-fixed-proportional-midpoint-integral-criterion.md) · [最优下指数的正则变化宿主](stable-dilation-extremizers.md)

## 逐点删薄精确保留慢变权重

设一个无限整数集 \(C\) 具有统一的前缀集中界：存在 \(c,\eta>0\) 使全部充分大的 \(M\le N\) 满足
\[
             C(M)\le c(M/N)^\eta C(N).                                      \tag{1}
\]
若 \(\Phi(z)\ge0\)，且它在半直线 \([Z,\infty)\) 上的 Lipschitz 常数随 \(Z\to\infty\) 趋于零，则存在单一子集 \(C_\Phi\subset C\)，对所有充分大的整数 \(N\) 有
\[
 C_\Phi(N)\sim C(N)e^{-\Phi(\log N)},\qquad
 F_{C_\Phi}(z)=F_C(z)-\Phi(z)+o(1).                                         \tag{2}
\]
对小正整数及零补任意固定的 \([0,1]\) 权重。其余位置 \(x\in C\) 取权重 \(w(x)=\exp[-\Phi(\log x)]\)，不在 \(C\) 的位置取零。取累计权重整数部分增加的位置组成 \(C_\Phi\)。因为单点权重在 \([0,1]\)，一步增加至多一，且权重为零时不会增加。每个前缀的计数恰为该前缀总权重的整数部分。同一个选择对所有前缀成立。[Lean 累计取整引理](../../MathlibResearch/DiscreteGrowthPath.lean)

记 \(w(N)=\exp[-\Phi(\log N)]\)。固定 \(J\ge1\)，在 \(N2^{-J}\le x<N\) 上一致有 \(w(x)/w(N)=1+o_J(1)\)。当 \(x\) 和 \(N\) 都充分大时，若 \(N2^{-j-1}\le x<N2^{-j}\)，则 \(w(x)/w(N)\le 2^{(j+1)\eta/2}\)。由 (1)，所有 \(j\ge J\) 的这些段总贡献至多 \(O(2^{-J\eta/2})w(N)C(N)\)。这是从每段的点数上界 \(O(2^{-j\eta})C(N)\) 求和得到。极早的有限个点至多贡献一个常数，\(w(N)C(N)\to\infty\)，因为 \(\Phi(z)=o(z)\)，而固定较早 \(M\) 后 (1) 给出 \(C(N)\gg N^\eta\)。取整误差也至多一。先让 \(N\to\infty\)，再令 \(J\to\infty\)，即得 (2)。第二式还用到 \(\log\lfloor e^z\rfloor-z=O(e^{-z})\) 及 \(\Phi\) 的尾部 Lipschitz 界。所有步骤均保留无平方差性质。

本项目有两份可用的真宿主。第一份 \(A(N)\sim D(N)/w_0(N)\)，其中 \(w_0(N)\) 为已有的对数幂乘迭代对数幂。真实一致放大给出 \(D(M)/D(N)\ll (M/N)^\gamma\)，且 \(w_0(N)/w_0(M)\ll (N/M)^{\gamma/2}\)，所以 \(A\) 满足 (1)。第二份 \(B\subset A\) 达到下指数 \(a=\liminf\log_N D(N)>0\)，其计数满足 \(B(N)\sim N^a e^{-u(\log N)}\)，其中 \(u\) 凹且尾部 Lipschitz 常数趋零，由此它也满足 (1)。[两份真宿主及其一致界](stable-dilation-extremizers.md)

## 误差包络的可积阈值

若两个前缀对数计数的归一化误差满足
\[
       |g_C(t)-g_E(t)|\le \varepsilon(t),\qquad
       \int_{t_0}^\infty \varepsilon(t)\,dt<\infty,                         \tag{3}
\]
则两者的正亏损积分同时收敛或同时发散，且正部之差绝对可积。对差作用 \(L_h\)，三项各为可积函数的固定平移。再用正部函数的 1-Lipschitz 性即可。原变量中，(3) 是 \(\int |\log C(\lfloor e^z\rfloor)-\log E(\lfloor e^z\rfloor)|\,dz/z^2<\infty\)。特别地，对数幂损失给出的 \(O(\log z)\) 误差满足 (3)。

**尖锐性。** 设 \(\varepsilon(t)\) 最终非增、趋于零，且 \(\int^\infty \varepsilon(t)\,dt=\infty\)。有两份嵌套的真实无限无平方差集 \(B_\Phi\subset B\)，均达到下指数 \(a\)，均正则变化，且 \(0\le g_B-g_{B_\Phi}\le \varepsilon(t)+o(e^{-t})\)。对于每个 \(h=1/k\)，\(B\) 的中点正亏损积分有限，\(B_\Phi\) 的中点正亏损积分无穷。两者的带符号中点积分均收敛。这里一份固定的 \(B_\Phi\) 同时用于所有 \(k\)。

令
\[
 \alpha(t)=\tfrac13\int_0^1\varepsilon(t+s)\,ds,\quad
 \psi(t)=\alpha(t)(2+\cos t),\quad
 \Phi(z)=z\psi(\log z).
\]
\(\alpha\) 非增、趋零且不可积，几乎处处有 \(\alpha'(t)=(\varepsilon(t+1)-\varepsilon(t))/3\to0\)。因此 \(0\le\psi\le\varepsilon\)，且 \(\Phi\) 满足 (2) 所需的尾部 Lipschitz 界。式 (2) 给出 \(g_{C_\Phi}=g_C-\psi+o(e^{-t})\)。由于 \(\Phi\) 尾部 Lipschitz 常数趋零，权重在任何固定整数尺度倍数下的比值趋一。于是 \(B_\Phi(\lfloor\lambda N\rfloor)/B_\Phi(N)\to\lambda^a\) 对每个 \(\lambda>0\) 成立。也可由 \(B_\Phi(N)\sim N^a e^{-u(\log N)-\Phi(\log N)}\) 直接验证均匀最不利放大指数仍达到 \(a\)。

对任意固定 \(v\)，\(\alpha(\cdot+v)-\alpha\in L^1\) 尾部，这是对单调差积分后只剩两端长 \(|v|\) 的区间。因而
\[
 L_h\psi(t)=
       \alpha(t)\operatorname{Re}\big((1-p e^{-i\ell}-q e^{ir})e^{it}\big)+R_h(t),
       \qquad R_h\in L^1.                                                   \tag{4}
\]
系数非零。若为零，凸组合 \(p e^{-i\ell}+q e^{ir}\) 等于 1 迫使两相位均为 1，而 \(0<r=\log(1+h)<1\)。该论证事实上对所有 \(0<h<1\) 成立。按单位周期分段积分，\(\alpha\) 与任何非零等振幅余弦乘积的正部、负部都不可积。每个周期上的积分至少为一个正的常数乘该周期右端的 \(\alpha\)，后者级数因 \(\int\alpha=\infty\) 而发散。故 \(L_h\psi\) 的正负部均不可积。

对原来的 \(B\)，有 \(F_B(z)=az-u(z)+o(1)\) 且 \(u\) 凹，故 \(2F_B(z)-F_B((1-h)z)-F_B((1+h)z)\le o(1)\)。因此正部积分有限。由于 \(g_B(t)\to a\)，带符号积分根据原判据的边界公式收敛，故其负部也可积。从 \(L_hg_{B_\Phi}=L_hg_B-L_h\psi+o(e^{-t})\) 得 \(B_\Phi\) 的正负部均不可积。又因为 \(g_{B_\Phi}(t)\to a\)，其带符号积分仍收敛。可取 \(\varepsilon(t)=1/t\)，也可取 \(1/(t\log t)\) 和更慢发散的迭代对数包络。此构造说明在同一真实集合、正确的正则变化指数和所有固定倍数增长比之外，正部可积需要额外的信息。

把同一删薄用于第一份近 \(D\) 宿主 \(A\)，则 \(A_\Phi\) 与 \(A\) 分别具有同样的真实上下指数，且
\[
 0\le \log D(N)-\log A_\Phi(N)
    \le \log w_0(N)+(\log N)\varepsilon(\log\log N)+o(1).
\]
对每个固定 \(h\)，\(A,A_\Phi\) 至少有一份的正部积分发散。若两个正部都可积，因两条带符号积分的截断值均有界，两条负部也必可积，与 (4) 矛盾。该结论不依赖原容量的指数是否收敛。另一方面，两条带符号积分的差总趋于有限极限，因为归一化误差趋零，积分只剩边界上固定长度的平移项。亚幂近似足以比较带符号判据的收敛性，正部判据需要更小的可积包络或真实最大性的输入。

## 尖锐性仍可与共同的全尺度覆盖并存

令 \(\theta=0.24349470633049\ldots\) 为已构造的全窗最大空隙幂。可从已有的覆盖集截取一个稀疏骨架 \(R\)，使全部充分大的 \(x\) 都有
\[
 R\cap[x,x+O(x^\theta(\log x)^K)]\ne\varnothing,\qquad
 R(N)\ll N^{1-\theta+o(1)}
\]
其中 \(K\) 是一个固定常数。做法是在每个二进壳 \([X,2X)\) 内按长 \(\lceil X^\theta(\log X)^K\rceil\) 分成完整块，每块只留一点，末尾未满块交由相邻壳补覆盖。取 \(K\) 略大于已有覆盖对数指数即可。骨架是原集合的子集，仍真实无平方差。[全窗覆盖原构造](equal-rank-modular-amplification-and-window-coverage.md)

对 \(C=B,B_\Phi\) 或 \(C=A,A_\Phi\)，同时换成
\[
                   \widehat C=25 C\ \cup\ (2+25R).
\]
各分量内部的平方差可约去平方 \(25\)。跨分量的差是 \(\pm2\bmod5\)，两者都是非二次剩余。因此这两个嵌套集合仍真实无平方差，且共用同一份覆盖骨架。由于 \(1-\theta<0.758076425\le a\)，骨架点数对上述所有前缀为相对 \(o(1)\)。所以
\[
 F_{\widehat C}(z)=F_C(z-\log25)+o(1).
\]
已有的凸主项在平移后仍凸，两份近 \(D\) 宿主的对数误差只改变 \(O(1)\)，慢删薄项也因尾部 Lipschitz 常数趋零而只改变 \(o(1)\)。上述正部和带符号比较全部保留。全尺度最大空隙界可以与两个相反的正部积分行为同时存在。
