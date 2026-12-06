# 预先指定的平方进位因子与小素数幂的必要占比

在模 \(m\) 上，令 \(S(m)\) 为最大安全表的大小。表中不同两点的差在两个方向上都不能是模平方，非单位平方也计入，\(S(1)=1\)。定义平方模数的归一化容量
\[
 F(q)=S(q^2)/q^{3/2}.
\]
本稿讨论两种选择。第一种先任意固定根的一部分 \(g\)，再枚举余因子。第二种容许所有素因子和深度均经挑选，只研究单个根必须具有什么算术结构。

### 固定任意奇因子以后的均值

称模四余三的素数为方向素数。对奇数 \(g\) 写
\[
 E(g)=\min_{\substack{0\le\phi_p\le\pi/4\\\sum\phi_p\le\pi/2}}
      \sum_{\substack{p\mid g\\p\equiv3\ (4)}}v_p(g)
                  \log\frac{\sqrt p}{R_p(\phi_p)},\qquad
 R_p(\phi)=\frac{1+\sqrt p\tan\phi}{1+\tan\phi/\sqrt p}.
\]
极小值存在，且 \(E(g)\ge0\)。若 \(g\) 至多含两个方向素数，给它们各分配 \(\pi/4\) 即有 \(E(g)=0\)，两个素数的大小及幂次不限。其余模四余一的素因子对 \(E(g)\) 均无贡献。

**定理 1.** 设 \(g,Y\) 为正整数，\(g\) 为奇数，\(X=gY\to\infty\)。一致地有
\[
 \frac1Y\sum_{Y\le v<2Y}F(gv)
 \le \exp(E(g))\exp\!\left(O\!\left(
      \frac{\log(2X)\log\log\log(16X)}{\log\log(16X)}\right)\right).
 \tag{1}
\]
允许 \((g,v)>1\)。特别地，在 \(E(g)=o(\log X)\) 的任何预定因子上，满足 \(S((gv)^2)\ge(gv)^{3/2+2\delta}\) 的余因子比例至多为 \(X^{-2\delta+o(1)}\)，其中 \(\delta>0\) 固定。

**证明。** 对奇根 \(j\)，已有的扇形定理给出
\[
 F(j)\le\prod_{p\mid j,\ p\equiv3\ (4)}
       \left(\sqrt p/R_p(\phi_p)\right)^{v_p(j)}
 \quad \text{若 } \sum\phi_p\le\pi/2 .
 \tag{2}
\]
它使用模平方图的正半定核，包含全部非单位平方。[扇形定理及证明](sector-bounds-for-mixed-square-difference-moduli.md)

对充分大的 \(X\) 取 \(\tau=1/\log\log(16X)\)，将 \(E(g)\) 的最优角乘 \(1-\tau\)。当 \(t=\tan\phi>0\) 时，
\[
 0\le \frac{d\log R_p}{d\log t}
   =\frac{\sqrt p\,t}{1+\sqrt p\,t}
       -\frac{t/\sqrt p}{1+t/\sqrt p}\le1,\qquad
 \frac{d\log\tan\phi}{d\log\phi}=\frac{2\phi}{\sin(2\phi)}\le\pi/2
\]
对 \(0<\phi\le\pi/4\) 成立。每层旧角至多引入 \(O(\tau)\) 的对数损失，零角无需变化。所有旧方向幂次之和至多为 \(\log g/\log 3\)，故旧层总损失为 \(O(\tau\log(2X))\)。

令 \(s\) 为奇平方自由数，\(r\) 为其方向素数个数。在每个这样的素数上把角再增加 \(\tau/r\)，超过 \(\pi/4\) 时截到 \(\pi/4\)，\(r=0\) 时跳过。收缩后可用角至少为 \(\pi\tau/2\)，所以合法，即使新增的素数已经整除 \(g\)。递增性保证这些旧层依然满足刚才的估计。每个新层的最终角至少为 \(\tau/r\)，且 \(R_p(\tau/r)\ge\sqrt p\tan(\tau/r)\)，故其归一化损失至多 \(r/\tau\)。因而
\[
 F(gs)\le \exp(E(g)+O(\tau\log(2X))) (e/\tau)^r r!.
 \tag{3}
\]
这里用了 \(r!\ge(r/e)^r\)，空积取一。

对 \(1\le T\le 2Y\)，至多 \(T(\sum_{p\le2X}p^{-1})^r/r!\) 个 \(s\le T\) 可含 \(r\) 个不同方向素数。这由对所有递增素数列求倍数个数得到。又 \(\sum_{p\le2X}p^{-1}\ll\log\log(16X)\)，例如取 \(\sigma=1+1/\log(2X)\)，使用 \(\sum_{p\le2X}p^{-1}\le e\log\zeta(\sigma)\) 及积分比较。由 \(r!\le2X\) 得 \(r\ll\log(2X)/\log\log(16X)\)。乘上 (3)，阶乘抵消，再对 \(r\) 求和，得到
\[
 \sum_{\substack{s\le T\\s\ {\rm odd,\ squarefree}}}F(gs)
 \le T\exp(E(g))\exp\!\left(O\!\left(
 \frac{\log(2X)\log\log\log(16X)}{\log\log(16X)}\right)\right).
 \tag{4}
\]

剩余余因子由下列对任意正整数 \(b,j\) 的切片处理：
\[
 S((bj)^2)\le b^2 S(j^2),\qquad F(bj)\le\sqrt b F(j).
 \tag{5}
\]
固定模 \(b^2\) 的一个余类，把其中的差写为 \(b^2d\)。该数为模 \((bj)^2\) 平方当且仅当 \(d\) 是模 \(j^2\) 平方，因为 \(b^2\mid x^2\) 蕴含 \(b\mid x\)，可以消去 \(b^2\)。每个切片内的商点是模 \(j^2\) 安全表。这也解释了 (5) 何以允许共享素因子。

唯一写 \(v=bs\)，令 \(b\) 收下 \(v\) 的全部二进部分和全部重次奇素数幂。这样的 \(b\) 或为强数或为两倍强数，且强数可写成 \(a^2c^3\)，故 \(b\le T\) 的可能值至多 \(O(\sqrt T)\) 个。于是 \(\sum_{b\le2Y}b^{-1/2}\ll\log(2Y)\)，只在这些 \(b\) 上求和。在 (5) 令 \(j=gs\)，再对 \(T=2Y/b\) 用 (4) 即得 (1)。比例断言由 \(gv\ge X\) 得到。

还有一个逐项结论。若某个余因子已经达到上述容量，则由 (5)
\[
 v\ge (gv)^{4\delta}/F(g)^2 \ge (gv)^{4\delta}\exp(-2E(g)).
 \tag{6}
\]
例如在至多两个方向素数的奇根上，即使容许精心挑选余因子，它也必须至少为最后根的 \(4\delta\) 次幂。

**一根深奇素数幂可超过基准。** 设 \(g=p^e h\)，\(p\equiv3\bmod4\)，\(e\ge1\)，\(h\) 的素因子均模四余一。记 \(R_Y=\max_{j\le2Y}\omega_3(j)\)。则均匀地有
\[
 \frac1Y\sum_{Y\le v<2Y}F(gv)
 \le X^{o(1)}\min\{1,\ p^{-(e-R_Y)/2}\}.                 \tag{7a}
\]
特别是 \(R_Y\log p=o(\log X)\) 时保留了整份 \(p^{-e/2}\) 节省直到亚幂误差。这个条件包括 \(p=(\log X)^{o(1)}\)，也包括某些随 \(X\) 增大的大素数与较短余因子窗口。

定理 1 已给出 (7a) 中的一。另令 \(\xi=\tau/\sqrt p\)，给 \(p\) 留角 \(\pi/2-\xi\)，\(s\) 的各方向各加 \(\xi/r\)，包括重叠的 \(p\)，这里不截角。旧层的归一化因子满足
\[
 \frac{\sqrt p}{R_p(\pi/2-\xi)}
  =\frac{\tan\xi+1/\sqrt p}{1+\tan\xi/\sqrt p}
  \le p^{-1/2}(1+O(\tau)).
\]
新层各损至多 \(r/\xi\)。重做 (3)–(4) 的计数，多出的因子 \(p^{r/2}\le p^{R_Y/2}\) 一致提出。全部旧层引入的 \(\exp(O(e\tau))\) 仍为 \(X^{o(1)}\)。(5) 处理所有次数及二进部分，包括 \(p\mid v\)。由不同素数个数的阶乘界，\(R_Y\ll\log(2Y)/\log\log(16Y)\)。

**二进变体。** 设 \(g=2^e h\)，其中 \(h\) 的所有素因子都模四余一。令 \(r_*\) 为 \(r^2+(\sqrt2-1)r-2\sqrt2=0\) 的正根，\(c_2=\log_2(r_*/\sqrt2)=0.07278326\ldots\)。则
\[
 \frac1Y\sum_{Y\le v<2Y} F(gv)
      \le (2^e)^{-c_2}X^{o(1)}.                         \tag{7}
\]
给二进分量 \(\phi_2=\pi/2-\tau\)，再将余角分给 \(s\) 的方向素数。具体取 \(u>0\) 使 \(u+(1+\cot\phi_2)u(1+u)/\sqrt2=1\)。充分大的 \(X\) 下 \(u\le\tan\phi_2\)，由二进扇形定理，每层所得行和 \(1+u=r_*+O(\tau)\)。与基准 \(\sqrt2\) 比较，总因子为 \((2^e)^{-c_2}\exp(O(\tau\log(2X)))\)。奇层计数与 (4)–(5) 相同。[二进有向核](sector-bounds-for-mixed-square-difference-moduli.md)

### 任意选择全部因子时的逐点限制

**定理 2.** 设 \(0<\delta<1/4,\ A>1/(2\delta)\) 固定。令 \(q\) 经过任意正整数序列，\(r=\omega_3(q)\to\infty\)，并假设 \(F(q)\ge q^{2\delta}\)。对任意至多两个指定方向素数的集合 \(\Pi\)，记
\[
 B_\Pi=\prod_{\substack{p\mid q,\ p\equiv3\ (4)\\p\le r^A,\ p\notin\Pi}} p^{v_p(q)},
 \quad L=\log q,\quad b=\log(2^{v_2(q)})/L,\quad
 a_\Pi=\log B_\Pi/L .
\]
则一致地有
\[
 b+a_\Pi\ge \frac{2\delta-1/A}{1/2-1/A}-o(1),\qquad
 a_\varnothing\ge
 \frac{2\delta-1/A+(c_2+1/A)b}{1/2-1/A}-o(1).
 \tag{8}
\]
特别在奇根上，即使先拿掉任意两个方向素数，剩下的小方向素数幂仍要承担正比例的总对数尺度。取 \(\delta=0.758076425-3/4\)，在任意固定 \(\varepsilon>0\) 下可取足够大的固定 \(A\)，使这个比例至少为 \(0.0323057-\varepsilon\)，对充分大的 \(r\) 成立。

**证明。** 令 \(\eta=1/\log(2+r)\)。在第一个估计中，切去整个二进分量及 \(B_\Pi\)，按 (5) 的归一化成本为 \((b+a_\Pi)L/2\)。给至多两个指定方向各取角 \(\pi/4-\eta/2\)，对数成本共 \(O(\eta L)\)。其余仍在的方向素数 \(p>r^A\) 各取 \(\eta/r\)，总角至多 \(\pi/2\)。每一层的对数成本不超过 \(\log(r/\eta)\)。因为 \(\log p>A\log r\)，这些层的总成本至多
\[
 (1/A+o(1))(1-b-a_\Pi)L .
\]
模四余一各方向没有影响。将前述成本相加，用 \(\log F(q)\ge 2\delta L\) 得第一式。对于第二式，切去 \(B_\varnothing\)，给二进分量 \(\pi/2-\eta\)，剩余大方向各取 \(\eta/r\)。由 (7) 证明中的逐层行和，二进成本为 \((-c_2+o(1))bL\)，所以
\[
 2\delta\le a_\varnothing/2-c_2 b+
                  (1/A+o(1))(1-a_\varnothing-b)+o(1).
\]
整理即得 (8)。

若 \(q\) 为奇数且 \(r=(\log q)^{o(1)}\to\infty\)，则至少三个不同的 \(p\le r^A\) 满足 \(v_p(q)\ge(\log q)^{1-o(1)}\)。在小方向中去掉对数权重最大的两个，剩余总和仍 \(\gg_{\delta,A}\log q\)，最大剩余权重至少是其 \(1/r\)，每个 \(\log p\le A\log r\)。故第三大以及前两大权重所对应的幂次均有上述下界。方向素数个数有界时，已有的逐点结论给出三个有界素数的深幂要求。[有界方向数的定理](sector-bounds-for-mixed-square-difference-moduli.md)

### 对真实区间极值集的含义

记 \(D(N)\) 为 \([0,N)\) 中无正平方差集的最大点数。设 \(E(g)=o(\log X)\)。对每个 \(v\in[Y,2Y)\) 任取 \(N_v\ge(gv)^2\)、一份真实最大集 \(A_v\)、模 \((gv)^2\) 的一个单位。考虑物理距离大于 \(H\) 且单位缩放后某一方向成非零模平方的点对，任取极大匹配，记未配点为 \(U_v\)。则已有的位置着色和所有尺度放大与 (1) 给出
\[
 \frac1Y\sum_{Y\le v<2Y}\frac{|U_v|}{D(N_v)}
     \ll D(H+1)X^{3/2-2\gamma+o(1)},\qquad\gamma=0.758076425 .
\]
逐项估计是 \(|U_v|\le D(H+1)D(\lceil N_v/(gv)^2\rceil)S((gv)^2)\) 与 \(D(\lceil N_v/(gv)^2\rceil)\ll D(N_v)(gv)^{-2\gamma}\)。这将原来要求完整根区间的匹配结论推广到可以事先固定深幂因子的等差子序列。可用的匹配仍只反映模平方障碍。全由少数深方向幂刻意构成的例外平方根，其容量与真实区间增长指数的关系仍待解决。[匹配证明](mean-modular-capacity-and-multiscale-radix-histories.md) · [所有尺度放大](nested-interval-amplification.md) · [有限核验](../../work/check_pinned_square_radices.py)
