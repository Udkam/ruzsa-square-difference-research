# 周期根权的混合与稀疏极值集的负谱

记 \(I_N=\{0,\ldots,N-1\}\)，\(A\subseteq I_N\) 是无正平方差集，
\(M=|A|\)，且 \(F_A(\alpha)=\sum_{x\in A}e(\alpha x)\)。
沿用带真实平方支撑的 Gaussian 混合。主项在既约中心
\(a/q\) 处写成 \(H_w(a;q)J_{a/q}(\alpha)\)，其中 \(H_w(a;q)\)
是 \(w(x)e(ax^2/q)\) 的周期均值。弧函数 \(J\) 随 \(N,a/q,\alpha\)
而变，对根权是相同的。
[周期根权的主项、误差和相位](periodic-root-weights-and-negative-square-arcs.md)

## 多个小周期的凸混合可以保护哪些分母

固定 \(3/4<\beta<1\)、\(0<\delta<\beta-3/4\)、\(0<\gamma<1\)
和非负整数 \(k\)。取 \(1<a_0<2\)，令 \(z=(\log N)^{a_0}\)、
\(X=N^\delta\)，并令 \(S\) 包含所有 \(p\le z\) 的素数。
对分母 \(q\) 写 \(q=sq_0\)，其中 \(s\) 含 \(q\) 在 \(S\) 上的
全部素因子幂，\((q_0,\prod_{p\in S}p)=1\)。再定义
\[
                R(s)=\prod_{p\mid s}p^{\lceil v_p(s)/2\rceil}.
\]
也就是说，\(R(s)^2\) 是 \(s\) 的最小平方倍数。

**定理。** 存在非负根权 \(w\)，它是均值为一、周期不超过 \(X\)
的根权的凸混合。对全部满足下列条件的分母，其主项系数的辐角
绝对值一致不超过 \(\pi/8\)，允许系数为零。

- \(R(s)\le X^{1-\gamma}\)。
- \(q_0\) 是完全平方。
- \(s\) 的奇次素因子中至多有 \(k\) 枚 \(p\equiv3\bmod4\) 的素数。

对任何 \(M\ge N^\beta\) 的无正平方差集，在不满足上述条件的中心
上，真平方核的主项仍须给出至少 \(\gg M^2/N\) 的总负贡献。
可再要求这些分母的 \(q_0\le C(N/M)^2\)。这项结论用的是同一个
加权平方核。混合权的共同周期可以很大，乘子误差只取决于各分量
周期的上界 \(X\)。

### 局部几何分布

记
\[
      g(a;p^m)=p^{-m}\sum_{x\bmod p^m}e(ax^2/p^m),\qquad
      g(a;1)=1.
\]
从模 \(p^m\) 的本原分子 \(a\) 出发，令一个随机变量 \(V_p\)
满足 \(\Pr(V_p\ge v)=\lambda_p^v\)。记 \(b=\lceil m/2\rceil\)，
把 \(m\le2V_p\) 时的系数理解为一。该轴的平均系数恰为
\[
 B_p(a;m)=\lambda_p^b+
         (1-\lambda_p)\sum_{j<b}\lambda_p^j g(a;p^{m-2j}).             \tag{1}
\]
对 \(p\equiv1\bmod4\) 取 \(\lambda_p=2/\sqrt p<1\)。若 \(m\) 偶，
所有 \(g\) 都为正实数。若 \(m\) 奇，普通 Gauss 系数为
\(p^{-(m-2j)/2}\chi_p(a)\)，故相对于 \(\lambda_p^b\)，
可能的负贡献至多
\[
    \frac{(1-\lambda_p)\sqrt p}{p\lambda_p-1}
       =\frac{\sqrt p-2}{2\sqrt p-1}<\frac12.
\]
因此 \(B_p(a;m)\ge\lambda_p^b/2\)。

对 \(p\equiv3\bmod4\)，取
\[
 \phi=\frac{\pi}{16(k+1)},\qquad
 \lambda_p=\frac{\sqrt p+\tan\phi}{\sqrt p+p\tan\phi}.
\]
偶 \(m\) 同样给正实数。奇 \(m\) 的实部恰为 \(\lambda_p^b\)，
而虚部与它的比至多 \((1-\lambda_p)\sqrt p/(p\lambda_p-1)=\tan\phi\)。
此处 \(\lambda_p p>1\) 且 \(\lambda_p<1\)。对 2 取固定
\(1/2<\lambda_2<1\)，足够接近 1 使
\(2(1-\lambda_2)/(2\lambda_2-1)\le \sin\phi\)。因为
\(|g(a;2^h)|\le \sqrt2\,2^{-h/2}\)，在 (1) 中去掉
\(\lambda_2^b\) 后的模至多
\(2(1-\lambda_2)\lambda_2^b/(2\lambda_2-1)\)。
于是 \(|\arg B_2|\le\phi\) 且 \(|B_2|\ge\lambda_2^b/2\)。
上述奇素数 Gauss 公式也可从二位递推
\(G(a;p^m)=pG(a;p^{m-2})\) 看出。二进界直接来自 Gauss 和
模长平方中至多两项存活。
[Gauss 模长与偶指数的系数](periodic-root-weights-and-negative-square-arcs.md#超出保护深度的准确代价)

### 限制每个分量周期时的相对误差

令 \(V_p\) 独立并取 \(D=\prod_{p\in S}p^{V_p}\)。对 \(D\le X\)
作条件化，根权取
\[
              w(x)=\mathbb E[D\,\mathbf1_{D\mid x}\mid D\le X].          \tag{2}
\]
每个分量的均值为一。形式上的未截断平均在给定 \(q\) 处也有
明确系数，因为各 \(g\) 的模不超过一。固定 \(D\) 时，
根权 \(D\mathbf1_{D\mid x}\) 的系数就是 \(g(aD^2;q)\)，
这是在公共周期上把均匀根换成 \(D\) 的倍数。用 CRT 分解。
在 \(q_0\) 上，\(D\) 是单位，变量置换把 \(D^2\) 消去。
在 \(p\mid s\) 上，消去 \(D/p^{V_p}\) 的平方单位后得到
(1) 中的局部系数。故未截断的系数为
\[
          H_\infty(a;q)=g(a_0';q_0)\prod_{p\mid s} B_p(a_p;v_p(s)),      \tag{3}
\]
其中 \(a_0',a_p\) 是 CRT 给出的本原分子。只要 \(q_0\) 是平方，
其 Gauss 系数为正实数 \(q_0^{-1/2}\)，因为 \(2\in S\)。
由 (1)，其它因子里只有 2 和 \(p\equiv3\bmod4\) 的奇指数
会占角度预算。全部角度相加至多 \((k+1)\phi=\pi/16\)。

选一个仅依赖 \(k,a_0\) 的小常数 \(t>0\)，使
\(a_0(1/2+t)<1\) 且 \(\sup_p\lambda_p p^t<1\)。
这样的 \(t\) 存在，因为各 \(\lambda_p\ll_k p^{-1/2}\)，
而固定有限个小素数都满足 \(\lambda_p<1\)。
几何级数给出
\[
             \mathbb E D^t\le \exp(O_{k,t}(z^{1/2+t}))=N^{o(1)}.        \tag{4}
\]
对于 \(p^m\mid s\) 的局部项，以 \(b=\lceil m/2\rceil\) 写
\[
 \mathbb E\!\left[p^{tV_p}|g(a_p;p^{m-2V_p})|\right]
          \le C_{k,t}\lambda_p^b p^{tb}.                               \tag{5}
\]
其中 \(V_p\ge b\) 部分为
\((1-\lambda_p)\lambda_p^b p^{tb}/(1-\lambda_pp^t)\)。
其余部分用
\(|g(a;p^h)|\le\sqrt2\,p^{-h/2}\) 求几何和，再使用
\(p^{b-m/2}/(\lambda_p p^{1+t}-1)=O_k(1)\)。
从 (1) 同时有 \(|B_p|\ge\lambda_p^b/2\)。

在 \(D>X\) 上用 \(\mathbf1_{D>X}\le (D/X)^t\)，结合
(4)、(5) 及独立性，给出
\[
 \frac{\big|\mathbb E[\mathbf1_{D>X}g(aD^2;q)]\big|}
 {|H_\infty(a;q)|}
   \le X^{-t}R(s)^t (2C_{k,t})^{\omega(s)} N^{o(1)}
   \le N^{-\delta\gamma t+o(1)}                                   \tag{6}
\]
对 \(R(s)\le X^{1-\gamma}\) 一致成立。这里 \(q_0\) 因子在分子、
分母相消。对 \(q\le\sqrt N\)，
\(\omega(s)=O(\log N/\log\log N)\) 由不同素数乘积至少为
\(\omega(s)!\) 得到。条件化只另外改变 \(1+o(1)\) 的正实归一因子。
故实际系数在充分大 \(N\) 上的相位仍在 \(\pm\pi/8\) 内。
此相对论证也适用于自选的素数菜单，只要
\(\sum_{p\in S}p^{-1/2+t}=o(\log N)\)；固定包含 2。

### 真平方支撑和受保护弧的尾端

对于除数权 \(w_D=D\mathbf1_{D\mid x}\)，在每层 Gaussian
尺度 \(H\) 上有
\(S_{H,w_D}(\alpha)=S_{H/D,1}(D^2\alpha)\)。
沿用先前的模型弧 \(q\le H/8\)、\(|\alpha-a/q|\le2/(qH)\)。
记 \(\theta=\alpha-a/q\)、\(g_0=\gcd(q,D^2)\)、\(q'=q/g_0\)、
\(Z=1-2i\theta H^2\)、\(y=q|Z|/H\)。
在变换后的除数变量中作 Poisson 展开，分母是 \(q'\)；
时间因子仍是 \(Z^{-1/2}\)，且 Gaussian 宽度变为
\(y'=q'|Z|D/H=(D/g_0)y\)。
每项 Gauss 系数的模至多 \(\sqrt{2q'}\)。
保留 \(k=0\) 恰得原模型系数 \(g(aD^2;q)\)。
在原模型弧内有 \(y=O(1)\)。
若 \(y'\le1\)，非零项的 Gaussian 和为 \(O(e^{-c/(y')^2})\)；
若 \(y'\ge1\)，则为 \(O(y')\)。
乘以公共因子 \(O(\sqrt{D/H}(y')^{-1/2})\)，
误差至多 \(O(D/\sqrt H)\)。
若 \(\alpha\) 位于全部模型弧外，Dirichlet 近似可取
\(H/8<q\le H\)、\(|\theta|\le2/(qH)\)，故 \(y'=O(D/g_0)\)
且 \(y'\ge D/(8g_0)\)。这次保留所有项，用
\(\sum_k e^{-c k^2/(y')^2}\ll1+y'\)，得
\[
           |S_{H,w_D}(\alpha)|\ll
       \frac{\sqrt {g_0}+D/\sqrt {g_0}}{\sqrt H}
       \ll \frac D{\sqrt H}.
\]
这使各除数权在同一模型弧上的一致误差只需线性支付周期 \(D\)。

将这个误差乘回先前的 Gaussian 混合权可得
\(O(DN^{-1/4}(1+\log N))\)。由于 (2) 中 \(D\le X\)，
混合后的误差为 \(O(XN^{-1/4}(1+\log N))\)，平方支撑与
同一主项函数保留。对角贡献至多 \(O(XN^{-1/4}M)\)。
相比 \(M^2/N\)，两项总误差的小量条件是 \(\delta<\beta-3/4\)。
[Gaussian 混合与对角项计算](periodic-root-weights-and-negative-square-arcs.md#保持方向并降低时间核的相位)

对受保护分母，把 \(J\) 的上限延为无穷后，相位绝对值至多
\(\pi/8\)。与空间系数的积有非负实部。恢复有限上限时，
每项误差至多 \(C|H_w(a;q)|\sqrt{q/\sqrt N}\)。
即使对于未受保护的 \(q\)，都有 \(|H_w(a;q)|\le q_0^{-1/2}\)，
因为 \(q_0\) 属于奇数上的完整 Gauss 和，每个 \(D\) 对它是单位。
因此受保护中心的误差至多 \(C\sqrt{s}N^{-1/4}\le CXN^{-1/4}\)。
同一 \(\alpha\) 在任何二进分母段只进入至多一个非零的 \(J\)，
因为其弧半径至多 \(1/(4q^2)\)，且既约中心差至少 \(1/(qq')\)。
所以总误差再乘 \(O(1+\log N)\) 即可。

在 \(|\alpha|\le1/(16N)\) 的零频弧，
\(H_w(0;1)=1\)、\(\Re J\gg1\) 且 \(|F_A|\gg M\)。
零频贡献 \(\gg M^2/N\) 只能由未受保护中心抵消。
若 \(q_0>Q_*\)，在每层 Gaussian 尺度弧不交，而
\(|H_w(a;q)|\le Q_*^{-1/2}\)，这些中心的总负贡献
至多 \(CM/\sqrt{Q_*}\)。取 \(Q_*=C_1(N/M)^2\) 且 \(C_1\)
够大，则至少一个固定比例的必需负贡献来自 \(q_0\le Q_*\)。

## 混合的全子积保护也有必要的根模预算

取有限非空的模四余一素数集 \(P\)，并为每个 \(p\in P\) 指定
正整数深度 \(r_p\)。设 \(B=\prod_{p\in P}p^{r_p}\)。
对每个轴、每个 \(1\le j\le r_p\)，选一个本原分子 \(a_p\)，
使它在模 \(p\) 上的归一二次 Gauss 和为 \(-p^{-1/2}\)。
对所有非空 \(T\subseteq P\) 及各 \(1\le j_p\le r_p\)，
考虑分母 \(\prod_{p\in T}p^{2j_p-1}\) 上由这些局部分子拼成的
单个 CRT 频率。若除数根权的任意凸混合在全部这些频率上的
系数都非负，则其分量里必有 \(B\mid D\) 的正权重。
特别地，若混合只用 \(D\le X<B\)，便有一个该族频率的系数
至多为
\[
              - B^{-1/2}\prod_{p\in P}(1+p^{-1/2})^{-1}.            \tag{7}
\]

证明不要求被混合的除数 \(D\) 有独立的素数赋值。记
\(I_{p,j}(D)=\mathbf1_{p^j\mid D}\) 和
\(h_{p,j}(D)=g(a_p D^2;p^{2j-1})\)。逐点有
\[
 h_{p,j}(D)=
 \begin{cases}
  1,&v_p(D)\ge j,\\
  -p^{v_p(D)-j+1/2},&v_p(D)<j.
 \end{cases}
\]
由此 \(I_{p,1}=(h_{p,1}+p^{-1/2})/(1+p^{-1/2})\)，并且
\[
 I_{p,j+1}=p^{-1/2}I_{p,j}
                 +\frac{h_{p,j+1}-p^{-1}h_{p,j}}{1+p^{-1/2}}.
\]
因此 \(I_{p,r}\) 可写成常数 \(c_{p,r}=p^{-r/2}/(1+p^{-1/2})\)
加上 \(h_{p,1},\ldots,h_{p,r}\) 的非负线性组合。归纳时被减去的
\(h_{p,j}\) 系数是 \(p^{-1}/(1+p^{-1/2})\)，源于
\(p^{-1/2}I_{p,j}\) 的相应系数为
\(p^{-1/2}/(1+p^{-1/2})\)，所以仍然非负。取 \(D=p^r\)
还可见常数项和所有系数的和为一。

把这些展开式相乘并对混合分布求均值。由 CRT，每个非空乘积
\(\mathbb E\prod h_{p,j_p}\) 正是所列的一个系数，且为实数。
所以 \(\mathbb P[B\mid D]\) 等于 \(\prod c_{p,r_p}\)
加这些系数的非负加权和，各权重的和是 \(1-\prod c_{p,r_p}\)。
若 \(X<B\)，左端为零，得到 (7)。
相同推导允许有符号的除数根权组合，只要权系数总和为一，
因为 \(X<B\) 时 \(\mathbf1_{B\mid D}\) 逐分量为零。
还能用它处理任意周期不超过 \(X\) 的根权组合。具体而言，
对全部分量周期与检验分母的一个共同倍数，平均单位替换
\(x\mapsto ux\)。每个分量的原周期 \(D_i\) 保持不变，
且平均后只依赖 \(\gcd(x,D_i)\)。对 \(D_i\) 的除数使用
Möbius 反演，便把该分量写成 \(d\mathbf1_{d\mid x}\) 的有符号
组合，其中 \(d\mid D_i\)。平均仍保持均值一。
在任何给定的检验分母，单位替换只把分子乘上一个平方单位。
因此，若在每个上述 CRT 分子的平方单位轨道上的实际系数均有
非负实部，平均后也如此，这与 (7) 矛盾。更精确地说，
某一平方单位轨道的原系数实部至少有一个不大于 (7) 的右端。
这给出了全子积点态保护的必要预算，与前面的 \(R(s)\)
在根的数量级上一致。它不定位真极值集在这些频率处的质量，
也不限制只对实际有能量的个别分子作保护。

## 单个周期会漏掉超出其预算的实整数谱

固定 \(\eta>0\)、\(1<a_0<2\)。对任何大小 \(M\ge N^\beta\)
的真实无平方差 \(A\)，存在真实无平方差子集 \(A'\subseteq A\)，
\(|A'|\ge MN^{-o(1)}\)，使所有均值为一、周期为 \(\sqrt L\) 且
\(L\le N^\eta\) 的单个根权都有以下性质。在一批未被 \(L\) 整除的
素数分母上，个别主项的负部之和至少为 \(c|A'|^2/N\)。
批次对每个 \(L\) 可以不同。这是对负部总量的结论。

取 \(P=(\log N)^{a_0}\)、\(K=\lceil C_\eta\log N/\log P\rceil\)
枚 \(p\equiv1\bmod4\) 的不同素数于 \([P,2P]\)。按模四素数定理，
这样的素数有 \(\asymp P/\log P\) 枚，足够选取。
对每个 \(p\) 取满足 \(g(b_p;p)=-p^{-1/2}\) 的本原分子 \(b_p\)，
这样的分子由 Gauss 系数的两个实符号保证存在。令
\(\epsilon^2=\sqrt P/K\)。则 \(\epsilon=o(1)\) 且
\(\epsilon K=o(\log N)\)。
[固定模数的素数定理](https://kskedlaya.org/ant/chapter-5.html#section-5-4)

给点赋权
\[
 W_\xi(x)=\prod_p(1+\epsilon\cos(2\pi b_p x/p+\xi_p)),\qquad
 F_\xi(\alpha)=\sum_{x\in A} W_\xi(x)e(\alpha x).
\]
各 \(\xi_p\) 独立均匀。给定 \(u\in[-1/32,1/32]\)，固定除
\(\xi_p\) 外的相位。将少一个因子的权总和记 \(M_{-p}\)。
在 \(\alpha=b_p/p+u/N\) 上，作为 \(\xi_p\) 的一次三角多项式，
\(F_\xi(\alpha)\) 的 \(-1\) 次系数的模至少为
\((\epsilon/2)M_{-p}\cos(\pi/16)\)，因为它来自 \(u/N\) 的系数。
各一阶项合计的逐点模上界为 \(\epsilon M_{-p}\)。
若常数项的模至少 \(2\epsilon M_{-p}\)，所有相位都有
\(|F_\xi(\alpha)|\ge\epsilon M_{-p}\)。
否则逐点上界为 \(3\epsilon M_{-p}\)，而均方至少为
\((\epsilon/2)^2M_{-p}^2\cos^2(\pi/16)\)。
两种情形都说明，对一个固定正比例的 \(\xi_p\)，
\(|F_\xi(\alpha)|\gg\epsilon F_\xi(0)\)，其中用了
\(F_\xi(0)\le(1+\epsilon)M_{-p}\)。

对 \(u\) 积分再对 \(p\) 求和，选一组真实相位，使 \(\gg K\)
枚 \(p\) 各在一个固定正比例的 \(u\) 子集上满足此界。
现在按 \(W_\xi(x)/(1+\epsilon)^K\) 独立保留每个点。
所得点数均值为 \(m_0=F_\xi(0)/(1+\epsilon)^K\ge
M\exp(-O(\epsilon K))\)。在每个短弧上以 \(c\epsilon\) 为
\(u\) 的网格间距，并包括零频。各复傅里叶和的方差至多 \(m_0\)。
Chebyshev 不等式及对多对数个网格点的并集估计，给一份
子集使全部网格误差均小于预给的小常数乘 \(\epsilon m_0\)，
且 \(|A'|\asymp m_0\)。实际与平均傅里叶和在 \(u\) 上的
Lipschitz 常数分别至多 \(2\pi|A'|\) 和 \(2\pi m_0\)。
故可在所有此前良好的 \(u\) 上保住
\(|F_{A'}(b_p/p+u/N)|\gg\epsilon |A'|\)。

任何 \(L\le N^\eta\) 只能含至多 \(\eta\log N/\log P\) 枚
所用素数。取 \(C_\eta\) 充分大，则仍有 \(\gg K\) 枚良好素数
与 \(L\) 互素。对这些素数，任何给定的周期根权的
\(H_w(b_p;p)\) 都等于未加权的 \(-1/\sqrt p\)，由 CRT 独立性。
在上述 \(u\) 短弧上 \(\Re J_{b_p/p}\gg1\)，直接在其积分中
保留从 1 到 2 的尺度即得。弧长换算为 \(du/N\)，故所需的
素数负部总量至少为
\[
                  c\frac{K\epsilon^2}{\sqrt P}\frac{|A'|^2}{N}
                   =c\frac{|A'|^2}{N}.
\]
从真实极值集开始时，子集仍保留原增长指数。所用删薄并不保证
固定常数的纪录容量假设。单周期的限制也不会自动传递给凸混合，
正如前面的定理已保护整批这样的素数。对所有负谱的下一处
缺口包括较大的 \(R(s)\)、多个奇指数定向素因子，以及非平方的
外部部分 \(q_0\)。

## 有限核验

用直接枚举的周期 Gauss 和核验了 2,380 个局部几何权模式和 109 个
截断混合模式。另在 150 个有理弧参数上，将实际 Gaussian 根和
直接与约分后的 Poisson 展开比较，并对 300 个深度与赋值组合核对
全子积障碍所用的非负线性展开。渐近的截断和概率删薄由上文证明。

## 定向奇素因子数可以缓慢增长

取 \(0<c<1-a_0/2\)，令 \(k=\lceil(\log N)^c\rceil\)。
前面的保护定理对这个 \(k\) 仍成立，条件中的奇赋值可以任意深。
只需改变几何分布的选择并在截断时保留逐素数的相对误差。
令 \(\phi=\pi/(16(k+1))\)。对所有奇素数统一取
\[
             \lambda_p
             =\frac{\sqrt p+\tan\phi}{\sqrt p+p\tan\phi}.
\]
对 \(2\) 取 \(\lambda_2=1-\phi/16\)。与 (1) 相同，令
\(b=\lceil v_p(q)/2\rceil\)。在 \(\lambda_p^b\) 之外的局部
系数之和，其绝对值至多 \(O(1/k)\lambda_p^b\)。
对奇素数这是几何和给出的 \(\tan\phi\) 界，对 \(2\) 用
\(2(1-\lambda_2)/(2\lambda_2-1)\le\sin\phi\)。
模四余一的因子仍是正实数。模四余三仅在赋值为奇时占用角度，
至多 \(k\) 个这样的因子和二进轴一共仍只占 \(\pi/16\)。

取固定小常数 \(t_*>0\)，在 Rankin 截断中改用 \(t=t_*/k\)。
对全部 \(p\le z\) 有 \(t\log p=o(1)\)，且
\[
 \frac{\lambda_p}{1-\lambda_p}\ll\frac{k}{\sqrt p},\qquad
 \frac{\lambda_p}{1-\lambda_p}(p^t-1)
             \ll t_*\frac{\log p}{\sqrt p}.
\]
二进轴也满足这两个界。取 \(t_*\) 小到使最后一项小于 \(1/2\)，
于是
\(\mathbb E p^{tV_p}\le1+O((\log p)/\sqrt p)\)。
对 \(V_p<b\) 的 Gauss 项，乘上 \(p^{tV_p}\) 后仍至多为
\(O(1/k)\lambda_p^b p^{tb}\)，因为 \(p^{tV_p}\le p^{tb}\)。
将两段相加再除以未加权系数，得到更精确的逐轴比值
\[
 \frac{\mathbb E[p^{tV_p}|g(a_p;p^{v_p(q)-2V_p})|]}
                 {|B_p(a_p;v_p(q))|}
 \le p^{tb}\exp\!\left(O\!\left(\frac1k+\frac{\log p}{\sqrt p}\right)\right).
\]
未出现于分母的轴只支付 \(\mathbb E p^{tV_p}\)。
Chebyshev 上界经部分求和给
\(\sum_{p\le z}(\log p)/\sqrt p=O(\sqrt z)\)。
于是 (6) 的相对截断误差现在至多为
\[
   \exp\!\left(-\delta\gamma t_*\frac{\log N}{k}
                  +O\left(\frac{\omega(s)}k+\sqrt z\right)\right)=o(1).
\]
这里 \(\omega(s)=O(\log N/\log\log N)\)，且 \(k\sqrt z=o(\log N)\)。
条件化的概率归一同样趋于一。周期上限仍为 \(X\)，所以真实平方
乘子误差与原定理完全相同。这个论证允许
\((\log N)^c\) 条奇指数定向轴共同出现在一个分母里。
对 \(k=8,32,128\) 的共 300 个局部 Gauss 系数作了直接枚举，
数值核对了这里所用的相位和局部矩界。
另有稀疏多项式素数菜单的处理，其中素数可在读过点集后选择。
[多项式素数菜单](sparse-root-mixtures-for-polynomial-primes.md)
