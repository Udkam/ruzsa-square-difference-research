# 同一个长平方近差点对的全部平方因子

令 \(A\subset I_N\) 为未经修改的无平方差极值集，\(S=D(N)\)。每个点对固定使用同一个物理余差窗 \(|y-x-r^2|<B\)，其中 \(B=o(\sqrt N)\)。本文计量该点对可以同时约去哪一些平方模数。对同一个余差，还能统计其全部平方因子，即使对应的素数不整除原来主根。

固定小常数 \(a>0\)。取非负光滑权 \(W(t)=w(t/\sqrt N)\)，支撑在 \([a\sqrt N,2\sqrt N]\)，在 \([2a\sqrt N,\sqrt{5N/4}]\) 上等于一，并取非负 \(\phi\in C_c^\infty((-1,1))\) 且积分为正。每个正权三元组 \((x,y,r)\) 的权为 \(W(r)\phi((y-x-r^2)/B)\)。记 \(d=y-x\)、\(e=d-r^2\)。由 \(A\) 的合法性，\(e\ne0\)。由于 \(B=o(\sqrt N)\)，每个有正权的点对只对应一个根。设
\[
 G_B(d)=\int_0^\infty W(t)\phi((d-t^2)/B)\,dt,\qquad
 \mathcal M=\sum_{x<y\in A}G_B(y-x).
\]
换元 \(z=t^2\) 可见 \(G_B(d)\ll B/\sqrt N\)，且当 \(5a^2N\le d<N\) 时 \(G_B(d)\gg B/\sqrt N\)。由[一致放大](repacked-interval-exponent.md)，存在 \(\gamma>1/2\) 使得 \(D(L)\ll(L/N)^\gamma D(N)\) 对 \(L\le N\) 成立。固定 \(a\) 足够小，短差 \(d<5a^2N\) 的点对至多 \(SD(\lceil5a^2N\rceil+1)\le S^2/8\)，故 \(\mathcal M\asymp BS^2/\sqrt N\)。用 \(G_B(d)/\mathcal M\) 给点对加权成为概率分布。对任意正整数 \(s\)，有
\[
                  \Pr[s^2\mid d]\ll s^{-2\gamma}.                      \tag{1}
\]
对 \(s^2\le N\)，固定左端点后，将相同的模 \(s^2\) 纤维约去平方伸缩，右端点至多有 \(D(\lceil N/s^2\rceil)\) 种。对 \(s^2>N\) 没有正差。此时 (1) 是对未经修改的同一个极值集的真实点对界。

## 同时能约去的模数精确服从一条分布

记 \(u(n)=\prod_p p^{\lfloor v_p(|n|)/2\rfloor}\) 对非零整数 \(n\) 定义。令 \(C=\gcd(r,u(e))\)，其因子恰为能同时从此根约去 \(q\)、从此差和余差约去 \(q^2\) 的模数。得知同一点对满足模数 \(q_1,q_2\)，等价于它满足其最小公倍数：
\[
                q\mid C\quad\Longleftrightarrow\quad q\mid r\ \text{且}\ q^2\mid d.       \tag{2}
\]
令 \(M_C(k)\) 为所有实际三元组中 \(C=k\) 的权重之和。对每个正差 \(d\)，令 \(U_d\) 在模 \(u(d)\) 上均匀，记 \(C_d=\gcd(U_d,u(d))\)。则给定 \(0\le\sigma<2\gamma-1\)，对每个固定 \(\epsilon>0\) 有
\[
\begin{split}
 \sum_{k\ge1}k^\sigma\left|M_C(k)-\sum_{x<y\in A}G_B(d)\Pr[C_d=k]\right|
 \ \ll_{\sigma,\epsilon}\ S D(\lceil B\rceil)\sqrt{N/B}
                 +\mathcal M B^{-\gamma+\sigma/2+\epsilon}.             \tag{3}
\end{split}
这个近似在同一个点对上同时刻画任意素数组合，模型的条件除数概率恰为 \(\mathbf1_{q^2\mid d}/q\)。

为证，固定整数 \(q\le\sqrt B\)，用 (2) 把 \(x,y\) 送入同一模 \(q^2\) 纤维，并把根除以 \(q\)。此前的[平滑平方误差](near-square-pair-transport-across-square-quotients.md)可直接用于商纤维。窗宽为 \(B/q^2\ge1\)，根权为 \(W(qt)\)，尺度比的平方根为 \(O(\sqrt{N/B})\)。所得离散权与连续权的误差至多为
\[
            O\bigl(S\sqrt{N/B}\,D(\lceil B/q^2\rceil)\bigr).
\]
连续权恰为 \(q^{-1}\sum_{x<y:q^2\mid d}G_B(d)\)，其中 \(1/q\) 是实积分的换元因子。对连续、离散两边分别作 Möbius 反演以求精确值 \(C=k\)，再对 \(k\) 加权求和。第 \(q\) 个误差的重数代价至多 \(\sum_{k\mid q}k^\sigma\le q^\sigma\tau(q)\)。由一致容量界，\(D(\lceil B/q^2\rceil)\ll q^{-2\gamma}D(\lceil B\rceil)\)。因此这一误差可求和。对 \(q>\sqrt B\)，离散部分为零，因为 \(q^2\mid e\ne0\) 且 \(|e|<B\)。连续部分用 (1) 的尾和
\[
        \sum_{q>\sqrt B}\tau(q)q^{\sigma-1}\Pr[q^2\mid d]
                      \ll_\epsilon B^{-\gamma+\sigma/2+\epsilon}.
\]
这证明 (3)。

## 余差本身的完全平方因子

令 \(M_E(k)\) 为实际三元组中 \(u(e)=k\) 的权重之和。记 \(\rho_m(d)=\#\{z\bmod m:z^2\equiv d\pmod m\}\)。对每个正差 \(d\)，取相互独立的非负整数 \(J_p\)，使
\[
            \Pr[J_p\ge j]=p^{-2j}\rho_{p^{2j}}(d)\quad(j\ge1),
                  \qquad  E_d=\prod_p p^{J_p}.
\]
这确为概率分布。右侧是均匀余数提升后的一列递减概率，趋于零，且 \(\sum_p\Pr[J_p\ge1]<\infty\)，因为对不整除 \(d\) 的奇素数，模 \(p^2\) 的根至多两个。对每个 \(q\)，CRT 给出 \(\Pr[q\mid E_d]=\rho_{q^2}(d)/q^2\)。有第二条有限比较式
\[
 \sum_{k\ge1}\left|M_E(k)-\sum_{x<y\in A}G_B(d)\Pr[E_d=k]\right|
              \ll_\epsilon S\sqrt{NB}\log^2(2B)+\mathcal M B^{-1/2+\epsilon}.        \tag{4}
\]

为证，先记 \(P_m\) 为实际权中 \(m\mid e\) 的总量，暂令 \(m=q^2\le B\)。取 \(F(\alpha)=\sum_{x\in A}e(\alpha x)\)，其中指数记号 \(e(t)=\exp(2\pi i t)\)。模 \(m\) 正交性和 Fourier 反演将 \(P_m\) 写成
\[
 \frac Bm\sum_{h\bmod m}\int_{\mathbb R}\widehat\phi(B\alpha)|F(\alpha+h/m)|^2
              \sum_{r}W(r)e(-\alpha r^2-hr^2/m)\,d\alpha .              \tag{5}
\]
令 \(g=(h,m)\)，\(m'=m/g\)，\(I_{\xi}(\alpha)=\int W(t)e(-\alpha t^2-\xi t)\,dt\)，并记完全 Gauss 和 \(T_j=\sum_{z\bmod m}e((-hz^2+jz)/m)\)。对每个模 \(m\) 的根余类作 Poisson 求和，(5) 的根和成为 \(m^{-1}\sum_{j\in\mathbb Z}T_j I_{j/m}(\alpha)\)。\(T_j=0\) 除非 \(g\mid j\)。写 \(j=gk\) 后，约去 \(g\) 并对缩减 Gauss 和取平方，只有满足 \(m'\mid2(h/g)t\) 的至多两个差 \(t\) 可以留下，因此 \(|T_j|/m\le\sqrt{2/m'}\)。

以 \(R=\sqrt N\) 记原根尺度。对 \(0<|k|\le 8m'R|\alpha|\)，每个积分由二阶导数界控制为 \(O(|\alpha|^{-1/2})\)，与[前述 Poisson 证明](near-square-pair-transport-across-square-quotients.md#平滑的整数平方与连续平方)相同。该段总误差为 \(O(\sqrt{m'}R\sqrt{|\alpha|})\)。对 \(|k|>8m'R|\alpha|\)，一阶导绝对值至少 \(|k|/(2m')\)。分部积分两次，利用 \(\|W''\|_1\ll1/R\)、\(\|W'\|_1\ll1\)、\(\|W\|_1\ll R\)，每项积分至多 \(O(m'^2/(Rk^2))\)。乘 Gauss 权后，该段总误差为 \(O(m'^{3/2}/R)\)，因 \(m'\le m\le B\le R\)，至多为 \(O(\sqrt{m'})\)。故根和与其 \(j=0\) 项的绝对差至多
\[
                         O\bigl(\sqrt m(1+\sqrt{N|\alpha|})\bigr).        \tag{6}
\]

将 \(j=0\) 项代回 (5)，再对 \(h\) 正交求和，主项为 \(\sum_{x<y}G_B(d)\rho_m(d)/m\)。误差用 (6) 和二进频带上的 Gaussian 主控。对每个 \(j\ge0\)，精确有
\[
\frac1m\sum_{h\bmod m}\int_{\mathbb R}e^{-\pi(B\alpha/2^j)^2}
                 |F(\alpha+h/m)|^2\,d\alpha
  =\frac{2^j}{B}\sum_{x,y:m\mid(y-x)}e^{-\pi(2^j(y-x)/B)^2}.
\]
利用 \(\widehat\phi\) 的衰减对频带求和。右侧在 \(j=0\) 的点对能量由模平方纤维的短窗容量控制为 \(O(SD(\lceil B/q^2\rceil))\)。因此
\[
    \left|P_{q^2}-\sum_{x<y}G_B(d)\frac{\rho_{q^2}(d)}{q^2}\right|
          \ll q\sqrt{N/B}\,S D(\lceil B/q^2\rceil).                     \tag{7}
\]
Möbius 反演后求总变差，每个 \(q\) 的代价至多 \(\tau(q)\)。对 \(q\le\sqrt B\) 用 \(D(\lceil B/q^2\rceil)\le2B/q^2\) 和 \(\sum_{q\le Q}\tau(q)/q\ll\log^2(2Q)\)，得到 (4) 第一项。

对 \(q>\sqrt B\)，离散部分仍为空。逐素数数根得
\[
             \rho_{q^2}(d)\le4^{\omega(q)}\gcd(q,u(d))
                \le4^{\omega(q)}\sum_{s\mid q,\ s^2\mid d}s.            \tag{8}
\]
具体地，当 \(p^{2j}\mid d\) 时，模 \(p^{2j}\) 的根恰有 \(p^j\) 个。当 \(v_p(d)<2j\)，奇数赋值无根，偶数赋值 \(2i\) 可约去 \(p^{2i}\)，每个单位根有 \(p^i\) 个提升。奇素数的单位平方至多两个根，模 2 的幂至多四个，后者可由 \((x-y)(x+y)\) 对两个奇根的赋值检验得到。结合 CRT 即得 (8)。对 (8) 用 (1) 取期望，并用 \(\gamma>1/2\)，有 \(\mathbb E\rho_{q^2}(d)\ll4^{\omega(q)}\tau(q)=q^{o(1)}\)。于是再乘反演代价 \(\tau(q)\) 和 \(q^{-2}\) 的尾和为 \(O_\epsilon(B^{-1/2+\epsilon})\)，得 (4) 第二项。

## 对真实大极值集的后果

连续模型中，\(C_d=1\) 的概率为 \(\prod_{p^2\mid d}(1-1/p)\)。其负对数至多 \(2\sum_{p^2\mid d}1/p\)，在点对权重下的期望由 (1) 一致有界。Jensen 不等式给出模型中 \(C_d=1\) 的平均概率至少是一个固定正常数。对 \(E_d=1\) 同理，因为 \(\rho_{p^2}(d)/p^2\le1/2\)，且 \(\rho_{p^2}(d)\le 4+p\mathbf1_{p^2\mid d}\)。

因此，当 \(B^{3/2}/D(\lceil B\rceil)\) 与 \(N/S\) 的比趋于无穷时，(3) 保证至少常数倍 \(BS^2/\sqrt N\) 个真实点对不能通过任何 \(q\ge2\) 同时约去原差中的 \(q^2\) 和原根中的 \(q\)。当 \(\sqrt B/\log^2(2B)\) 与 \(N/S\) 的比趋于无穷时，(4) 更保证至少同量级的真实点对具有平方自由的非零余差。两者均要求 \(B\to\infty\)。也可将 \(\phi\) 支撑限定在正半段或负半段，分别保证所需的余差符号。

沿 \(S=N^{b+o(1)}\)、\(3/4<b<1\) 的上指数峰值，第一条适用于任意 \(B=N^\theta\) 且 \((1-b)/(3/2-b)<\theta<1/2\)，第二条适用于 \(2(1-b)<\theta<1/2\)。这里保留下来的每一对都来自原来未经编辑的同一极值集。结论说明商尺度上的近差见证不能覆盖所有旧点对。它没有把这些真实平方自由余差组装成短尺度的无平方差集，也没有推出增长指数收敛。

用[同一份 \(D(95)=23\) 精确极值集](signed-square-sums-and-diagonals-in-reflection-cycles.md#真精确宿主上的两种零和现象) 对八个整数窗共 642 个真实点对复算。两种因子统计的 26 个除数计数都能反演回逐点对的精确值，其中 10 个是在 \(q>1\) 时的正计数。另以 11,440 个有限完全 Gauss 和、2,256 个模平方根计数核对了 (6) 所用的完全和界与 (8)。这些是有限代数核对，渐近估计由上面的积分与容量界给出。
