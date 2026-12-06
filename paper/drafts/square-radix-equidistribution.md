# 平方进位下近极值集的低位分布与高位避让

写 $[N]=\{0,\ldots,N-1\}$，令 $D(N)$ 为其中无正平方差集合的最大基数。取非空 $A\subseteq[N]$，记 $S=|A|$，并在 $A$ 上均匀抽取整数 $X$。对素数 $p$，用平方基数 $Q=p^2$ 写
$$
X=QR+C,\qquad 0\le C<Q .
$$
若 $S\ge N^{3/4+\delta}$（固定 $\delta>0$），在尺度 $p\asymp N^{1/4}$ 的几乎所有素数上，低位 $C$ 的熵与 $\log Q$ 相差 $o(1)$。若 $A$ 无平方差，行号 $R$ 与低位 $C$ 的互信息却至少为 $\log(Q/D(Q))-o(1)$。这些断言适用于每个占 $D(N)$ 固定正比例的集合，因为已知 $D(N)\gg N^{\alpha_0}$，其中 $\alpha_0>3/4$。下文所有对数均为自然对数，熵以自然单位计。[Krachun 的严格超四分之三下界](https://arxiv.org/abs/2608.01325) [Naslund 的进一步下界](https://hexagonmath.org/pdf/2610.00151v1)

## 带窗口和例外比例的大筛

预先固定 $[N]$ 的一个区间分划，记非空占用的窗口为 $J_1,\ldots,J_L$（可直接去除与 $A$ 不交的窗），其长度为 $H_j$，点数为 $s_j>0$。记 $J$ 为随机点 $X$ 的窗口编号，$\Pr(J=j)=s_j/S$。对 $r\bmod Q$ 定义
$$
\mu_{p,j}(r)=\Pr(C=r\mid J=j),\qquad
\Delta_{p,j}=Q\sum_{r\bmod Q}(\mu_{p,j}(r)-1/Q)^2,\qquad
\Delta_p^{\rm win}=\sum_j(s_j/S)\Delta_{p,j}.
$$
取 $T\ge2$，令 $\mathcal P_T=\{p\text{ 素数}:T\le p\le 2T\}$ 非空。则
$$
\frac{1}{|\mathcal P_T|}\sum_{p\in\mathcal P_T}\Delta_p^{\rm win}
\le E:=\frac{\sum_{j=1}^L H_j+16LT^4}{S|\mathcal P_T|}
\le \frac{N+16LT^4}{S|\mathcal P_T|}.
\tag{1}
$$
因此对每个 $u>0$，违反 $\Delta_p^{\rm win}\le u$ 的素数比例至多为 $E/u$。分划可依赖 $A$，在对素数取平均时固定。

证明令 $e(t)=\exp(2\pi i t)$，$F_j(\xi)=\sum_{a\in A\cap J_j}e(a\xi)$。有限傅里叶正交给出
$$
s_j^2\Delta_{p,j}=\sum_{h=1}^{p^2-1}|F_j(h/p^2)|^2.
$$
所有非零频率 $h/p^2$ 都保留，包括 $p\mid h$ 的项。不同素数分母的非零既约分数不重合，因为其既约分母只能是相应的 $p$ 或 $p^2$。同一素数下各频率也互异。圆周上任意两频率距离至少为 $1/(16T^4)$，这是由不同既约分母的乘积及同一分母内的间隔给出的。

Montgomery–Vaughan 的加法大筛定理 1 对支撑长度 $H_j$、频率间距 $\gamma$ 给出平方和上界 $(H_j+\gamma^{-1})\sum|a_n|^2$。这里 $\sum|a_n|^2=s_j$。除以 $s_j S$，再对窗口求和即得 (1)。除法正好对应随机点所在窗口的质量加权，无需假设每个窗的大小或点数相同。[Montgomery–Vaughan，The large sieve，定理 1 及式 (1.4)](https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/5adbb05b-05d0-4779-b1fd-304ec1ec257a/content)

由素数定理，(1) 给出 $E\ll (N/T+LT^3)\log(2T)/S$。忽略常数和对数因子，选择 $T\asymp(N/L)^{1/4}$ 使这个上界最小，得到
$$
E\ll\frac{N^{3/4}L^{1/4}\log(2N)}{S}. \tag{2}
$$
例如 $S\ge N^{3/4+\delta}$，取初始分划的窗口数至多 $N^{4\delta-\varepsilon}$（固定 $0<\varepsilon<4\delta$；$T$ 按初始窗口数选取）。则 $E\ll N^{-\varepsilon/4}\log(2N)$。除比例 $O(\sqrt E)$ 的素数外，均有 $\Delta_p^{\rm win}\le\sqrt E$；对每个这样的素数，随机点落在 $\Delta_{p,J}>E^{1/4}$ 的窗口中的概率至多为 $E^{1/4}$。当 $L=1$ 时，$E\ll N^{3/4}\log(2N)/S$。更一般地，若 $S\ge N^\alpha$、$L\le N^\ell$、$T\asymp N^t$，则任何满足
$$
1-\alpha<t<(\alpha-\ell)/3
$$
的固定指数 $t$ 都使误差以 $N$ 的负次幂趋零。这是由 (1) 推出的底数范围。

## 低位与粗窗口几乎独立，却与行号有显著互信息

对模 $Q$ 的概率分布 $\mu$，记熵为 $\mathsf H(\mu)$，卡方量为 $\Delta=Q\sum_r(\mu(r)-1/Q)^2$。由 Jensen 不等式，
$$
0\le\log Q-\mathsf H(\mu)
=\sum_r\mu(r)\log(Q\mu(r))\le\log(1+\Delta).
$$
再按窗口使用 Jensen，有
$$
\log Q-\mathsf H(C\mid J)\le\log(1+\Delta_p^{\rm win}),\qquad
I(J;C)\le\log(1+\Delta_p^{\rm win}).
$$
若 $A$ 无平方差，给定行号 $R$ 后，该行中出现的低位组成 $[Q]$ 内的无平方差集合。进一步给定 $J$ 也只有至多 $D(Q)$ 种低位。于是
$$
I(R;C\mid J)\ge
\log\frac Q{D(Q)}-\log(1+\Delta_p^{\rm win}). \tag{3}
$$
在任一固定幂上界 $D(Q)\ll Q^{1-\eta}$（$\eta>0$）下，这个互信息对好素数至少为 $\eta\log Q-O(1)$。特别地，取单窗时，即使允许对接近极值的实际输入选择典型平方进位，$I(R;C)$ 仍随尺度增长。低位的熵亏损则趋于零。分窗时 (3) 还把这种依赖定位到比预定窗口更细的行号上。[Naslund，上界定理 1.1](https://hexagonmath.org/pdf/2611.00293v1#page=8)

若需要由完整的行组成粗窗口，可把每个预定内部边界舍入到不超过它的最近 $Q$ 的倍数，并保留外端 $0,N$，得到依赖 $p$ 的行组编号 $J_p$。与原编号不同的概率 $b_p$ 至多为 $L_0Q/S$，其中 $L_0$ 是含空窗在内的初始窗口数。因为每个边界只移动至多 $Q$ 个位置，使用无平方差性还可将此界换为 $L_0D(Q)/S$。由编号的误差事件，
$$
\mathsf H(J\mid J_p),\ \mathsf H(J_p\mid J)
\le h_2(b_p)+b_p\log L_0,
$$
其中 $h_2$ 是二元熵，此处沿用原编号以包含空窗。故当 $b_p\log(2L_0)=o(1)$ 且 (2) 趋零时，典型 $p$ 亦有 $I(J_p;C)=o(1)$，(3) 对 $J_p$ 的右侧只需再减去 $o(1)$。例如在 (2) 的幂次范围内取 $T\asymp(N/L_0)^{1/4}$，有 $L_0Q/S\ll\sqrt{NL_0}/S=o(1)$，且衰减为负次幂。这里的舍入论证传递的是熵结论，(1) 的卡方平均证明使用同一组预定窗口。

## 两个独立抽点的低位差

设 $X,X'$ 独立，低位分别为 $C,C'$。在给定两点分属窗口 $i,j$ 后，对每个 $r\bmod Q$ 都有
$$
\left|Q\Pr(C-C'=r\mid J=i,J'=j)-1\right|
\le\sqrt{\Delta_{p,i}\Delta_{p,j}}. \tag{4}
$$
事实上，写 $\mu_{p,i}=1/Q+e_i$、$\mu_{p,j}=1/Q+e_j$，则余类 $r$ 的概率为 $1/Q+\sum_s e_i(s)e_j(s-r)$，Cauchy–Schwarz 即给出 (4)。所有 $r$ 共用同一个误差。记 $\Delta_p$ 为合并全部窗口的低位卡方量，则由凸性 $\Delta_p\le\Delta_p^{\rm win}$。不加窗口条件时，(4) 的误差为 $\Delta_p$。抽样允许 $X=X'$；若要求不同，则需按该条件重新归一化。单点低位的卡方趋零只保证绝大多数列接近均值，(4) 的逐余类相对误差来自两个独立点的卷积。

## 成对重列在两个远隔的高位移上完全不相交

取 $T=N^{1/4}/2$，于是 $Q=p^2\in[\sqrt N/4,\sqrt N]$。给定满足 $\Delta_p=o(1)$ 的一个好素数，设
$$
A_c=\{u:Qu+c\in A\},\quad s_c=|A_c|,\quad
K=3\lceil N/Q\rceil+3.
$$
称 $s_c\ge S/(2Q)$ 的列为重列。因 $\Delta_p=Q^{-1}\sum_c(Qs_c/S-1)^2$，轻列不超过 $4\Delta_p Q$ 个。因此对每个 $r\bmod Q$，在满足 $c-d=r\bmod Q$ 的 $Q$ 对有向列中，至少 $(1-8\Delta_p)Q$ 对为双重列。

在 $[Q/8,Q/4]$ 中选 $p\nmid k$ 的整数，并设 $r=k^2\bmod Q$。所得 $r$ 有 $\gg Q$ 个且两两不同，因为奇素数平方下的单位平方只有两个根 $\pm k$。对任意满足 $c-d=r\bmod Q$ 的列对，
$$
t=\frac{k^2-c+d}{Q},\qquad
t'=\frac{(Q-k)^2-c+d}{Q}
$$
均为整数。若 $A$ 无平方差，则 $A_c\cap(A_d+t)$ 与 $A_c\cap(A_d+t')$ 均为空，否则对应的两点之差分别为 $k^2$ 或 $(Q-k)^2$。这两个正平方都小于 $N$，且两处禁位移的间隔满足
$$
t'-t=Q-2k\in[Q/2,3Q/4].
$$
这一结论指定两个位移，中间的位移可以有重叠。

将 $A_c,A_d$ 嵌入 $\mathbb Z/K\mathbb Z$。所有高位都位于 $[0,\lceil N/Q\rceil)$，而对上述 $k$，充分大的 $N$ 下有 $0\le t,t'\le\lceil N/Q\rceil+1$。故这两处的循环交集也为空。在这个循环群上对所有位移取平均，交集大小恰为 $s_cs_d/K$。总计有 $\gg Q^2$ 对不同的有向双重列，它们的平均交集至少为
$$
\frac{S^2}{4Q^2K}\gg\frac{S^2}{NQ}.
$$
一旦 $S\ge N^{3/4+\delta}$，该平均至少按 $N^{2\delta}$ 增长，而每对指定的两个位移上交集严格为零。由 (4)，落入上述 $\gg Q$ 个单位平方低位差之一的独立点对还占全部有序抽点的一定正比例。因而低位已经几乎均匀时，跨列的高位分布仍须系统性地避开真正的整数平方差；这排除了对所有位移都以平均交集的 $o(1)$ 比例为误差的混合估计。

以上估计给出平方进位下的分布约束与排除的混合假设。如何把这些位移上的零交集转化为 $D(N)$ 的近次乘性或证明上下增长指数相同，仍未解决。

## 无圈投影能从实际集合中保留多少点

设 $S\ge N^\gamma$，$3/4<\gamma\le1$ 固定，且 $p\in[T,2T]$、$T=N^{1/4}/2$。由单窗形式的 (1) 和 Markov 不等式，除比例 $O(1/\log N)$ 的素数外，
$$
\Delta_p\ll N^{3/4}\log^2 N/S. \tag{5}
$$
本节所有投影结论在一个选定的好素数上对**所有** $A'\subseteq A$ 同时成立。若 $A'\bmod p^2$ 的不同剩余类之间在后减前为平方时连有向边，且此有向图无圈，则
$$
\frac{|A'|}{S}\ll N^{-1/8}+
  (\log N)\,N^{-(\gamma-5/8)/2}. \tag{6}
$$
若 $p\equiv3\bmod4$，并且投影在任意方向上都没有平方边，则
$$
\frac{|A'|}{S}\ll(\log N)\,N^{-(\gamma-1/2)/2}. \tag{7}
$$
素数定理在模四的两个互素类中各给出渐近一半，因此 (7) 的例外在该同余类中所占比例也为 $O(1/\log N)$。这些界应用于任一固定比例的实际近极值集时，可取任何小于已知下界指数的 $\gamma>3/4$。

**投影容量。** 若所用的模 $p$ 数字本身含有向圈，在每个数字上任选一个原来的模 $p^2$ 顶点。圈边的非零差是模 $p$ 的非零平方，因而每条边都沿同一方向提升到模 $p^2$，给出矛盾。故投影至模 $p$ 后仍无圈，可把这些数字排成一个次序，使每个后减前的二次特征都为 $-1$。设共有 $t$ 个数字，取前后两半 $X_0,Y_0$，大小分别为 $a=\lfloor t/2\rfloor$、$b=\lceil t/2\rceil$。若两半均非空，由二次特征 $\chi$ 的平移正交关系得
$$
a^2b^2
=\left|\sum_{x\in X_0,\,y\in Y_0}\chi(y-x)\right|^2
\le a\sum_{x\bmod p}\left|\sum_{y\in Y_0}\chi(y-x)\right|^2
=a(pb-b^2).
$$
所以 $\lfloor t^2/4\rfloor\le p$，即 $t\le\sqrt{4p+1}\le 2\sqrt p+1$，$t\le1$ 时同样成立。这个证明同时适用于 $p\equiv1,3\bmod4$。前一种情形中，每条边与其反向边同时存在；后一种情形中，任意两个不同模 $p$ 数字的差在恰好一个方向为平方。因此，若后一种情形还要求两个方向均无边，只能用一个模 $p$ 数字。提升回模 $p^2$，无圈、无边两种假设下支持的大小分别至多为 $p(2\sqrt p+1)$ 和 $p$。[平方步长分布稿的有限域证明](record-scales.md)

**从支持数到所保留的质量。** 对任何 $E\subseteq\mathbb Z/Q$，写 $v=|E|/Q$。若 $\mu$ 是低位边际，由 Cauchy–Schwarz 得
$$
\mu(E)\le v+\sqrt{v(1-v)\Delta_p}\le v+\sqrt{v\Delta_p}.
$$
第一式可将 $1_E$ 减去其均匀均值 $v$ 后，再对其与 $\mu-1/Q$ 的内积应用不等式。保留质量 $|A'|/S$ 至多为其投影支持的 $\mu$ 质量。两种情形分别代入 $v\ll p^{-1/2}\ll N^{-1/8}$ 和 $v\le p^{-1}\ll N^{-1/4}$，再由 (5) 得 (6)、(7)；后一式用 $\gamma\le1$ 吸收单独的 $N^{-1/4}$。这里限制的是在原整数点中抽取一个子集、并让它的直接投影满足无圈或无边条件。结论对重新编码的点、允许循环的规则或少数例外模数未作判定。

**远离平衡尺度时可直接看模 $p$。** 令 $T=N^t$ 乘以一个固定正常数，$0<t\le1/2$；若需要 $p^2\le N$，在端点取 $T=\sqrt N/2$。上面的支持约束已经落在模 $p$ 上。对频率 $1\le h<p$、$T\le p\le2T$ 使用普通大筛，其间距至少为 $1/(4T^2)$。故除去比例 $O_t(1/\log N)$ 后，**模 $p$** 的卡方量至多为 $O_t(N\log^2N/(ST))$。按相同的质量估计，无圈和 $p\equiv3\bmod4$ 无边情形分别得到
$$
\frac{|A'|}S\ll_t T^{-1/2}+(\log N)\sqrt{\frac{N}{S T^{3/2}}},
\qquad
\frac{|A'|}S\ll_t T^{-1}+(\log N)\sqrt{\frac{N}{S T^2}} .
$$
特别地，在 $T=\sqrt N/2$ 上两式分别为 $O(N^{-1/4})$ 和 $O((\log N)/\sqrt S)$，前者用到 $\gamma>3/4$。此时 $Q\asymp N$，与 (6)、(7) 考察的 $Q\asymp\sqrt N$ 是不同的平方进位尺度。

若需把例外素数也包含进来，同一范围内每个模 $p$ 类在 $[N]$ 中至多有 $\lceil N/p\rceil$ 个点。因此对全部这些素数，无圈表单次至多保留 $O(N^{3/4}/S)$ 的比例，在 $p\equiv3\bmod4$ 的无边情形中至多保留 $O(\sqrt N/S)$。当 $S\gg N^\gamma$ 且 $\gamma>3/4$ 时，连例外素数也有幂次损失；上面的大筛在典型素数上给出更强的实际损失率。

在 $T=\sqrt N/2$ 的同一个好素数上，还可允许每个输入点在 $K$ 张表中自行选择一张。即使对每张表分别作模 $p^2$ 的仿射单位重编码 $x\mapsto a x+b$（$p\nmid a$），它在模 $p$ 上仍是双射，故拉回后联合支持至多含 $K(2\sqrt p+1)$ 个模 $p$ 类；在 $p\equiv3\bmod4$ 的无边情形至多含 $K$ 个。将联合支持的均匀比例作为 $v$，仍有保留质量 $\le v+\sqrt{v\Delta_p^{(1)}}$，其中 $\Delta_p^{(1)}\ll\sqrt N\log^2 N/S$ 为模 $p$ 的卡方量。于是 $K=N^{o(1)}$ 时，两种情形的保留比例分别至多为 $N^{-1/4+o(1)}$ 和 $N^{-\gamma/2+o(1)}$。反过来，若须保留 $N^{-o(1)}$ 比例，由于 $\sqrt{\Delta_p^{(1)}}$ 按负次幂衰减，必有 $v\ge N^{-o(1)}$。所以无圈表至少需要 $N^{1/4-o(1)}$ 张，在 $p\equiv3\bmod4$ 使用无边表时至少需要 $N^{1/2-o(1)}$ 张。这里的表都采用同一个好素数；具体选哪些表、各点如何分配均可依赖 $A$。

## 稀疏平方模数在较大进位上的改进

若要研究完整的模 $p^2$ 边际，可使用 Baier–Zhao 的平方模数大筛。其定理 1 的式 (1.7) 对模 $q^2$ 的互素频率给出上界因子
$$
(TN)^\varepsilon\bigl(T^3+N+\min(N\sqrt{T},\sqrt{N}T^2)\bigr)
$$
（取 $q\le2T$，绝对常数并入隐常数）。式 (1) 还含有 $h=pa$, $1\le a<p$ 的频率 $a/p$。对这部分单独用间距 $1/(4T^2)$ 的普通大筛，代价 $N+4T^2$，可由前式吸收。因而单窗口的素数平均满足
$$
\mathbb E_{p\in\mathcal P_T}\Delta_p
\ll_\varepsilon
\frac{(TN)^\varepsilon\log(2T)}{S}
\left(T^2+\frac NT+\min\!\left(\frac N{\sqrt T},\,\sqrt{N}T\right)\right).
$$
例如 $T\asymp N^t$、$1/4<t<1/3$ 时，括号的幂次为 $1/2+t$，普通大筛给出的则为 $3t$。因此只要 $\gamma>1/2+t$，就可选足够小的 $\varepsilon$，使完整低位卡方的平均仍趋零。对于接近 $3/4$ 的 $\gamma$，这一结果把可取的 $t>1/4$ 的范围从 $t<\gamma/3$ 扩展到 $t<\gamma-1/2$（同时要求 $t<1/3$）。这项改进扩大了可用模数范围；此处两种大筛给出的单窗最佳密度门槛仍为 $3/4$。[Baier–Zhao，定理 1，式 (1.7)](https://arxiv.org/pdf/math/0512271#page=2)
