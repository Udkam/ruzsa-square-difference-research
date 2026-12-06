# 同禁光滑平方类的增长指数与最小二次非剩余

用平方自由正整数表示正有理数模平方的类。对有限 \(T\ni1\)，记 \(D_T(N)\) 为 \(I_N=[0,N)\cap\mathbb Z\) 中同时避开 \(c r^2\ (c\in T,\ r\ge1)\) 的最大点数。记 \(a(T),b(T)\) 为其下、上增长指数，\(a_*=\inf_T a(T),\ b_*=\inf_T b(T)\)。令 \(H(P)\) 为由不超过 \(P\) 的素数生成的平方类群，即所有仅有这些素因子的正平方自由数。每个有限 \(T\) 都包含在某个 \(H(P)\) 中，因此
\[
 a_*=\lim_{P\to\infty}a(H(P)),\qquad b_*=\lim_{P\to\infty}b(H(P)).
\]
两极限均单调递减。以下给出对这两个常数的共同约束，以及在 \(P\) 随 \(N\) 增长时可用的有限界。[多平方类极值的定义与数字构造](several-squareclasses.md)

## 最小二次非剩余的指数

对奇素数 \(p\) 令 \(n(p)\) 为最小正二次非剩余，置 \(\lambda=\limsup_{p\to\infty}\log n(p)/\log p\)。则
\[
                      b_*\ \ge\ a_*\ \ge\ (1+\lambda)/2.                \tag{1}
\]
因而若同禁有限平方类的上指数下确界恰为 \(1/2\)，则对每个 \(\epsilon>0\)，所有充分大奇素数均满足 \(n(p)\le p^\epsilon\)。这正是 Vinogradov 的最小二次非剩余猜想。式 (1) 本身允许 \(\lambda=0\)。[Tao 对该猜想的表述](https://arxiv.org/abs/1410.7073)

固定 \(T\)。若 \(\lambda=0\)，平方根下界由图的最大度 \(O_T(\sqrt N)\) 得到。若 \(\lambda>0\)，任取 \(0<\theta<\lambda\)。有无穷多个奇素数 \(p\) 满足 \(n(p)\ge p^\theta\)，其中无穷多个属于同一模四余类。对这些足够大的 \(p\)，\(T\) 中每个系数的全部素因子都小于 \(n(p)\)，故每个系数在 \(p\) 处均为单位平方，并且是模一切 \(p^k\) 的平方。写 \(t=n(p)\)，字母 \(0,1,\ldots,t-1\) 的所有前向差均为非零模平方。

若该余类为 \(1\bmod 4\)，把这 \(t\) 个字母同时乘以模 \(p\) 的一个非剩余，得到 \(t\) 个点，其每一双向非零差都是非剩余。用 \(p^2\) 进制，低位任选上述字母，高位任选一个模 \(p\) 数字。每份字母块大小 \(pt\)。两个不同的词在首次相异的 \(p\) 进数位若是奇数位，差的赋值为奇数，若是偶数位，除去该位的 \(p\) 幂后为单位非剩余。因此同时避开所有 \(c r^2\)，重复数字块并对任意 \(N\) 取整得到
\[
 a(T)\ge \frac{\log(pt)}{2\log p}\ge(1+\theta)/2 .
\]

若该余类为 \(3\bmod4\)，任取其中 \(m\) 个充分大的不同素数 \(p_i\)，并写 \(t_i=n(p_i)\)。其前向差为模平方，后向差为模非平方。按 Krachun 的有秩数字块，在模 \(p_i^{2e_i}\) 下选 \((p_it_i)^{e_i}\) 个字母，形成 \(t_i^{e_i}\) 层秩，每个非零有向模平方差都使秩严格下降。中国剩余定理把模数与大小分别相乘，秩相加。对合成块用低位优先的秩编码，所得整数的每个正差在某个所用素数幂处不是平方，因此同时排除全部 \(T\)。取 \(e_i=\lfloor V/\log t_i\rfloor,\ V\to\infty\)，得到
\[
 a(T)\ge\frac{m+W}{1+2W},\qquad W=\sum_{i=1}^m\frac{\log p_i}{\log t_i}
       \le \frac{m}{\theta}.
\]
对固定深度的数字块先取词长趋于无穷，可得到全尺度下增长指数；随后才让深度增加。上式的分式随 \(W\) 递减，故 \(a(T)\ge m(1+\theta)/(2m+\theta)\)。令 \(m\to\infty\)，再令 \(\theta\uparrow\lambda\)，即证 (1)。这里只在精选素数处要求 \(T\) 的元素同时为平方。[Krachun，引理 3–5 与式 (2.6)](https://arxiv.org/html/2608.01325v1#S2) [多平方类的秩编码细节](several-squareclasses.md)

同一证明给出更一般的有限场判据。令 \(\mathcal P(P)\) 是使所有素数 \(\ell\le P\) 均为模 \(p\) 单位平方的奇素数 \(p\)。令 \(u(p)\) 是模 \(p\) 最长有序链的长度，要求每个后项减前项是非零平方；当 \(p\equiv1\bmod4\) 时这就是 Paley 图的团数。置
\[
 \kappa=\lim_{P\to\infty}\limsup_{\substack{p\to\infty\\p\in\mathcal P(P)}}
             \frac{\log u(p)}{\log p}.
\]
外层极限依单调性存在，内层素数集由等差数列素数定理为无限集。对任意有限 \(T\)，取固定 \(P\) 包含其全部素因子；上面两种模四情形都可用任一有序链替代连续字母。因此
\[
                 2b_*-1\ \ge\ 2a_*-1\ \ge\ \kappa\ \ge\ \lambda .
\]
最后一式取满足 \(n(p)\ge p^\theta\) 的素数即可。故沿每个固定光滑阈值下完全分裂的素数寻求长链，是比分别寻找长的初始二次剩余区间更宽的途径。

## 同时容许 \(P\) 和 \(N\) 增长

有绝对常数 \(c,C>0\)，对整数 \(P,N\ge2\) 有
\[
 \log\frac{D_{H(P)}(N)}{\sqrt N}
 \ \ge\ c\,\frac{\log N\,\log(2P)}{P}
          -C\left(\log(2P)+\frac{\sqrt P}{\log(2P)}\right).           \tag{2}
\]
特别地，\(a(H(P))\ge\tfrac12+c\log(2P)/P\)。若 \(P=P(N)\to\infty\) 且 \(P\le(\log N)^{2/3}\)，则充分大时 (2) 给
\[
 D_{H(P)}(N)\ \ge\ \sqrt N\exp\!\left(\frac{c}{2}
        \frac{\log N\,\log(2P)}{P}\right).
\]
这里的附加幂指数随 \(P\) 增大可以趋零。

事实上，取 \(M=8\prod_{\ell\le P,\ \ell\ {\rm 奇素数}}\ell\)。Linnik 定理对互素余类 \(1\bmod M\) 给素数 \(p\equiv1\bmod M,\ p\ll M^{C_0}\)，所以 \(\log p\ll P\)。由二次互反律和二的补充定律，每个素数 \(\ell\le P\) 在 \(p\) 处均为单位平方。又 \(p>P\)，因为 \(p\equiv1\bmod M\) 且 \(M\) 大于 \(P\)（也可由所有素数 \(\le P\) 整除 \(M\) 得到）。故 \(0,\ldots,P\) 的前向差全是非零平方；因 \(p\equiv1\bmod4\)，上一节的双向非剩余数字块可取 \(t=P+1\)。[Heath-Brown，定理 1 及其对 Linnik 定理的表述](https://ora.ox.ac.uk/objects/uuid%3Ab63b8b4f-ad21-4de4-a86b-c82fdfc87997/files/m23439806c997d19e6ad333ac00b75a12)

把 \(k=\lfloor\log N/(2\log p)\rfloor\) 个完整低位块与一个任意的最高位 \(H(P)\)-合法集拼接，最高位宽为 \(R=\lfloor N/p^{2k}\rfloor\)。若低位相异，其 \(p\) 处证书仍有效；低位相同时正差为最高位差的 \(p^{2k}\) 倍。因 \(p\) 与全部系数互素，这给
\[
 D_{H(P)}(N)\ge (pt)^k D_{H(P)}(R).
\]
写 \(B_P=\sum_{c\in H(P)}c^{-1/2}=\prod_{\ell\le P}(1+\ell^{-1/2})\)。任一宽 \(R\) 的点的禁邻点数至多 \(2\sqrt R\, B_P\)，所以贪心给 \(D_{H(P)}(R)\ge\sqrt R/(3B_P)\)，对 \(R=1\) 也有效。从 \(R\ge N/(2p^{2k})\) 得 \(D_{H(P)}(N)\ge\sqrt N\, t^k/(3\sqrt2 B_P)\)。Chebyshev 素数计数上界经分部求和给 \(\log B_P\le\sum_{\ell\le P}\ell^{-1/2}\ll\sqrt P/\log(2P)\)。结合 \(k\ge\log N/(2\log p)-1\) 与 \(t=P+1\)，即得 (2)。最高位这一步避免为不完整数字块支付 \(p\) 量级的损失。

式 (1)、(2) 都没有给出 \(b_*\le a(\{1\})\) 或 \(b_*\le3/4\)。要由连续字母路线得出 \(b_*>1/2\)，还需证明 \(\lambda>0\)，而 Vinogradov 的猜想恰给出 \(\lambda=0\)。有序链路线只需 \(\kappa>0\)，本文也未得到这个不等式。在 (2) 中，下界随 \(P\) 的衰减是不能据此断言严格不等式的原因。
