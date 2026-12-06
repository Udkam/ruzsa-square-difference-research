# 截断平方差密度与周期长度

对整数 \(H\ge1\)，记 \(\delta_H\) 为 \(\mathbb Z\) 中避开距离 \(1^2,\ldots,H^2\) 的集合所能达到的最大上密度。记 \(r(t)\) 为 \(\mathbb Z/t\mathbb Z\) 上避开所有非零有向平方差的最大基数。对有限禁距，Carraher、Galvin、Hartke、Radcliffe 与 Stolee 的定理 2 保证最大密度由周期集达到。以下考察周期长度对把截断解提升为全尺度构造的影响。[期刊原文](https://doi.org/10.1016/j.disc.2016.05.018)

## 截断密度与一个有限尺度只差常数因子

任何长 \(H^2\) 的整数区间内，一个截断合法集至多有 \(D(H^2)\) 个点。反过来，取 \([0,H^2)\) 的一个极值集，将其以周期 \(2H^2\) 重复，相邻两份间的正差至少 \(H^2+1\)。故
\[
    \frac{D(H^2)}{2H^2}\le\delta_H\le\frac{D(H^2)}{H^2}. \tag{1}
\]
若 \(\beta_H(t)\) 为所有 \(t\) 周期合法集的最大密度，始终可取空集。于是 \(\delta_H=\max_{t\ge1}\beta_H(t)\)，单取 \(t=2H^2\) 便能达到 \(\delta_H/2\)。这控制了相对密度，但把该解用于全平方差问题时还须处理根 \(r>H\)。

## 最短根与完整平方模数

定义
\[
   \kappa(t)=\prod_{p^e\parallel t}p^{\lceil e/2\rceil},\qquad Q(t)=\kappa(t)^2 .
\]
整数 \(r\) 满足 \(t\mid r^2\) 当且仅当 \(\kappa(t)\mid r\)。若 \(B+t\mathbb Z\) 为非空截断合法集，则 \(\kappa(t)>H\)，否则同一余类中有两点相距 \(\kappa(t)^2\)。

先假设 \(B\subset\mathbb Z/t\mathbb Z\) 的不同元素间已经没有任何模平方差。把 \(B\) 的全部提升放入 \(\mathbb Z/Q(t)\mathbb Z\)，得到 \(C\)，其密度仍为 \(|B|/t\)。若 \(c-c'\equiv r^2\pmod{Q(t)}\)，模 \(t\) 独立性迫使 \(c\equiv c'\pmod t\)，于是 \(t\mid r^2\)、\(\kappa(t)\mid r\)，进而 \(c=c'\pmod{Q(t)}\)。所以 \(C\) 在平方进位 \(Q(t)\) 上可以无限重复。具体地，两个不同的数位词在最低不同位的差模 \(Q(t)\) 非平方，而较低的公共位给出的整除因子本身是平方。由此当 \(t>1\)、\(B\) 非空时有
\[
    \liminf_{N\to\infty}\frac{\log D(N)}{\log N}
       \ \ge\ 1+\frac{\log(|B|/t)}{2\log\kappa(t)}. \tag{2}
\]
同一构造给出真正的跨截断尺度不等式。约定 \(\delta_0=1\)。在每组 \(Q(t)\) 进位的低位采用 \(C\)，高位采用一个避开前 \(\lfloor K/\kappa(t)\rfloor\) 个平方的周期最优集。若输出有根不超过 \(K\) 的平方差，低位必相同，根除以 \(\kappa(t)\) 后便在高位产生一个被禁止的差。因此对每个 \(K\ge1\) 都有
\[
     \delta_K\ \ge\ \frac{r(t)}{t}\,\delta_{\lfloor K/\kappa(t)\rfloor}. \tag{3}
\]
这里使用一个完全模独立的字母表，以便同时覆盖所有高位输入。

## 所有短周期的最优密度可精确刻画

设 \(t\le2H+1\) 且截断合法集非空。由 \(t/\kappa(t)\in\mathbb N\) 及 \(t<2\kappa(t)\)，得到 \(t=\kappa(t)\)，故 \(t\) 平方自由且 \(H<t\)。每个非零模平方都能取根 \(1\le r\le\lfloor t/2\rfloor\le H\)，因为一个根与其负数的平方相同。如果不同的占据余类相距 \(r^2\bmod t\)，周期性允许选出距离恰为 \(r^2\) 的整数代表，产生矛盾。反过来，平方自由且 \(H<t\) 时，模 \(t\) 的独立集周期重复便是截断合法集。因此
\[
     b_H:=\max_{1\le t\le2H+1}\beta_H(t)
       =\max_{\substack{H<t\le2H+1\\t\ {\rm squarefree}}}\frac{r(t)}{t}. \tag{4}
\]

这个周期阈值会损失真实的有限尺度密度。例如 \(H=5\) 时右端只有 \(t=6,7,10,11\)。模 \(7\) 与模 \(11\) 的任意非零差都有一个方向是平方，模 \(6\) 的同一结论可直接枚举。模 \(10\) 投影到模 \(5\) 保持全部有向平方关系，因为模 \(2\) 的两个元素都是平方；而模 \(5\) 的图是五边形。故四个模数的 \(r(t)\) 分别为 \(1,1,2,1\)，有 \(b_5=1/5\)。截断问题的真实最优值为 \(\delta_5=5/17\)，最小最优周期恰为 \(17\)，附后的有限验证给出证明。

令 \(\alpha^+\)、\(\alpha^-\) 分别为 \(\log D(N)/\log N\) 的上、下极限。相邻平方数的对数比趋于一，故取 \(N=H^2\) 仍给出同一对极限。式 (4) 还给出
\[
 \limsup_{H\to\infty}\left(1+\frac{\log b_H}{2\log H}\right)
  =\frac12+\frac12\limsup_{\substack{t\to\infty\\t\ {\rm squarefree}}}
    \frac{\log r(t)}{\log t}\ \le\ \alpha^- . \tag{5}
\]
因为同一窗口内 \(\log t=\log H+O(1)\)，且每个平方自由 \(t\) 出现在 \(H=t-1\) 的窗口内，等式的两向都成立。最后的不等式用 (2)。由 (1)、(5)，倘若沿一列实现 \(\alpha^+\) 的 \(H\)，有 \(b_H\ge\delta_H H^{-o(1)}\)，则 \(\alpha^-=\alpha^+\)。

这个交换条件已有数论代价。取 Naslund 的全尺度整数下界 \(\alpha_0=0.7580758318008816\)。仅在任意无穷多个 \(H\) 上做到 \(b_H\ge\delta_H H^{-o(1)}\)，就要求无穷多个平方自由 \(t\) 满足 \(r(t)\ge t^{2\alpha_0-1-o(1)}=t^{0.5161516636\ldots-o(1)}\)。这与平方自由模数上预期的 \(r(t)\le t^{1/2+o(1)}\) 不相容；该预期尚未证明。因而一般周期最优解的存在本身不足以推出交换条件。[Naslund 定理 1.1 与第 1.1 节对模数猜想的讨论](https://hexagonmath.org/pdf/2610.00151v1#page=2)

还可排除若干具体短周期。把平方自由 \(t\) 的奇部记为 \(u=u_+u_-\)，两部分分别收集 \(1,3\bmod4\) 的素因子。令 \(p_*\) 为 \(u_-\) 最大素因子，当 \(u_-=1\) 时取 \(p_*=1\)。有 \(r(t)=r(u)\)，因为偶模数的模 \(2\) 分量无法排除任何方向的平方。固定除 \(p_*\) 之外的 \(3\bmod4\) 分量后，投影到 \(1\bmod4\) 分量为单射。在这些分量上，Paley 图的半正定核张量界给出切片大小至多 \(\sqrt{u_+}\)。于是
\[
   \frac{r(t)}t\le t^{-1/2}\frac{\sqrt{u_-}}{p_*}.
\]
若 \(u_-\le p_*^2\)，特别是 \(u\) 至多有两个 \(3\bmod4\) 素因子，则 \(\beta_H(t)\le H^{-1/2}\)，而由 (1) 有 \(\delta_H\gg H^{2\alpha_0-2}\)。此类短周期的密度相对最优密度至多为 \(O(H^{-0.0161516636\ldots})\)。一般地，要达到 \(\delta_H H^{-o(1)}\)，必须有 \(u_-/p_*^2\ge H^{4\alpha_0-3-o(1)}\)。上述切片时，\(p_*\) 分量任意非零差的两个方向恰有一个为平方，而 \(u_+\) 分量的平方条件对方向对称。[切片论证与半正定核](typical-square-radices.md)

## 素数周期复制的删点下界

设 \(p\) 为奇素数，\(0\le T<p\)。记 \(C(p,T)\) 为 \(\mathbb F_p\) 上避开有向差 \(r^2\bmod p\)（\(1\le r\le T\)）的最大基数。两个端点可以交换，故两个方向都受限制。则
\[
 C(p,T)\le \frac{p(1+\sqrt p)}{T+1+\sqrt p}.                              \tag{6}
\]
令 \(I=\{0,\ldots,T\}\subseteq\mathbb F_p\)，\(w(r)=|I\cap(I+r)|/(T+1)\)。它是三角权在圆上的周期化，\(w(0)=1,\ \sum_r w(r)=T+1\)。写 \(e_p(z)=\exp(2\pi iz/p)\) 及 \(w(r)=\sum_j c_j e_p(jr)\)，其中 \(c_j=|\sum_{u\in I}e_p(ju)|^2/[p(T+1)]\ge0\)、\(\sum_j c_j=1\)。故对 \(a\ne0\)，
\[
 \left|\sum_r w(r)e_p(ar^2)\right|
 \le \sum_j c_j\left|\sum_r e_p(ar^2+jr)\right|=\sqrt p .
\]
最后的 Gauss 和等式可将模平方展开，按两变量之差 \(v\) 分组，内层线性和仅在 \(2av=0\) 时存活。若 \(S\) 合法且 \(m=|S|>0\)，则 \(\sum_r w(r)|S\cap(S+r^2)|=m\)，因为每个带非零权的 \(r\ne0\) 都有代表 \(\pm j,\ 1\le j\le T\)。对交数作 Fourier 展开并取实部，零频贡献为 \((T+1)m^2/p\)，其他频率的总贡献由 Parseval 下界为 \(-\sqrt p(m-m^2/p)\)。移项即得 (6)。

现在将底点集 \(S\) 完整重复 \(L\) 次，得到其在圆 \(\mathbb Z/(Lp)\) 上的原像。圆上只禁 \(1\le r^2<Lp\)，令 \(T=\lfloor\sqrt{Lp-1}\rfloor\)。当 \(1\le L\le p\) 时，\(T<p\)，完整原像合法当且仅当 \(S\) 对 \(C(p,T)\) 合法，故至多可选 \(O(p/\sqrt L)\) 个底点。当 \(L>p\) 时，\(p^2<Lp\)，每个非空完整纤维内部都已出现非零平方差。

也可在每个纤维中任意删点。令 \(E\) 为原像的任一圆上合法子集，\(F_x\) 为其在 \(x\bmod p\) 的纤维点数。若 \(x-y=r^2\bmod p,\ x\ne y,\ 1\le r\le T\)，加 \(r^2\) 把 \(y\) 纤维双射到 \(x\) 纤维，故 \(F_x+F_y\le L\)。当 \(L\le p\) 时，\(F_x>L/2\) 的底点集因此至多有 \(C(p,T)\) 个点，得到
\[
       |E|\le \tfrac L2\bigl(|S|+C(p,T)\bigr).                              \tag{7}
\]
若 \(L>p\)，直接在每一纤维上加 \(p^2\) 即给出 \(2F_x\le L\)。在圆与普通线段中还都可按层标模 \(p\) 分组。每组内的原位置形如 \(x+pj+p^2u\)，其中 \(u\) 取值于至多 \(\lceil L/p\rceil\) 个连续整数，故 \(F_x\le pD(\lceil L/p\rceil)\)。特别地，若 \(D(v)\ll v^{1-\delta}\)，则 \(L\ge p\) 时任意逐点修复至多保留 \(O((L/p)^{-\delta})\) 比例。整体再作平方倍数伸缩，在周长 \(d^2Lp\) 中只占 \(d^2\) 的倍数时，任一平方差的根须被 \(d\) 整除。除回 \(d^2\) 正好恢复原圆及其截断范围。

普通线段 \([0,Lp)\) 也有带端点误差的版本。任选 \(1\le K<\min(p,L)\)，置 \(T_K=\lfloor\sqrt{Kp}\rfloor\)。取底点代表 \(x,y\in[0,p)\)，若 \(x-y\equiv r^2\bmod p\)、\(1\le r\le T_K\)，则整数 \(k=(r^2-x+y)/p\) 满足 \(0\le k\le K\)。从 \(y\) 的层标加 \(k\) 至多有 \(k\) 个位置超出线段，故任一线段合法子集满足 \(F_x+F_y\le L+K\)。以 \((L+K)/2\) 为门槛得到
\[
     |E|\le \tfrac{L+K}{2}|S|+\tfrac{L-K}{2}C(p,T_K).                       \tag{8}
\]
写 \(m=|S|\)。若 \(m/\sqrt p\to\infty,\ Lm^2/p^2\to\infty\)，可取 \(p^2/m^2=o(K)\) 且 \(K=o(\min(p,L))\)。代入 (6)、(8) 给出 \(|E|\le(1/2+o(1))Lm\)。例如 \(p\equiv\pm2\bmod5\) 时，从区间极值集中取最大的一类模 \(5\) 元素，逆向绕圆的差模 \(5\) 等于非平方 \(p\bmod5\)，故 \(C(p,\lfloor\sqrt{p-1}\rfloor)\ge D(p)/5\)。对这样的圆上极值种子及任一固定 \(\varepsilon>0\)，\(L\ge p^{\,2-2\alpha_0+\varepsilon}\) 已足以触发线段和圆上的一半删点界。要求在圆上完整重复时，可保留的底点数与种子之比至多为 \(p^{-\varepsilon/2+o(1)}\)。这里 \(\alpha_0=0.7580758318008816\)，使用的是 \(D(p)\ge p^{\alpha_0-o(1)}\)。[Naslund，定理 1.1](https://hexagonmath.org/pdf/2610.00151v1#page=2)

## 长周期中尚须修复哪些边

给定任意周期 \(t\) 的非空截断合法集 \(B+t\mathbb Z\)，把余类 \(B\) 作为一个有限无向图的顶点。只在不同顶点 \(x,y\) 的某个有向差等于尚未禁止的非零平方剩余时连边。设该图为 \(\Gamma_H(t,B)\)，边数为 \(e\)。它能通过枚举根 \(H<r\le\lfloor t/2\rfloor\)，将 \(\pm r^2\bmod t\) 去重并去掉零及已禁止剩余，再检查 \(B\) 中的点对而精确构造出来。若有 \(R\) 个剩余的无向差类 \(\{s,-s\}\)，则最大度至多 \(2R\)。保留一个独立子集，便使余类对所有平方都分离；反过来，每个完全分离的子集在该图中必定独立。因此能保留的最大点数恰是 \(\alpha(\Gamma_H(t,B))\)。记
\[
   f=\frac{|B|}{\alpha(\Gamma_H(t,B))}.
\]
随机排序顶点，取早于各自全部邻点的顶点，再用 Cauchy–Schwarz，得到可计算的界
\[
  f\le 1+\frac{2e}{|B|}\le 1+2R
   \le 1+2\max(0,\lfloor t/2\rfloor-H).
\]
由 (2) 的完全提升，设 \(\eta=|B|/t\)，就有 \(\alpha^-\ge 1+\log(\eta/f)/(2\log\kappa(t))\)。

特别地，考虑一列 \(H\to\infty\)，使 \(\log D(H^2)/(2\log H)\to\alpha^+\)，且有 \(\eta\ge\delta_H H^{-o(1)}\)。若 \(t\le H^{O(1)}\) 并满足
\[
   \log f\ \le\ 2(1-\alpha^+)\log(\kappa(t)/H)+o(\log H),
\]
则上面的提升给出 \(\alpha^-=\alpha^+\)。这是对实际剩余差图的充分判据；用 \(1+2e/|B|\) 替换 \(f\) 仍然充分。其中特例 \(t\le 2H+H^{o(1)}\) 有 \(f\le H^{o(1)}\)，而 \(H<\kappa(t)\le t\)。长达 \(2H^2\) 的周期虽由 (1) 自动达到常数比例密度，但尚未证明其剩余差图能满足这一修复界。

## 有限验证：\(\delta_5=5/17\)

模 \(17\) 中取 \(B=\{0,2,5,7,12\}\)。其非零有向差与 \(\{\pm1,\pm4,\pm8\}\) 不交，而后者已包含 \(1,4,9,16,25\bmod17\) 及其负数，故周期集密度 \(5/17\) 可以达到。其差集含 \(2=6^2\bmod17\)，说明继续放宽根上限会破坏这组占据余类。

为核验上界，以最后 25 位的合法二进字为状态 \(s\)，最低位表示最新位置。令 \(V_n(s)\) 为从任意合法初态出发，添加 \(n\) 位后以 \(s\) 结束时，新增的 1 的最大数目。初值 \(V_0\equiv0\)，转移权为新增的位。以下纯整数计算验证全部 \(10\,894\) 个状态都满足 \(V_{138}(s)=V_{104}(s)+10\)。递推对同时加常数保持不变，故这一恒等式向后每一步都成立；每追加 34 位，最大权重恰增长 10。任意截断合法集的指示序列都是一条合法路径，上密度至多 \(10/34\)。上下界相合，而既约分母 \(17\) 必须整除任何最优周期。这项有限验证已用正向和逆向递推独立运行，以下给出逆向版本，尚未用 Lean 形式化。

~~~python
width = 25
forbidden = sum(1 << (r*r - 1) for r in range(1, 6))
states = {0}
for _ in range(width):
    states = {2*s+b for s in states for b in (0, 1)
              if b == 0 or (s & forbidden) == 0}
assert len(states) == 10894
value = dict.fromkeys(states, 0)
for n in range(1, 139):
    following = {}
    for s in states:
        bit = s & 1
        candidates = (s // 2, s // 2 + (1 << (width-1)))
        following[s] = bit + max(value[p] for p in candidates
                                 if p in states and (bit == 0 or (p & forbidden) == 0))
    value = following
    if n == 104:
        base = value.copy()
assert all(value[s] == base[s] + 10 for s in states)
~~~

还有一个不需程序的对照。距离 \(1,4\) 在任意五点连续区间内给出五边形，故 \(\delta_2\le2/5\)。模 \(5\) 的 \(\{0,2\}\) 可一直规避前四个平方，所以 \(\delta_2=\delta_3=\delta_4=2/5\)。由此 \(\delta_{2\cdot2}>\delta_2^2\)，给出了朴素次乘不等式的反例。
