# 用行列切片估计无平方差集合时会损失多少

2026 年 11 月 24 日。令 $D(n)$ 为 $[0,n)$ 中无正平方差整数集的最大大小。取平方基数 $n=s^2\ge4$，将 $[0,n)^2$ 中的整数格点 $(i,j)$ 编码为 $ni+j\in[0,n^2)$。真正的无平方差集合在每一行和每一列上的切片都无平方差，因为行、列的编码步长分别是 $1$ 和 $n=s^2$。下面检验这些局部限制对目标上界 $D(n^2)\le n^{o(1)}D(n)^2$ 能给出多少信息。

## 切片和额外差值的下界反例

对任意指定的 $K$ 个正平方差值，存在一个格点集 $E$，使所有行和列都满足完整的无平方差约束，编码后也避开全部指定差值，并且

$$|E|\ge\frac{nD(n)}{3(2K+1)}.$$

证明取极值集 $B\subseteq[0,n)$，考虑 $E_t=\{(i,j):i+j-t\in B\}$。每个行或列切片都是 $B$ 的平移子集。对每个格点和每个 $b\in B$，恰有一个 $t$ 满足 $i+j-t=b$；可能的 $t$ 少于 $3n$ 个。因此有一个 $|E_t|\ge nD(n)/3$。若继续排除一个给定的整数差 $d>0$，每个编码点至多与其左右两个相距 $d$ 的点冲突。全部额外差的冲突图最大度至多 $2K$，贪心独立集至少保留 $|E_t|/(2K+1)$ 个点。取子集也保留了所有切片约束。

结合每行至多 $D(n)$ 的平凡上界，单用行列约束时允许的最大规模介于 $nD(n)/3$ 与 $nD(n)$ 之间。若希望这种松弛给出 $C D(n)^2$，必要条件是 $2K+1\ge n/(3C D(n))$。若只要求 $n^{o(1)}D(n)^2$，相应门槛也带一个 $n^{o(1)}$ 因子。特别地，现有固定幂上界 $D(n)\le C_0 n^{1-\eta}$ 给出 $n/D(n)\ge n^\eta/C_0$，所以任取 $K=n^{o(1)}$ 个额外真平方差，仍留下多项式量级的差距。该结论针对切片松弛；集合 $E$ 通常含有其他整数平方差。[Naslund，上界定理 1.1](https://hexagonmath.org/pdf/2611.00293v1#page=8)

## 沿固定对角方向的所有切片

有一类对角约束可以同时完整加入。设固定方向族 $V\subseteq\mathbb Z^2$ 有一个与增长中的 $n$ 无关的正平方整数 $q$，使每个 $(a,b)\in V$ 都满足 $|qa+b|$ 为非零平方。若某组固定方向在无穷多个平方基数下同时编码成非零平方步长，就可以固定其中一个基数为 $q$。坐标轴也满足这一条件。

改取 $E_t=\{(i,j):qi+j-t\in B\}$。参数 $t$ 至多有 $(q+2)n$ 个，故某个 $E_t$ 至少有 $nD(n)/(q+2)$ 个点。对任意 $(a,b)\in V$ 和任一格线 $w+\mathbb Z(a,b)$，如果两个选中点的参数之差是正平方 $k^2$，那么它们在 $B$ 中对应的差的绝对值便为 $|qa+b|k^2$，仍是非零平方，矛盾。因此每条这样的线都满足完整切片约束。额外禁止 $K$ 个任意指定的真实差值后，至少还可保留 $nD(n)/((q+2)(2K+1))$ 个点。在不受这个共同 $q$ 控制的随 $n$ 变化方向族上，以上计数没有给出统一常数。

格线切片采用固定的二维方向。若要求对一维编码中步长 $h^2$ 的完整等差数列施加切片约束，跨过块边界时会发生进位。这样的要求等价于禁止所有可出现的差 $h^2 k^2$，可直接计入上述 $K$，每个 $h$ 至多贡献 $\lfloor\sqrt{n^2-1}/h\rfloor$ 项。取 $h=1$ 已经包含全部正平方差，因此任意这种方向族不能一概视同固定格线。

## 可完全穷举的方基数

取 $n=4$，$D(4)=2$。对 $4\times4$ 棋盘按 $4i+j$ 编码。偶格点的编码集合为 $\{0,2,5,7,8,10,13,15\}$，每条行列切片合法。全部正平方差点对只有 $(7,8)$，差 $1$ 跨过了一行的末尾。去掉 $8$ 后得到七点无平方差集。

逐个枚举 $2^{16}=65536$ 个子集，行列约束下最大为 $8$，共有两个最优子集；禁止全部整数平方差时最大为 $7$，共有四个最优子集。可按如下伪代码复核，两类边分别有 $24$ 和 $34$ 条。

```text
对 0 ≤ x < y < 16，记 (i,j) = divmod(x,4)，(k,l) = divmod(y,4)
若同一行且 |j-l| 是正平方，或同一列且 |i-k| 是正平方，加入行列边
若 y-x ∈ {1,4,9}，加入整数边
对每个 16 位掩码，若未同时包含任一边的两个端点，统计其置位个数
```

因此 $D(16)=7>D(4)^2$。这个例子否定常数为一的精确有限不等式，渐近上允许的 $n^{o(1)}$ 损失仍需单独研究。

## 现有上界中的换尺度估计

OpenAI 的原上界在较短平方步长数列上比较有符号多线性傅里叶泛函 $Y$。Naslund 的改进在定义 6.1 取 72 个位置，引理 8.2 将余类分解为平方步长数列，命题 8.7 通过较短尺度上的 $Y(\ell,A'_j)^{1/72}$ 控制特定结构量。最后结合密度 $\alpha$ 的界 $\alpha^{72}\le Y\le C L^{-a}\alpha^\vartheta$ 推出固定幂节省。较短尺度的集合大小只给 $Y$ 的下界，不能在需要上界的递推右侧用其大小直接替换 $Y$。Green–Sawhney 的命题 6.1 则选取一个依赖密度和集合的平方步长子数列。以上文献都使用了切片之外的信息；本笔记没有从这些换尺度估计推出 $D(nm)\le(nm)^{o(1)}D(n)D(m)$。[OpenAI，平方步长比较原文](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/transfer.tex) [Naslund，第 8 节](https://hexagonmath.org/pdf/2611.00293v1#page=84) [Green–Sawhney，第 6 节](https://arxiv.org/html/2411.17448v2#S6)

## 任意维数的坐标切片

对 $n\ge2$、$k\ge1$，令 $H_{n,k}$ 为 $[0,n)^k$ 上的图。两个格点相邻，当且仅当它们只在一个坐标上不同，且该坐标差的绝对值是正平方。记 $L_n=\lfloor\sqrt{n-1}\rfloor^2$。则

$$
\frac{n^kD(n)}{n+L_n}
\ \le\ \alpha(H_{n,k})\ \le\ n^{k-1}D(n).
$$

上界由平行于第一坐标轴的 $n^{k-1}$ 条格线得出。下界取一个极值集 $B\subset[0,n)$，记 $r=\max B-\min B$，把 $B$ 平移进 $[0,r]$。取 $Q=r+L_n+1\le n+L_n$。对模 $Q$ 的每个剩余类 $u$，令
$$
E_u=\{(x_1,\ldots,x_k)\in[0,n)^k:\ \textstyle\sum_i x_i\bmod Q\in B+u\bmod Q\}.
$$
若同一坐标线上的两点相差正平方 $d\le L_n$，选定方向后同时落入 $E_u$ 将给出 $d\equiv b-b'\pmod Q$。由于 $|d-(b-b')|\le L_n+r<Q$，这迫使 $d=b-b'$，与 $B$ 的选取矛盾。每个格点恰被 $|B|$ 个平移选中，故取平均便得 $|E_u|\ge n^kD(n)/Q$ 的一个 $u$。上式使用与极值集直径无关的分母。

这将二维中 $nD(n)/3$ 的下界提高到 $n^2D(n)/(n+L_n)>nD(n)/2$，并给出与维数无关的密度常数。当 $n$ 是平方数，每条坐标边在 $n$ 进位编码下都对应真正的整数平方差。若只在这些边之外再禁 $K$ 个指定的整数差值，每个点至多新增 $2K$ 个邻点，故仍可在某个 $E_u$ 中保留至少 $n^kD(n)/((n+L_n)(2K+1))$ 个点。实际区间还含有同时改变多个坐标的平方差。

## 区间禁距图的 Lovász 数与非负三角多项式

给定 $N\ge2$ 和 $S\subseteq\{1,\ldots,N-1\}$，以 $0,\ldots,N-1$ 为顶点，在 $|x-y|\in S$ 时连边，记所得图为 $G_N(S)$。记 $\gamma(S)$ 为以下多项式中常数项 $a_0$ 的下确界：
$$
P(\xi)=a_0+\sum_{s\in S}a_s\cos(2\pi s\xi),\qquad
P(0)=1,\qquad P(\xi)\ge0\quad(\xi\in\mathbb R/\mathbb Z).
$$
各 $a_s$ 均为实数，可取任一符号。对标准 Lovász 数恒有
$$
\boxed{\,N\gamma(S)\ \le\ \vartheta(G_N(S))\ \le\ (2N-1)\gamma(S)\,}.
$$

**归一化。** 取原始半正定规划 $\vartheta(G)=\max\{\langle J,X\rangle:X\succeq0,\ \operatorname{tr}X=1,\ X_{xy}=0\ (xy\in E)\}$。这里 $J$ 为全一矩阵，$\langle J,X\rangle=\sum_{x,y}X_{xy}$。任一非空独立集 $A$ 给出可行矩阵 $\mathbf1_A\mathbf1_A^{\mathsf T}/|A|$，故 $\alpha(G)\le\vartheta(G)$。其对偶为最小化 $t$，约束 $tI+W-J\succeq0$，其中 $W$ 实对称，只有边上的非对角条目可以非零，边权可因位置而异。原始可行点 $I/N$ 正定，对偶与原始最优值相等。[DeCorte、de Oliveira Filho、Vallentin，有限图的半正定规划](https://pmc.ncbi.nlm.nih.gov/articles/PMC8863813/) [Knuth，Lovász 数的等价定义](https://arxiv.org/abs/math/9312214)

**下界。** 对任一对偶可行的 $(t,W)$，置 $z_j=e^{2\pi i j\xi}$。实对称性给出
$$
F(\xi)=z^*(tI+W)z
=Nt+2\sum_{s\in S}\left(\sum_{j=0}^{N-1-s}W_{j,j+s}\right)\cos(2\pi s\xi).
$$
半正定约束给出 $F(\xi)\ge z^*Jz=|\sum_j z_j|^2\ge0$，尤其 $F(0)\ge N^2$。故 $F/F(0)$ 是 $\gamma(S)$ 的可行多项式，常数项满足 $Nt/F(0)\le t/N$。这里 $t\ge1$ 来自对偶约束的对角元。对所有对偶证书取下确界即得下界。

**上界。** 给定可行多项式 $P$，取 $Q=2N-1$。在 $\mathbb Z/Q\mathbb Z$ 上定义 $c_0=a_0$、$c_s=c_{-s}=a_s/2$ 对 $s\in S$，其他 $c_j=0$。整数 $-(N-1),\ldots,N-1$ 在模 $Q$ 下两两不同。循环矩阵 $C_{xy}=c_{x-y}$ 的第 $\ell$ 个傅里叶特征值为
$$
\sum_{j\bmod Q}c_j e^{-2\pi i j\ell/Q}=P(\ell/Q).
$$
这些特征值均非负。常数向量上的特征值为 $P(0)=1$，因此 $QC-J_Q\succeq0$。限制到前 $N$ 个坐标，对角元来自 $Qc_0=Qa_0$。两点之间的整数差位于 $[-N+1,N-1]$，这个区间内每个模 $Q$ 剩余类只有一个代表，故非对角元 $Qc_{x-y}$ 只可能出现在 $|x-y|\in S$ 的位置。这个主子矩阵给出 $t=Qa_0$ 的区间图对偶证书。对 $P$ 取下确界即得上界。

端点 $N=2$ 可以直接校验。若 $S=\{1\}$，由 $P(0)=1$ 和 $P(1/2)\ge0$ 得 $a_0\ge1/2$，取 $P=(1+\cos(2\pi\xi))/2$ 达到等号。此时 $G=K_2$、$\vartheta=1$，上式给出 $1\le1\le3/2$。若 $S=\varnothing$，则 $\gamma=1$，空边图 $\vartheta=2$，上式仍成立。

**平方差的推论。** 取 $S_N=\{m^2:1\le m^2\le N-1\}$。Fan 与 Lott 的定理 1.1 和 1.3 分别给出可行多项式的构造和常数项下界。原文把频率截在其参数处，因此这里代入 $N-1$。记 $L(N)=\sqrt{\log N\,\log\log N}$，得到
$$
\gamma(S_N)=\exp[-\Theta(L(N))],\qquad
\vartheta(G_N(S_N))=N\exp[-\Theta(L(N))].
$$
特别地，若采用任何已证的 $D(N)\ll N^{1-\eta}$（$\eta>0$），就有 $\vartheta(G_N(S_N))/D(N)\ge N^{\eta-o(1)}$。因此在整个区间上优化每条边的对偶权重，也无法用标准 Lovász 数直接得到固定的幂节省。[Fan–Lott，2026 年 10 月 12 日第 2 版，定理 1.1、1.3](https://arxiv.org/html/2610.07765v2#S1) [Naslund，定理 1.1](https://hexagonmath.org/pdf/2611.00293v1#page=8)

**加入二点相关非负约束。** 令 $\vartheta'(G)$ 为原始规划再要求 $X_{ij}\ge0$ 后的最优值，即 Schrijver 的强化。对任何 $N$ 顶点图，
$$
\frac{\vartheta(G)^2}{N}\ \le\ \vartheta'(G)\ \le\ \vartheta(G).
$$
取 $\vartheta$ 的一个最优实 Gram 矩阵 $X_{ij}=\langle u_i,u_j\rangle$，则 $\sum_i\|u_i\|^2=1$ 且 $\|\sum_i u_i\|^2=\vartheta$。置 $h=(\sum_i u_i)/\sqrt{\vartheta}$，令 $e_i=u_i/\|u_i\|$，零向量对应 $e_i=0$。写 $p_i=\langle h,e_i\rangle^2$。由 Cauchy–Schwarz，
$$
\vartheta
=\left(\sum_i\|u_i\|\langle h,e_i\rangle\right)^2
\le \sum_i p_i.
$$
令 $w_i=p_i(e_i\otimes e_i)$，$T=\sum_i p_i^2>0$。其 Gram 矩阵逐项非负，边上为零，迹为 $T$。将该矩阵除以 $T$，便是 $\vartheta'$ 的可行点。由于 $\|h\otimes h\|=1$ 且 $\langle h\otimes h,\sum_iw_i\rangle=T$，其目标至少为 $T$。最后 $T\ge(\sum_i p_i)^2/N\ge\vartheta^2/N$。于是平方差图也满足 $\vartheta'(G_N(S_N))=N\exp[-\Theta(L(N))]$。进一步加入三个或更多顶点之间的约束会改变可行域，本结论没有判定这些强化的效果。
