# 短尺度跳步上的平方纤维占位也有幂次损失

记 $I_N=[0,N)\cap\mathbb Z$，$D(N)$ 为无正平方差集的最大基数，$M=D(L)$。对非空无平方差集 $E\subset I_N$，独立均匀取 $x\in E$ 与 $Q\le q<2Q$ 的整数根，$Q=\lfloor\sqrt{N/L}/4\rfloor$。令 $T_E(x,q)$ 为包含 $x$ 的长 $L$、步长 $q^2$ 且完全落在 $I_N$ 中的窗口的最大占位数除以 $M$；没有窗口时取零。以 $p_*(s,w)$ 表示 $L=\lfloor e^s\rfloor,N=\lfloor e^{s+w}\rfloor$ 时 $\mathbb E T_E$ 在所有此类 $E$ 上的最大值。以下估计保留全部合数根，允许逐点、逐根、看过整个 $E$ 后选窗口。

设全尺度 $D(L)\gg L^\gamma$，其中 $\gamma>3/4$，且 $b=\limsup_{n\to\infty}\log D(n)/\log n<1$。当前可取 $\gamma=0.75807627$。前者来自项目的全尺度放大，后者来自无平方差集的严格幂次上界。[下界证书](nested-interval-amplification.md) · [上界，Theorem 1.1](https://hexagonmath.org/pdf/2611.00293v1)

**定理。** 固定
\[
                    0<\theta<\min\{1/2,(4\gamma-3)/(9-8\gamma)\}.
\]
取任意一列上指数尺度 $X\to\infty$，即 $D(X)=X^{b+o(1)}$，写 $z=\log X$。存在常数 $r,\sigma>0$，使对所有充分大的该列 $X$，同时对每一个 $t\in[1-r,1]$ 有
\[
                  p_*(tz,2\theta tz)\le e^{-\sigma tz}.              \tag{1}
\]
可任意缩小 $r$。例如 $\theta=1/100$、$\gamma=0.75807627$ 可用 50 阶矩。常数 $\sigma$ 还依赖 $1-b$，此处只断言其严格为正。下文先给任何尺度都能用的高矩和逆命题，再在上指数带上加强所需点数下界，推出这个参数范围。

**对平均判据的后果。** 给定任意 $0<\rho,\eta<1$ 和 $\delta>0$，再取 $2\theta\le\eta$、$r<1-\rho$，并置 $w=2\theta z$。沿上述真尺度有
\[
  \frac{1}{1-\rho}\int_\rho^1
       \min\{tw,4\log(1/p_*(tz,tw))\}\,dt\gg_{\rho,\theta,b,\gamma} z . \tag{2}
\]
确实，在长度 $r$ 的同一段上，被积函数至少为 $\min(2\theta,4\sigma)\,tz$。所以即使仅要求任意短的固定相对跳步，并允许带内部分尺度例外，平均截断占位损失 $O(z/(\log z)^{1+\delta})$ 的充分条件仍然不成立。原先关于**有符号的实际中点亏损**的实变量充分条件不受影响，增长指数本身依然未定。[平均判据及两个不同的量，式 (1)–(3)](averaged-midpoint-defect-and-weighted-window-repair.md)

## 重余类和低分母的估计

固定下面要选的正数 $\epsilon<1,\nu,\sigma$。暂时设 $Q\asymp L^\theta,\ N\asymp Q^2L$，且对 $d\le Q^{1-\epsilon}$ 有
\[
 D(\lceil N/d^2\rceil)\ll M L^{\nu+o(1)}(Q/d)^{2b}.                 \tag{3}
\]
取任一非空独立集，写 $S=|E|$，假设 $\mathbb E T_E\ge u=L^{-\sigma}$。全窗占位至多 $M$，且至多 $S$，故 $S\ge uM$。模 $q^2$ 的类 $j$ 中若至少有 $uM/2$ 个 $E$ 点，就将 $j$ 放进 $H_q$，记相应的周期指示为 $f_q$。则
\[
            |H_q|\le 2S/(uM),\qquad
            \frac1{QS}\sum_{Q\le q<2Q}\sum_{x\in E} f_q(x)\ge u/2.  \tag{4}
\]
第二式中 $q$ 遍历整个根带；未进入重类的情形必有 $T_E<u/2$。

在模 $q^2$ 上，对 $d\mid q$ 令 $P_df$ 为固定 $x\bmod d^2$ 时的均匀条件均值，定义
\[
              \Pi_h f=\sum_{d\mid h}\mu(h/d)P_df,\qquad h\mid q .
\]
Möbius 反演给 $f=\sum_{h\mid q}\Pi_h f$。若一个加性字符的既约分母为 $v$，设 $m(v)=\prod_{p^j\parallel v}p^{\lceil j/2\rceil}$，$m(1)=1$。$P_d$ 恰好保留 $m(v)\mid d$ 的字符，从而 $\Pi_h$ 的频率均有 $m(v)=h$。并且 $\|\Pi_h f_q\|_\infty\le\tau(h)$。

由于模 $d^2$ 每条物理纤维除去平方倍率后仍独立，它的 $E$ 点数至多 $D(\lceil N/d^2\rceil)$。给定 $r\bmod d^2$，条件均值 $P_df_q(r)$ 为该余类上重标签数乘 $d^2/q^2$。求和即得
\[
 \frac1S\sum_{x\in E} P_df_q(x)
 \le \frac{d^2}{q^2}\frac{|H_q|}{S}\,D(\lceil N/d^2\rceil)
 \ll u^{-1}L^{\nu+o(1)}(d/Q)^{2(1-b)}.                              \tag{5}
\]
最后一项仅用于 $d\le Q^{1-\epsilon}$。由 $P_df_q\ge0$ 与 $\tau(q)^2=L^{o(1)}$，对每个 $q$，所有 $h\mid q,\ h\le Q^{1-\epsilon}$ 的 $\Pi_h f_q$ 的绝对值在 $E$ 上的平均之和，至多为 $u^{-1} L^{\nu-2\epsilon\theta(1-b)+o(1)}$。只要 $\nu+2\sigma<2\epsilon\theta(1-b)$，这一量为 $o(u)$。式 (4) 遂给出
\[
 F(x)=\sum_{Q\le q<2Q}\ \sum_{\substack{h\mid q\\h>Q^{1-\epsilon}}}
                         \Pi_h f_q(x),\qquad
                   S^{-1}\sum_{x\in E}F(x)\ge Qu/4.                 \tag{6}
\]

## 完整周期的高阶矩

取正整数 $k$，固定而与 $L$ 无关。以 $\mathbb M$ 表示在所有 $q^2$ 的一个公共周期上均匀平均。展开实函数 $F^{2k}$。一个由 $h_1,\ldots,h_{2k}$ 给出的乘积项，只有在每个素数的最大正赋值 $\max_i v_p(h_i)$ 都至少出现两次时，才可能有非零均值。若仅一个因子达到最高值 $e$，来自它的每个频率的分母含 $p^{2e-1}$ 或 $p^{2e}$，其余频率的分母在 $p$ 处至多为 $p^{2e-2}$。这些频率之和不可能是整数。此论证适用于具有多个公因子的合数，也允许同一 $q$ 重复出现。

于是对每个可能有贡献的元组，
\[
        \operatorname{lcm}(h_1,\ldots,h_{2k})
             \le (h_1\cdots h_{2k})^{1/2}\le(2Q)^k.
\]
给定最小公倍数 $v$ 时，每个 $h_i$ 均为 $v$ 的因子，故总计至多 $Q^{k+o(1)}$ 个有序元组。对每个 $h_i>Q^{1-\epsilon}$，其所属的 $q_i$ 仅有 $O(Q^\epsilon)$ 种。以各因子的一致无穷范数控制单项均值，得到
\[
                          \mathbb M F^{2k}\ll Q^{k+2k\epsilon+o(1)}.  \tag{7}
\]
这里的 $o(1)$ 可依赖固定 $k$。特别是，证明并未将不同根的纤维占位当作独立。

关于分母相消的相邻文献，Bloom 与 Kuperberg 研究有理数和为整数的更精细计数以及它与奇阶矩的关系。此处所需的整周期估计来自上面的最高赋值条件、分母去重和一致无穷范数。真正把它用于短跳的是随后在真实长度 \(N\) 区间的采样以及 \(S\) 的下界。[Bloom–Kuperberg，§2 及附录 A](https://arxiv.org/html/2312.09021v2)

## 从整个周期限制到原整数区间

$F^k$ 是有理频率指数和，归并相同频率后各既约分母至多 $D_0=(2Q)^{2k}$，故不同频率在单位圆上间隔至少为 $D_0^{-2}$。对任意这种频率表、系数 $a_\alpha$ 和 $N\ge1$，有
\[
 \sum_{n=0}^{N-1}\left|\sum_\alpha a_\alpha e^{2\pi i n\alpha}\right|^2
       \ll \bigl(N+D_0^2\log(2D_0)\bigr)\sum_\alpha|a_\alpha|^2.
\]
确实，指数采样的 Gram 矩阵对角元为 $N$，不同频率的矩阵元由有限几何和至多为 $1/(2\|\alpha-\beta\|_{\mathbb R/\mathbb Z})$。以频率间隔在左右两边求调和和，任一行的非对角绝对值之和至多 $O(D_0^2\log(2D_0))$。用 $2|a_\alpha a_\beta|\le|a_\alpha|^2+|a_\beta|^2$ 即得。对 $F^k$，共同周期的 Parseval 恒等式给 $\sum|a_\alpha|^2=\mathbb M F^{2k}$。

经典对偶大筛可去掉这里只为保持证明直接而容许的对数因子。[Montgomery–Vaughan](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

由 (6)、Jensen、$E\subset I_N$ 以及 (7)，
\[
 S(Qu/4)^{2k}\ll (N+Q^{4k})\,Q^{k+2k\epsilon+o(1)}.
\]
将 $S\ge uM\gg L^{\gamma-\sigma}$ 代入，只要
\[
 \gamma-(2k+1)\sigma>
 \max\{1+2\theta-(1-2\epsilon)k\theta,\ (3+2\epsilon)k\theta\},      \tag{8}
\]
即得到矛盾。

**任意短跳尺度上的逆命题。** 当 $Q\asymp L^\theta,\ N\asymp Q^2 L$，选择 $\epsilon,k,\sigma>0$ 使 (8) 严格成立时，无需假设 (3)，也无需 $L$ 接近上指数。若某个 $E$ 有 $\mathbb E T_E\ge u\ge L^{-\sigma}$，则至少 $QuL^{-o(1)}$ 个根 $q$ 各有一个约数 $d\mid q,\ d\le Q^{1-\epsilon}$，以及一个余类 $j\bmod d^2$，使
\[
 |E\cap(j+d^2\mathbb Z)|\ \ge\ u^2 L^{-o(1)}M(Q/d)^2.              \tag{9}
\]
事实上，(7) 及其采样上界均不需要 (3) 或 (6)。利用 $S\ge uM$ 和 (8)，它们给出大 $h$ 部分在 $E$ 上的绝对值均值 $\big(S^{-1}\sum_{x\in E}|F(x)|^{2k}\big)^{1/(2k)}=o(Qu)$。在 (4) 的总和中，低 $h$ 部分因此至少贡献 $Qu/3$（已除以 $S$）。对 Möbius 展开取绝对值，再用 $0\le P_df_q\le1$。每个 $q$ 至多出现 $\tau(q)^2=L^{o(1)}$ 个这样的项，所以至少 $QuL^{-o(1)}$ 个根各有一项 $\mathbb E_{x\in E}P_df_q(x)\ge uL^{-o(1)}$。在 (5) 第一不等式处以该 $d$ 的实际最大纤维占位替代容量，再用 $|H_q|\le2S/(uM)$，得到 (9)。

特别地，将此纤维约去平方倍率，得到长度 $v=\lceil N/d^2\rceil\asymp L(Q/d)^2$ 的真实无平方差集；其密度达到 $u^2L^{-o(1)}M/L$。此时 $v/L\gg Q^{2\epsilon}$，故高平均占位必须在一个长出固定幂次的商区间中留下可测的密度。不同根所给出的 $d$ 可以重合，包括 $d=1$。

## 选取参数和整段峰值尺度

在 $\theta<(4\gamma-3)/9$ 的范围，开区间 $((1-\gamma)/\theta+2,\ \gamma/(3\theta))$ 的长度严格大于一，故含一个整数 $k$。先取 $\epsilon>0$ 足够小，使 (8) 在 $\sigma=0$ 时严格成立，再选 $\nu,\sigma>0$ 足够小，使 (8) 和 $\nu+2\sigma<2\epsilon\theta(1-b)$ 都严格成立。当 $\theta=1/400,\ k=100$ 时，(8) 右方在 $\epsilon=0$ 的两项分别为 $0.755$ 和 $0.75$。这说明式 (9) 的无支撑版本已有一段明确适用范围。

对上指数列 $X$ 与 $1-r\le t\le1$，分块得到
\[
 D(\lfloor X^t\rfloor)\ge D(X)/\lceil X/\lfloor X^t\rfloor\rceil
       \ge L^{b-(1-b)r/(1-r)-o(1)},\qquad L=\lfloor X^t\rfloor .
\]
选 $r$ 使 $(1-b)r/(1-r)<\nu$。由上指数定义，对全部 $v=\lceil N/d^2\rceil$，$d\le Q^{1-\epsilon}$，有 $D(v)\le v^{b+o(1)}$。因为 $L\ll v\ll L^{1+2\theta}$，这个次幂误差统一于整个 $t,d$ 范围。又 $v\asymp L(Q/d)^2$，所以 (3) 在整段同时成立。

### 用成对交纤维加强高矩的点数下界

式 (8) 只用了 $S\ge uM$。在上指数带还可证明 $S\gg u^4M^2/D(U)$，其中 $U=\lceil N/Q^4\rceil$。写 $m_q(x)=|E\cap(x+q^2\mathbb Z)|$，由 $\mathbb E T_E\ge u$，有 $\mathbb E_{x,q}m_q(x)\ge uM$，而 $m_q(x)\ll M$。对 $q\ne r$，真实交纤维给[共同余类加权碰撞式 (1)](two-selected-roots-and-weighted-fibre-collision.md#按公因子分组的二阶界)，即
\[
   \mathbb E_x m_q(x)m_r(x)
         \le D(\lceil N/\operatorname{lcm}(q,r)^2\rceil)S
         \le S\,\gcd(q,r)^2D(U).
\]
对 $d=\gcd(q,r)\le R$，根对比例为 $O(d^{-2})$，合计贡献 $O(SD(U)R)$。对 $d>R$，各项至多 $O(M^2)$，根对比例之和为 $O(1/R)$。同根的贡献为 $O(M^2/Q)$。Jensen 因此给出
\[
   u^2 M^2\ll S D(U) R+M^2/R+M^2/Q .
\]
令 $R$ 为不小于一个足够大的常数乘 $u^{-2}$ 的最小整数。取 $\sigma<\theta/2$，使 $u^2Q\to\infty$。吸收末两项即得所述点数下界。若 $D(L)\ge L^{b-\nu}$，则由 $D(U)\le U^{b+o(1)}$ 得
\[
                 S\gg L^{b(1+2\theta)-2\nu-4\sigma-o(1)}.
\]
用这个估计代替 (8) 前的 $S\ge uM$。由于 $b\ge\gamma$，只要取整数 $k$ 满足
\[
 \frac{(1-\gamma)(1+2\theta)}{\theta}<k<
                          \frac{\gamma(1+2\theta)}{3\theta},
\]
再取足够小的 $\epsilon,\nu,\sigma>0$（仍满足低分母条件），则两个采样项的指数均严格低于 $S$ 的下界指数。该开区间在定理的范围内长度大于一。具体 $\theta=1/100,\ k=25$ 时，采样指数在 $\epsilon,\sigma,\nu=0$ 的边界分别为 $0.77$ 与 $0.75$，而 $\gamma(1+2\theta)=0.7732377954$。沿上述整段峰值尺度可取同一个 $r$，排除所有 $E$ 的 $\mathbb E T_E\ge L^{-\sigma}$。略缩小 $\sigma$ 吸收整数取整，即得 (1)。

同一证明覆盖**整个上指数带**。对所有满足 $D(L)\ge L^{b-\nu}$ 的充分大整数 $L$，由 $D(v)\le v^{b+o(1)}$ 直接取得 (3)。所以 $Q\asymp L^\theta$ 时的幂次上界在这个带内统一成立。现在用[固定比例中点判据的凸截断](a-fixed-proportional-midpoint-integral-criterion.md#只控制靠近上指数的尺度)可见，若指数不收敛，这个带内的正中点亏损（取整带宽可减半吸收）承载无穷的积分。仅将近满占位要求限制在正亏损尺度，仍无法覆盖这部分无穷的积分。

该障碍估计平均根上的最大真实占位。按点或按整套极值集精心挑出的极少数根、无需高占位的多窗协同机制，以及直接从真实 $D$ 控制有符号中点亏损，仍在它的适用范围以外。

运行 \(\texttt{python -B work/check_short_jump_square_occupancy_moments.py}\) 可用整数复核 Möbius 分解与 200 项条件投影上界。在含根 $2,3,4,6,8$ 的共同周期 576 上，482 项带唯一最高素数赋值的四因子乘积全部均值为零，另有 194 项允许的乘积具有非零均值。参数示例用有理数复核。由各正素数赋值至少重复两次推出最小公倍数的平方整除分母乘积，已写成 Lean 引理。高阶矩与整数采样的渐近结论来自上述纸笔证明。[核验脚本](../../work/check_short_jump_square_occupancy_moments.py) · [Lean 素数赋值引理](../../MathlibResearch/ConditionedSquareMoments.lean)
