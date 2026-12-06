# 未检测平方的根迫近有界分母有理数

设 \(t=\prod_{i=1}^k p_i>1\) 为奇平方自由数，\(1\le H<t\)，\(Q=\lceil2t/H\rceil\)。记 \(M(t,H)\) 为模 \(t\) 下没有 \(1\le r\le H\) 的根的**非零平方**个数。则有绝对常数 \(C\) 使
\[
                  M(t,H)\le t\,\left(\frac{C Q^2}{k}\right)^k .       \tag{1}
\]
当 \(H/t\) 固定时，这从全部 \(t\) 个余类中节省了 \(k^k\exp(-O(k))\) 的因子。若 \(k\log k=(1-o(1))\log t\) 且 \(Q=k^{o(1)}\)，未检测的模平方至多有 \(t^{o(1)}\) 个。这里允许 \(H\) 远小于 \(t/2\)。

## 哪些根可以避开一段弧

取模平方 \(d\ne0\) 的任一根 \(r\)，写 \(e_i=t/p_i\)，取 \(c_i\) 为 \(2r e_i^{-1}\bmod p_i\) 的绝对值最小代表的绝对值，并令 \(\alpha_i=c_i/p_i\in[0,1/2]\)。中国剩余定理允许各局部根独立取正负。因此，把整数根除以 \(t\) 后，在圆周 \(\mathbb R/\mathbb Z\) 上的全体根形如
\[
               x_0+\Big\{\sum_{i\in J}\alpha_i:J\subseteq\{1,\ldots,k\}\Big\}.
\]
这只需对每个坐标定向，使符号翻转增加 \(c_i e_i\bmod t\)。向量 \((c_i)\) 唯一决定 \(d\)，因为 \(4d\equiv(c_i e_i)^2\bmod p_i\)。

**有理逼近引理。** 若这些根都避开 \([0,H/t]\)，则存在分母 \(1\le q_i\le Q\) 的有理数 \(a_i/q_i\in[0,1]\)，使
\[
                     \sum_i|\alpha_i-a_i/q_i|\le3.                    \tag{2}
\]
事实上，抽屉原理应用于 \(0,\alpha_i,\dots,Q\alpha_i\bmod1\)，给出整数 \(a_i,q_i\) 满足 \(|q_i\alpha_i-a_i|\le1/Q\)。按 \(q_i\) 和误差 \(\alpha_i-a_i/q_i\) 的符号分组。在同一组中，只要还有至少 \(q_i\) 项，取其中 \(q_i\) 个分子的前缀和（包括空和），其中两个模 \(q_i\) 相等。取出两者之间的非空子组，其分子之和被 \(q_i\) 整除，项数至多 \(q_i\)。依次取到剩余至多 \(q_i-1\) 项。块内各误差同号，故该块所有坐标一起翻转给出一个长度
\[
            h=\sum_{\text{块内 }i}|\alpha_i-a_i/q_i|\le1/Q
\]
的圆周步长，反向翻转可改变步长的符号。块互不相交，可以选择每块初态，使所有步都正向。若这些步长合计至少 1，依次翻转将走满一周，其经过的根中必有一个在长 \(H/t\) 的指定弧内，因为每个步长都严格小于 \(H/t\)。故完整块的总步长小于 1。固定 \(q\) 后，两种符号的余项合计贡献不超过 \(2(q-1)/(qQ)\)，对 \(q\le Q\) 求和小于 2，即得 (2)。对于 \(d\ne0\)，该根弧不含根和未检测等价。

## 计数及对增长指数的约束

可能的有理中心共有至多 \((Q+1)^2\) 个。对每个指定的中心向量 \((y_i)\)，用指数权上界 (2) 中的格点数。对 \(\lambda=k/3\) 有
\[
 e^{3\lambda}\prod_i\sum_{n=0}^{(p_i-1)/2}e^{-\lambda|n/p_i-y_i|}
    \le e^k\prod_i 2(1+3p_i/k).
\]
最后一步用两侧的几何级数。将 \(p_i\) 递增排序，则 \(p_i\ge i\)，因而
\[
 \prod_i(1+p_i/k)
 =\frac{t}{k^k}\prod_i(1+k/p_i)
 \le\frac{t}{k^k}{2k\choose k}.
\]
合计全部中心，并用向量 \((c_i)\) 对平方的单射关系，得到 (1)。

设 \(B+t\mathbb Z\) 避开 \(1^2,\ldots,H^2\)。在 \(B\) 上连接有非零模平方差的两点，每个点至多有 \(2M(t,H)\) 个邻点。逐次留一点并移去其邻点，可抽到 \(|S|\ge |B|/(1+2M(t,H))\) 个完全模分离的余类。因此在 (1) 后面所述的 \(M(t,H)\le t^{o(1)}\) 情形，\(S\) 保住 \(B\) 的指数。另一个有用的归一化是 \(L=\operatorname{lcm}(1,\ldots,Q)\)。式 (2) 给 \(\sum_i\|L\alpha_i\|_{\mathbb R/\mathbb Z}\le3L\)。取 \(p_i\nmid 2L\) 时，乘 \(4L^2 e_i^{-2}\bmod p_i\) 是点坐标上的双射，使局部平方差成为 \(c_i'^2\)，其中 \(c_i'/p_i=\|L\alpha_i\|\)。这可与对素因子坐标分组的抽取结合。[按坐标分组的证明](short-period-many-primes.md)

更具体地，记 \(a,b\) 为 \(\log_N D(N)\) 的下、上极限，设 \(D(H^2)=H^{2b-o(1)}\)，且在奇平方自由 \(t\asymp H\) 上达到 \(|B|/t\ge D(H^2)H^{-2-o(1)}\)。令 \(\theta=k\log k/\log t\)。由完全模分离集的全尺度放大，\(|S|\le t^{2a-1}\)。另一方面，截断的傅里叶估计给 \(|B|\le\sqrt t\exp(k\log k+O(k))\)。代入 (1) 与贪心抽取得
\[
          2b-\tfrac32-o(1)\ \le\ \theta\
             \le\ 1-2(b-a)+o(1).
\]
这里右界也用了 \(k\log k\le\log t+O(k)\)，由不同素因数的乘积至少为 \(k!\) 得到。若 \(a<b\)，稀疏素因子和几乎达到最大素因子个数的两端都会被排除。整数极值集能否提供这样的周期解仍是单独的问题。[截断傅里叶估计与全尺度放大](short-period-root-orbits.md) · [完整根的有限复核](../../research/short_period_root_orbits.py)

## 区分模 4 余 1 和余 3 的素因子

令 \(h=\#\{p\mid t:p\equiv3\bmod4\}\)，仍记 \(k=\omega(t)\)。对每个截断周期解有
\[
 \log|B|\ \le\ \tfrac12\log t+\log(h!)
     +\tfrac12\sum_{\substack{p\mid t\\p>k^2}}\log(p/k^2)
     +O\big(k\log(2Q)\big).                                           \tag{3}
\]
对完全模分离的集合 \(S\)，还有单独的估计 \(|S|\le e\,h!\sqrt t\)。以下构造给出两式，不需要假设 Ruzsa 的平方根猜想。完全模问题的傅里叶背景见 [Ford 与 Gabdullin](https://arxiv.org/abs/2007.05774)。

在 \(p\equiv1\bmod4\) 的坐标用函数 \(K_p\)，其在零处取 1，在非零平方上取 \(2/(1+\sqrt p)\)，其余取零。未归一化 Fourier 变换的平凡特征值为 \(\sqrt p\)，非平凡特征值为零或 \(2\sqrt p/(1+\sqrt p)\)，这来自二次 Gauss 和。它是偶函数。在 \(p\equiv3\bmod4\) 的坐标用 \(T_p(x)=\#\{r:r^2=x\bmod p\}/\sqrt p\)，其平凡特征值为 \(\sqrt p\)，非平凡特征值为 \(i\) 或 \(-i\)。这是因为非平凡二次 Gauss 和的模为 \(\sqrt p\)，复共轭等于原和的相反数。记 \(V\) 为这 \(h\) 个素数，\(\delta_0\) 为零点指标函数。在它们的乘积上定义
\[
 F(x)=\sum_{A\subseteq V}(h-|A|)!
               \prod_{p\in A}T_p(x_p)\prod_{p\notin A}\delta_0(x_p).
\]
用 \((F(x)+F(-x))/2\) 对称化，并乘上所有 \(p\equiv1\bmod4\) 的 \(K_p(x_p)\)，得到全模核 \(K(x)\)。该核非负，支撑包含于模平方和其相反数的并，且 \(\widehat K(0)\ge\sqrt t\)。

为证所有 Fourier 特征值非负，给定频率，先指定 \(F\) 展开项中用了 \(T_p\) 的平凡频率坐标 \(J\)，提出 \(\prod_{p\in J}\sqrt p\)。令 \(d=h-|J|\)，\(n\) 为非平凡频率坐标总数，有 \(n\le d\)。其余项中，空集对实部贡献 \(d!\)，奇数个非平凡特征值乘积的实部为零，偶数个的贡献取绝对值后至多
\[
   \sum_{\substack{2\le l\le n\\l\ {\rm even}}}{n\choose l}(d-l)!
                 \le d!\sum_{l=2}^\infty 1/l! < d!.
\]
这给出正实部，乘其余非负局部特征值即可。估计核的点值时，设 \(U\subseteq V\) 是 \(x\) 在 \(V\) 中的非零坐标集合。只有 \(A\supseteq U\) 能贡献，故
\[
 K(x)\le e\,h!\prod_{\substack{p\mid t\\x_p\ne0}}\frac2{\sqrt p}.
\]
确切地说，可把其中的 \(h!\) 换成 \((h-|U|)!\)，因为其余坐标合计的系数不超过
\(\sum_{j=0}^{h-|U|}{h-|U|\choose j}(h-|U|-j)!\le e(h-|U|)!\)。

设 \(\mathcal M\) 为未检测的非零平方集合，\(w(d)=\prod_{p:d\bmod p\ne0}2/\sqrt p\)。正半定性给
\[
  \frac{|B|^2}{\sqrt t}\le\sum_{x,y\in B}K(x-y)
      \le e\,h!\,|B|\left(1+2\sum_{d\in\mathcal M}w(d)\right).
\]
对完全模分离的 \(S\)，仅有对角贡献，故得所称完全模上界。对截断问题，以 \(\mathcal F_Q\) 表示分母至多 \(Q\) 的全部上述中心。(2) 允许以 \(\exp(k-\tfrac{k}{3}\sum_i\mathrm{dist}(\alpha_i,\mathcal F_Q))\) 主化每个未检测平方的指示。局部 \(c_i=0\) 的权为 1，对 \(c_i\ne0\) 先对所有有理中心求和再用两侧几何级数。因此
\[
    \sum_{d\in\mathcal M}w(d)
       \le e^k\prod_{p\mid t}
       \left(1+C Q^2\left(\frac1{\sqrt p}+\frac{\sqrt p}{k}\right)\right).
\]
各因子的对数至多 \(\max(0,\log(\sqrt p/k))+O(\log(2Q))\)，即得 (3)。[共同 Fourier 频率的加权估计](truncated-square-positive-kernels.md)

在 \(t\asymp H\) 的峰值密度上，(3) 无条件要求
\[
             \log(h!)+\tfrac12\sum_{p\mid t,\ p>k^2}\log(p/k^2)
                       \ge (2b-\tfrac32-o(1))\log t .
\]
因此，如果大于 \(k^2\) 的素因子只贡献 \(o(\log t)\) 的额外对数，例如最大素因子至多为 \(k^{2+o(1)}\)，模 4 余 3 的素因子本身就必须至少有 \((2b-3/2-o(1))\log t/\log\log t\) 个。这是对实际截断周期模型的限制，独立于 \(a=b\) 是否成立。

**完全模平方情形的两个补充。** 若 \(h\) 奇，记 \(p_*=\min V\)。在 \(F\) 的定义中只保留 \(|A|\equiv h\bmod2\) 的项。在给定 \(J\) 的特征值检验中，若 \(h-|J|\) 偶，正实部的上述估计照用；若为奇，每一项含奇数个非平凡局部特征值，实部全为零。平凡特征值仍至少为 \(\sqrt t\)，且每一项的 \(A\) 非空，使零点值至多 \(e\,h!/\sqrt{p_*}\)。这给 \(r(t)\le e\,h!\sqrt{t/p_*}\)。Ford–Gabdullin 的定理 1.1 也有最小余 3 素因子的节省，其表述中的组合因子使用所有素因子的个数。[原文定理 1.1](https://arxiv.org/pdf/2007.05774#page=2)

当 \(h\le3\) 时可以直接取到 \(r(t)\le\sqrt t\)，允许任意多个余 1 素因子。对 \(h=0\) 已有余 1 的核。只需在余 3 部分 \(v=\prod_{p\in V}p\) 构造支撑于有向平方的非负核 \(U\)，其 Fourier 变换实部非负且满足 \(\widehat U(0)\ge\sqrt v\,U(0)\)，再对称化并乘余 1 各核。下式中略写的坐标因子均取 \(\delta_0\)：
\[
\begin{array}{c|c}
 h&U\\ \hline
 1&T_1\\
 2&T_1T_2+\delta_0\otimes\delta_0\\
 3&T_1T_2T_3+T_1+T_2+T_3 .
\end{array}
\]
当 \(h=2\)，两个非平凡频率的乘积为 \(\pm1\)，加 1 后实部非负，且 \(\widehat U(0)=\sqrt v+1=\sqrt v\,U(0)\)。当 \(h=3\)，恰有两个非平凡频率时，三重项实部的绝对值是剩下那个平凡频率的 \(\sqrt p\)，其一次项恰补足。三个频率都非平凡则实部为零，其余情形直接非负。令 \(x,y,z\) 为三个素数的平方根，则
\[
      \widehat U(0)-\sqrt v\,U(0)
        =xyz+x+y+z-1-xy-yz-zx=(x-1)(y-1)(z-1)\ge0 .
\]
这证明了所述有限范围，并且只依赖对实际独立集的二次型不等式。
