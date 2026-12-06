# 用旧集相位质量控制低度外点的真实容量

记 $I_L=[0,L)\cap\mathbb Z$，$J=[L,L+H)\cap\mathbb Z$，$A\subset I_L$ 为真实无平方差集。令 $M=D(L)$，$\gamma=0.75807627$，并使用统一估计 $D(uv)\gg u^\gamma D(v)$。对 $y\in J$，写 $d_A(y)=|\{a\in A:y-a\text{ 为正平方}\}|$。最后达标宽窗要求找到大量低度且彼此无平方差的外点，再控制它们的旧邻域并集。下文分别给出充分容量条件和对旧集小编辑的稳定性。[全尺度放大界](nested-interval-amplification.md) · [低度外点的删点预算](partial-fibre-exchanges-and-unit-trees.md#有绝对删点预算的交换可筛去哪些真实外点)

## 低相位质量能保留近满的真实低度容量

令 $P$ 是奇平方自由模数，写 $J_c=J\cap(c+P\mathbb Z)$，$F_c=\alpha_\square(J_c)$，以及
\[
  V_c=\{a\in A:c-a\text{ 是模 }P\text{ 平方}\},\qquad
  \rho_c=|V_c|/M,\qquad \kappa=1-\frac{1}{2\gamma}.
\]
零亦算模平方。假定 $1\le H\le L$ 且 $P^2\le H/4$。对每个 $c$，有
\[
\frac1{|J_c|}\sum_{y\in J_c}d_A(y)
 \ll 2^{\omega(P)}
     \left(\frac{|V_c|P}{H}
                  +\sum_{a\in V_c}\frac{1}{\sqrt{L-a+H}}\right)
 \ll 2^{\omega(P)}\left(\frac{|V_c|P}{H}
                         +\frac M{\sqrt L}\rho_c^\kappa\right).       \tag{1}
\]
第一条界保留可直接计算的深度权重。特别地，若 $P\le H/\sqrt L$，则整式至多为 $O(2^{\omega(P)} M\rho_c^\kappa/\sqrt L)$。

证明 (1)。对固定旧点 $a$，能够命中 $J$ 的正根在长度 $O(H/\sqrt{L-a+H})$ 的实区间内。CRT 说明 $r^2\equiv c-a\pmod P$ 至多有 $2^{\omega(P)}$ 个根类，且 $a\notin V_c$ 时无根。所以旧点 $a\in V_c$ 能提供的该相位真平方边数至多 $O(2^{\omega(P)}(1+H/(P\sqrt{L-a+H})))$。除以 $|J_c|\asymp H/P$ 得第一式。

为证第二式，若 $v=|V_c|>0$，令 $T=L(v/M)^{1/\gamma}$。深度 $L-a$ 至少 $T$ 的点贡献至多 $v/\sqrt T$。较浅部分按 $L-a$ 二进分层，用 $|A\cap[L-u,L)|\le D(\lceil u\rceil)\ll M(u/L)^\gamma$，对 $u\ge1$ 成立。浅层和至多 $O(M L^{-\gamma}T^{\gamma-1/2})$，因为 $\gamma>1/2$。若 $T<1$，浅层为空。两项的界都是 $O(M\rho_c^\kappa/\sqrt L)$。$v=0$ 时求和为零。

下面把均值变成**近满独立容量**。若 $E\subseteq J_c$ 是禁止点，$|E|\le\sigma |J_c|$，当 $\sigma=o(1)$ 且 $P^2/H=o(1)$ 时，
\[
 \alpha_\square(J_c\setminus E)\ \ge\
 F_c\left(1-O\!\left(\sigma^{\gamma/(1+\gamma)}
                             +(P^2/H)^\gamma\right)\right).         \tag{2}
\]
先从右端留一段长 $T_1$ 的空间，在左侧长度 $H-T_1$ 的相位内取极值集。因为相同模 $P$ 的位置中只有同模 $P^2$ 的两点才可能相差平方，宽 $T_1$ 的单相位容量至多 $P D(\lceil T_1/P^2\rceil)$，而 $F_c\ge P D(\lfloor H/P^2\rfloor)$。全尺度放大给初始截短的相对容量损失 $O(((T_1+P^2)/H)^\gamma)$。随后在所有 $0\le jP\le T_1$ 中均匀选一次整体平移。每个种子点命中坏点的概率至多 $|E|/(\lfloor T_1/P\rfloor+1)\ll\sigma H/T_1$。取不超过均值的平移，再移去碰撞点。令 $T_1$ 为 $H\max(\sigma^{1/(1+\gamma)},P^2/H)$ 的向上取整便得到 (2)。这是同一真实相位内的构造，允许随后把事先相容的多个相位的选出集合直接合并。[有限平移碰撞引理](../../MathlibResearch/RowPacking.lean)

由 (1) 和 Markov 不等式，取 $E=\{y\in J_c:d_A(y)\ge d\}$，可用 (1) 右端除以 $d$ 作为 $\sigma$。只要这个比值趋零，就保留 $1-o(1)$ 的真实相位容量。

### 对靠近宽窗供给上限的模数

以 $H=\lfloor L^{3/4}\rfloor$、$P\asymp L^\theta$ 为例，其中 $0<\theta\le(1-\gamma)/(4(2\gamma-1))$。若观察到某一相位的未认证旧点数满足 $|V_c|\ll M P^{1-2\gamma}$，则对每个
\[
 0<\eta<\theta(2\gamma-1)\kappa,\qquad d=(M/\sqrt L)L^{-\eta},
\]
有 $\alpha_\square(\{y\in J_c:d_A(y)<d\})=(1-o(1))F_c$。这里 $2^{\omega(P)}=P^{o(1)}$。在供给上限 $\theta=0.1171764697\ldots$，允许的 $\eta$ 严格小于 $0.0205898721\ldots$。

这个前提包括固定相位的全纤维旧缺额足够小的情形，因为 $F_c(I_L)\ll M P^{1-2\gamma}$。构造不必再单独证明此相位的低度候选密度或独立容量。仍需核对 $F_c$ 是否大于所需外点数，以及这些点是否共享足够小的旧邻域。已有跨模数计数限制了可能具有这种小相位质量的模数数目。[全纤维缺额](avoiding-prescribed-square-roots-in-exterior-exchanges.md) · [相位稀少性](sieving-compatible-phases-at-an-exact-peak.md)

## 低度独立容量对绝对编辑稳定

对任意旧集 $A$、$A'$ 及同一个外部区域 $U\subseteq J$，令
\[
 C_{A,U}(d)=\alpha_\square(\{y\in U:d_A(y)<d\}),\qquad
 k_+=|A'\setminus A|,\quad k_-=|A\setminus A'|.
\]
令 $\Lambda_L=\max_{1\le n\le L}\tau(n)$。对每个整数 $t\ge2$ 有
\[
 \begin{split}
 C_{A',U}(d+t)&\ge C_{A,U}(d)
                          -\Lambda_L\frac{k_+(k_+-1)}{t(t-1)},\\
 C_{A,U}(d+t)&\ge C_{A',U}(d)
                          -\Lambda_L\frac{k_-(k_--1)}{t(t-1)}.         \tag{3}
 \end{split}
\]
同一估计适用于整窗、任何余类或任何固定的真实候选位置。证明只需第一式。取 $A$ 下的低度极值集，丢弃从新添旧点集合收到至少 $t$ 条平方边的外点。余者在 $A'$ 下的度数小于 $d+t$。被丢的外点每个至少贡献 $t(t-1)$ 个有序的新增旧点对。两旧点的共同外点数至多为其距离的约数数，因此丢点数满足 (3)。公式保留单边编辑量，纯删旧点时第一项修正为零。

**改进的编辑界。** 若旧点预算为 $k$，并且有 $n>0$ 个外点各看到其中至少 $t$ 个旧点，反过来按外点对计数可得
\[
 n\bigl(t^2-k\Lambda_H\bigr)\le k(t-\Lambda_H),\qquad
                 \Lambda_H=\max_{1\le h\le H}\tau(h).                 \tag{4}
\]
每个外点先任选恰 $t$ 个邻点，令 $s_a$ 是旧点 $a$ 被选的次数。两个外点的共同旧邻点至多 $\Lambda_H$，因为两根的差与和的积等于外点差。故 $\sum_a s_a=nt$，$\sum_a s_a^2\le nt+\Lambda_H n(n-1)$。Cauchy–Schwarz 给 (4)。特别地，当 $t^2\ge2k\Lambda_H$，式 (3) 的对应方向可用 $2k/t$ 代替原损失。

在 $\beta>3/4$ 的最后达标尺度，令 $g_0\asymp M L^{-1/4}$、$t\asymp(M/\sqrt L)L^{-\eta}$。若 $k_\pm=O(g_0 L^\xi)$ 且 $2\eta+\xi<\beta-3/4$，由 (4) 得容量损失 $O(L^{1/4+\eta+\xi})=o(g_0)$。取 $d$ 与 $t$ 同阶，即在两个相差常数倍的门槛之间给出双向稳定性。选择 $A'$ 可依赖全部真实外点。反过来，若有固定比例的所需外点必须通过高于 $t$ 的度数门槛，则 $n\gg g_0\gg t$，故由 $k\ge nt^2/(t+(n-1)\Lambda_H)$ 得 $k\ge g_0 L^{\beta-3/4-2\eta-o(1)}$。这也适用于允许任意内段重排的成功扩展。[8,064 组整数编辑与相位检查](../../work/check_low_degree_exterior_capacity.py) · [外点对上界及其取等例](outer-pair-packing-for-low-degree-exchanges.md)

## 一致随机取点的期望限制

对一个固定实际独立外集 $Y$，若独立以同一概率 $p$ 保留各点，并为入选点删除其全部旧邻点，期望净增量为
\[
                    p|Y|-\sum_{a\in A}(1-(1-p)^{d_Y(a)}),
\]
其中 $d_Y(a)$ 是旧点 $a$ 接到 $Y$ 的真邻点数。该函数在 $[0,1]$ 上凸，因为 $(1-p)^k$ 在整数 $k\ge2$ 时凸，而 $k=0,1$ 时仿射。故最佳平均值出现在端点。若全取 $Y$ 没有正增量，一致概率的独立抽样不会给出正的期望增量。选出有竞争力的子集需要利用邻域重合，或另行重排内部位置。
