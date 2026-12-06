# 从指定集合的原位置抽取可作多次反射的子集

令 \(I_n=[0,n)\cap\mathbb Z\)，\(D(n)\) 为其中无正平方差集的最大基数。对任意整数 \(K\)，本文的反射为 \(x\mapsto K-x\)，几何中心是 \(K/2\)。记 \(\mathrm{QR}(q)=\{t^2\bmod q:t\in\mathbb Z\}\)，包括零及非单位平方。所有对数取自然对数。

## 定理与模数大小

固定 \(0<\delta\le1/2\)。对所有充分大的 \(n\)、所有 \(A\subseteq I_n\) 满足 \(|A|\ge n^{1/2+\delta}\)，以及任意 \(1\le k\le n^{\delta/4}\) 个整数 \(K_1,\ldots,K_k\)，存在奇平方自由模数 \(q\) 和模 \(q\) 的余类 \(r\)，使
\[
 \begin{split}
 q&\le(\log n)^{C_\delta J},\qquad
 C_\delta=2+4/\delta,\qquad J=\left\lceil\frac{\log(4k)}{\log(8/7)}\right\rceil,\\
 B&=\{x\in A:x\equiv r\bmod q\},\qquad |B|\ge |A|/(2q),\\
 &\hspace{12mm}\pm(K_i-2r)\bmod q\ \notin\mathrm{QR}(q)\quad(1\le i\le k).
 \end{split}                                                               \tag{1}
\]
中心大小不受限制，允许重合。若给定的 \(A\) 无正平方差，则 \(B\cup(K_i-B)\) 对每个 \(i\) 分别无正平方差。确实，两份各自保持无平方差性，跨份有向差为 \(K_i-x-y\equiv K_i-2r\bmod q\)，两个方向均已排除，零也已排除。因此每个并的基数都是 \(2|B|\)。不同反射像之间的点对不包含在这个断言中。

特别地，若 \(\log(2k)\log\log(3k)=o(\log n)\)，则 \(q=n^{o(1)}\)。为核对这个推论，将 \(\log(2k)\) 同 \(\sqrt{\log n}\) 比较。较小时 \(\log(2k)\log\log n=o(\log n)\)，较大时 \(\log\log(3k)\ge(\log\log n)/2\)。故两种情况下都有 \(J\log\log n=o(\log n)\) 且最终 \(k\le n^{\delta/4}\)。对于任何预先指定的区间精确极值集 \(A\)，可由此保留原位置上的 \(D(n)n^{-o(1)}\) 个点。应用时取固定的 \(\delta>0\) 使 \(D(n)\ge n^{1/2+\delta}\) 即可，已有初等平方差构造足以给出这样的 \(\delta\)。[区间极值的下界及其来源](square-difference-exponent.md)

## 一个中心的例外位置

从式 (1) 的余类证书推出无平方差、不交及并集点数 \(2|B|\) 的有限步骤，已由 Lean 内核核对。声明对所有有限中心同时使用同一个 \(B\)。下文给出能找到大余类的解析证明。[Lean 定理 \(\mathtt{inplace\_residue\_reflections}\)](../../MathlibResearch/SquareSumMasks.lean#L92)

固定 \(C>1\)，设 \(z=(\log n)^C\)，取 \(\mathcal P=\{p:z/2<p\le z,\ p\equiv1\bmod4\}\)，记 \(P=|\mathcal P|\)。模四的素数定理给 \(P\asymp z/\log z\)。设
\[
 j=\left\lfloor\frac{\log n}{2\log z}\right\rfloor,\qquad
 \mathcal D=\Big\{\prod_{p\in S}p:S\subseteq\mathcal P,\ |S|=j\Big\},\qquad
 T=\binom Pj .
\]
对充分大的 \(n\)，有 \(j\to\infty,\ j=o(P)\)。唯一分解给 \(|\mathcal D|=T\)。每个 \(d\in\mathcal D\) 满足
\[
 n^{1/2-o(1)}\le (z/2)^j\le d\le z^j\le \sqrt n,\qquad
 T\ge(P/j)^j\ge n^{\,1/2-1/(2C)-o(1)}.                                  \tag{2}
\]
最后一步用 \(\log P=C\log\log n-\log\log\log n+O_C(1)\)，以及
\(\log j=\log\log n-\log\log\log n+O_C(1)\)。下文所有 \(o(1)\) 只依赖于固定的 \(C\)。

对整数 \(K\) 及位置 \(x\in I_n\)，考察 Legendre 符号 \(\chi_p(K-2x)\)，\(p\in\mathcal P\)。负值少于 \(P/8\) 个的位置总计
\[
                         \le n^{1/2+1/(2C)+o(1)},                          \tag{3}
\]
一致于 \(K\)。证明先处理零值过多，再处理非零字符的偏差。

**零值。** 设 \(Z(x)\) 为零值个数。若 \(Z(x)>P/8\)，则至少有 \(\binom{\lfloor P/8\rfloor}{j}\) 个 \(d\in\mathcal D\) 整除 \(K-2x\)。对每个 \(d\)，因 \(d\) 为奇数，合格的 \(x\) 在 \(I_n\) 中至多有 \(n/d+1\) 个。又因 \(j=o(P)\)，充分大时 \(\binom{\lfloor P/8\rfloor}{j}/T\ge 10^{-j}\)，逐个比较乘积中的 \(j\) 项即可。双重计数及 (2) 给
\[
           \#\{x:Z(x)>P/8\}\le 10^j(n/(z/2)^j+1)=n^{1/2+o(1)}.
\]

**非零字符。** 令 \(E\) 为负值少于 \(P/8\) 且 \(Z(x)\le P/8\) 的位置。对固定 \(x\in E\)，写 \(L=P-Z(x)\)，\(H=\sum_{p\in\mathcal P}\chi_p(K-2x)\)，于是 \(H\ge5P/8\)。定义
\[
 \sum_{\ell=0}^L e_\ell u^\ell=\prod_{p\in\mathcal P}(1+u\chi_p(K-2x))
       =(1+u)^{(L+H)/2}(1-u)^{(L-H)/2}.
\]
以 \(G\) 表示这个多项式，有 \((1-u^2)G'=(H-Lu)G\)。系数比较给出 \(e_0=1,\ e_1=H\) 及
\[
                 \ell e_\ell=H e_{\ell-1}-(L-\ell+2)e_{\ell-2}
                    \qquad(2\le\ell\le j).
\]
因 \(j=o(P)\)，充分大时 \(4jL\le H^2\)。归纳得 \(e_\ell/e_{\ell-1}\ge H/(2\ell)>0\)：上一项比值给出的扣除至多是 \(2L(\ell-1)e_{\ell-1}/H\le H e_{\ell-1}/2\)。故对每个 \(x\in E\)，
\[
 \sum_{d\in\mathcal D}\chi_d(K-2x)
       =e_j\ge \frac{(H/2)^j}{j!}\ge(5/16)^j T,\qquad
 \chi_d=\prod_{p\mid d}\chi_p .                                            \tag{4}
\]
每个 \(\chi_d\) 是导子恰好为 \(d\) 的原始字符，因为 \(d\) 为平方自由奇数，且它在每个素数分量上均非主。

**乘法大筛。** 对任意整数 \(M\)、长度 \(V\ge1\) 和整数 \(Q\ge1\)，有
\[
 \sum_{d\le Q}\frac{d}{\varphi(d)}
      \sum_{\chi\bmod d}^{*}\left|\sum_{M<m\le M+V}c_m\chi(m)\right|^2
        \le (V+Q^2)\sum_{M<m\le M+V}|c_m|^2 ,
\]
星号取原始字符。Montgomery 与 Vaughan 在 §19.3 式 (19.28) 及定理 19.16 中给出这一形式，包括整数区间的任意起点；Kedlaya 的讲义给出从加法大筛到原始字符的证明。[Montgomery–Vaughan 作者教材，第 174 页](https://personal.science.psu.edu/rcv4/571s25/montgomery-vaughanII.pdf) · [Kedlaya，MIT 18.785 讲义](https://kskedlaya.org/18.785/largesieve2.pdf)

取 \(Q=\lfloor\sqrt n\rfloor\)，让 \(c_m\) 为 \(\{K-2x:x\in E\}\) 的指示函数。这些整数彼此不同，均落在长度至多 \(2n\) 的区间中，即使 \(K\) 为负数或特别大也适用。将 (4) 对 \(E\) 求和，再对 \(d\) 用 Cauchy–Schwarz 和大筛，得到
\[
 \big((5/16)^jT|E|\big)^2
 \ \le\ T\sum_{d\in\mathcal D}\left|\sum_{x\in E}\chi_d(K-2x)\right|^2
 \ \le\ 3nT|E|.
\]
于是 \(|E|\le 3n(16/5)^{2j}/T\)（空集时也成立）。结合 (2) 和 \(j=o(\log n)\)，再加上零值例外，得到 (3)。

## 选同一模数并保留同一批原点

取 \(C=C_\delta\)。由 (3) 和 \(1/(2C_\delta)<\delta/8\)，对所有充分大的 \(n\)，每个中心的例外点至多 \(n^{1/2+\delta/4}\)。即使 \(k=n^{\delta/4}\)，全部中心的联合例外也至多 \(n^{1/2+\delta/2}\le |A|/4\)。因此 \(A\) 中至少 \(3|A|/4\) 个点对每个中心各有至少 \(P/8\) 个非平方剩余见证。

从 \(\mathcal P\) 中独立均匀、有放回抽取 \(J\) 个素数。对上述任意一点，至少有一个中心未抽到见证的概率至多 \(k(7/8)^J\le1/4\)。线性期望表明存在一次选择，同时为全部中心抽到见证的 \(A\) 点至少有 \(9|A|/16\)。将抽到的不同素数相乘得 \(q\le z^J\)。同一素数重复出现只需保留一次。对每个有见证的 \(x\) 及每个 \(i\)，有某个 \(p\mid q\) 使 \(K_i-2x\) 是模 \(p\) 非平方剩余。因 \(p\equiv1\bmod4\)，\(-(K_i-2x)\) 在同一个 \(p\) 下也是非平方剩余。所以两个符号在模 \(q\) 下均非平方。这个性质仅由 \(x\bmod q\) 决定。将这些点按余类分开，至少有一类容纳 \(|A|/(2q)\) 个点，得到 (1)。

## 与可以自由选余类时的区别

当 \(r\) 可以自由选时，只需从依赖于中心的模数中找一个满足双符号非平方的余类；原位问题还要求该类在预先给定的 \(A\) 中有足够多的点。例如单一中心 \(K=0\) 时，自由选择 \(q=5,r=1\) 即可，两种符号在模五下是 2 和 3。

固定这个 \(K=0\)。每个充分大 \(n\) 有一个无平方差输入 \(A_n\subset I_n\)，满足 \(|A_n|\ge D(n)n^{-o(1)}\)，使得一切
\[
             1\le q\le u=\left\lfloor\frac{\log n}{\log\log n}\right\rfloor
\]
都没有既含 \(A_n\) 的点又满足 (1) 最后一行的余类。具体取 \(L=\mathrm{lcm}(1,\ldots,u)\)，则 \(\log L=\sum_{p^e\le u}\log p=O(u)\)。后一初等界可由 \(\sum_{m<p^e\le2m}\log p\le\log\binom{2m}{m}\le2m\log2\) 按二次幂分段求和得到。令 \(m=\lceil n/L^2\rceil\)，取 \(I_m\) 的极值集 \(U\)，置 \(A_n=L^2U\)。其最大可能坐标为 \(L^2(m-1)<n\)。按平方倍数缩放保持无平方差性，而 \(I_n\) 可分为至多 \(L^2\) 个长度不超过 \(m\) 的块，故
\[
             |A_n|=D(m)\ge D(n)/L^2=D(n)n^{-o(1)}.
\]
每个 \(q\le u\) 整除 \(L\)，所占的余类只能是 \(0\bmod q\)，此时 \(K-2r\equiv0\) 已是模平方。例子排除的是在这些指数近优输入上使用固定大小模数给出原位余类证书。它只给出上述构造输入的结论，不涉及所有精确极值集所需的最小模数，也不排除通过余类证书以外的方式作反射。
