# 从幂归一化纪录的间距检验 Ruzsa 的增长指数

研究笔记，2026-11-24。写 \(I_n=[0,n)\cap\mathbb Z\)，\(D(n)\) 为其中无正平方差集合的最大基数，\(D(0)=0\)。记
\[
 a=\liminf_{n\to\infty}\frac{\log D(n)}{\log n},\qquad
 b=\limsup_{n\to\infty}\frac{\log D(n)}{\log n}.
\]
下文使用两项输入。其一是对 \(t\ge n\) 有 \(D(t)\ge C(t/n)^{s}D(n)\)，其中 \(s=0.7580758318008816\)。这来自主稿命题 1，将放大倍数取为 \(\lfloor t/n\rfloor\ge t/(2n)\) 后调整常数。其二是固定幂上界给出的 \(b<1\)。因此 \(0<s\le a\le b<1\)。关于原问题与输入的文献截止日为 2026-11-23。[Ruzsa 原题，第 208 页](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4) · [主稿命题 1 及其来源](square-difference-exponent.md) · [固定幂上界原文](https://github.com/openai/math/tree/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026) · [Naslund 的上界预印本](https://hexagonmath.org/2611.00293v1)

## 一、一个等价判据

对 \(0<\gamma<b\)，按递增次序列出 \(D(t)/t^\gamma\) **严格刷新历史最高值**的整数 \(r_1=1,r_2,\ldots\)。该序列无穷，因为取值无界。定义
\[
 R_\gamma=\limsup_{i\to\infty}\frac{\log r_{i+1}}{\log r_i}\in[1,\infty].
\]
忽略首项 \(r_1=1\)。若 \(s<\gamma<b\)，有
\[
 s+\frac{\gamma-s}{R_\gamma}\ \le a\le\
 \gamma+\frac{b-\gamma}{R_\gamma}.                                      \tag{1}
\]
约定 \(1/\infty=0\)。右侧对所有 \(0<\gamma<b\) 成立。

**证明。** 若 \(r_i\le t<r_{i+1}\)，左端的纪录值不小于 1，向前放大的估计给
\[
 D(t)\ge C(t/r_i)^sD(r_i)\ge C t^s r_i^{\gamma-s}.
\]
取对数并用 \(\log t\le\log r_{i+1}\) 即得左界。取实现 \(R_\gamma\) 的子列，并取 \(t=r_{i+1}-1\)。纪录的定义给
\[
 D(t)\le D(r_i)(t/r_i)^\gamma\le t^\gamma r_i^{\,b-\gamma+o(1)} .
\]
由于 \(\log(r_{i+1}-1)/\log r_{i+1}\to1\)，得到右界。

从而 \(a=b\) 时每个 \(0<\gamma<b\) 均有 \(R_\gamma=1\)。反过来，只要有一列 \(\gamma_j\uparrow b\) 满足 \(R_{\gamma_j}=1\)，就有 \(a=b\)。事实上若 \(a<b\)，每个 \(a<\gamma<b\) 都满足
\[
 R_\gamma\ge(\gamma-s)/(a-s)>1\quad(a>s),\qquad
 R_\gamma=\infty\quad(a=s).
\]
若 \(b=s\)，由 \(s\le a\le b\) 直接结论成立。左界中的 \(s\) 也可换成 0，只用单调性就能得到 \(R_\gamma\ge\gamma/a\)。

**换成有限区间的说法。** \(a<b\) 当且仅当存在固定 \(0<\gamma<b,\ \eta>0\) 和趋于无穷的整数 \(n\)，满足
\[
 D(t)\le D(n)(t/n)^\gamma \qquad (1\le t\le\lfloor n^{1+\eta}\rfloor). \tag{2}
\]
正向可任选 \(a<\gamma<b\)，在上述大间距的左端取严格纪录 \(n=r_i\)，并选 \(1+\eta<R_\gamma\)。所有更早的 \(t\) 也满足 (2)。反向在 (2) 中取最右端，得到 \(a\le(\,b+\eta\gamma\,)/(1+\eta)<b\)。所以证明每个充分接近 \(b\) 的固定 \(\gamma<b\) 的纪录间距满足 \(r_{i+1}=r_i^{1+o(1)}\)，就足以解决原题。式 (1)–(2) 没有提供这个目前缺失的间距上界。

式 (2) 与收敛互斥的方向已有 [Lean 证明](../../MathlibResearch/PowerScaleGrowth.lean)。形式化还给出增益的极限值：若 \(\log_n D(n)\to b\)，取 \(t=\lfloor n^{1+\eta}\rfloor\)，则
\[
 \frac{\log(D(t)/t^\gamma)-\log(D(n)/n^\gamma)}{\log n}
 \longrightarrow \eta(b-\gamma)>0.
\]

**低谷的两侧都要消耗尺度。** 若 \(s<a<\gamma<b\)，实际有更强的必要条件
\[
 R_\gamma\ge \frac{\gamma-s}{a-s}\,\frac{1-a}{1-\gamma}.                 \tag{2a}
\]
取 \(t_j\to\infty\) 使 \(D(t_j)=t_j^{a+o(1)}\)，令 \(r_i\le t_j<r_{i+1}\)。由于两端的纪录值至少为 1，第一段估计给 \((\gamma-s)\log r_i\le(a-s+o(1))\log t_j+O(1)\)。将 \(I_{r_{i+1}}\) 划分成长至多 \(t_j\) 的区间，又有
\[
 r_{i+1}^\gamma\le D(r_{i+1})\le 2(r_{i+1}/t_j)D(t_j),
\]
故 \((1-a-o(1))\log t_j\le (1-\gamma)\log r_{i+1}+O(1)\)。将两段对数尺度的比相乘即得 (2a)。在 \(a=s<\gamma\) 时第一段已给 \(R_\gamma=\infty\)。更直接地，若 \(a<c<b\)，固定
\[
 (a-s)/(c-s)<u<1<v<(1-a)/(1-c).
\]
对所有充分大的 \(j\)，从 \(t_j^u\) 到 \(t_j^v\) 的每个整数 \(x\) 都满足 \(D(x)<x^c\)。左半区间使用 \(D(x)\le C^{-1}(x/t_j)^sD(t_j)\)，右半使用 \(D(x)\le 2(x/t_j)D(t_j)\)。两式取对数后，各自在距 \(c\log x\) 一个固定比例的 \(\log t_j\) 处给出严格上界。

**固定一次放大也能检测振荡。** 给定 \(k>1\)，令 \(T(n)=\lfloor n^k\rfloor\)，并定义一次放大的对数增益
\[
 G_k(n)=\frac{\log D(T(n))-\log D(n)}{(k-1)\log n}.
\]
则有以下两边都能用的界：
\[
 a-\frac{b-a}{k-1}\le\liminf G_k\le a\le b\le\limsup G_k
 \le b+\frac{b-a}{k-1}.                                                   \tag{2b}
\]
另由全尺度放大和区间分割，\(\liminf G_k\ge s,\ \limsup G_k\le1\)。特别地，**任意单个固定** \(k>1\) 的 \(G_k\) 收敛就与原增长指数收敛等价，收敛时极限相同。若 \(a<b\)，每一种固定幂次放大在不同起点上的增益振幅都至少为 \(b-a\)。这区别于 (2)，它只看给定的右端点，无需在之前的整个区间验证纪录。

为证 (2b)，写 \(u(n)=\log_nD(n)\)。有
\[
 (k-1)G_k(n)=\big(k+o(1)\big)u(T(n))-u(n).
\]
相邻端点之比 \(T(n+1)/T(n)\to1\)。其间任意整数 \(x\) 均有 \(D(T(n))\le D(x)\le2D(T(n))\)（将区间分两段），且 \(\log x/\log T(n)\to1\) 一致，故 \(u(T(n))\) 的下、上极限恰为 \(a,b\)。在使 \(u(T(n))\to a\) 或 \(b\) 的子列使用 \(a-o(1)\le u(n)\le b+o(1)\)，得 (2b) 的两条内侧不等式；在全序列分别取两个极端得两条外侧不等式。

对平方放大 \(k=2\)，已有 [Lean 中的正反向证明](../../MathlibResearch/PowerScaleGrowth.lean)。具体只需检验
\[
  \frac{\log D(4^j)-\log D(2^j)}{j\log 2}\longrightarrow L
  \quad(j\to\infty,\ j\text{ 取遍正整数}).
\]
这就推出所有整数 \(n\) 上 \(\log_nD(n)\to L\)。一个纸笔解释是，对 \(2^j\le n<2^{j+1}\)，\(D(n)\) 与 \(D(2^j)\) 的比至多 2，\(D(n^2)\) 与 \(D(4^j)\) 的比至多 4。故 \(\lvert G_2(n)-G_2(2^j)\rvert=O(1/j)\) 一致，再用 (2b)。增益收敛本身仍是待证的算术命题。

## 二、在逼近上极限的尺度上同时控制两侧

固定 \(0<\alpha<b<\beta<1\)。有无穷多个 \(n\) 使 \(\log_n D(n)\to b\)，且在每个这样的 \(n\) 有
\[
 \frac{D(t)}{D(n)}\le
 \begin{cases}(t/n)^\alpha&1\le t\le n,\\(t/n)^\beta&t\ge n.\end{cases} \tag{3}
\]
取 \(Y\to\infty\) 使 \(\log_Y D(Y)\to b\)。先让 \(X\le Y\) 最大化 \(D(t)/t^\alpha\)；此最大值趋于无穷，故 \(X\to\infty\)。当 \(\log_Y D(Y)>\alpha\) 时，
\(\log_X D(X)\ge\alpha+(\log_YD(Y)-\alpha)\log Y/\log X\ge\log_YD(Y)\)。
再让 \(n\ge X\) 最大化 \(D(t)/t^\beta\)；尾部趋于零，故最大值达到。对 \(X\le t\le n\)，有 \((t/n)^\beta\le(t/n)^\alpha\)，对 \(t<X\) 在 \(X\) 处拼接两个界即可。对 \(t\ge n\) 直接用尾部最大值。最后
\(\log_n D(n)\ge\beta+(\log_XD(X)-\beta)\log X/\log n\ge\log_XD(X)\)
对充分大的 \(X\) 成立，因为这时 \(\log_XD(X)<\beta\)。

对角选取 \(\alpha_j\uparrow b,\ \beta_j\downarrow b,\ n_j\to\infty\)，使 (3) 成立且 \(\log_{n_j}D(n_j)\to b\)。例如在每个紧区间 \(0<c\le\lambda\le C<\infty\) 上均有
\[
 D(\lfloor\lambda n_j\rfloor)/D(n_j)\le \lambda^b+o(1)
\]
且误差一致。这是归一化曲线的上界，尚缺相应的下界。

## 三、两个区间和一个平移的有限不等式

设 \(E\subset\mathbb Z\) 无非零平方差，\(J,J+h\) 为两个长 \(n\) 的整数区间，\(h>0\)。以两区间的凸包和交分别计数，得
\[
 |E\cap J|+|E\cap (J+h)|\le D(n+h)+D((n-h)_+).                         \tag{4}
\]
取 \(B\subseteq I_n\)，若 \(U=B\cup(B+h)\) 无非零平方差，则在 (4) 中取 \(E=U,J=I_n\)，左侧至少是 \(2|B|\)。式 (4) 所用的两个不同长度窗口的并、交上界，以及这一平移推论，均已通过 [Lean 内核检查](../../MathlibResearch/TranslateUnionGrowth.lean)。另令 \(g=|U|-|B|\)，写 \(h=c v^2\)，\(c\) 无平方因子。沿同余类模 \(h\) 分链可得
\[
 |B|\le\lceil n/h\rceil g,\qquad |B|\le(c-1)g.                          \tag{5}
\]
第一式因 \(B\) 占用的每个剩余类至多有 \(\lceil n/h\rceil\) 个点，且至少贡献一个新点。对第二式，把 \(U\) 按公差 \(h\) 的连续段分开；每段长度至多为 \(c\)，否则两点之差为 \(ch=(cv)^2\)。每段的末点均不属于 \(B\)，故每段中 \(B\) 的点数至多为 \(c-1\) 倍该段的非 \(B\) 点数。对 \(c=1\) 也成立。两个增量界已有 [Lean 证明](../../MathlibResearch/TranslateUnionGrowth.lean)。

**不选纪录时的限制。** 在任意尺度 \(n\)，若精确极值集可沿 \(h\le n\) 完整复制，则 \(c=\operatorname{sf}(h)>1\)，且
\[
 \frac{D(n)}{c-1}\le D(n+h)-D(n)\le D(h).
\]
第一步来自 (5)，第二步来自将长 \(n+h\) 的区间分成两段。于是 \(c-1\gg(n/h)^s\)，从 \(c\le h\) 得每个精确极值集的首个安全平移均满足 \(H(A)\gg n^{s/(1+s)}\)；若 \(H(A)>n\) 则该界直接成立。固定平方自由部分 \(c\) 时，距离甚至须达到 \(n\) 的一个固定正比例。

还可以计数例外尺度。给定 \(1\le H\le X,\ K\ge2\)，考察 \(X\le n<2X\) 中存在 \(h\le H,\ c=\operatorname{sf}(h)\le K\)，以及大小至少 \((1-1/(2K))D(n)\) 的可安全平移集合 \(B\subseteq I_n\) 的尺度。这样的尺度至多有 \(6HK\) 个。事实上 \(c=1\) 不可能；由 (5)，
\[
 D(n+H)\ge(1-1/(2K))D(n)\,c/(c-1)
           \ge (1+1/(2K))D(n).
\]
每个例外的增量至少为 \(D(X)/(2K)\)。而所有 \(X\le n<2X\) 的 \(D(n+H)-D(n)\) 之和望远镜消去后至多 \(H D(3X)\le3H D(X)\)，即得计数。特别是若 \(H=H(X)\to\infty,\ H=o(\sqrt X)\)，在该区间除 \(o(X)\) 个尺度以外，任一精确极值集即使允许删去至多 \(D(n)/(2H)\) 个点，沿任何 \(h\le H\) 仍不能复制。这里可取 \(K=H\)。

设 \(n\) 满足 (3) 的右半边，\(m=D(n)\)，\(A\subseteq I_n\) 为任一精确极值集。则存在仅依赖 \(\beta<1\) 的 \(c_1,c_2>0\)，使每个 \(1\le h\le c_1 n\) 和每个可安全平移的 \(B\subseteq A\) 都满足
\[
 \frac{m-|B|}{m}\ \ge c_2\max\{h/n,1/\operatorname{sf}(h)\}
 \ \ge c_2/\sqrt n .                                                     \tag{6}
\]
这里安全指 \(B\cup(B+h)\) 无非零平方差，\(\operatorname{sf}(h)=c\)。证明中令 \(u=h/n\)。由 (5) 第一式及 \(|U|\le m(1+u)^\beta\) 知
\[
 |B|/m\le (1+\beta u)/(1+u/(1+u)).
\]
选 \(0<c_1<1\) 使 \(1/(1+c_1)>\beta\)，便得到亏损 \(\gg_\beta u\)。第二式给 \(|B|/m\le(1-1/c)(1+\beta u)\)，故亏损至少为 \(1/c-\beta u\)。按 \(1/c\ge2\beta u\) 与其反面合并两个界。最后用 \(c\le h\) 及 \(\max(h/n,1/h)\ge1/\sqrt n\)。由于 \(m\ge Cn^s\)，删点数的下界随 \(n\) 增长。

**有多少尺度满足这个删点下界？** 对任意固定 \(b<\beta<1\)，令 \(\mathcal T_\beta\) 为所有满足 \(D(t)\le D(n)(t/n)^\beta\) 对每个 \(t\ge n\) 成立的起点 \(n\)。这些起点的下对数密度满足
\[
 \liminf_{X\to\infty}\frac{1}{\log X}\sum_{\substack{n\le X\\n\in\mathcal T_\beta}}\frac1n
 \ \ge 1-b/\beta>0.                                                       \tag{6a}
\]
令 \(F(N)=\max_{t\ge N}\log(D(t)/t^\beta)\)。若 \(F(N)>F(N+1)\)，最大值必在 \(N\) 取得；这一下降量由 \(D(N+1)\ge D(N)\) 至多为 \(\beta\log(1+1/N)\)。另一方面，对任意 \(0<\epsilon<\beta-b\) 及一切充分大的 \(N\)，有 \(F(N)\le(b+\epsilon-\beta)\log N\)。从 1 到 \(X\) 累加下降量，让 \(\epsilon\downarrow0\) 即得 (6a)。因此在具有这个正下对数密度的一组尺度上，式 (6) 同时限制该尺度的每个精确极值集和全部 \(h\le c_1 n\)。

## 四、精确极值集的首个安全平移

沿第二节同一列 \(n_j\)，任选精确极值集 \(A_j\subseteq I_{n_j}\)。定义 \(H(A_j)\) 为使 \(A_j\cup(A_j+h)\) 无正平方差的最小正整数 \(h\)。该最小值存在，因固定有限差集时，可把 \(h\) 选在两个充分大的相邻平方正中间，使 \(h+(A_j-A_j)\) 避开所有平方。则
\[
 \liminf_{j\to\infty}\frac{H(A_j)}{n_j}\ \ge 2^{1/b}-1>1.               \tag{7}
\]
证明对所有极值集一致。固定 \(b<\beta_*<1\)；当 \(j\) 充分大，(6) 可统一使用 \(\beta_*\)，从而 \(h/n_j\le c_1(\beta_*)\) 不能完整复制。对 \(h/n_j\to u\in(0,1]\)，将 (3) 代入 (4)，得
\[
 \limsup |B|/D(n_j)\le\big((1+u)^b+(1-u)^b\big)/2<1.
\]
当 \(u=1\) 时第二项仍趋于零，因为 \(\alpha_j\) 一致远离 0。严格不等号来自 \(x^b\) 的严格凹性。对 \(h/n_j\to u\ge1\)，区间交的相对长度趋于 0，故同理由 (4) 得上界 \((1+u)^b/2\)，在 \(u<2^{1/b}-1\) 时严格小于 1。结合子列紧性即证 (7)。在任一紧子区间 \(K\subset(0,2^{1/b}-1)\)，实际上存在 \(\epsilon_K>0\)，使 \(h/n_j\in K\) 时必须删除至少 \(\epsilon_KD(n_j)\) 个点。

上述论证把所有 \(h<n_j\) 同时排除后，对 \(h\ge n_j\) 的完整复制还有 \(2m\le D(n_j+h)\le m(1+h/n_j)^{\beta_j}\)。因此，对充分大的 \(j\) 已有整数下界 \(H(A_j)\ge\lceil n_j(2^{1/\beta_j}-1)\rceil\)。

**有正上密度的尺度需要这种距离。** 固定 \(0<\lambda<2^{1/b}-1\)。令 \(S_\lambda\) 为满足“\(I_N\) 中每个精确极值集 \(A\) 都有 \(H(A)>\lambda N\)”的整数 \(N\)。则
\[
 \limsup_{X\to\infty}|S_\lambda\cap[1,X]|/X>0 .                         \tag{7a}
\]
固定 \(b<\theta<1\)，在每个 \(n=n_j\) 上用 \(F_\theta(N)=\max_{t\ge N}\log(D(t)/t^\theta)\)。当 \(\beta_j<\theta\) 时，(3) 给 \(F_\theta(n)=\log(D(n)/n^\theta)\)，且对 \(X\ge n\) 有
\[
 F_\theta(n)-F_\theta(X)\ge(\theta-\beta_j)\log(X/n).
\]
由 (6a) 证明中的逐步降幅界，在 \([n,X)\) 至少有 \((\theta-\beta_j)n\log(X/n)/\theta\) 个 \(\mathcal T_\theta\) 中的整数。

取 \(0<d<\lambda\) 足够小，使 (6) 在每个这样的整数 \(N\) 处排除 \(h/N\le d\) 的完整复制。令 \(Q(u)=(1+u)^b+(1-u)_+^b\)。在 \([d,\lambda]\) 上 \(Q\) 的最大值严格小于 2，故可取固定 \(\delta>0\) 使 \((1+\delta)^b\max_{[d,\lambda]}Q<2\)。取 \(X=\lfloor(1+\delta)n\rfloor\)。若 \(n\le N<X,\ u=h/N\in[d,\lambda]\)，在 (3) 中用 \(t=N+h,(N-h)_+\)，得
\[
 \big[D(N+h)+D((N-h)_+)\big]/D(n)
       \le (N/n)^b Q(u)+o(1)<2 .
\]
这里幂函数的上界在包括 0 的有界区间内一致，因为 \(\alpha_j,\beta_j\to b>0\)，且 \(D(0)=0\)。由于 \(D(N)\ge D(n)\)，(4) 排除余下这些 \(h\)。所以 \([n,X)\) 中的上述右侧纪录均在 \(S_\lambda\) 内，其数目至少为 \((1-b/\theta-o(1))n\log(1+\delta)\)，证明 (7a)。这给出了任意逼近 (7) 阈值的固定距离的正自然上密度；当 \(\lambda\) 向阈值变化时，所得密度下界可以趋于零。

**下对数密度也为正。** 同一集合 \(S_\lambda\) 还满足
\[
 \liminf_{X\to\infty}\frac{1}{\log X}
       \sum_{\substack{N\le X\\N\in S_\lambda}}\frac1N>0.                 \tag{7b}
\]
先选 \(b<\rho<\beta<\theta<1\)，使 \((1+\lambda)^\beta<2\)，并置 \(\ell=s/2\)。按 (6) 对 \(\theta\) 选 \(0<d<\lambda\)，以排除小位移。对全部 \(p\in[\ell,\beta]\)，由严格凹性和紧性，
\[
 M=\max_{\ell\le p\le\beta,\ d\le u\le\lambda}
        \big((1+u)^p+(1-u)_+^p\big)<2 .
\]
固定 \(\delta>0\) 使 \((1+\delta)^\beta M<2\)，写 \(Z=(1+\delta)(1+\lambda)\)。以下常数仅依这些固定参数。

对小参数 \(\varepsilon>0\)，取凸函数 \(P\)，令 \(P(0)=0\)，
\[
 P'(x)=\ell+\min\{\beta-\ell,\max(0,\varepsilon x)\}.
\]
给定任意 \(k\in\mathcal T_\rho\)，在整数 \(t\ge1\) 上最大化
\[
  \log[D(t)/D(k)]-P(\log(t/k)).
\]
记 \(x=\log(t/k)\)。当 \(x\le0\) 时，上式至多 \(-\log C+(s-\ell)x\)，这是因为 \(D(k)\ge C(k/t)^sD(t)\)。当 \(x\ge0\) 时，上式至多 \(\rho x-P(x)\)，它在尾部按负斜率 \(\rho-\beta\) 线性下降。\(t=k\) 时取值 0，因此有最大点 \(n\)，且 \(c_0k\le n\le C_0k\)，两个常数与 \(k\) 无关。令 \(p=P'(\log(n/k))\)。由 \(P'\) 的上下界及其 Lipschitz 常数，写 \(z=t/n>0\)，可得
\[
 D(t)/D(n)\le
 \begin{cases}z^\ell& z\le1,\\ z^\beta&z\ge1,\end{cases}
 \qquad D(t)/D(n)\le z^p\exp\{\varepsilon(\log z)^2/2\}.
\]
因此，对任意指定的 \(\tau>0\)，可预先取 \(\varepsilon\) 足够小，使 \(D(t)/D(n)\le z^p+\tau\) 对全部 \(0\le z\le Z\) 一致成立。先取 \(0<\zeta<1\) 使 \(\zeta^\ell<\tau\)，它控制 \(z\le\zeta\)。再在 \([\zeta,Z]\) 用第二个估计。\(z=0\) 直接用 \(D(0)=0\)。

取 \(2\tau<2-(1+\delta)^\beta M\)。在 \(n\le N<\lfloor(1+\delta)n\rfloor\) 上，若 \(u=h/N\in[d,\lambda]\)，则
\[
 [D(N+h)+D((N-h)_+)]/D(n)\le(1+\delta)^\beta M+2\tau<2 .
\]
且 \(n\in\mathcal T_\beta\)，故按 (7a) 的尾部下降计数，同一区间有 \(\gg n\) 个 \(\mathcal T_\theta\) 中的 \(N\)，常数可对全部充分大的 \(k\) 一致取定。在这些 \(N\) 上，(6) 再排除小位移。因而对每个充分大的 \(k\in\mathcal T_\rho\)，都有
\[
 \sum_{\substack{c_0k\le N\le (1+\delta)C_0k\\N\in S_\lambda}}1/N\gg1 .
\]
乘以 \(1/k\)，对 \(k\le X/((1+\delta)C_0)\) 的这些纪录求和。每个 \(N\) 所对应的 \(k\) 均在 \([N/((1+\delta)C_0),N/c_0]\)，其权重之和有与 \(N\) 无关的常数上界。又由 (6a) 知 \(\mathcal T_\rho\) 的下对数密度为正，交换求和即得 (7b)。此论证给出按 \(1/N\) 加权的下界，正的下自然密度仍未得到。

**从复制失败的频率反推下指数。** 前一论证可以在有限终点截断，从而使右侧直接出现实际的 \(D(X)\)。固定 \(\lambda>0\)，置 \(q_\lambda=\min\{1,\log 2/\log(1+\lambda)\}\)。对每个 \(0<\rho<q_\lambda\)，有常数 \(c_\rho>0,\ C_\rho<\infty\)（也允许依赖 \(\lambda\) 及固定的放大估计），使
\[
 \sum_{\substack{N\le X\\N\in S_\lambda}}\frac1N
 \ \ge c_\rho\left[\log X-\frac{\log D(X)}{\rho}\right]_+ - C_\rho .
                                                                            \tag{7c}
\]
若 \(\rho\le s/2\)，证明中改用 \(\ell=\min(s/2,\rho/2)\)。选 \(\rho<\beta<q_\lambda\) 和 \(\beta<\theta<1\)，故 \((1+\lambda)^\beta<2\)。对 \(k\le X\)，只在 \(k\le t\le X\) 上定义右侧纪录 \(\mathcal T_{\rho,X}\)。相应的包络 \(F_{\rho,X}(k)\) 在 \(k=1\) 处至少为 0，在 \(k=X\) 处等于 \(\log D(X)-\rho\log X\)。逐步降幅仍至多 \(\rho/k\)，故截断纪录的权重和至少为 (7c) 中正部括号的值。

对每个这样的 \(k\)，在 \(1\le t\le X\) 上取同一凸惩罚的最大点 \(n\)。比较点 \(t=k\) 仍在区间内，故 \(c_0k\le n\le C_0k\) 及全部局部幂界仍成立。只取 \(k\le X/(C_0Z)\)（可增大 \(C_0\) 使 \(C_0 Z\ge1\)），就保证后续所有涉及的窗口长度均不超过 \(X\)。略去末尾这一固定倍数区间及有限个小 \(k\)，至多损失 \(O(1)\) 的对数权重。在 \([n,\lfloor(1+\delta)n\rfloor)\) 上对 \(F_{\theta,X}\) 作同样的降幅计数，所得 \(N\) 的右侧界足以覆盖所用 \(N+h\le X\)。重复 (7b) 的双计数，即得 (7c)。

因此对每个 \(\lambda<2^{1/a}-1,\ \lambda>0\)，\(S_\lambda\) 的**上对数密度为正**：取 \(a<\rho<q_\lambda\)，沿 \(\log_X D(X)\to a\) 代入 (7c)。同理若 \(b<q_\lambda\)，在全体大 \(X\) 上使用 (7c) 就恢复 (7b)。反过来，若能对除上对数密度为零的例外外的所有 \(N\)，构造至少一个可在距离 \(h\le\lambda N\) 内完整复制的精确极值集（允许两份重叠），则 \(a\ge q_\lambda\)。例如 \(\lambda=1.49\) 时，这个充分条件将给 \(a\ge\log 2/\log 2.49=0.75979427\ldots\)。这里仅给出可改进已知指数的构造目标，该比例下的构造尚未获得。

若限制位移有固定正下界，上述逆推还允许两窗出现**不同的近极值图案**。固定 \(0<d<\lambda\)。记 \(P_{d,\lambda}(N)\) 为所有 \(dN\le h\le\lambda N\) 和无平方差 \(E\subset I_{N+h}\) 中，两个窗口 \(I_N,h+I_N\) 较小点数除以 \(D(N)\) 的最大值，小 \(N\) 无整数位移时记为 0。若对每个 \(\epsilon>0\)，集合 \(\{N:P_{d,\lambda}(N)<1-\epsilon\}\) 都有零上对数密度，则
\[
                         a\ge q_\lambda .                                \tag{7d}
\]
证明在 (7c) 中固定任意 \(\rho<q_\lambda\)，这次直接用给定的 \(d\)。在每个 \(n\le N<\lfloor(1+\delta)n\rfloor\) 和每个 \(h/N\in[d,\lambda]\)，(4) 给两个窗口点数之和至多为 \([(1+\delta)^\beta M+2\tau]D(n)\)。中括号小于 2，且与尺度无关。由于 \(D(N)\ge D(n)\)，必有 \(P_{d,\lambda}(N)\le1-\epsilon_0\)，这里 \(\epsilon_0>0\) 固定。对这些整段 \(N\) 直接双计数，以 \(\epsilon=\epsilon_0/2\) 应用假设，再让 \(\rho\uparrow q_\lambda\) 即证。特别是如能对一列 \(\lambda_j\downarrow 2^{1/b}-1\) 从上方逼近、各有某个 \(d_j>0\) 满足上述构造条件，便推出 \(a=b\)。\(d>0\) 对此条件很重要：相距 \(o(N)\) 的两窗可因覆盖相同的点而同时近满。

式 (4) 还适用于两个窗口中互不相同的图案。若它们在同一无平方差集合中都容纳 \((1-o(1))D(n_j)\) 个点，则两个起点的距离除以 \(n_j\) 的每个有限正聚点至少为 \(2^{1/b}-1\)。聚点 0 确实可以出现。例如取 \(E=A_j\)，向右移动 \(h=o(n_j)\) 个位置后只会丢掉至多 \(D(h)=o(D(n_j))\) 个点。在振荡假设给出的单指数区间 (2) 上有更直接的定量版：若 \(1\le h\le n\) 且 \(n+h\) 落在 (2) 内，两窗口合计至多
\[
 2D(n)-\gamma(1-\gamma)D(n)(h/n)^2 .
\]
确实，对 \(0\le u<1\)，函数 \((1+u)^\gamma+(1-u)^\gamma\) 的二阶导数至多 \(-2\gamma(1-\gamma)\)，这是对凸函数 \(x^{\gamma-2}\) 的中点不等式。积分两次并在 \(u=1\) 取连续极限。

因此若 (2) 成立，且同一无平方差集合的两个窗口都容纳至少 \((1-\epsilon)D(n)\) 个点，设起点距离为 \(h\)，并只要求 \(n+h\) 仍在 (2) 中，就有以下间隔：
\[
 \frac h n\le\sqrt{\frac{2\epsilon}{\gamma(1-\gamma)}}\qquad\text{或}\qquad
 \frac h n\ge [2(1-\epsilon)]^{1/\gamma}-1 .
\]
第一项覆盖 \(h\le n\)，第二项来自 \(h\ge n\) 时交集为空。特别是 \(\epsilon=0\) 时，即使窗口内的点集形状不同，两个**不同**的满窗口起点也必须相距至少 \((2^{1/\gamma}-1)n\)；这里无需剔除 \(h=o(n)\) 的情形。这个结论用的是 (2) 两边指数完全相同的性质。

上述窗口限制给出了振荡必须伴随的几何现象。要从这里排除振荡，尚需证明真实无平方差集在式 (2) 的候选长区间上一定产生超过该幂上界的点数；其中任一有限平移不等式单独都没有给出这一结论。

**有限核对。** [穷举脚本](../../research/record_window_check.py) 枚举 \(1\le n\le20\)、\(1\le h\le n\) 及每个可安全平移的 \(B\subset I_n\)。共 23,504 组 \((n,h,B)\)，每组均满足 (4) 的平移推论和 (5) 的两个界。另计算了所有小规模精确极值集的首个安全平移。在 \(n=16\) 的四个精确极值集中，最小值为 5，最大值为 37；在 \(n=20\) 的五个精确极值集中，首个安全平移都是 5。这些小例子也说明，(7) 所选择的尺度条件有实质作用。

**一个较大区间上的具体结论。** \(D(73)=20\)。在同一无平方差整数集中，若两个不同的长 73 窗口都含 20 个点，其起点至少相距 **116**。对 \(1\le h\le115\)，下表每行以单调性给 \(D(73+h)+D((73-h)_+)\le39\)，而两个满窗口在 (4) 左侧给 40。给出的 116 是必要下界。[Dean 等人，表 1](https://alexricemath.com/wp-content/uploads/2025/08/ForbiddenDifferencesPaper4.pdf#page=6)

| \(h\) 的范围 | \(D(73+h)\) 的上界 | \(D((73-h)_+)\) 的上界 |
|---|---:|---:|
| 1–7 | 20 | 19 |
| 8–23 | 23 | 16 |
| 24–33 | 25 | 14 |
| 34–44 | 27 | 12 |
| 45–51 | 29 | 10 |
| 52–57 | 30 | 9 |
| 58–70 | 33 | 6 |
| 71–90 | 38 | 1 |
| 91–115 | 39 | 0 |

**最小间距恰为 125。** 这比仅用两窗口点数总和给出的 116 更强。给一个长 73 的满窗口按 \(0,\ldots,72\) 编号。它必须含有
\[
 F=\{0,2,5,7,65,67,70,72\}.
\]
事实上若漏掉坐标 \(x\)，两侧最多容纳 \(D(x)+D(72-x)\) 个点。对 \(F\) 的前四个坐标，这两项分别为 \((0,19),(1,18),(2,17),(3,16)\)，后四个由反射得到。[Dean 等人，表 1](https://alexricemath.com/wp-content/uploads/2025/08/ForbiddenDifferencesPaper4.pdf#page=6)

左窗的坐标 \(x\in F\) 与右窗的坐标 \(y\in F\) 实际相距 \(h+y-x\)。下表各栏均为正平方。

| \(h\) | 116 | 117 | 118 | 119 | 121 | 122 | 123 | 124 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| \(x\) | 0 | 70 | 2 | 0 | 0 | 65 | 2 | 0 |
| \(y\) | 5 | 2 | 5 | 2 | 0 | 7 | 0 | 72 |
| 平方根 | 11 | 7 | 11 | 11 | 11 | 8 | 11 | 14 |

剩下 \(h=120\)。从左窗中去掉与 \(F\cup(120+F)\) 中任一点相差正平方的位置。剩下的坐标恰为 \(F\)、两个单点 \(10,52\)，以及以下九对：
\[
 (12,13),(15,24),(17,33),(19,55),(26,62),(28,37),(35,60),(50,59),(53,57).
\]
每一对内部都相差正平方，因此左窗至多保留 \(8+2+9=19\) 个点，矛盾。

在 \(h=125\) 有显式构造。令 \(R=\{0,2\}+5\{0,1,2,3,4\}\)，\(A=R+25\{0,2\}\)。则 \(A\subset I_{73}\) 有 20 点，而两份的并为 \(R+25\{0,2,5,7\}\)。若两点的 \(R\) 坐标模 5 不同，差模 5 为 2 或 3。若模 5 相同但 \(R\) 坐标不同，差被 5 整除一次。若 \(R\) 坐标相同，则约去 25 后，高位集合的正差只有 \(2,3,5,7\)。三种情形均无正平方差。这证明 125 可以达到。上述 [独立穷举](../../research/record_window_check.py) 还给出共有 12 种长 73 满窗口图案，在距离 125 处恰有四种可共存的有序图案对。
