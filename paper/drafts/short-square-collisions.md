# 素数平方进位下，短高位差迫使数字拼接出现平方差

记 $[n]=\{0,\ldots,n-1\}$。给定平方进位 $P=q^2$ 和无正平方差集 $B\subseteq[P]$，写 $b=|B|$。称正整数 $t$ 为坏差，如果 $t$ 本身不是平方，且某些 $x,y\in B$、正整数 $r$ 满足 $Pt+x-y=r^2$。此时高位集合 $\{0,t\}$ 无平方差，而拼接集 $B+P\{0,t\}$ 含有平方差。对每个有限宽度，这个见证也是通用拼接失败的必要条件。[有限宽度的 Lean 充要判据](../../MathlibResearch/BoundedTransfer.lean)

## 估计与后果

取奇素数 $p$，令 $P=p^2$。如果 $2\le M\le P$ 且 $[1,M)$ 内没有坏差，则有绝对常数界

$$
b\ll
\begin{cases}
P/\sqrt M,& p\equiv3\pmod4,\\
P^{3/4}+P/\sqrt M,&p\equiv1\pmod4.
\end{cases}
$$

更强地，当 $M\ge40$ 且 $b$ 超过右侧表达式的一个充分大绝对常数倍时，在 $[M/10,M)$ 内至少有 $cMb/P$ 个不同的坏差，常数 $c>0$ 绝对。若 $B$ 是 $[P]$ 的任意极值集，已知下界 $D(P)\gg P^{\alpha_0}$，其中 $\alpha_0=0.7580758318008816$。因此对每个充分大的奇素数 $p$，存在

$$
1\le t\ll P^{\,2-2\alpha_0}=P^{0.4838483363982368}
$$

使这个 $B$ 拼接 $\{0,t\}$ 时出现平方差。所用指数来自已有下界；以下短区间估计为本项目纸笔推导，优先权及 Lean 形式化尚待核验。[Naslund，定理 1.1](https://hexagonmath.org/pdf/2610.00151v1)

## 对任意奇数平方进位的证明

设 $q\ge3$ 为奇数。写 $e_k(z)=\exp(2\pi iz/k)$ 和 $G_k(c,h)=\sum_{u\bmod k}e_k(cu^2+hu)$。定义

$$
\lambda(P)=\max_{\substack{k\mid P,\ k>1\\(c,k)=1}}\max(0,-\operatorname{Re}G_k(c,0)/k).
$$

下文证明上节的两个断言对所有奇数平方 $P$ 都成立，右侧统一换成 $P\lambda(P)+P/\sqrt M$。当 $M<40$，第一个断言直接来自 $b\le P$；以下设 $40\le M\le P$。

令 $R=\lfloor q\sqrt{M-1}\rfloor$，$L=\lfloor R/4\rfloor$，$v=\lfloor3R/4\rfloor$。三角形权 $w(r)=\max(0,1-|r-v|/L)$ 满足 $\sum_r w(r)=L\asymp R$，其正支集包含在 $[R/2,R]$ 内。计入重数的同余计数为

$$
S=\sum_{r}w(r)\sum_{x,y\in B}{\bf1}_{r^2\equiv x-y\pmod P}.
$$

**各频率的下界。** 对任一 $a\not\equiv0\bmod P$，把 $a/P$ 约成 $c/k$。权在模 $k$ 上的 Fourier 系数绝对值为

$$
|\widehat w(h)|=\frac1L\left|\sum_{0\le i<L}e_k(hi)\right|^2.
$$

这是因为未平移的三角形权是长度 $L$ 的区间指示函数与其反射的卷积除以 $L$。设 $d=L\bmod k$。长度 $L$ 的区间里每个剩余类出现 $\lfloor L/k\rfloor$ 或 $\lceil L/k\rceil$ 次。由正交性，非零频率的总质量为

$$
\frac1k\sum_{0\ne h\bmod k}|\widehat w(h)|=\frac{d(1-d/k)}{L}\le1.
$$

奇数 $k$ 上 $(c,k)=1$ 给出 $|G_k(c,h)|=\sqrt k$。直接把模长平方展开，令两求和变量之差为 $z$。对另一变量求和时，只有 $k\mid 2cz$ 的项留下，故 $z=0$，模长平方为 $k$。将 $w$ 在模 $k$ 上展开可得

$$
\operatorname{Re}\sum_r w(r)e_P(ar^2)
\ \ge\ L\,\operatorname{Re}G_k(c,0)/k-\sqrt k
\ \ge\ -L\lambda(P)-q .
$$

零频率的值为 $L$。令 $\widehat{1_B}(a)=\sum_{x\in B}e_P(ax)$，利用差的两个因子互为共轭并代入 Parseval 恒等式 $P^{-1}\sum_a|\widehat{1_B}(a)|^2=b$，得到

$$
S\ge \frac{L}{P}b^2-(L\lambda(P)+q)b. \tag{1}
$$

**从同余碰撞得到真正的整数平方差。** 每个被计入的三元组有一个确定的整数 $t=(r^2-x+y)/P$。由 $|x-y|<P$、$R/2\le r\le R$ 和 $M\ge40$，得 $M/10\le t<M$。例如下界可用 $R\ge(9/10)q\sqrt{M-1}$ 代入 $t>R^2/(4P)-1$。若 $t=s^2$，则 $s\asymp\sqrt M$，而

$$
|r-qs|=\frac{|x-y|}{r+qs}<q/s .
$$

每个 $s$ 至多对应 $1+2q/s$ 个整数 $r$。所有这些 $s$ 加起来至多有 $O(\sqrt M+q)=O(q)$ 个 $(r,s)$ 对。对给定的 $r,s$，整数差 $x-y$ 已固定，所以至多有 $b$ 个有序点对。故平方 $t$ 的总贡献为 $O(qb)$，其中也计入了 $x=y$。

若没有坏差，则 $S\ll qb$，与 (1) 合并即得 $b\ll P\lambda(P)+P/\sqrt M$。若 $b\ge C(P\lambda(P)+P/\sqrt M)$ 且 $C$ 足够大，(1) 表明扣除平方 $t$ 后还剩 $\gg Rb^2/P$ 的权重。固定一个非平方 $t$，有 $|r^2-Pt|<P$，而此区间内正权平方之间的间距至少为 $R$。至多 $1+2P/R=O(P/R)$ 个 $r$ 可以贡献，每个至多贡献 $b$。相除得互异坏差至少有 $\gg R^2 b/P^2\gg Mb/P$ 个。

**化到素数平方。** 当 $P=p^2$ 时，非平凡分母只有 $p,p^2$。写 $u=i+pj$ 并先对 $j$ 求和可得 $G_{p^2}(c,0)=p$。模 $p$ 的 Gauss 和模长为 $\sqrt p$；若 $p\equiv3\bmod4$，负号交换非零平方与非平方，从而 $G_p(c,0)+\overline{G_p(c,0)}=0$。所以此时 $\lambda(P)=0$，而 $p\equiv1\bmod4$ 时 $\lambda(P)\le p^{-1/2}$，证毕。最后取 $M=\lceil C_1(P/b)^2\rceil$，其中 $C_1$ 足够大；对 $b=D(P)\gg P^{\alpha_0}$，有 $M\le P$ 且 $P^{3/4}=o(b)$。如有需要可将 $M$ 增至 $40$；由此得到上节的数值推论。

此论证限制的是固定低位 $B$ 与所有合法高位集兼容的可能性。给定一个特定的高位极值集 $U$，要排除 $B+PU$，仍须证明它的正差集命中上述坏差；对可随高位改变低位集合的拼接，须另外处理。上述估计本身没有推出 $D(PM)<D(P)D(M)$。


## 特定高位集合可以避开这些坏差

上述量词不能换成对每个大高位集合都强制碰撞。具体取 $3/4<\beta<\alpha_0$，固定 $0<\theta<1-\beta/\alpha_0$。对大的奇素数平方 $P$，选 $L=4^k\asymp P^\theta$，取 $[\lfloor P/L\rfloor]$ 的极值集 $B'$ 和 $B=L B'$。因 $L$ 为平方，$B$ 无平方差，且 $|B|\gg (P/L)^{\alpha_0}\ge P^\beta$（充分大的 $P$）。

考虑模 $L$ 的 $2^k$ 个剩余类，其四进制数字都取自 $\{0,2\}$。不同的两个代表之差的 $2$ 进赋值是小于 $2k$ 的奇数，任意选取整数代表都保有此性质。每类在 $[P]$ 中各选一个代表组成 $U$，可在两个不同类中分别选近 $0$ 和近 $P$ 的代表。所得 $U$ 横跨宽度 $P-O(L)$，且 $|U|\asymp P^{\theta/2}$。对 $u\ne v$，整数 $P(u-v)+x-y$ 的 $2$ 进赋值仍是该奇数，因为 $P$ 为奇数、$L\mid x-y$。同一高位上的平方差则由 $B$ 的性质排除。于是整个 $B+PU$ 无平方差，尽管 $M=P$ 时上述坏差有 $\gg |B|$ 个。这个特定的 $U$ 小于已知高位极值规模；如何控制高低两层都接近极值的情形仍待研究。
