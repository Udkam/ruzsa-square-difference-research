# 以平方步长数列覆盖区间平方差图

取 $[X]=\{0,\ldots,X-1\}$，在两个顶点的距离为正平方时连边，记所得图为 $G_X$，$D(X)=\alpha(G_X)$。下面的第一轮容器将所有独立集编码为一个小指纹和一个至多 $4XD(U)/U$ 点的候选集。取 $X=n^2,U=n$ 时，指纹的大小和记录所有可能指纹的对数成本均为 $o(D(n)^2)$。第二轮能否再把候选集压缩到目标大小，取决于怎样根据候选集本身选择数列。

## 第一轮的超饱和估计

令 $2\le U\le X$，并记
$$
R=\lfloor\sqrt{X/U}\rfloor,\qquad
T=\max_{1\le k\le\sqrt X}\tau(k),\qquad F=\frac{XD(U)}{U}.
$$
这里 $\tau(k)$ 是正因子个数。对 $V\subseteq[X]$ 写 $e_X(V)$ 为两端都在 $V$ 内的无向边数，$u_+=\max(0,u)$。则
$$
e_X(V)\ \ge\
\frac{R|V|}{2T}\left(\frac{|V|}{2F}-1\right)_+ . \tag{1}
$$

对 $1\le d\le R$，遍历 $-(U-1)d^2\le x<X$ 内全部整数起点。取
$$
V_{d,x}=\{i\in[U]: x+d^2i\in V\},\qquad v_{d,x}=|V_{d,x}|.
$$
每个 $a\in V$ 对每个 $i\in[U]$ 恰贡献一个起点 $x=a-d^2i$，故 $\sum_x v_{d,x}=U|V|$。起点总数为 $X+(U-1)d^2\le2X$。在每条数列上，$G_U[V_{d,x}]$ 的独立数至多 $D(U)$，从而
$$
2e_U(V_{d,x})\ge v_{d,x}^2/D(U)-v_{d,x}.
$$
这一图论不等式可由随机排序得到。选取早于其所有邻点的顶点即得独立集，期望大小为 $\sum_v1/(1+\deg v)\ge v_{d,x}^2/(v_{d,x}+2e_U(V_{d,x}))$；空集直接处理。对起点应用 Cauchy–Schwarz，再对 $d$ 求和，得到
$$
2\sum_{d,x}e_U(V_{d,x})\ \ge\
RU|V|\left(\frac{|V|}{2F}-1\right).
$$
所有计入的边都是真正的整数平方差。一条平方差 $k^2>0$ 能被 $d$ 计入，必有 $k^2=d^2r^2$ 且 $1\le r^2<U$，故 $d\mid k$。给定 $d$，该边至多有 $U-r^2\le U$ 个起点。每条整数边的总重数至多 $UT$。再用 $e_X(V)\ge0$ 得到 (1)。

## 可从指纹重建的容器

固定顶点顺序以打破平局。给定独立集 $I$，令 $V=[X]$，并从空指纹 $S$ 开始。只要 $|V|>4F$，取 $G_X[V]$ 的最大度顶点 $v$。若 $v\notin I$，只从 $V$ 删去 $v$。若 $v\in I$，将 $v$ 写入 $S$，随后从 $V$ 删除 $v$ 及其在 $V$ 内的所有邻点。记最终剩余集合为 $W$。则 $I\subseteq S\cup W$ 且 $|W|\le4F$。仅凭 $S$ 就能重建 $W$，重放时用 $v\in S$ 判定是否同时删除邻点即可。

当 $|V|>4F$ 时，(1) 给出最大度至少 $R|V|/(4TF)$。设 $\delta=R/(4TF)$。由于 $F\ge X/U\ge R^2$，恒有 $0<\delta\le1/4$，亦包括 $R=1$。每向指纹写入一个顶点，候选集至少收缩到原大小的 $1-\delta$ 倍；单独删除只会继续缩小。若 $X\le4F$，指纹为空。若 $X>4F$，可取
$$
|S|\le B=\min\!\left(X,\left\lceil\frac{4TF}{R}\log\frac{X}{4F}\right\rceil\right). \tag{2}
$$
确实，在接受 $B$ 个顶点后，由 $(1-\delta)^B\le e^{-\delta B}$ 或总顶点数的截断，算法必已停止。因此不要求所有参数都产生非平凡压缩。可能的指纹个数至多 $\sum_{j=0}^{B}\binom Xj$，$1\le B\le X$ 时其对数为 $O(B\log(eX/B))$。

取 $X=n^2,U=n$。有 $F=nD(n)$、$R=\lfloor\sqrt n\rfloor$ 和 $T=n^{o(1)}$。后一估计只需初等因子界。固定 $\varepsilon>0$，对足够大的素数 $p$ 有 $h+1\le2^h\le p^{\varepsilon h}$，有限个小素数的贡献对 $k\le\sqrt X$ 至多是 $\log(2X)$ 的固定次幂，因此 $T\ll_\varepsilon X^\varepsilon$。结合 (2) 得
$$
B\le n^{1/2+o(1)}D(n),\qquad
\log \#\{\text{可能指纹}\}\le n^{1/2+o(1)}D(n).
$$
取任何固定 $a>1/2$ 且 $D(t)\gg t^a$，两式右边都是 $o(D(n)^2)$。例如模 $205$ 的经典构造给出 $a=\log(2460)/\log(42025)$。候选集的大小上界依然是 $4nD(n)$。[Beigel–Gasarch，定理 3.7](https://arxiv.org/pdf/0804.4892#page=8) [项目内的有限放大证明](../../MathlibResearch/Transfer205.lean)

## 第二轮的容量与周期集合

对 $W\subseteq[X]$ 和同一套平方步长数列，记 $c_{d,x}(W)=\alpha(G_U[W_{d,x}])$。约定空图的独立数为零。定义各步长的覆盖成本及其均值
$$
C_d(W)=\frac1U\sum_x c_{d,x}(W),\qquad
\overline C_U(W)=\frac1R\sum_{d=1}^R C_d(W).
$$
每个 $w\in W$ 对每个 $d$ 被覆盖 $U$ 次。因此 $\alpha(G_X[W])\le C_d(W)$ 对每个 $d$ 成立。还可以把 (1) 的证明局部化。对 $V\subseteq W$，先逐数列用 $c_{d,x}(W)$ 替换 $D(U)$，再用加权 Cauchy–Schwarz，得到
$$
e_X(V)\ge\frac{R|V|}{2T}
  \left(\frac{|V|}{\overline C_U(W)}-1\right)_+
\quad (W\ne\varnothing).
$$
容量为零的项，其 $v_{d,x}$ 也为零，可在求和中删去。

以下用一个具体集合检验第二轮均匀使用所有步长的损失。令 $X=n^2,U=n$，取
$$
q=2^{\lfloor\log_4(n/D(n))\rfloor},\quad Q=q^2,\quad
W=[n^2]\cap Q\mathbb Z,\quad m=\lceil n/Q\rceil.
$$
于是 $n/(4D(n))<Q\le n/D(n)$，$D(n)\le m\le4D(n)+1$，且 $|W|=\lceil n^2/Q\rceil\asymp nD(n)$。

若 $d$ 为奇数，一条数列内命中 $W$ 的下标恰为某一模 $Q$ 余类与一个整数区间的交集。若命中 $t$ 个点，这些下标为长度 $t\le m$、步长 $Q$ 的等差数列。由于 $Q$ 是平方，诱导图与 $G_t$ 同构，$c_{d,x}(W)=D(t)$。对 $1\le t\le m$，区间分块给出 $D(m)\le\lceil m/t\rceil D(t)\le(2m/t)D(t)$。利用每个 $d$ 下命中数的和都是 $n|W|$，及至少一半的 $d\le R$ 为奇数，得到
$$
\overline C_n(W)\ge\frac{|W|D(m)}{4m}\gg nD(D(n)). \tag{3}
$$
令 $\beta=\liminf_{s\to\infty}\log D(s)/\log s$。沿使 $D(n)=n^{\beta+o(1)}$ 的序列，$D(D(n))\ge n^{\beta^2-o(1)}$，因为 $D(n)\to\infty$，且任意固定 $\varepsilon>0$ 下所有充分大的 $t$ 都满足 $D(t)\ge t^{\beta-\varepsilon}$。由 (3)，均匀成本相对目标 $D(n)^2$ 的比值至少为
$$
n^{(1-\beta)^2-o(1)}.
$$
已知固定幂上界保证 $\beta<1$，故差距为正的幂次。[Naslund，定理 1.1](https://hexagonmath.org/pdf/2611.00293v1#page=8)

这个 $W$ 的真实独立数正好是 $D(|W|)$，因为乘以平方 $Q$ 给出从 $G_{|W|}$ 到 $G_{n^2}[W]$ 的图同构。区间分块给出
$$
\alpha(G_{n^2}[W])=D(|W|)\le\lceil |W|/n\rceil D(n)\ll D(n)^2.
$$
数列覆盖也能取得这一量级。选 $d=q\le R$，非空数列必须有 $Q\mid x$。起点区间长度为 $n^2+(n-1)Q\le2n^2$，故这类起点不超过 $2|W|+1$ 个。每条数列容量至多 $D(n)$，于是 $C_q(W)\le(2|W|+1)D(n)/n\ll D(n)^2$。均匀平均在 (3) 失去的幂次来自对步长的选择。这个 $W$ 的大小与第一轮上界同阶；论证没有断定它是上述确定算法的某个实际输出。

## 足以推出增长指数存在的剩余估计

对每个候选集 $W$，允许依赖 $W$ 选择非负权重 $\lambda_{d,x}$。要求每个 $w\in W$ 所在数列的权重和至少为一。记
$$
\mathcal K_U(W)=\min_\lambda\sum_{d,x}\lambda_{d,x}c_{d,x}(W).
$$
这是有限的分数覆盖规划，每个独立集沿各数列计数即得 $\alpha(G_X[W])\le\mathcal K_U(W)\le\min_d C_d(W)$。它的优化可逐条数列选择权重。

**固定短尺度的局限。** 对每个 $E\subseteq[U]$，有 $\alpha(G_U[E])\ge |E|D(U)/(2U)$。事实上，在模 $2U$ 的圆周上均匀平移一个位于 $[U]$ 的最优独立集，与 $E$ 取交。两个绝对值都小于 $U$ 的整数差若在该模数下同余，就必相等，故所得交集独立，且期望大小就是所述下界。因此
$$
\mathcal K_U(W)\ge |W|D(U)/(2U).
$$
取 $U=n$、$X=nM$，让初次算法输入空独立集。对于 $4D(n)<n$，算法只逐点删除，末端恰有 $\lfloor4MD(n)\rfloor$ 个顶点。固定这样的 $n$ 令 $M=n^{k-1}\to\infty$，上述下界给出 $\mathcal K_n(W)\gg MD(n)^2/n$。由于 $D(M)/M\to0$，其与 $D(n)D(M)$ 的比值无界。故连续两轮都选固定长度 $n$，无法给出对全部 $k$ 一致的该类覆盖证书，即使每条数列的权重都依容器优化。

**平衡分割的充分条件（尚未证明）。** 存在 $n_j\to\infty$ 和 $\varepsilon_j\to0^+$，使 $\log D(n_j)/\log n_j\to\beta$。对每个 $j$、每个整数 $k\ge2$，取 $n=n_j$、$a=n^{\lfloor k/2\rfloor}$、$b=n^{\lceil k/2\rceil}$，故 $a\le b\le a^2$ 且 $X=ab=n^k$。要求第一轮在长度 $U=b$ 时对任意独立集输出的每个末端 $W$，其第二轮**长度 $a$** 的分数覆盖均满足
$$
\mathcal K_a(W)\le n^{\varepsilon_j\sqrt k}D(a)D(b). \tag{4}
$$
第二轮取自己的步长范围 $1\le d\le\lfloor\sqrt b\rfloor$。第一轮输出 $|W|\le4aD(b)$，因此刚才的分数覆盖下限 $|W|D(a)/(2a)$ 与目标相容。第一轮实际选用的集合及其中的算术结构仍然需要控制。

为验证这一条件足够，令 $\theta>1/2$ 满足 $D(t)\gg t^\theta$。第一轮有 $R=\lfloor\sqrt a\rfloor$、$F=aD(b)$。由 (2) 得 $B\ll 1+T\sqrt a\,D(b)\log(2b)$。对每个固定 $\varepsilon>0$ 有 $T\ll_\varepsilon (ab)^\varepsilon\le C_\varepsilon a^{3\varepsilon}$，且 $\log(2b)\le 2\log(2a)$。取 $\varepsilon$ 足够小，便有 $B\le a^{-\delta_0} D(a)D(b)$ 对某个固定 $\delta_0>0$ 及所有充分大的 $a$ 成立，误差对 $k$ 一致。由指纹及 (4) 得
$$
D(n^k)\le 2 n^{\varepsilon_j\sqrt k}
   D(n^{\lfloor k/2\rfloor})D(n^{\lceil k/2\rceil}).
$$
将 $k$ 递归分成 $\lfloor k/2\rfloor,\lceil k/2\rceil$ 直至叶子均为 $1$。有 $k$ 个叶子和 $k-1$ 个内节点。深度 $\ell$ 的内节点个数至多 $2^\ell$，其指数 $h$ 的和至多 $k$，故该层的 $\sum\sqrt h\le 2^{\ell/2}\sqrt k$。深度至多 $\lceil\log_2 k\rceil$，求和得全部内节点的 $\sum\sqrt h\le Ck$，其中 $C$ 为绝对常数。于是
$$
D(n^k)\le 2^{k-1}n^{C\varepsilon_j k}D(n)^k.
$$
在 $n^k\le X<n^{k+1}$ 间用单调性，对固定 $j$ 令 $X\to\infty$，得 $\limsup_X\log D(X)/\log X\le \log D(n_j)/\log n_j+C\varepsilon_j+\log 2/\log n_j$。再令 $j\to\infty$ 即得上、下极限相等。本稿证明了 (1)–(3)、固定短尺度的反例，以及从 (4) 到极限存在的条件推论。为实际容器建立平衡分割估计 (4) 仍是缺口。

## 同时要求平方根被许多给定的整数整除

令 \(I_M=[0,M)\cap\mathbb Z\)。在 \(I_M\) 的平方差图中，只保留根被 \(d\ge1\) 整除的边，所得图在整个区间的独立数恰为
\[
 E_d(M)=(d^2-r)D(h)+rD(h+1),\qquad M=d^2h+r,\quad 0\le r<d^2 .
\]
约定 \(D(0)=0\)。这样的边恰好连接同一模 \(d^2\) 类里商的绝对差是非零平方的点。各类可独立选自己的极值集，因此总和同时给出上界与下界。限制到任意 \(U\subseteq I_M\) 后，上界仍成立。[Lean 中的纤维等价与求和上界](../../MathlibResearch/SquareStepFibres.lean)

给定非空有限的正整数族 \(\mathcal D\)，给每个 \(d\) 赋非负权 \(w_d\)，总权为 1。取整数 \(T_d\ge1\)、实数 \(0<\theta\le1\)。对当前剩余集合 \(V\) 的每个 \(x\)，若 \(V\) 中与它相差 \((dr)^2,\ r\ne0\) 的不同邻点少于 \(T_d\)，称 \(d\) 在 \(x\) 处失效。只要有点的失效权重至少为 \(\theta\)，就删去这样一个点，并在剩余集合中重算邻点。终止时的同一集合 \(V\subseteq U\) 同时满足：每个保留点的失效权重小于 \(\theta\)，且
\[
 |U\setminus V|\le \theta^{-1}\sum_{d\in\mathcal D}w_d T_d E_d(M).       \tag{5}
\]

确实，对固定 \(d\) 标记所有在删去时 \(d\) 失效的点。每个标记点向后面的标记点至多有 \(T_d-1\) 条这样的边。按删除次序的逆序贪心着色只需 \(T_d\) 色，每色至多 \(E_d(M)\) 个点。给标记数乘以 \(w_d\) 后相加，每个被删点至少收到权 \(\theta\)，得到 (5)。特别地，若希望每个保留点对**每个** \(d\) 都达标，均匀赋权并取 \(\theta=1/|\mathcal D|\)，损失至多 \(\sum_d T_d E_d(M)\)。

**峰谷推论。** 写 \(a=\liminf\log_M D(M)\)，\(b=\limsup\log_M D(M)\)。取固定 \(\gamma=0.758075831865\)，使用已证的全尺度放大 \(D(XL)\gg X^\gamma D(L)\)。对 \(d^2\le M\)，有
\[
 E_d(M)\le d^2D(\lceil M/d^2\rceil)\ll d^{2(1-\gamma)}D(M).
\]
实际上令 \(L=\lceil M/d^2\rceil\)、\(X=\lfloor M/L\rfloor\)，则 \(XL\le M\)、\(X\ge d^2/4\)。[放大定理及固定证书](fixed-alphabet-optimality.md)

假设 \(a<b\)。沿后继低谷 \(M\) 有 \(D(M)=M^{a+o(1)}\)。对任意 \(U\subseteq I_M\) 满足 \(|U|\ge M^{\beta-o(1)}\)、\(\beta>a\)，取
\[
 0<\delta<1/2,\quad \lambda,\kappa>0,\qquad
 \lambda+\kappa+2(1-\gamma)\delta<\beta-a.                              \tag{6}
\]
令 \(H=\lfloor M^\delta\rfloor\)，\(\mathcal D\) 取 \([H,2H]\) 中的全部整数，或只取其中素数，赋均匀权。由 (5) 取 \(T_d=\lceil M^\lambda\rceil,\ \theta=M^{-\kappa}\)，得到一个 \(V\)，删去比例为 \(O(M^{-\eta})\)，其中 \(\eta>0\) 可取为 (6) 严格余量的一半。在 \(V\) 的每个点，对比例超过 \(1-M^{-\kappa}\) 的这些 \(d\)，该点在**同一** \(V\) 内都有至少 \(M^\lambda\) 个邻点，其实际平方根被 \(d\) 整除。若把 (6) 换成 \(\lambda+(3-2\gamma)\delta<\beta-a\)，则每一点对 \(1\le d\le 2H\) 的全部整数都达标。由峰值字母生成的整词 \(U=B^k\) 是第一种情形的实例，可沿对角序列取 \(\log_M |B^k|\to b\)。[峰值与低谷的对齐](personal-square-root-scales.md)

**两步可到达多少个真正不同的点。** 只取素数版。由二倍区间的素数计数，\(|\mathcal D|\gg H/\log H\)。一个非零根 \(r<\sqrt M\) 同时被其中至多 \(\log M/(2\log H)\) 个素数整除。因此在 \(V\) 中只保留根带有所选素因子的边，每个点的不同邻点仍有至少 \(J=M^{\lambda+\delta-o(1)}\) 个。两不同整数中心的共同平方邻点数至多
\[
 C_M=6\max_{1\le h<M}\tau(h)=M^{o(1)}.
\]
在两中心外侧，共同邻点对应 \(r^2-s^2=h\)，两侧分别按因数分解计数；在两中心之间，\(r^2+s^2=h\)，整数表示数至多 \(4\tau(h)\)。[两平方和表示公式](https://dlmf.nist.gov/27.13#iv)

从任一保留点 \(x\) 取 \(L=\lfloor J/(4(C_M+1))\rfloor\) 个不同邻点作第一层。对其中一个 \(y\)，从它的邻点中去掉根点 \(x\)、整个第一层以及与其余第一层点共有的邻点，总共去掉至多 \(1+L+(L-1)C_M\) 个点。每个 \(y\) 仍有至少 \(J/2\) 个第二层邻点，不同 \(y\) 的这些点两两不交。对充分大的 \(M\)，每个 \(x\) 因而是一个两层树的根，有至少 \(M^{2(\lambda+\delta)-o(1)}\) 个不同末端。这里的树是所选边组成的子图，未要求它是诱导树。

取 \(\beta\to b\) 并让 \(\delta\) 从下方逼近 \((b-a)/(2(1-\gamma))\)，同时让 \(\lambda,\kappa\) 为充分小的固定正数。对任意固定 \(\varepsilon>0\)，在假设的峰谷序列上，几乎每个整词都必须在两步内到达至少 \(M^{(b-a)/(1-\gamma)-\varepsilon}\) 个不同的整词，且两步的根均有预定区间内的素因子。

**可以连续向前走多少步。** 对有限非空 \(W\subseteq I_M\)，分别只数比 \(x\) 大及比 \(x\) 小的平方邻点。固定 \(d\)，在某一方向少于 \(T_d\) 个邻点的顶点数至多 \(T_d E_d(M)\)：把所有这样的点按整数的增序或降序排列，每点在指定方向至多有 \(T_d-1\) 个邻点，反向贪心着色。先同时标出一个方向或另一个方向未达标的点，再一次删去其中失效除数总权至少为 \(\theta\) 的点。一轮损失至多 \(2\sum_d w_d T_d E_d(M)/\theta\)。重复 \(K\) 轮得到嵌套集 \(W_0=U\supseteq W_1\supseteq\cdots\supseteq W_K\)。其总损失至多上述数的 \(K\) 倍。每个 \(x\in W_j,\ j>0\)，对权重超过 \(1-\theta\) 的同一批除数，较大和较小两个方向在 \(W_{j-1}\) 内各有至少 \(T_d\) 个邻点。这里必须从一层走到前一层；一个非空有限集合的最大点不可能在同一个集合内拥有更大的邻点。

特别地，取素数版及 \(K=\lfloor M^\zeta\rfloor\)，其中
\[
 \zeta+\lambda+\kappa+2(1-\gamma)\delta<\beta-a,\qquad \zeta>0.
\]
几乎每个整词可作为严格递增路径的起点，路径有 \(K\) 步。每一步对当时那个点的几乎所有指定素数分别提供至少 \(M^\lambda\) 种下一步。汇总这些素数，每一步至少有 \(M^{\lambda+\delta-o(1)}\) 个不同的较大点可选。所得递增路径数是这些逐步选择数的乘积，不同路径允许有相同终点。若要求任何预先给定、甚至走到当前点才选择的除数 \(1\le d\le2H\) 都可用，则用全部整数、\(\theta=1/|\mathcal D|\)，把严格不等式换为 \(\zeta+\lambda+(3-2\gamma)\delta<\beta-a\)。在这个版本中，逐步指定的行进方向也可以任意改变，非单调的走法可能返回旧点。

由此，一个直接面向原题的充分条件是找到一列趋近 \(b\) 的峰值字母表，使在其每个充分大深度（只需覆盖实现下极限的深度）有固定正比例的整词不能开始这样的单调路径，例如对所有充分小的固定 \(\delta>0\)，根带有 \([M^\delta,2M^\delta]\) 中素因子的递增路径从这些点出发均至多有 \(M^{o(1)}\) 步。若 \(a<b\)，适当固定正 \(\delta,\lambda,\kappa,\zeta\) 后，上述逐层估计与此性质矛盾。目前还没有对峰值字母表证明这样的路径长度界。因数分解只控制两个不同中心的共同一步邻点；它允许不同长路径再次相遇。

## 七十二个傅里叶位置的上界给出的稠密集合推论

取任意已证估计 \(D(n)\le Cn^u,\ 0<u<1\)。九月的 AI 辅助论文给出这样的固定 \(u\)，其仓库包含完整定理和比较器配置。十一月 Naslund 的纸面定理允许取 \(u=0.9999873\)。该论文的 Lean 配套在若干解析和有限计算假设下得到 \(0.99999\)，本段的具体数字使用纸面定理。[九月的主定理源码](https://github.com/openai/math/blob/main/lean/OAI/Combinatorics/SquareDifference/Main.lean) · [十一月论文](https://hexagonmath.org/2611.00293v1) · [作者列出的形式化假设](https://github.com/enaslund/sarkozy-upper-bound-0.9999875/blob/bddc800fadcb7efc3397d8a3dfe7a3ce2d7fbe84/lean/TRUST_MAP.md)

在上面的有向逐层删除中，不对 \(a,b\) 作任何假设。设 \(0<\delta<1/2\)，给 \([M^\delta,2M^\delta]\) 中的素数赋均匀权。对每个这样的 \(d\)，精确纤维公式给出 \(E_d(M)\le d^2D(\lceil M/d^2\rceil)\ll M^{u+2\delta(1-u)}\)。任取非负 \(\epsilon\) 与正的 \(\zeta,\lambda,\kappa\)，满足
\[
 \epsilon+\zeta+\lambda+\kappa < (1-u)(1-2\delta).
\]
对每个充分大的 \(M\) 和每个 \(|U|\ge M^{1-\epsilon}\) 的 \(U\subset[0,M)\)，除 \(o(|U|)\) 个起点外，均可在 \(U\) 中走出 \(\lfloor M^\zeta\rfloor\) 步严格递增的平方差路径。每一步对当时的点，除至多 \(M^{-\kappa}\) 比例的上述素数外，每个素数 \(d\) 都至少有 \(M^\lambda\) 个可选的下一点，其差的整数平方根被 \(d\) 整除。只需把 \(K=\lfloor M^\zeta\rfloor,T_d=\lceil M^\lambda\rceil,\theta=M^{-\kappa}\) 代入逐层总损失界，上面的严格不等式使总损失为 \(o(|U|)\)。

例如取 \(\delta=1/4\)，取 \(\epsilon=\zeta=\lambda=\kappa=10^{-6}\)。左边为 \(4\cdot10^{-6}\)，右边为 \(6.35\cdot10^{-6}\)。整段区间和包括任意位置删点后的稠密集合都适用。对只知基数指数超过 \(0.758\) 的稀疏集合，原不等式的假设依然是实质障碍。
