# 相容余类总权重的大素因子限制

记 $D(N)$ 为 $[0,N)\cap\mathbb Z$ 中的无平方差容量，$a=\liminf\log_ND(N)$，$b=\limsup\log_ND(N)$。[上轮的有限证书](conditional-growth-from-modular-hulls.md)需要从一张模平方冲突图中提取带亚幂损失的独立子族。这里只要模数的素因子满足明确的门槛，就能上界**任意独立子族**的总权重，因而也上界任意诱导子图的贪心证书。估计不依赖于全图平均度，也不要求先固定子族。

## 结论

取平方模数 $Q$，若干互不相同的余类 $r_i\bmod Q$ 及非退化的区间 $[u_i,v_i]\subset[0,1]$。称这些数据相容，若对每个不同 $i,j$，当 $r_j-r_i$ 为模 $Q$ 平方时有 $v_j\le u_i$。模平方包含零。置 $\ell_i=v_i-u_i$。将 $Q$ 分为两个互素完全平方 $Q_0,Q_1$，其中 $Q_1>1$ 为奇数。记 $d=\prod_{p\mid Q_1}p$ 和

$$
\mathcal E_t(d)=
\prod_{p\mid d}\left(1+\frac{p^{3/2-2t}}{1-p^{-1/2}}\right)-1 .
$$

对每个 $t\in[a,b]$，有

$$
\boxed{\quad \sum_i(\ell_i/Q)^t\ \le\
  2Q_0^{1-t}\mathcal E_t(d). \quad}                         \tag{1}
$$

式 (1) 使用的是待确定的指数区间本身。它不需要用已知统一放大指数替代 $t$。$Q_1$ 中的素数幂指数可以任意大。选择不同的互素分解，可以取相应右端的最小值。

## 任意相容余类可在每个真实尺度重新填充

先取 $Q_0=1$。对任意整数 $L$，在第 $i$ 个放大的区间 $(Lu_i,Lv_i]$ 中，选用模 $Q$ 余类 $r_i$ 的连续 $\lfloor L\ell_i/Q\rfloor$ 个位置。在它们的商坐标中取一份真极值集，再把合并的物理点统一减一，使其落入 $[0,L)$。设合并后的集合为 $Z_L$，则

$$
|Z_L|=\sum_i D(\lfloor L\ell_i/Q\rfloor).
$$

同一行的实际平方差可约去平方 $Q$。不同行若产生正平方差，则余类差是模 $Q$ 平方，区间顺序又迫使实际差为负。不同余类之间没有重合。更强地，**$Z_L$ 中没有正差在全部 $p\mid d$ 下同时是非零二次剩余**。同行差在每个素数下为零。不同行若全为非零二次剩余，逐级开平方和中国剩余定理会使差成为模 $Q$ 平方，仍与区间顺序矛盾。选法不受旧种子中每个余类的占据率限制。[不同宽度的真行填充及其 Lean 核验](../../MathlibResearch/MixedResidueIntervals.lean)

将 $Z_L$ 按实际顺序切为人数相差至多一的两半 $B,C$。若 $|Z_L|\ge2$，每个从 $B$ 到 $C$ 的差均为正。对 $q\mid d$，两半各自模 $q$ 的占位向量记作 $f_q,g_q$。同一模 $q$ 类分为 $q$ 个模 $q^2$ 的真平方纤维，故

$$
\|f_q\|_2\|g_q\|_2
\le q D(\lceil L/q^2\rceil)\sqrt{|B|\,|C|}.
$$

用均值 $(p-1)/(2p)$ 归一化每个素数的非零平方指示函数。去掉常数后的单素数卷积算子在欧氏范数下的范数至多 $p/(\sqrt p-1)$。这来自非零频率的二次 Gauss 和模为 $\sqrt p$，以及零剩余项的绝对值为一。按非空素数子集展开归一化核。在子乘积 $q$ 处用上面的占位界及 Cauchy–Schwarz。由于联合平方差计数为零，其常数项 $|B||C|$ 必被非平凡项吸收。除去 $\sqrt{|B||C|}$ 得

$$
\sqrt{|B||C|}\ \le\
\sum_{\substack{q\mid d\\q>1}}c_qD(\lceil L/q^2\rceil),
\qquad
c_q=q^2\prod_{p\mid q}(\sqrt p-1)^{-1}.
$$

用 $|Z_L|\le1+2\sqrt{|B||C|}$，也涵盖 $|Z_L|\le1$。写 $D_*(x)=D(\lfloor x\rfloor)$、$D(0)=0$。由删掉一个端点可损失至多一点，换成实数 $L$ 后只增加依赖此有限布局的常数。于是

$$
\sum_i D_*(L\ell_i/Q)
\ \le\ 2\sum_{\substack{q\mid d\\q>1}}c_qD_*(L/q^2)+O(1)
\qquad(L\ge1).                                               \tag{2}
$$

这一步保留了每个子乘积自身的容量，没有先把它们都用同一个已知幂界代替。[同一归一化的既有点对 Fourier 证明](record-scales.md#纪录尺度上多个奇素数的联合平方性)

## 从有限伸缩不等式提取整个指数区间

一般地，若 $0<\alpha_i,\beta_j\le1$、$u_i,v_j>0$，并且

$$
\sum_i u_iD_*(\alpha_i L)\le
\sum_j v_jD_*(\beta_j L)+O(1)
$$

对全部充分大的 $L$ 成立，则对所有 $t\in[a,b]$ 有 $\sum_i u_i\alpha_i^t\le\sum_j v_j\beta_j^t$。

当 $a<t<b$，写 $H_t(z)=e^{-tz}D_*(e^z)$。左、右各项化为带权的有限平移，权分别为 $u_i\alpha_i^t,v_j\beta_j^t$，加法误差为 $O(e^{-tz})$。从任意大的高点中选 $z_*$，使 $H_t(z_*)\to\infty$，并在它前后选端点 $z_-,z_+$，使两端 $H_t$ 都趋于零，且 $z_+>z_*+1$。将整条不等式在这段上积分。对每个固定后移 $h\ge0$，积分改变至多两个长度为 $h$ 的边界积分。由 $D$ 单调，$H_t(z-h)\le e^{th}H_t(z)$，这些边界积分为 $o(1)$。主积分至少为 $\int_{z_*}^{z_*+1}H_t(z)\,dz\gg_t H_t(z_*)$，趋于无穷。约去主积分即可比较权重和。端点指数由连续性得到。

若 $a=b=t$，取 $0<\varepsilon<t$。在足够大的区间 $z\ge z_0$ 上，以 $\exp(-\varepsilon|z-T|)$ 作积分权。由 $H_t(z)\le e^{\varepsilon z/2}$ 对充分大的 $z$ 成立，主积分有限。选择任意大的 $T$ 使 $H_t(T)\ge e^{-\varepsilon T/2}$，主积分至少是其固定正倍数。固定后移 $h$ 使积分权的比值在 $e^{-\varepsilon h}$ 与 $e^{\varepsilon h}$ 之间。左端有限边界和加法误差的总贡献为 $O(e^{-\varepsilon T})$，相对主积分趋零。因此两边的权重和分别用因子 $e^{-\varepsilon h}$、$e^{\varepsilon h}$ 比较。最后令 $\varepsilon\downarrow0$，得到同一结论。这项提取只用 $D$ 的单调性和两个指数的定义。

将该原理用到 (2)，右端的权重和正好是 $2\mathcal E_t(d)$，得到 $Q_0=1$ 时的 (1)。一般情形按余类 $r_i\bmod Q_0$ 分组。在任一组内减去共同余数再除以 $Q_0$，所得新余类按模 $Q_1$ 相容。若新余类差在模 $Q_1$ 下为平方，乘回平方 $Q_0$ 后在模 $Q_1$ 下仍是平方，且原差模 $Q_0$ 为零。两者由 CRT 合成原模 $Q$ 的平方条件，原区间顺序仍适用。每组的权重相对新模数乘 $Q_0^{-t}$，总共至多 $Q_0$ 组，即得 (1)。

## 回到高增长尺度的证书

在 $I_N$ 的真实极值集取端点区间，若 $s\le b$，每个非退化模 $Q$ 纤维的 $\ell_i/Q$ 至少为 $1/(N-1)$。对任意诱导子族 $V$，用随机优先序得到的独立集总权至少为上轮定义的 $\Gamma_s(V)$。所以由 (1) 的 $t=b$ 情形，

$$
\sup_V\Gamma_s(V)
\ \le\ 2(N-1)^{b-s}Q_0^{1-b}\mathcal E_b(d).                 \tag{3}
$$

设 $Q\le N$，$s=b-o(1)$，并把所有素因子 $p\ge N^\epsilon$ 的完整平方幂放入 $Q_1$，其中 $\epsilon>0$ 固定、$Q_1>1$。这些素因子至多有 $1/(2\epsilon)$ 个，故 $\mathcal E_b(d)\ll_\epsilon N^{-\epsilon(2b-3/2)}$。若要有 $\Gamma_s(V)\ge N^{-o(1)}$，则式 (3) 强制

$$
\frac{\log Q_0}{\log N}\ge
\frac{\epsilon(2b-3/2)}{1-b}-o(1).                            \tag{4}
$$

这里 $b<1$ 可由已知固定幂次上界使用。特别地，只有大素因子的平方模数会让每个子族的证书质量都损失一个固定幂。混合模数中，小素因子承担的乘积也必须足够大。对主要由小素因子和深幂组成的模数，右端可能无法给出节省。式 (4) 因此筛掉了部分证书来源，增长指数本身仍待比较。[固定幂次上界](https://github.com/openai/math/tree/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026)
