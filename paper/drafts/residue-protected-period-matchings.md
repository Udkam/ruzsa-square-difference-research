# 用受保护的余类同时放大各周期的平方边匹配

写 \(I_X=\{0,\ldots,X-1\}\)，\(D(X)\) 为其中无正平方差集合的最大基数。对 \(B\subseteq I_X\) 和整数 \(m\ge X\)，记 \(\nu_m(B)\) 为形如 \(x<y\) 且 \(m-(y-x)\) 是正平方的点对的最大匹配数。匹配中所有端点在 \(B\) 内两两不同。因此在两份 \(B,m+B\) 的并中，即使允许分别选点删除，仍须至少删除 \(\nu_m(B)\) 个点。

**定理。** 对每个充分大的整数 \(X\) 和每个预先指定的精确极值集 \(A\subseteq I_X\)，存在同一个真实无平方差集 \(B\subseteq I_X\)，使
\[
 |A\mathbin\triangle B|\ll D(X)/\log X,\qquad
 \min_{X\le m\le 2X}\nu_m(B)\ \ge\
 \sqrt X\exp\!\left[\left(\tfrac12\log2+o(1)\right)
                    \frac{\log X}{\log\log X}\right].                 \tag{1}
\]
极小值遍历整数，误差及隐常数与 \(A\) 无关。以下各对数均为自然对数。在全区间均匀抽取 \(O(\sqrt X/\log X)\) 个点再去除平方差，可给出 \(\gg\sqrt X/(\log X)^2\) 的匹配下界。式 (1) 先在模数上找出许多不相交的余类对，再分别在整数区间内实现它们。[均匀抽样估计](simultaneous-matching-skeleton.md)

## 同一抽样保留各候选图的孤立边

设有限简单图 \(G,H\) 有相同顶点集，边集不交，且各自最大度至多 \(\Delta\)。各点以概率 \(p\) 独立抽入 \(S\)，从 \(S\) 中去掉所有在 \(G[S]\) 中有邻点的点，得 \(F\)。有绝对常数 \(c_0,c,C>0\)，使对每个正整数 \(k\)，若
\[
                    p\Delta\le c_0,\qquad \mu=p^2|E(H)|\ge Ck^3,
\]
则除去概率至多 \(e^{-c\mu}+4^{-k}\) 的情形，\(H[F]\) 中有至少 \(\mu/4\) 条两两不交的边。对一族 \(H\) 用并集界，同一个 \(F\) 可供全族使用。

事实上，记 \(Z=|E(H[S])|\)。共享端点的不同 \(H\) 边对对 Janson 交叠量的贡献为 \(O(p\Delta\mu)\)，故 \(\Pr(Z<\mu/2)\le e^{-c\mu}\)。令 \(W\) 计有序相交边对，第一条属 \(H\)，第二条为另一条 \(H\) 边或 \(G\) 边，三端点均抽中。则 \(\mathbb EW\ll p\Delta\mu\)。指定一个、两个或三个端点，所含三元组数分别为 \(O(\Delta^2),O(\Delta),O(1)\)，重数也计在内。展开 \(W^k\)，条件于先前三元组的所有顶点已经抽中，它们至多有 \(3k\) 个。按下一个三元组同这些顶点的交集大小分组，条件期望之和至多
\[
 C_1p\Delta\mu+C_2\{k(p\Delta)^2+k^2p\Delta+k^3\}\le\mu/16.
\]
后一步先缩小 \(c_0\) 再放大 \(C\)。逐次求和给 \(\mathbb E W^k\le(\mu/16)^k\)，因而 \(\Pr(W>\mu/4)\le4^{-k}\)。每条抽中而有干扰的 \(H\) 边都计入 \(W\)，其余边互不相交且两端均在 \(F\)。[Janson，Poisson approximation for large deviations](https://doi.org/10.1002/rsa.3240010209)

## 为所有非零模周期选取余类对

取大整数 \(n\)，在 \([n(\log n)^2,2n(\log n)^2]\) 中选 \(n\) 个互不相同的 \(1\bmod4\) 素数，记乘积为 \(J\)，置 \(\rho=2^{-n}\)。固定模四的素数定理保证候选数 \(\gg n\log n\)。设 \(Q\) 为模 \(J\) 的平方余类集，含零，\(Q^\times\) 为其单位部分。中国剩余定理和 \(\sum_{p\mid J}1/p\le1/(\log n)^2\) 给出
\[
 Q=-Q,\qquad |Q|=J\rho\prod_{p\mid J}(1+1/p)\asymp J\rho,\qquad
 |Q^\times|=J\rho\prod_{p\mid J}(1-1/p)\asymp J\rho.
\]
[固定模数的算术级数素数定理](https://kskedlaya.org/ant/chapter-5.html)

固定 \(s\ne0\bmod J\)。至少有 \(cJ\rho\) 个不同的 \(d=s-r_0^2\bmod J\) 满足 \(r_0\) 是单位且 \(d\notin Q\)。确实，取某个 \(p\mid J\) 使 \(s\ne0\bmod p\)。记 \(\chi\) 为模 \(p\) 的二次特征，则 \(\sum_r\chi(s-r^2)=-1\)。这是因为 \(-1\) 是平方，而 \(v^2=r^2-s\) 的解由 \((r-v)(r+v)=s\) 给出，恰有 \(p-1\) 个。因此单位 \(r\) 中至少 \((p-3)/2\) 个使 \(s-r^2\) 为非平方。其余素因子上可任取单位根。各单位平方恰有 \(2^n\) 个单位根，所求的不同 \(d\) 至少占 \(|Q^\times|\) 的一个绝对正比例。

在 \(\mathbb Z/J\mathbb Z\) 上令 \(G\) 连结不同的点中差属于 \(Q\) 的点对，令 \(H_s\) 包含所有 \(\{b,b+d\}\)，其中 \(d\) 遍历刚得到的差。因 \(Q=-Q\)，两图无公共边；自环已由 \(d\notin Q\) 排除。每条无向边至多来自两个有向差。于是
\[
           |E(H_s)|\asymp J^2\rho,\qquad
           \Delta(G),\Delta(H_s)\ll J\rho.
\]
置 \(\delta=1/\log X,\ K=\delta/\rho\)。下文选 \(n\) 使 \(n\asymp\log X/\log\log X\)。以 \(p_1=K/J\) 抽样，并按 \(G\) 删点，其中 \(p_1\Delta\ll\delta\) 且 \(\mu\asymp K^2\rho=\delta^2/\rho\gg(\log J)^3\)。取 \(k=\lceil20\log J\rceil\)，对全部非零 \(s\) 用引理。同一模独立集 \(C\) 在每个 \(H_s\) 内有至少
\[
                          h=\lfloor c_1\delta^2/\rho\rfloor            \tag{2}
\]
条两两不交的边，其中 \(c_1>0\) 足够小。原抽样期望大小为 \(K\)，故可同时要求 \(|C|\le2K\)。一个非零 \(s\) 的匹配还给 \(|C|\ge2h\)。为每个非零 \(s\) 固定任意 \(h\) 条匹配边，并为每条选定方向 \(b,b'\) 及一个根类 \(r_0\)，使 \(s=b'-b+r_0^2\bmod J\)。在 \(s=0\) 时选 \(h\) 个不同余类 \(b\in C\)，分别使用 \((b,b)\) 和根类 \(0\)。这里同一余类稍后将承载两个不同的整数端点。

## 保护原极值集，再实现整数边

将整套余类平移一个 \(t\bmod J\)。删去 \(A\) 中模 \(J\) 落入 \(t+C+Q\) 的原点，记余集为 \(A_*\)。对均匀的 \(t\)，所删点数的期望至多
\[
           D(X)\,|C|\,|Q|/J\ll K\rho\,D(X)=\delta D(X).
\]
固定一个不超过该界的 \(t\)。所有余类 \(t+C\) 中的整数均与 \(A_*\) 不重合，由 \(0\in Q\) 即知；它们和 \(A_*\) 间的两个方向也都没有平方差，因为 \(Q=-Q\)。因此整套余类已经同时得到保护，以下整数抽样可在固定 \(t\) 后进行。

令 \(V=\{x\in I_X:x\bmod J\in t+C\}\)。物理图 \(G_X\) 在 \(V\) 上连结正平方差。不同的受保护余类间没有这类边。同一余类内若两点相差 \(r^2\)，则 \(J\mid r^2\)，由 \(J\) 平方自由有 \(J\mid r\)。故 \(\Delta(G_X)\le2\sqrt X/J\)。

设 \(J\le\sqrt X/\log X\)，\(R_m=X/\sqrt m\)。存在绝对常数 \(C_2\)，对所有整数 \(m\ge X\) 且 \(R_m\ge C_2J\) 作如下构造。取 \(s=m\bmod J\) 及预选的 \(h\) 组余类。对于其中一组 \((b,b',r_0)\)，取全部 \(r\equiv r_0\bmod J\) 使
\[
                 d=m-r^2\in[X/4,X/2],\qquad r>0.
\]
若 \(s=0\)，再按 \(m\bmod8\) 加一个根条件以保证整数 \(d\) 为非平方。若 \(4\mid m\) 取 \(r\equiv1\bmod4\)；若 \(m\equiv1\bmod8\) 取 \(r\equiv2\bmod4\)；若 \(m\equiv5\bmod8\) 或 \(m\equiv2,3\bmod4\) 取 \(r\equiv0\bmod4\)。分别可见 \(d\equiv3\bmod4,\ d\equiv5\bmod8\) 或 \(d\equiv2,3\bmod4\)（其中 \(m\equiv5\bmod8\) 也给 \(d\equiv5\bmod8\)）。\(J\) 为奇数，因此这些条件与 \(J\mid r\) 可由中国剩余定理合并为一个模 \(4J\) 的根类。若 \(s\ne0\)，\(d\bmod J=b'-b\notin Q\) 已足以保证 \(d\) 非平方。

根区间长度为 \((X/4)/(\sqrt{m-X/4}+\sqrt{m-X/2})\asymp R_m\)，所以每组选出 \(\asymp R_m/J\) 个不同的 \(r\)，放大 \(C_2\) 即可一致吸收取整。对每个所得 \(d\)，加入所有 \(x,x+d\in I_X\) 且 \(x\equiv t+b\bmod J\) 的无序边。另一端自动属于 \(t+b'\bmod J\)，每个 \(d\) 有 \(\asymp X/J\) 种起点。端点在不同模对之间完全分离；在同一个余类内的情形，\(d>0\) 保证端点不同。所得图 \(H_m\) 与 \(G_X\) 边集不交，且
\[
              |E(H_m)|\asymp hXR_m/J^2,\qquad
              \Delta(H_m)\ll R_m/J\le \sqrt X/J .
\]
在 \(V\) 中以 \(p_2=c_2J/\sqrt X\) 独立抽点，按 \(G_X\) 删去受干扰的端点，得同一个整数无平方差集 \(F\)。取绝对常数 \(c_2\) 足够小，引理中 \(p_2\Delta\le c_0\) 且 \(\mu\asymp hR_m\gg(\log X)^3\)。令 \(k=\lceil20\log X\rceil\)，对不超过 \(X^2\) 个允许的 \(m\) 用并集界，存在一次抽样使 \(\nu_m(F)\gg hR_m\) 同时成立。置 \(B=A_*\cup F\)。它无平方差且两部分不交，故 \(|F|\le D(X)-|A_*|\)，这一步用到了 \(A\) 的精确极值性。因此 \(|A\triangle B|\le2|A\setminus A_*|\ll\delta D(X)\)。

一个小模数可以直接检验两个分支。取 \(J=5,\ C=\{0,2\}\)。对 \(s=1,2,3,4\)，分别取 \((b,b',r_0)=(0,2,2),(2,0,2),(0,2,1),(2,0,1)\)。对 \(s=0\) 取 \((0,0,0)\) 并加上述模四根条件。取 \(X=10^6\)，对连续的 \(m=X,\ldots,X+1000\) 用整数平方根枚举，每个周期有 8 至 32 个符合条件的根，全部对应非平方 \(d\) 和指定的端点余类。

## 周期范围和增长指数

取 \(n\) 为满足 \((2n(\log n)^2)^n\le\sqrt X/\log X\) 的最大整数 \(n\ge3\)。则 \(n=(1/2+o(1))\log X/\log\log X\)，且按上法构造的 \(J\le\sqrt X/\log X\)。当 \(X\le m\le 2X\) 时有 \(R_m\ge\sqrt{X/2}\ge C_2J\)，由 (2) 及 \(\nu_m(B)\gg hR_m\) 即得 (1)。若更重视周期范围，可另取任意固定 \(0<\lambda<1/2\)，令 \(n=\lfloor\lambda\log X/\log\log X\rfloor\)。这给出另一个 \(B\)，在 \(X\le m\le X^2/(C_2J)^2\) 上同时满足
\[
   J=X^{\lambda+o(1)},\qquad
   \nu_m(B)\ge\frac X{\sqrt m}
        \exp\!\left[(\lambda\log2+o(1))
                  \frac{\log X}{\log\log X}\right].                   \tag{3}
\]
在更远的周期，根区间可能短于 \(4J\)，指定余类中出现所需根的保证到此为止。

这个增益来自较大的受保护植入集。任意 \(F\subseteq I_X\) 若只有 \(O(\theta\sqrt X)\) 个点，则在 \(M\le m\le2M\)、\(M\ge X\) 上总有某个 \(m\) 满足 \(\nu_m(F)\ll\theta^2 X/\sqrt M\)。每对点在该周期区间中至多对应 \(O(\sqrt M)\) 个根，求和再除以周期数即得。这说明只数同一小植入集的内部边已有不可突破的平均值界。式 (1) 仍为 \(X^{1/2+o(1)}\) 的删除数，低于已知的 \(D(X)\gg X^\gamma\)（\(\gamma>1/2\)）。它尚不能迫使两份模板损失固定点数比例，也未给出 \(\log D(X)/\log X\) 收敛所需的跨尺度上界。[全尺度下界](square-difference-exponent.md) · [周期复制需要的保留率](periods-at-a-downcrossing.md)
