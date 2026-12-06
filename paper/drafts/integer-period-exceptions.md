# 哪些整数周期无法承载原极值集的增长指数

令 \(I_X=[0,X)\cap\mathbb Z\)，\(D(X)\) 为其中无正平方差集合的最大大小。给 \(m\in[X,2X)\) 与整数 \(K\ge1\)，在周期提升 \(B+m\mathbb Z\) 中禁止所有距离 \(1\le r^2\le Km\)。令 \(\operatorname{sf}(m)\) 为唯一使 \(m/\operatorname{sf}(m)\) 为整数平方的正平方自由整数。

**定理。** 假设 \(\log(2K)\log\log X=o(\log X)\)。存在 \(L_X=\exp(O(\log(2K)\log\log X))=X^{o(1)}\)，使下列结论同时对每个无平方差集 \(E\subset I_X\) 成立。

1. 若 \(\operatorname{sf}(m)\le K\)，周期 \(m\) 连一个点也不能放。反之，若 \(\operatorname{sf}(m)>K\)，任一单点的周期提升均合法。
2. 在其余周期中，除至多 \(O_A(\sqrt{KX}/(\log\log X)^A)\) 个以外，每个 \(m\) 都能从 \(E\) 中保留至少 \(|E|/L_X\) 个原点，构成合法的周期提升。这里 \(A>0\) 任意固定，例外集合与 \(E\) 无关。所留子集可以依赖 \(m\)。

第一项等价于检验两个相同余类之间的距离。若 \(m=u v^2\)、\(u\) 平方自由，那么最小的正平方倍数是 \(u m=(uv)^2\)。第二项估计**已经扣除**第一项的全部周期。若 \(K\to\infty\)，第一项周期数渐近为
\[
       \frac{12(\sqrt2-1)}{\pi^2}\sqrt{KX}.
\]
对平方自由 \(u\le K\) 求和，每项计数为 \((\sqrt2-1)\sqrt{X/u}+O(1)\)；再用 \(\sum_{u\le K}\mu^2(u)/\sqrt u\sim(12/\pi^2)\sqrt K\)。故在自然的 \(\sqrt{KX}\) 量级上，能解释几乎全部失败的周期。

例如 \(m=75\) 时，\(\{0,2,5\}+75\mathbb Z\) 避开了前 \(\lfloor\sqrt{150}\rfloor=12\) 个正平方。但当 \(K\) 从 2 增至 3，每个点与第三个周期副本都恰相差 \(225=15^2\)。整数程序核对了 16,000 对周期与截断参数，并对下面的基本对称多项式比较了 21,420 个系数递推。[整数核验](../../work/check_integer_period_exceptions.py)

## 加权估计少数二次特征

取 \(Y=(\log(3X))^{100}\)。令 \(\mathcal L\) 为 \([Y/2,Y]\) 中所有 \(1\bmod4\) 的素数，\(T=|\mathcal L|\asymp Y/\log Y\)。对平方自由的 \(1<d\le2KX\)，如果 \(\ell\in\mathcal L\) 中满足 \((d/\ell)=-1\) 的少于 \(T/4\)，将 \(d\) 放入 \(\mathcal E\)。有
\[
             \sum_{d\in\mathcal E}\frac{\tau(d)}{\sqrt d}
                   \ll_A(\log Y)^{-A}.                              \tag{1}
\]
这里 \(\tau\) 是正因子数函数。因为 \(2KX\le X^2\) 对充分大 \(X\) 成立，任一 \(d\) 在 \(\mathcal L\) 中只有 \(O(\log X/\log Y)=o(T)\) 个素因子。故对坏 \(d\) 有 \(\sum_{\ell\in\mathcal L}(d/\ell)\ge T/3\)。

先固定 \(B>0\)。当 \(1<d\le(\log Y)^B\) 时，Siegel–Walfisz 定理应用到模 \(4d\)（需要时用 \(8d\)）的单位类，得负号所占比例为 \(1/2+o_B(1)\)。事实上与 \(d>1\) 对应的实本原特征来自实二次域，与模四非平凡特征不同，故在 \(1\bmod4\) 的单位类上仍非主特征。这个范围内无例外。[Siegel–Walfisz 定理及其模数范围](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

当 \(d\le\sqrt Y\) 时，以 \(\mathcal L\) 的示性函数为系数，应用普通乘法大筛于各个 \(d\) 给出的互异本原二次特征，导子至多 \(4\sqrt Y\)。角色和的平方和为 \(O((Y+(4\sqrt Y)^2)T)=O(YT)\)。故这一范围总共只有 \(O(Y/T)=O(\log Y)\) 个坏 \(d\)。用 \(\tau(d)\ll d^{1/8}\)，其中大于 \((\log Y)^B\) 的坏 \(d\) 对 (1) 的贡献至多 \(O((\log Y)^{1-3B/8})\)。[普通乘法大筛，Heath-Brown 原文开头](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf)

最后考虑 \([D,2D]\)，其中 \(\sqrt Y\le D\le2KX\)。令 \(r=\lceil\log D/\log Y\rceil\)。对坏 \(d\)，将 \((d/\ell)\in\{-1,0,1\}\) 的第 \(j\) 个基本对称多项式记为 \(e_j\)，非零符号数为 \(n\)，符号和为 \(S\ge T/3\)。对生成多项式 \((1+z)^{(n+S)/2}(1-z)^{(n-S)/2}\) 求导，得
\[
     (j+1)e_{j+1}=S e_j-(n-j+1)e_{j-1},\qquad e_0=1,\quad e_1=S.
\]
由 \(r\ll\log X/\log Y=o(T)\)，有 \(r\le S^2/(4n)\)。归纳给 \(e_j\ge (S/(2j))e_{j-1}>0\) 对 \(1\le j\le r\) 成立，因而 \(e_r\ge(T/6)^r/r!\)。

将 \(e_r\) 写成对 \(r\) 个不同 \(\ell\) 的乘积 \(b\) 求和，\(b\) 为奇平方自由，\(b\le Y^r\)。若 \(d\) 为奇数，由平方互反有 \((d/b)=(b/d)\)；若 \(d=2d'\) 为偶数，系数只需乘 \((2/b)\)，再对奇平方自由 \(d'\) 求和。Heath-Brown 二次大筛的两边参数至多为 \(2D,Y^r\)，系数平方和至多 \(\binom Tr\)。由上述下界、\(r!\le r^r\) 及 \(Y^r\ge D\) 得
\[
 |\mathcal E\cap[D,2D]|
   \ll_\epsilon (2D Y^r)^\epsilon (2D+Y^r)
                           (36r/T)^r
   \ll_\epsilon D^{4\epsilon}(C r\log Y)^r .
\]
最后用到了 \(Y^r\le DY\le D^3\)。又 \(r\le3\log D/\log Y\)，且 \(\log(Cr\log Y)\le (1+o(1))\log\log X\)。因 \(\log Y=(100+o(1))\log\log X\)，固定 \(\epsilon=1/100\) 即见坏数为 \(O(D^{1/5})\)。该区间对 (1) 最多贡献 \(O(D^{1/5+1/8-1/2})\)。二进求和并取充分大的 \(B=B(A)\)，即得 (1)。[Heath-Brown，定理 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf)

## 从字符例外转回物理周期

写 \(m=u v^2\)、\(a=\operatorname{sf}(k)\)。若某个 \(1\le k\le K\) 使 \(d=\operatorname{sf}(km)\in\mathcal E\)，则
\[
             u=\operatorname{sf}(ad)=ad/\gcd(a,d)^2 .
\]
对一个给定 \(d\)，每个可能的 \(a\le K\) 对应至多 \(\sqrt{2X/u}\) 个 \(m\)。求和时使用
\[
 \sum_{\substack{a\le K\\a\ {\rm 平方自由}}}
       \frac{\gcd(a,d)}{\sqrt{ad}}
 \le \frac1{\sqrt d}\sum_{j\mid d}j
          \sum_{\substack{a\le K\\j\mid a}}\frac1{\sqrt a}
 \le 2\sqrt K\,\frac{\tau(d)}{\sqrt d}.
\]
所以所有这些周期的总数由 (1) 控制在第二项的误差内。如果有 \(d=1\)，恰是前述 \(u\le K\) 的内部平方倍数障碍。

对其余每个周期，每个 \(k\le K\) 至少有 \(T/4\) 个 \(\ell\) 使 \((\operatorname{sf}(km)/\ell)=-1\)。从中再去掉整除 \(km\) 的素数，损失至多 \(O(\log X/\log Y)=o(T)\)。剩下的至少 \(T/5\) 个素数都使 \(km\) 成为非平方剩余。独立均匀抽 \(h=\lceil10\log(2K)\rceil\) 个 \(\ell\)，某个 \(k\) 被完全漏掉的概率至多 \(K(4/5)^h<1\)。故可为这个 \(m\) 选出一组素数，使其不同成员的乘积 \(Q\le Y^h=:L_X\) 排除所有 \(km\)。在 \(E\) 的最重模 \(Q\) 类中取 \(B\)。若两个周期副本相距正平方 \(r^2\le Km\)，必有 \(r^2=x-y+km,\ x,y\in B,\ 0\le k\le K\)。当 \(k=0\) 由 \(E\) 自身排除，其余因 \(r^2\equiv km\bmod Q\) 而被排除。

因 \(K=X^{o(1)}\)，从 \(X\) 到 \(Km\) 的宽度比仍只有 \(X^{o(1)}\)。本定理控制的是整数周期的失败数量。若改进每次亚幂宽度放大后的保留率，使归一化误差沿整条增长链可求和，那么从同一条周期路线也能比较两个增长指数。[阈值末端与误差累积](periods-at-a-downcrossing.md) · [用 Gallagher 定理进一步压低额外例外数](integer-periods-gallagher.md) · [同一子集服务多数素数的版本](prime-period-hosts.md) · [素数宿主的亚幂例外数](prime-period-exceptional-hosts.md) · [预先指定素数时的限制](prime-period-fixed-host.md)
