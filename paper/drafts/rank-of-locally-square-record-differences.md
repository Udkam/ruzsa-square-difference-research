# 纪录尺度上共同局部平方差的平方类秩

记 \(D(N)\) 为 \(I_N=[0,N)\cap\mathbb Z\) 内的无正平方差容量，
令 \(A\subset I_N\)，\(M=|A|\)。把正有理数模有理平方所得的群
记为 \(V_\infty\)，即以素数赋值奇偶为坐标的二元向量空间。
下文的计数对任意整数点集成立。将它与纪录尺度上的联合局部平方
下界合用，可以排除只用少量乘法生成元提升多数局部平方差的方案。
[联合局部平方下界](sector-kernels-for-joint-prime-square-bias.md)

## 每个端点的低秩上界

对一个秩为 \(r\) 的子空间 \(V\subseteq V_\infty\)，取 \(r\) 个
主元素数坐标组成 \(P\)，使 \(V\to\mathbb F_2^P\) 的投影单射。
这样的 \(P\) 可对一个基的坐标矩阵作高斯消元得到。每个类的
正平方自由代表 \(h\) 被它在 \(P\) 中所有奇赋值素数的乘积整除，
而这些素数的子集可以唯一识别该类。因此

\[
\begin{aligned}
 B(N,V)&=\#\{1\le d\le N:[d]\in V\}\\
  &=\sum_{\substack{h\text{ 平方自由}\\[h]\in V}}
           \left\lfloor\sqrt{N/h}\right\rfloor\\
  &\le \sum_{P'\subseteq P}
             \left\lfloor\sqrt{N/\textstyle\prod_{p\in P'}p}\right\rfloor.
                                                        \tag{1}
\end{aligned}
\]

对 \(1/2\le s<1\)，先在 \(h\le N\) 的项上用
\(\sqrt{N/h}\le (N/h)^s\)，再按同一主元投影求和，有

\[
 B(N,V)\le N^s\prod_{p\in P}(1+p^{-s})
       \le N^s\exp\bigl(O_s(r^{1-s})\bigr).               \tag{2}
\]

这一步只需第 \(j\) 个最小主元素数至少为 \(j+1\)。若用
Chebyshev 素数计数上界，则 \(p_j\gg j\log(2j)\)，从而

\[
 B(N,V)\le
 N^s\exp\left(C\,\frac{r^{1-s}}{(\log(2r))^s}\right)
 \qquad(r\ge1),                                         \tag{3}
\]

其中 \(C\) 在 \(s\) 的任意固定紧区间
\([s_0,s_1]\subseteq[1/2,1)\) 内一致。把和在 \(j=\lfloor\sqrt r\rfloor\)
处分段，前段为 \(O(r^{(1-s)/2})\)，后段可以先提出
\((\log r)^{-s}\) 再求和，即得此界。秩零时 (1) 直接给出平方数的计数。

固定 \(x\in A\) 后，符合 \(y>x\) 且 \([y-x]\in V\) 的邻点数
至多 \(B(N,V)\)，因为每个差确定唯一的 \(y\)。因此给**每个**
端点 \(x\) 一个自选秩至多 \(r\) 的空间 \(V_x\)，即使它们可在看完
整份 \(A\) 后才选，满足 \([y-x]\in V_x\) 的全部有序点对仍至多有
\(M N^s\exp(O_s(r^{1-s}))\) 个。允许每点有 \(J\) 个空间组成的
菜单时，右端增加一个 \(J\) 因子。

## 应用于共同局部平方的真实整数差

取 \(3/4<\beta<1\)，令 \(N\) 为 \(D(N)/N^\beta\) 的左纪录，
且 \(A\) 是当时的一份真极值集。则 \(M\ge N^\beta\)。设
\(\mathcal E\) 是至少 \(g(N)M^2\) 个有序正差点对组成的集合，
\(g(N)=N^{-o(1)}\)。可以取 \(\mathcal E\) 为满足一批共同局部平方
条件的宏观点对，每个差仍是普通非平方。

固定 \(0<a<1/(1-\beta)\)，取
\(\max(1/2,1-1/a)<s<\beta\)。若每个 \(V_x\) 的秩至多
\((\log N)^a\)，则 (2) 说明这项逐端点处置最多覆盖
\(M^2N^{s-\beta+o(1)}\) 个点对。因此它覆盖的比例在
\(\mathcal E\) 内趋零。若允许 \(J=N^\eta\) 个空间，
且 \(0\le\eta<\beta-s\)，同样成立。特别地，\(\mathcal E\) 中保留
任何固定正比例的点对后，实际差的平方类秩仍大于 \((\log N)^a\)。
对 \(\beta\) 趋近现有下界 \(0.758076425\) 的情形，
对数秩指数 \(1/(1-\beta)\) 约为 \(4.13\)。
[全尺度放大下界](nested-interval-amplification.md)

当 \(g(N)\) 有固定正下界时，还可用 (3) 取到端点精度。令
\(L=\log N\)，\(s=\beta-1/\log L\) 和
\(R=c_\beta L^{1/(1-\beta)}/\log L\)。若 \(r\le R\)，(3) 中的指数
余项至多为 \(C_\beta c_\beta^{1-s}L/\log L\)。这是因为
\((1-s)/(1-\beta)=1+1/((1-\beta)\log L)\)，而
\((\log L)^{1-s}(\log L)^s=\log L\)。将 \(c_\beta\) 取小即有

\[
 B(N,V)\le N^\beta\exp\bigl(-L/(2\log L)\bigr)
 \qquad(\dim V\le R).
                                                        \tag{4}
\]

因此在固定正比例的共同局部平方信号中，这一秩以下的逐端点处置
仍遗漏 \(\gg M^2\) 个点对。遗漏图的最大度至多 \(M-1\)，所以至少
有 \(\gg M\) 条端点互异的遗漏边。若只计不同平方类，不限定线性
生成方式，那么覆盖 \(\lambda M^2\) 个点对至少需要
\(\lambda^2 M^2/(4N)\) 个类。确实 \(k\) 个不同平方自由代表按
大小排序，第 \(j\) 个至少为 \(j\)，故至多产生
\(\sqrt N\sum_{j\le k}j^{-1/2}\le2\sqrt{Nk}\) 个整数差。

## 乘法校正的总素因子规模

假设每个差可选一个正有理数乘以它，所有校正因子都由同一个有限
乘法生成表给出。一个差能被校正成有理平方，当且仅当它的平方类
在生成表的平方类线性包内。若该表中出现奇赋值的不同素数乘积
\(P_{\mathrm{corr}}\le N^C\)，线性包的秩至多
\(O_C(\log N/\log\log N)\)，因为 \(r\) 个不同素数的积至少为
\((r+1)!\)。由 (2) 取 \(s=1/2\)，即使每个点都可选取自己的
此类生成表，能校正的点对至多为
\(M^2N^{1/2-\beta+o(1)}\)。若一份生成表要处理固定正比例的
共同局部平方点对，(4) 和相同的阶乘估计强制
\(\log P_{\mathrm{corr}}\gg_\beta(\log N)^{1/(1-\beta)}\)。

这限制了对原差逐对乘上校正因子的做法。真平方的有符号核通过
加性 Fourier 变换作用于成批点对，仍需要另外分析。这里也没有
将局部平方信号转成可以重复放大的真实区间容量。

## 模数超过原区间，局部平方仍有近满匹配

以下仍在 \(\beta>3/4\) 的左纪录上取 \(A\) 为精确极值集，
记 \(\kappa=2\beta-3/2>0\)。取任意奇平方自由整数 \(q\ge3\)，
令 \(K_q(d)\) 指示 \(d\) 是模 \(q\) 的单位平方。定义

\[
 \rho_q=\prod_{p\mid q}\frac{p-1}{2p},\qquad
 E_q=\prod_{p\mid q}\left(1+\frac{p^{-\kappa}}{1-p^{-1/2}}\right)-1,
 \qquad
 \varepsilon_q=2^\beta E_q+
       \frac{6^{\omega(q)}(N^{3/4}+\sqrt q)}{M}.
\]

对任意 \(B,C\subset A\)，令 \(b=|B|/M,\ c=|C|/M\)，则

\[
 \left|M^{-2}\sum_{x\in B,\ y\in C}K_q(y-x)-\rho_qbc\right|
       \le \rho_q\sqrt{bc}\,\varepsilon_q.              \tag{5}
\]

**证明。** 对 \(s\mid q\)，令 \(\mu_{B,s}(r)\) 为 \(B\) 在
余类 \(r\bmod s\) 的点数除以 \(M\)，总质量为 \(b\)。若
\(s\le\sqrt N\)，一个模 \(s\) 余类可拆为 \(s\) 个模 \(s^2\)
的余类。减去各自首项并除以平方 \(s^2\) 保持无平方差性。由
纪录条件 \(D(L)\le M(L/N)^\beta\) 得
\(\|\mu_{B,s}\|_\infty\le 2^\beta s^{1-2\beta}\)。
当 \(s>\sqrt N\) 时，直接按格点数估计
\(\|\mu_{B,s}\|_\infty\le(N/s+1)/M\)，即使 \(s>N\) 也成立。
记 \(F_{B,s}(k)=\sum_r\mu_{B,s}(r)e^{2\pi i kr/s}\)。
加法特征正交性给
\(\sum_{k\bmod s}|F_{B,s}(k)|^2\le s b\|\mu_{B,s}\|_\infty\)，
对 \(C\) 同理。

在每个奇素数 \(p\) 上，
\(2K_p(t)=\mathbf 1_{t\ne0}+\chi_p(t)\)，其中 \(\chi_p\) 为
二次特征。非零频率的归一化系数绝对值至多
\((1+\sqrt p)/(2p)\)，零频为 \((p-1)/(2p)\)。
确实，对 \(h\ne0\)，将 \(t\ne0\) 送到 \((t+h)/t\) 是
通往 \(\mathbb F_p\setminus\{1\}\) 的双射，故
\(\sum_t\chi_p(t+h)\chi_p(t)=-1\)。\(h=0\) 时此和为 \(p-1\)。
展开 Gauss 和模长平方、按 \(h\) 分组可得非零频率上的
Gauss 和模长正好为 \(\sqrt p\)。CRT 给出模 \(q\) 的系数
是逐素数系数的乘积。导子恰为 \(s\) 的系数因此至多是
\(\rho_qs^{-1/2}C_s\)，其中 \(C_s=\prod_{p\mid s}(1-p^{-1/2})^{-1}\)。

在点对计数中，零频贡献正好为 \(\rho_qbc\)。每种非平凡导子
对应模 \(s\) 的本原频率。Cauchy–Schwarz 和上述 Parseval 界
给小导子 \(1<s\le\sqrt N\) 的贡献总和至多
\[
 \rho_q\sqrt{bc}\,2^\beta
       \sum_{\substack{s\mid q\\1<s\le\sqrt N}}s^{-\kappa}C_s
 \le \rho_q\sqrt{bc}\,2^\beta E_q.
\]
大导子 \(s>\sqrt N\) 的单项贡献至多
\(\rho_q\sqrt{bc}(N+s)s^{-1/2}C_s/M\)。
这里 \(N/\sqrt s\le N^{3/4}\)，\(\sqrt s\le\sqrt q\)，
且 \(C_s\le3^{\omega(q)}\)，导子数至多 \(2^{\omega(q)}\)，
求和即得 (5)。小导子的部分也见此前的模平方估计。
[原有小导子界](record-scales.md#纪录尺度上多个奇素数的联合平方性)

**可用尺度。** 任取固定 \(\delta>0\)，若 \(q\le N^{2\beta-\delta}\)
且 \(E_q\to0\)，则 \(\varepsilon_q\to0\)。
确实 \((\omega(q)+1)!\le q\) 给出 \(6^{\omega(q)}=N^{o(1)}\)，
而 \(M\ge N^\beta\)。要构造超出原区间的模数，
给定 \(1<\lambda<2\beta\)，取
\(a_0>1/\kappa\) 和 \(P=(\log N)^{a_0}\)。
取 \(r=\lfloor\lambda\log N/(a_0\log\log N)\rfloor\) 枚不同素数，
每枚位于 \([P,C_0P]\)，其中 \(C_0>1\) 是足够大的绝对常数。
素数的存在只需 Chebyshev 双边界
\(c_1z/\log z\le\pi(z)\le c_2z/\log z\)。
下界由 \(\binom{2m}{m}\ge4^m/(2m+1)\) 及
每枚素数对二项式的贡献至多 \(2m\) 得出。
上界可先由区间 \((m,2m]\) 的每枚素数整除该二项式，
按二进区间相加得 \(\sum_{p\le z}\log p=O(z)\)，
再将 \(p\le\sqrt z\) 的素数单独计数。于是
\(\pi(C_0P)-\pi(P)\gg P/\log P\)，而 \(a_0>1\)，足以选取
所需素数。它们的乘积 \(q=N^{\lambda+o(1)}>N\)，并满足

\[
 \rho_q=(1-o(1))2^{-r}=N^{-o(1)},\qquad
 E_q=O(r P^{-\kappa})=o(1),\qquad
 \frac{6^r(N^{3/4}+\sqrt q)}{M}
       \le N^{\max(3/4,\lambda/2)-\beta+o(1)}=o(1).
\]

最后一项用了 \(M\ge N^\beta\) 和 \(r=o(\log N)\)。
因此 (5) 在这类模数上给出相对混合，即使从整数区间到
模 \(q\) 的投影早已单射。每个单位平方差在所有 \(p\mid q\)
关联的 \(\mathbb Q_p\) 中也是平方。确实，在奇素数处从
非零根开始，利用 \(2x\) 可逆可逐位提升平方根。

**真极值上的匹配。** 取 \(X,Y\) 分别为 \(A\) 最左、最右的
\(\lfloor M/4\rfloor\) 个点。它们相距至少
\(2^{-1/\beta}N-1\)，因为从 \(X\) 的末点到 \(Y\) 的首点之间的
闭区间含至少 \(M/2\) 个 \(A\) 点。对每个 \(x\in X\) 可任意
指定一个秩至多 \((\log N)^a\) 的空间 \(V_x\)，其中
\(0<a<1/(1-\beta)\)。对 \(x\in X,\ y\in Y\)，在
\(K_q(y-x)=1\) 且 \([y-x]\notin V_x\) 时连边。
按 (2) 取相同的 \(s<\beta\)，每个左端点至多因秩条件失去
\(U_N=N^s\exp(O_s((\log N)^{a(1-s)}))\) 个原邻点。

只要 \(B\subset X,\ C\subset Y\) 各至少有
\[
 h_N=\left\lceil
       \max\{1,\,2\varepsilon_qM,\,4U_N/\rho_q\}
       \right\rceil
       =o(M)
\]
个点，(5) 先给 \(\rho_q|B||C|/2\) 条模平方边，
秩条件至多去掉 \(|B|U_N\) 条，故仍有边。
任一极大匹配的闲置两侧间无边，两侧初始大小相等，
所以该匹配至少有 \(\lfloor M/4\rfloor-h_N\) 条边。
每条边都是所有指定局部域中的平方，却是普通整数中的非平方。
这个结论对每份真实极值集、任意事后选择的这些低秩空间，以及
上述长度区间中任取的 \(r\) 枚素数成立。

## 有限整数核验

在素数 \(2,3,5,7,11\) 的五个坐标上遍历全部 374 个二元子空间，
对每个空间的每组可用主元坐标和六个 \(N\) 核对 (1)。
共通过 8,652 次精确整数计数。下列代码可独立重跑。

~~~python
from itertools import combinations
from math import isqrt, prod

primes = (2, 3, 5, 7, 11)
spaces = {frozenset({0})}
for _ in primes:
    spaces.update(
        frozenset(space | {v ^ w for v in space})
        for space in tuple(spaces)
        for w in range(32)
    )

checks = 0
for space in spaces:
    rank = len(space).bit_length() - 1
    for pivots in combinations(range(5), rank):
        mask = sum(1 << i for i in pivots)
        if len({v & mask for v in space}) != len(space):
            continue
        reps = [
            (prod(primes[i] for i in range(5) if v >> i & 1),
             prod(primes[i] for i in pivots if v >> i & 1))
            for v in space
        ]
        assert all(h % e == 0 for h, e in reps)
        for limit in (10, 30, 100, 300, 1000, 3000):
            actual = sum(isqrt(limit // h) for h, _ in reps)
            bound = sum(isqrt(limit // e) for _, e in reps)
            direct = sum(
                isqrt(limit // prod(primes[i] for i in subset))
                for size in range(rank + 1)
                for subset in combinations(pivots, size)
            )
            assert actual <= bound == direct
            checks += 1
assert (len(spaces), checks) == (374, 8652)
~~~

对 (5) 的有限复算另取 \(N\in\{6,15,30,84,150\}\)，
模数 \(q\in\{3,15,105,1001,15015\}\)，每组用种子 1177
抽取八份 \(A,B,C\)。先用有理数逐项展开
\(K_q/\rho_q=\prod_{p\mid q}(1+(K_p/\rho_p-1))\)，再用直接
余类占用计算检查各项 Parseval 上界。共检查 1,960 个导子项，
其中 1,696 个导子大于 \(\sqrt N\)，并核对了直接整数单位平方计数
与这组导子项的精确和。样本用于检验有限展开和大导子的格点估计。
