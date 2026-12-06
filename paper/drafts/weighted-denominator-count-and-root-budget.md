# 带根权的分母计数与保护素数的周期预算

记 \(A\subseteq I_N\) 是无正平方差集，\(M=|A|>0\)，
\(\mu\) 为 \(A\) 上的均匀概率。令 \(D(U)\) 为长度 \(U\) 的
整数区间上的无平方差容量。在既约频率 \(a/q\) 上，令
\(H_w(a;q)\) 为平均值一的周期根权 \(w(x)\) 乘
\(e(ax^2/q)\) 的周期平均。对分母族
\(\mathcal R\subset[Q,2Q)\)，定义
\[
  \mathcal W_w(\mathcal R)
     =\sum_{q\in\mathcal R}\sum_{\substack{a\bmod q\\(a,q)=1}}
           |H_w(a;q)|^2 .
\]
这个量直接代替原先由 Gauss 和给出的 \(2|\mathcal R|\)。
[原无权联合估计](short-scale-large-sieve-for-square-peak-pairs.md)

## 根权混合的分母平方和

若根权是任意非负的除数权 \(B\mathbf1_{B\mid x}\) 的凸混合，
先有一个无需素数独立性的上界。Gauss 约分后用
\((\mathbb E\sqrt{\gcd(q,B^2)})^2\le\mathbb E\gcd(q,B^2)\)。
对每个固定正整数 \(m\)，
\[
 \sum_{q\le 2Q}\gcd(q,m)
   =\sum_{d\mid m}\varphi(d)\left\lfloor\frac{2Q}{d}\right\rfloor
   \le 2Q\tau(m).
\]
等号展开来自 \(\sum_{d\mid g}\varphi(d)=g\)。
再用 \(\varphi(q)\le q\)，得到
\[
     \mathcal W_w([Q,2Q)\cap\mathbb Z)\le 4Q\,\mathbb E\tau(B^2).
\]
如果分量均满足 \(B\le N^\delta\)，这个上界是 \(QN^{o(1)}\)。
下述几何估计进一步给出根预算溢出时的幂次节省。

对每个入选素数 \(p\in S\)，令独立的随机赋值 \(V_p\) 满足
\(\Pr(V_p\ge j)=\lambda_p^j\)，取 \(B=\prod_{p\in S}p^{V_p}\)。
假设 \(\rho=\Pr(B\le X)>0\)，并以 \(B\le X\) 条件化混合根权
\(B\mathbf1_{B\mid x}\)。条件化前定义
\[
   A_p(m)=\mathbb E p^{\min\{V_p,m/2\}},\qquad A_p(0)=1.
\]
每个固定 \(B\) 的系数是约分到
\(q/\gcd(q,B^2)\) 的普通二次 Gauss 和除以其模数。因此
\[
   |H_w(a;q)|
    \le\sqrt{\frac2q}\,\mathbb E[\sqrt{\gcd(q,B^2)}\mid B\le X]
    \le \frac{\sqrt{2/q}}{\rho}
           \prod_{p\in S} A_p(v_p(q)).
   \tag{1}
\]
后一步使用非负性去掉截断，再对独立素数轴取期望。
[除数根权与 Gauss 约分](root-weight-mixtures-and-sparse-record-spectrum.md)

对 \(j\ge1\)，逐项拆开几何分布得到
\[
\begin{aligned}
 \frac{A_p(2j)}{p^j}
 &=\lambda_p^j\left[1+
    \frac{(1-\lambda_p)(1-(p\lambda_p)^{-j})}{p\lambda_p-1}\right],\\
 \frac{A_p(2j-1)}{p^{j-1/2}}
 &=\lambda_p^j\left[1+
    \frac{(1-\lambda_p)\sqrt p(1-(p\lambda_p)^{-j})}{p\lambda_p-1}\right].
\end{aligned}
\tag{2}
\]
这里取 \(p\lambda_p>1\)，这对现用的几何根权均成立。
确实，对两种奇偶，\(V_p<j\) 的和均是
\((1-\lambda_p)\sum_{\ell=0}^{j-1}(p\lambda_p)^\ell\)，
而 \(V_p\ge j\) 的贡献恰为 \(\lambda_p^j p^{m/2}\)。
这些根权的参数还满足
\((1-\lambda_p)\sqrt p/(p\lambda_p-1)\ll1\) 一致成立。
对模四余一的 \(\lambda_p=2/\sqrt p\)，这个比值小于 \(1/2\)。
对按角度选的奇素数，它等于 \(\tan\phi\)。二进参数保持在
\(1/2\) 以上的固定距离。因此
\[
       \frac{A_p(m)^2}{p^m}
              \ll \lambda_p^{2\lceil m/2\rceil}\qquad(m\ge1).
       \tag{3}
\]

函数 \(A_p(m)\) 非减，故
\(F(q)=\prod_{p\in S}A_p(v_p(q))^2\) 是乘法函数，且
\(f=F*\mu_{\mathrm{Mob}}\) 在每个素数幂上非负，从而逐点非负。
这里 \(\mu_{\mathrm{Mob}}\) 是 Möbius 函数。利用
\(\sum_{q<2Q}F(q)=\sum_{d<2Q} f(d)\#\{q<2Q:d\mid q\}\)，得到
\[
\begin{aligned}
 \sum_{q<2Q}F(q)
 &\le 2Q\sum_d f(d)/d\\
 &=2Q\prod_{p\in S}\left[
       1+\sum_{m\ge1}
            \frac{A_p(m)^2-A_p(m-1)^2}{p^m}\right]\\
 &\ll Q\prod_{p\in S}
              \left(1+C\frac{\lambda_p^2}{1-\lambda_p^2}\right).
\end{aligned}
\tag{4}
\]
最后一步用 (3)，每个 \(j\ge1\) 包含两种奇偶。
由 (1) 及 \(\varphi(q)\le q\)，
\[
   \mathcal W_w([Q,2Q)\cap\mathbb Z)
      \ll \rho^{-2}Q\prod_{p\in S}
              \left(1+C\frac{\lambda_p^2}{1-\lambda_p^2}\right).
   \tag{5}
\]

对 \(S=\{p:p\le z\}\)、\(z=(\log N)^{a_0}\)，固定定向预算时
\(\lambda_p\ll p^{-1/2}\)，乘积至多 \(\exp(O(\log(2z)))\)。
定向预算 \(k=\lceil(\log N)^c\rceil\)、\(0<c<1-a_0/2\)、
\(1<a_0<2\) 时，所有奇 \(p\) 有
\(\lambda_p\asymp k/(k+\sqrt p)\)，二进因子只贡献 \(O(\log k)\)
到乘积的对数。对 \(p\le k^2\) 逐个用
\(\log(1+C\lambda_p^2/(1-\lambda_p^2))=O(\log(2k))\)，
对 \(p>k^2\) 用 \(O(k^2/p)\)。故对数至多
\(O(k^2\log(2z)+k^2\log(2k))=o(\log N)\)。
在根权保护构造中 \(\rho=1-o(1)\)，因此这两种情形的一致平方和
均为 \(Q N^{o(1)}\)。

## 根预算溢出的分母

固定 \(k\)，令 \(s(q)=\prod_{p\in S} p^{v_p(q)}\)，
\(R(s(q))=\prod_{p\in S}p^{\lceil v_p(q)/2\rceil}\)。
取常数 \(t>0\) 足够小，使
\(\sup_{p\in S}\lambda_p^2 p^t<1\) 一致成立，并且 \(a_0 t<1\)。
把 (4) 用在非减的局部因子
\(A_p(m)^2p^{t\lceil m/2\rceil}\)。由 (3)，相应乘积至多
\[
   \prod_{p\le z}\left(1+C\frac{\lambda_p^2p^t}
                                  {1-\lambda_p^2p^t}\right)
      \le \exp(O(z^t))=N^{o(1)}.
\]
在 \(R(s(q))>X^{1-\gamma}\) 时除以 \(X^{(1-\gamma)t}\) 得
\[
 \mathcal W_w\{q\in[Q,2Q):R(s(q))>X^{1-\gamma}\}
    \ll Q\,X^{-(1-\gamma)t}N^{o(1)}
       \qquad(X=N^\delta).                                    \tag{6}
\]
这项节省对应小素部分的根预算溢出，要求定向预算为固定常数。
它在实际主弧上可与下述共同小尺度估计相乘，但不改变未选素数
构成的非平方外部部分。

## Gaussian 小尺度上的使用

设归一化偏移 \(u=N(\theta-a/q)\) 落在 \(|u|\asymp K\)，
\(K\ge1\)，小弧 \(K=1\) 可取 \(|u|\le1\)，记 \(U=N/K\)。
若主项写为 \(H_w(a;q)j_{a/q}(u)\)，且这层有
\(|j_{a/q}(u)|\ll L_K\)，则 \(\mathcal R\) 上任取分子和子弧，
其 \(N\int\) 归一化负质量 \(\mathcal E_w\) 满足
\[
  \mathcal E_w
     \ll \frac{K L_K}{M}
       \sqrt{\mathcal W_w(\mathcal R)\,(U+Q^2)D(\lceil U\rceil)} .
   \tag{7}
\]
证明是把每段的积分放进同一个宽 \(K\) 的 Gaussian 上界。
对这个 Gaussian 作 Fourier 反演，得到
\(K\widehat c(a/q)\)，其中
\(c(d)=\Pr(y-x=d)e^{-\pi(d/U)^2}\)。这些数非负。
在 \(|F_A|^2/M^2=|\widehat\mu|^2\) 的归一化下，平方和大筛给
\(\sum|\widehat c(a/q)|^2\ll(U+Q^2)D(\lceil U\rceil)/M^2\)。
再与 \(\mathcal W_w\) 作 Cauchy–Schwarz，得到 (7)。
这一论证也允许用两种核系数的差作为权。

对普通平方 Gaussian 的 \(j_{a/q}(u)=(1-2iu)^{-1/2}\)，
\(L_K=O(K^{-1/2})\)。对降低时间相位用的预先混合
\(j_{a/q}=J_{a/q}\)，有 \(L_K=O(K^{-1/4})\)。
后一个界用 \(|1-2iu/s|^{-1/2}\) 的绝对积分即可。具体写为
\(\int_1^\infty(s-1)^{-3/4}|s-2iu|^{-1/2}ds\)，按
\(s-1\le |u|\) 和 \(s-1>|u|\) 分开，便得到
\(O((1+|u|)^{-1/4})\)。
[无权 Gaussian 大筛](short-scale-large-sieve-for-square-peak-pairs.md)
· [时间核的定义](periodic-root-weights-and-negative-square-arcs.md)

还有一个集合依赖的平方和节省。对前述稀疏多项式素数菜单
\(\mathcal P\)，设激活概率为 \(v/\sqrt p\)，\(0\le v\le L_0\)，
其中 \(L_0\) 为固定常数，并限制每次至多选固定个数。其保留
概率有固定正下界。对单个 \(p\in\mathcal P\)，去掉全局保留
条件后，对 \(\sqrt{\gcd(q,B^2)}\) 的贡献在 \(v_p(q)=1\) 时
至多 \(1+L_0\)，在 \(v_p(q)\ge2\) 时至多 \(1+L_0\sqrt p\)。
因此 (4) 中这个素数的局部因子为 \(1+O_{L_0}(1/p)\)。
固定有一个 \(p\mid q\) 时，按 \(v_p(q)\) 求和会把该因子替换为
\(O_{L_0}(1/p)\)。其余因子的乘积有固定上界，因为
\(L_0\sum_{p\in\mathcal P}p^{-1/2}\le1/16\)。
于是
\[
 \mathcal W_w\{q\in[Q,2Q):\exists p\in\mathcal P,\ p\mid q\}
       \ll_{L_0} Q\sum_{p\in\mathcal P}\frac1p .                 \tag{8}
\]
在没有任何菜单素数整除时，混合前后的系数严格相等。
在其余分母上，普通 Gauss 的平方和至多每个分母
两单位，分母数至多 \(2Q\sum_{p\in\mathcal P}1/p\)。
故由两项平方和估计，(8) 也是系数变化的平方和上界。如果菜单由
\([P,2P]\) 中 \(S_0\) 枚素数组成，(7) 中变化所付的
有效分母数仅为 \(O(QS_0/P)\)。
[稀疏多项式根权](sparse-root-mixtures-for-polynomial-primes.md)

## 逐素数保护所需的最低预算

此处允许更一般的根权。令 \(w=\sum_i\pi_i w_i\)，其中
\(\pi_i\ge0\)、\(\sum_i\pi_i=1\)，\(w_i\) 为非负、
平均值一的任意周期根权，其周期 \(B_i\le X\)。
定义 \(\Lambda_p=\sum_{i:p\mid B_i}\pi_i\)。由逐分量计数，
\[
             \sum_p\Lambda_p\log p
               =\sum_i\pi_i\log\operatorname{rad}(B_i)
                 \le\log X.                                  \tag{9}
\]
若 \(p\equiv1\bmod4\) 且 \(\chi_p(a)=-1\)，在 \(p\nmid B_i\)
的分量上，通过 CRT 分离两个周期，系数恰为 \(-1/\sqrt p\)。
其余分量的系数实部至多一，因为权非负且平均值一。
故对每个这样的 \(a\)，有
\[
       \operatorname{Re}H_w(a;p)
          \le -p^{-1/2}+\Lambda_p(1+p^{-1/2}).                 \tag{10}
\]
要使某一个负 Gauss 分子获得非负实部，必须有
\(\Lambda_p\ge1/(1+\sqrt p)\)。甚至要使实部严格大于
\(-1/(2\sqrt p)\)，也必须
\(\Lambda_p>1/(2(1+\sqrt p))\)。因此即使看到 \(A\) 才选混合，
它也只能在 \([P,2P]\) 内将至多
\(O(\sqrt P\log X/\log P)\) 枚模四余一的素数提高到后一阈值。
这一计数上界只用 (9)，无需素数定理。
[有限覆盖预算的 Lean 引理](../../MathlibResearch/PeriodicRootBudget.lean)

在比例解释中，用固定模四的等差数列素数定理，
\([P,2P]\) 有 \(\sim P/(2\log P)\) 枚模四余一素数。因此对
\(P=N^\alpha\)、\(X\le N^\delta\)，其中 \(\alpha,\delta>0\)
固定，除去 \(O_{\alpha,\delta}(\sqrt P)\) 枚之外，所有这些素数
的全部负 Gauss 分子均仍满足
\(\operatorname{Re}H_w(a;p)\le-1/(2\sqrt p)\)。
同理，若保护所有 \(p\le z,\ p\equiv1\bmod4\) 的负 Gauss 分子，
只取上半段的素数便由 (9) 得 \(\sqrt z\ll\log X\)。
使用素数定理只为了给出有利类的渐近数量。导出预算的条件对任何
事先指定的有利类素数集成立。
[固定模数下的素数渐近公式及原论文书目](https://dlmf.nist.gov/27.11)

式 (5)–(8) 控制带权联合估计的代价，式 (9)–(10) 则限制
同时实行点态保护所覆盖的素数。仍需控制真实纪录极值集在
未受保护的分子与复合分母上的谱质量。

有限核验中，对 \(p=2,5,7,13\)、\(1\le m\le29\) 核对了
奇偶分解，另对周期上限 \(X=168\) 的 35 个实际分量直接
枚举归一化 Gauss 和。对所有 \(2\le q\le96\) 的本原分子
检查 (1)。共通过 2,921 项数值核验，渐近结论由上文证明。

## 逐素数保护达到对数平方尺度

式 (9) 给出的对数平方数量级可达到。固定分量周期上限
\(X=N^\delta\)、\(0<\delta<\beta-3/4\)，以及固定的定向轴预算。
取 \(z=c_0(\log N)^2\)，其中 \(c_0>0\) 足够小。
仍用逐素数独立的几何根权，并截断到 \(B\le X\)。
与先前多对数范围的做法相比，这次选择趋零的 Rankin 指数
\(t=1/\log(2z)\)。[几何根权及局部相位](root-weight-mixtures-and-sparse-record-spectrum.md)

对固定轴预算，\(\lambda_p/(1-\lambda_p)\ll 1/\sqrt p\)，
二进轴也可吸收入常数。因为 \(p^t-1\ll t\log p\)，对充分大
的 \(N\) 有
\[
 \log \mathbb E B^t
 \ll t\sum_{p\le z}\frac{\log p}{\sqrt p}
 \ll t\sqrt z.
\]
最后一步是 Chebyshev 素数上界的部分求和。设 \(s\) 是分母
的小素数部分并令 \(R(s)^2=s\operatorname{sf}(s)\)。
逐轴相对矩估计给截断前后系数之差相对未截断系数至多
\[
       X^{-t}R(s)^t \exp(O(\omega(s))+O(t\sqrt z)).
\]
其中逐轴常数可对 \(t\downarrow0\) 一致选取，这来自固定
的 \(\lambda_pp^t<1\) 余量和几何求和。
若 \(R(s)\le X^{1-\gamma}\)、\(\gamma>0\) 固定，
且 \(\omega(s)=o(\log N/\log\log N)\)，取 \(c_0\) 足够小，
上式趋于零。归一化条件概率也趋于一，所保护的系数保留相位余量。

特别地，这一根权可**同时**使所有 \(p\le z,\ p\equiv1\bmod4\)
的负 Gauss 分子具有正实部。对这些素数分母，\(R(p)=p\)
自动满足预算。结合 (9)，若 \(X\) 是 \(N\) 的固定正幂，
保护整个这类素数初段的最大 \(z\) 在常数范围内是
\((\log N)^2\) 量级。连续谱的真平方乘子误差仍由各分量周期
上限 \(X\) 控制。在 \(X\le N^\delta\) 下，可用此混合在既有
精度内排除这个素数初段的负主项。多素因子超出相对截断范围的
复合分母仍在剩余谱中。
