# 单个大素数上的联合扩张只需检查对数数量的相位

记 $I_L=[0,L)\cap\mathbb Z$，$D(L)$ 是无正平方差容量，$\gamma=0.75807627$。已证对所有正整数 $u,v$ 有 $D(uv)\gg u^\gamma D(v)$。取素数 $p\equiv1\bmod4$、$p\le L$。对旧集 $B\subset I_L$ 及相位 $c\bmod p$，令
\[
 V_c(B)=\{x\in B:x-c\bmod p\text{ 是平方，零也算}\},\qquad
 F_c(W)=\alpha_\square\bigl(I_W\cap(c+p\mathbb Z)\bigr).
\]
如果一组相位 $C$ 任意两者之差均为模 $p$ 非平方，就可同时放入各相位的真实纤维极值集。它们之间没有平方差，也与 $B\setminus\bigcup_{c\in C}V_c(B)$ 相容。该次联合重组相对 $|B|$ 的实际净增量是
\[
      G_W(B,C)=\sum_{c\in C}F_c(W)-
                    \left|\bigcup_{c\in C}V_c(B)\right|.             \tag{1}
\]
相位间重复排除的同一旧点在 (1) 只扣一次。[全尺度放大](nested-interval-amplification.md) · [单相位增量](avoiding-prescribed-square-roots-in-exterior-exchanges.md)

## 统一相位上界

固定 $\varepsilon>0$，写
\[
         k=\left\lceil(2-2\gamma+\varepsilon)\log_2 p\right\rceil .
\]
给定任意精确旧极值集 $A\subset I_L$，令 $M=D(L)$。进一步固定编辑预算 $\eta=\eta(L,p)$，满足 $\eta k=o(M)$。当 $p\to\infty$ 且 $p\le L$，存在一个只依赖 $A,p,\eta$ 的相位集 $S$，其大小小于 $k$，满足以下同时性。对**每个**无平方差旧集 $B$、$|A\triangle B|\le\eta$，对**每个** $L\le W\le2L$，每个满足 $G_W(B,C)\ge0$ 的相容相位组 $C$ 都有 $C\subseteq S$。若旧集只在原宽窗绝对预算内变动，即 $\eta=O(D(\lfloor L^{3/4}\rfloor))$，所需的 $\eta k=o(M)$ 自动成立。

这里的上界适用于联合考虑所有相位后再选的 $C$，因此包含多个单独亏损的相位合用后可获利的情形。它也允许看过相位后再决定编辑哪些旧点。在原宽度上若 $B$ 不是精确集，$G_W(B,C)\ge0$ 仍只表示相对 $|B|$ 非负。要超过 $D(L)$ 还需另付 $M-|B|$。

### 每个余类的真实容量

写 $U_p=\max_c F_c(2L)$。同模 $p$ 的点按模 $p^2$ 分为 $p$ 条纤维，跨纤维的差有奇数 $p$ 进赋值，故各纤维可独立取极值。若 $p^2\le 2L$，有
\[
 F_c(2L)\le pD(\lceil2L/p^2\rceil)\ll M p^{1-2\gamma}.
\]
最后一步用 $p^2\lceil2L/p^2\rceil\le 4L$、$D(4L)\le4M$ 及全尺度放大。若 $p^2>2L$，则 $F_c(2L)\le\lceil2L/p\rceil\ll L/p\ll M p^{1-2\gamma}$，最后一步用 $M\gg L^\gamma$ 与 $p\ge\sqrt L$。因此对全部 $p\le L$，
\[
                \max_c |A\cap(c+p\mathbb Z)|\le U_p
                      \ll M p^{1-2\gamma}.                            \tag{2}
\]

### 任意对数数量的相位几乎盖住整个旧集

设 $\chi$ 为模 $p$ 的二次特征。若 $C_0$ 是由 $j$ 个互异相位组成的集合，整个域中不被任一 $V_c$ 计入的余类数至多
\[
 \sum_{a\in\mathbb F_p}\prod_{c\in C_0}\frac{1-\chi(a-c)}2
                \le p2^{-j}+\frac j2\sqrt p.                          \tag{3}
\]
第一步在所有特征值为 $-1$ 时各因子等于一，其余乘积非负。将乘积展开。空项给 $p2^{-j}$。每个非空子族 $J$ 对应 $\prod_{c\in J}(X-c)$，根均简单。Weil 界给相应完整二次特征和绝对值至多 $(|J|-1)\sqrt p$。把这些界相加即得 (3)。[Weil 的原始论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/?page=1)

每个余类最多承载 $U_p$ 个真实旧点。将 (2)、(3) 合并，得到对任意 $j$ 个相位及任意 $A$ 的覆盖界
\[
  M-\left|\bigcup_{c\in C_0} V_c(A)\right|
        \ll M\left(p^{2-2\gamma}2^{-j}+j p^{3/2-2\gamma}\right).        \tag{4}
\]
取 $j=k$，两项都趋于零，这里第二项严格使用 $\gamma>3/4$。若换成绝对预算内的 $B$，同一并集至少有 $(1-o(1))M$ 个点，估计对所有 $C_0,B$ 一致。

### 相位组和所有可能相位分别受限

相容相位组 $C$ 至多有 $\sqrt p+1$ 个元素。可用标准 Paley 谱估计直接推出。矩阵 $\chi(x-y)$ 实对称，平方为 $pI-J$，其中 $J$ 是全一矩阵。用 $\sum_z\chi(x-z)\chi(y-z)=-1$（$x\ne y$）及对角项 $p-1$ 即可验证。相容相位的指示向量在该二次型中取值 $-|C|(|C|-1)$，范数上界给 $|C|\le\sqrt p+1$。于是整个 $C$ 的备用容量至多 $(\sqrt p+1)U_p=o(M)$。若 $|C|\ge k$，(4) 迫使删除 $(1-o(1))M$ 个旧点，故 $G_W(B,C)<0$。

最后即使允许 $B,W$ 随相位组改变，也只能用到少于 $k$ 个相位。取
\[
            S=\{c\bmod p: |V_c(A)|\le kU_p+\eta\}.
\]
已证任何不亏的 $C$ 有 $|C|<k$。对其中每个 $c$，由 (1) 有 $|V_c(B)|\le kU_p$，故 $c\in S$。若 $S$ 含 $k$ 个不同相位，则对那 $k$ 个相位，普通并集上界给覆盖点数至多 $k^2 U_p+k\eta=o(M)$。这与 (4) 矛盾。最后对 $\eta=O(D(\lfloor L^{3/4}\rfloor))$，全尺度放大给 $\eta/M\ll L^{-\gamma/4}$，足以允许全部 $p\le L$。

从统一并集覆盖量推相位表大小的有限步骤已有 Lean 证明。[并集计数引理](../../MathlibResearch/ExteriorSquareBands.lean#L103)

## 固定模数的联合重组仍会漏掉真实增长

这里取宽窗 $H(L)=\lfloor L^{3/4}\rfloor$、$W=L+H(L)$，允许平方自由模数 $P$ 的所有素因子皆为 $1\bmod4$。相容组 $C\bmod P$ 要求任意两不同相位至少在一个素数坐标上的差为非平方。记 $K_P$ 为其最大规模。允许任意合法 $B\subset I_L$，包括不达到 $D(L)$ 的输入。以精确容量为基准定义该模数的最佳非负净增量
\[
    J_P(L)=\max\left(0,\max_{B,C}
              \left[|B|-\left|\bigcup_{c\in C}V_c(B)\right|
                     +\sum_{c\in C}F_{c,P}(W)-D(L)\right]\right),
\]
其中 $V_c$ 和 $F_{c,P}$ 使用模 $P$。同一个 $B,C$ 在宽度 $L$ 也有一份真实重组，所以
\[
  J_P(L)\le K_P\,\big(F_{0,P}(W)-F_{0,P}(L)+1\big).                    \tag{5}
\]
这使用了各相位的增量振幅至多一个点。费用重叠可以改善相对于单相位的真实结果，但同一个组在旧宽度已经享有相同的重叠。[相位精确公式](limits-of-phase-optimized-full-fibre-gains.md)

标准 Paley 矩阵还给出 $K_P\le\sqrt P$。若 $A_p$ 为二次剩余边的邻接矩阵，则 $I+2A_p/(1+\sqrt p)$ 半正定，对角为 1，常数行和为 $\sqrt p$。取这些矩阵的张量积 $K$，对相容组的指示向量 $v$ 有 $v^{\mathsf T}Kv=|C|$。保留常数方向的贡献得 $v^{\mathsf T}Kv\ge |C|^2/\sqrt P$，即所需界。

令 $\Delta(L)=D(W)-D(L)$ 及 $b=\limsup\log D(L)/\log L$。固定一个允许模数菜单 $\mathcal P$，每个 $L$ 可从 $P\in\mathcal P,\ P\le U(L)$ 中自适应选模数，其中 $U(L)=L^{o(1)}$，记最大收益为 $J(L)$。如果存在 $3/4<s<b$ 和 $0<\lambda\le1$ 使
\[
                 \sum_{P\in\mathcal P}K_P P^{1-2s}<\lambda,             \tag{6}
\]
那么存在 $0<\kappa<1$，以及一列达到上指数的纪录 $X$，使每个 $[\kappa X,X]$ 都含有 $\gg X^{(3+s)/4}$ 个不同的 $L$ 满足 $D(L)=L^{b-o(1)}$，并且
\[
                    \lambda\Delta(L)-J(L)\gg D(L)L^{-1/4}.           \tag{7}
\]
取达到上指数的序列 $N$，并在 $[1,N]$ 选 $D(X)/X^s$ 最大的一点 $X$。由于 $s<b$，这些点趋于无穷，且 $D(X)=X^{b-o(1)}$。事实上 $D(X)/X^s\ge N^{b-s-o(1)}$，而 $D(X)\le X^{b+o(1)}$。对任意 $m\le X$ 还有纪录上界 $D(m)\le D(X)(m/X)^s$。

取充分小的常数 $\kappa>0$。令 $m_0=\lceil\kappa X\rceil$，从每个 $L_0\in[m_0,m_0+H(m_0))$ 出发，沿 $L_{j+1}=L_j+H(L_j)$ 走到首次达到或越过 $X$ 的端点 $Y\le X+X^{3/4}$。转移严格递增，同一整数不会出现在两条不同的序列中：若两条序列相遇，沿转移的单射性向前倒推，必有一个起点落在另一条序列上；而一次转移后已超过全部起点。每条序列有 $O_\kappa(X^{1/4})$ 步。把每步模数菜单扩展到 $P\le U_X:=\max_{L\le2X} U(L)=X^{o(1)}$。容量增量非负，可对每个模数分别伸缩求和 (5)。误差项 $+K_P$ 的总和为 $O_\kappa(X^{1/4+o(1)})$。从而
\[
  \sum_{L_j<Y}J(L_j)\le
          \sum_{P\le U_X,\,P\in\mathcal P}
                     K_P P D(\lceil Y/P^2\rceil)+O(X^{1/4+o(1)}).
\]
每个 $\lceil Y/P^2\rceil<X$，与 $X/P^2$ 比值为 $1+o(1)$，一致于亚幂模数。因此纪录上界把该和压到 $(\sum_P K_PP^{1-2s}+o(1))D(X)$。另一方面，$\sum_{L_j<Y}\Delta(L_j)=D(Y)-D(L_0)\ge (1-(2\kappa)^s)D(X)$，后一步用纪录和 $L_0\le2\kappa X$。取 $\kappa$ 使 $\lambda(2\kappa)^s$ 小于 (6) 的严格余量的一半。每条序列上的正缺口 $(\lambda\Delta(L_j)-J(L_j))_+$ 总和均为 $\gg D(X)$。

每条序列至多 $O_\kappa(X^{1/4})$ 步，所以选定一个充分小的常数 $c>0$ 后，小于 $c D(X)X^{-1/4}$ 的正缺口合计至多占总下界的一半。每步缺口又至多为 $\lambda\Delta(L_j)\le D(H(L_j))\le D(X)X^{-s/4}$，其中最后一步使用纪录。故每条序列都有 $\gg X^{s/4}$ 步达到大的缺口。共有 $H(m_0)\gg X^{3/4}$ 条互不相交的序列。对所有这些步，$\kappa X\le L<X$，区间覆盖给 $D(L)\ge D(X)/\lceil X/L\rceil\gg_\kappa D(X)$，故满足 (7) 与 $D(L)=L^{b-o(1)}$。

特别地，对任一固定 $P>1$，可取 $\lambda=1$，因为 $K_PP^{1-2s}\le P^{3/2-2s}<1$。于是即使允许所有旧集、所有可兼容相位及费用去重，单一固定模数在一列达到上指数的真增长尺度上仍有与 $D(L)L^{-1/4}$ 同阶的绝对缺口下界。尚未将这些失败定位到假想的指数下穿。稠密模数族也未必满足 (6)。

## 对原问题的作用范围

在假设的最后达标尺度，取 $H=\lfloor L^{3/4}\rfloor$，要重新超过阈值，需要净增量 $\gg D(L)H/L$。[最后达标尺度](periods-at-a-downcrossing.md) 在绝对预算内的旧集 $B$ 上，若单个素数 $p\le L$ 的相容相位组能产生这么大的净增量，以上相位定理给 $|C|=O(\log p)$，有界 $p$ 则取常数。每组在旧宽度也是合法重组，故其净增量至多是各相位容量增量之和。若 $p^2>H$，每相位至多新增 $\lceil H/p\rceil$ 个物理候选，联合新增至多 $O((1+\sqrt H)\log L)$，小于 $D(L)H/L$。若 $p^2\le H$，分成模 $p^2$ 纤维后有
\[
  \max_c[F_c(L+H)-F_c(L)]
       \le pD(\lceil H/p^2\rceil)
       \ll D(L)(H/L)^\gamma p^{1-2\gamma}.
\]
其中前一步使用容量的区间次可加性，后一步使用统一放大。因此即使允许所有相容相位及其共享成本，单素数仍必须满足
\[
  p\le L^{(1-\gamma)/(4(2\gamma-1))+o(1)}
       =L^{0.1171764697\ldots+o(1)}.
\]
这把原来只针对单相位的必要模数范围延伸到同一个素数上全部可能的联合相位。

上述门槛即使把每个相位关联的全部平方模纤维放满，也只留下一个 \(O(\log p)\) 大小的候选表。使用这个表可继续检查负单相位收益是否被实际旧点的重复费用抵消。它不估计这张表中相位的联合缺额，不能推出 (1) 在假设下穿时达到阈值。相容性是同一素数上的平方非剩余条件。平方自由合数上的相位可能在某个素数坐标重复，因此不能直接用 (3) 代替合数的联合计数。
