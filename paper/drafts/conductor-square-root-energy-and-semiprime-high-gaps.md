# 真实高间距上的平方根能量与两素数间距植入

记 $I_N=[0,N)\cap\mathbb Z$，$D(N)$ 为其真无平方差容量。对一个低位集 $A\subset I_N$，令 $S=|A|$，$T_m(A)=\#\{(a,a')\in A^2:m\mid a'-a\}$，并令
\[
 R_A(h)=\sum_{a,a'\in A}\#\{r\bmod h:r^2\equiv a'-a\pmod h\}.
\]
这个和在真实仿射布局 $A+mB$ 中给出对斜率 $N\le m\le16N$ 求和的平方边数。旧下界要求高间距的绝大部分由互异的 $1\bmod4$ 素因子承担。下面直接估计来自实际间距的平方根和，允许它的两个素因子都属于 $3\bmod4$。[仿射布局的真实整数计数](averaged-affine-square-edges-from-real-gaps.md)

## 按既约分母分解

写 $h=uv$，其中 $(u,v)=1$、$v$ 为奇平方自由数。令 $\mathcal C(v)$ 为 $v$ 的大于一的因子中，$3\bmod4$ 素因子个数为偶数的那些。定义
\[
 E_{u,A}(q)=\sum_{c\bmod u}\sum_{\substack{t\bmod q\\(t,q)=1}}
    \left|\sum_{a\in A,\ a\equiv c\pmod u}e^{2\pi i t a/q}\right|^2.
\]
则对每个实际 $h$ 有
\[
 R_A(h)\ \ge\ T_u(A)-\sum_{q\in\mathcal C(v)}\frac{E_{u,A}(q)}{\sqrt q}
 \ \ge\ T_u(A)-\sum_{q\in\mathcal C(v)}\sqrt q\,T_{uq}(A).             \tag{1}
\]

确实，对 $u\mid a'-a$ 的点对，模 $u$ 可以选择零根，故模 $v$ 的每个根都能提升成模 $h$ 的不同根。保留这些点对，将模 $v$ 的平方根计数函数和它的反射取平均。均值是 1。对一个既约分母为 $q\mid v$ 的非零频率，中国剩余定理把归一化傅里叶系数写成各素数上的归一化 Gauss 和。每个 $p\mid q$ 的因子的绝对值为 $p^{-1/2}$，在 $1\bmod4$ 时为实数，在 $3\bmod4$ 时为纯虚数。取实部后，奇数个虚因子的项消失，其余系数至少为 $-q^{-1/2}$。逐个模 $u$ 余类作 Fourier 展开得到第一个不等式。第二个不等式把既约频率扩至模 $q$ 的全部频率，用正交性得 $E_{u,A}(q)\le q T_{uq}(A)$。

例如若 $h=p_1p_2$，两素数不同且都为 $3\bmod4$，只有 $q=h$ 需要支付，因而
\[
                 R_A(h)\ge S^2-\sqrt h\,T_h(A).                  \tag{2}
\]
当 $h\asymp N$，同一模 $h$ 类在 $I_N$ 中只含 $O(1)$ 个坐标。故对任意 $S\gg N^\gamma$、$\gamma>1/2$ 的低位集，一致有 $R_A(h)\ge(1-o(1))S^2$。这一步只使用两素数方向和真实宽度，低位集无需有模均匀性。

更一般地，设 $A$ 合法且 $S\ge D(N)/L$，取已知一致放大指数 $\gamma>3/4$，置 $\sigma=2\gamma-1$、$\delta=\sigma-1/2>0$。对 $1\le m\le\sqrt N$，每个模 $m$ 类拆为 $m$ 个模 $m^2$ 类，故 $T_m(A)\ll S mD(\lceil N/m^2\rceil)\ll SD(N)m^{-\sigma}$。对 $\sqrt N<m<N$，用 $O(N/m)$ 个坐标的上界和 $D(N)\gg N^\gamma$ 得同一个估计。由 $T_u(A)\ge S^2/u$，(1) 只需检验
\[
       L u^{1-\sigma}\sum_{q\in\mathcal C(v)}q^{-\delta}
\]
小于一个充分小的正常数，即保证 $R_A(h)\ge S^2/(2u)$。例如把各素数的 $p^{-\delta}$ 分别按两种方向求成 $W_1,W_3$，分母和至多 $e^{W_1+W_3}(W_1+W_3^2/2)$。第一项计及至少一个 $1\bmod4$ 素因子的分母，第二项覆盖其余至少含两个 $3\bmod4$ 素因子的分母。小分母的真实能量 $E_{u,A}(q)$ 也可直接使用，无需逐项支付全模占位。

## 在任意给定真旧极值附近得到两素数间距

对任意固定 $\varepsilon>0$，每个充分大的 $N$ 和任意给定 $I_N$ 精确极值 $B_0$，存在真实合法 $B\subset I_N$，满足
\[
 |B\triangle B_0|=o(D(N)),\qquad
 \#\{(b,b')\in B^2:b'-b=3p\asymp N,\ p\equiv3\pmod4\text{ 为素数}\}
       \gg_\varepsilon \frac{D(N)^2}{(\log N)^{1+\varepsilon}}.   \tag{3}
\]
为构造此集，令 $Q$ 是不含 3 和 5 的奇素数前缀积，取不超过 $(\log N)^{\varepsilon/4}$ 的最大此前缀积。于是 $\omega(Q)\to\infty$。设 $P=(15Q)^2$，选 $1\le r\le15Q$ 满足 $r\equiv1\pmod{3Q}$ 及 $r\equiv4\pmod5$，置 $c=3r$。取 $I_{\lfloor N/(16P)\rfloor}$ 的一份真极值集 $C$。准备两份原样复制的整数点集
\[
        a+PC,\qquad a+c+P(t+C),\qquad
        0\le a<Q,\quad \left\lceil N/(3P)\right\rceil\le t\le\left\lfloor N/(2P)\right\rfloor.
\]
两份都在 $I_N$。各自以平方步长放大，彼此的差模 5 为 $\pm2$，所以可无条件合并。两份模板模 $Q$ 的余类为 $a$ 与 $a+c$。从 $B_0$ 删去对任一模板余类可能成带符号模平方差的点。均匀选 $a$ 时，每个旧点的被删概率至多 $4\prod_{p\mid Q}(p+1)/(2p)=o(1)$，故存在一个相位只删 $o(D(N))$。选相位以后可任意选择 $t$。两份新增模板的总点数由一致放大率也是 $o(D(N))$，由普通区间分块又有 $|C|\gg D(N)/P$。

固定 $x,y\in C$。两份模板中对应点的差为 $3(r+(P/3)(t+y-x))\in [N/4,3N/4]$。要求里面的素数同时为 $3\bmod4$，就是模 $4P/3$ 的一个既约余类，因为 $r$ 与 $P/3$ 互素，且 $P/3$ 为奇数。允许的 $t$ 给出一段长度 $\asymp N$、两端也与 $N$ 同阶的素数搜索区间。模数是固定对数幂大小。Siegel–Walfisz 型素数定理保证固定这对输入就有 $\gg N/(P\log N)$ 个合格的平移。对全部 $|C|^2$ 对输入和 $O(N/P)$ 个平移平均，有一次平移给出 $\gg |C|^2/\log N$ 个真实合格间距。代入 $P\ll (\log N)^{\varepsilon/2}$ 得 (3)。[算术级数中素数定理及其 Siegel–Walfisz 推论](https://arxiv.org/abs/2108.10878) · [已有的一致放大率](monotone-time-changes-for-joint-prime-alphabets.md)

## 对真实仿射拼接的后果

固定任意真低位极值 $A$ 与任意真高位极值 $B_0$，按 (3) 微调高位集。令 $F_m$ 仅计真高间距为上述 $3p$ 的平方边。对每个此类高间距，根区间在 $N\le m\le16N$ 内包含完整的一组模 $h$ 代表，故由 (2) 及逐根计数
\[
     \frac{1}{15N+1}\sum_{m=N}^{16N} F_m
       \gg_\varepsilon\frac{D(N)^4}{N(\log N)^{1+\varepsilon}}.      \tag{4}
\]
每条这样的高间距在固定 $m$ 时，对低坐标差的整段范围 $|d|<N$ 只有 $O(1)$ 个真实根，因为 $h\asymp N$ 且 $m\asymp N$。因此每条高位对至多贡献 $O(D(N))$ 条边，且每个实际顶点的度至多 $O(D(N))$。由 (4) 至少有 $\gg D(N)/(\log N)^{1+\varepsilon}$ 个斜率达到它的常数比例。在每个这样的斜率，按最大度贪心还可取 $\gg D(N)^3/[N(\log N)^{1+\varepsilon}]$ 条端点不交的真实平方边。[整数仿射边的根区间公式](averaged-affine-square-edges-from-real-gaps.md)

这是对部分斜率上真实冲突的下界。原增长指数所需的是可选的放大布局保留足够多点。式 (4) 不控制最有利斜率，也未在未编辑的任意真高位极值上建立 (3)。有限检查在九个完整区间极值上测试 503 个模数，用 Ramanujan 和以整数复算能量，再直接检查两份模板和背景的真实平方差及实际素数间距。[整数核验](../../work/check_conductor_square_root_energy.py)
