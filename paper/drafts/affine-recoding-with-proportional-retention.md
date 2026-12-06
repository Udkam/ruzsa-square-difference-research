# 允许保留固定比例时的仿射编码成本

对有限整数集 \(A\)、平方模数 \(m\) 与整数 \(a\)，设 \(R_{m,a}(A)\) 为 \(aA\bmod m\) 中最大安全字母表的大小。安全表示不同余类的任何有向差都不是模平方。记 \(I_N=\{0,\ldots,N-1\}\)，\(D(N)\) 为其中无正平方差集合的最大大小。固定 \(0<\lambda<1\)，令 \(\mathcal U_\lambda(N,k)\) 是保证每份至多 \(k\) 点的真实无平方差输入 \(A\subset I_N\)，都存在平方 \(m\le \mathcal U_\lambda(N,k)\) 与整数 \(a\) 使 \(R_{m,a}(A)\ge\lambda |A|\) 的最小预算。模数及斜率可依赖全部输入；统一平移无影响。

**定理。** 当 \(k\to\infty,\ k\le\sqrt N\) 时，
\[
     c_\lambda k^2 \ \le\ \mathcal U_\lambda(N,k)\
                    \ll_\lambda k^2\log^2(2N).                       \tag{1}
\]
特别地，\(k=\lfloor N^\theta\rfloor,\ 0<\theta\le1/2\) 时，最坏成本为 \(k^{2+o(1)}\)。若要求每个点都保留，同样参数下的最坏成本为 \(k^{4+o(1)}\)。两种情形都允许事后自由选择一整个仿射式。[全量保留的上下界](affine-recoding-of-square-free-integer-peaks.md)

## 同一余类空间中同时强制多种平方步长

写 \(g=\gcd(a,m)=su^2,\ m/g=sh^2,\ a_0=a/g\)，其中 \(s\) 无平方因子。若 \(d\) 是原差，\(ad\) 为模 \(m\) 平方等价于 \(s\mid d\) 且 \(a_0(d/s)\) 为模 \(h^2\) 平方。单位平方类由周期 \(P=P_h\le2h\) 控制，其中 \(P\) 为 \(h\) 所有奇素因子的乘积，再按 \(v_2(h)=0,1,\ge2\) 分别乘 \(1,4,8\)。取 \(1\le t\le P\) 且 \(t\equiv a_0\bmod P\)。每个 \(w\equiv t\bmod P\) 都使 \(a_0w\) 成为模 \(h^2\) 平方。以上也适用于 \(h=1\)。[精确分解与局部平方判据](affine-recoding-of-square-free-integer-peaks.md)

取整数 \(B\ge4\)，设 \(L_B=\operatorname{lcm}(1,\ldots,B)\)，
\[
              Q=sP L_B^2\le 2\sqrt m L_B^2,\qquad T=st .
\]
对每个 \(1\le j\le B\)，只要实际差满足
\[
                    d\equiv Tj^2\bmod Q,                             \tag{2}
\]
就有 \(d/(sj^2)\equiv t\bmod P\) 且为整数，因为 \(j\mid L_B\)。故 \(ad\) 为模 \(m\) 平方。这同时适用于负的整数差。

若某个输入子集能安全单射编码，则它所占的模 \(Q\) 余类集 \(C\) 的密度满足
\[
                   \frac{|C|}{Q}
                     \le\frac{D(B^2+1)}{B^2+1}.                      \tag{3}
\]
事实上，\(T\) 在加法群 \(\mathbb Z/Q\mathbb Z\) 中的阶为
\(P L_B^2/\gcd(t,P L_B^2)\ge L_B^2>B^2\)，因为 \(t\le P\) 且 \(B\ge4\)。对任意 \(u\bmod Q\)，考察 \(u+iT,\ 0\le i\le B^2\) 这些不同余类。若与 \(C\) 相交的指标中有差 \(j^2\)，任取这两个不同余类的实际代表即可由 (2) 得到冲突。因此最多有 \(D(B^2+1)\) 个相交指标。对 \(u\) 求和，每个 \(i\) 恰统计 \(|C|\) 个起点，给出 (3)。

特别地，对原始连续区间 \(I_H\)，每个余类含至多 \(\lceil H/Q\rceil\) 点，从而对于任意整数斜率有
\[
          \frac{R_{m,a}(I_H)}{H}\le
          \left(1+\frac{2\sqrt m L_B^2}{H}\right)
                               \frac{D(B^2+1)}{B^2+1}.              \tag{4}
\]
左侧的原输入区间本身允许有平方差，(4) 仍限制其中一切能安全编码的子集。对每个固定 \(\lambda>0\)，由 Sárközy 定理 \(D(n)/n\to0\)，先固定 \(B\) 使末因子小于 \(\lambda/3\)，再取 \(c'_\lambda>0\) 使 \(m\le c'_\lambda H^2\) 时括号不超过二。于是 \(R_{m,a}(I_H)<\lambda H\)。若 \(m=o(H^2)\)，同一论证给出一致的 \(R_{m,a}(I_H)=o(H)\)。

有限核验对 \(1\le\sqrt m\le10\) 的每种乘子取 \(B=4\)，穷举各强制差类在模 \(m\) 的代表，共 \(5\,828\) 次平方检验。另对每种参数实际选出一份安全支持，检查 \(385\) 次密度上界；直接枚举给 \(D(17)=7\)。[有限核验程序](../../work/check_affine_square_moduli.py)

## 整数反例与正向散列

对 (1) 的下界，取 \(\ell=\lfloor k/2\rfloor\)，由 Bertrand 定理选 \(\ell<p<2\ell\) 的素数。取 \(A=pI_\ell\)，则 \(A\subset I_N\)，不同点差在 \(p\) 处赋值恰为一，故是真实无平方差集。对所有 \(m,a\) 有 \(R_{m,a}(A)=R_{m,ap}(I_\ell)\)。故上节的结论对同一份实际输入同时阻止所有 \(m\le c'_\lambda\ell^2\) 与所有 \(a\)。

对上界，令 \(A\subset I_N\) 有 \(n\le k\) 个点。在 \([Y,2Y]\) 的素数中均匀选 \(p\)。每个非零点差被它整除的概率至多 \(C\log(2N)/Y\)，由该差至多有 \(\log N/\log Y\) 个这样的素因子和素数定理可得。因此当 \(Y\) 取 \(k\log(2N)/(1-\lambda)\) 的充分大常数倍时，同余点对数的期望至多 \((1-\lambda)n\)。存在 \(p\) 可使最多删去该数目的点即实现模 \(p\) 单射。以 \(x\mapsto px\bmod p^2\) 映余下的点，任意非零差在 \(p\) 处的赋值为一，故保留至少 \(\lambda n\) 个安全字母。原输入可任意。

## 提高宿主密度时的限制

取 \(1\le\ell<p\le2\ell,\ p^2\le N\)，以及一份 \(I_{\lfloor N/p^2\rfloor}\) 内的精确极值集 \(E\)。同一反例可扩为
\[
            A=p^2E+pI_\ell,\qquad
            |A|=\ell D(\lfloor N/p^2\rfloor).
\]
不同低位仍由一次 \(p\) 赋值保护，同一低位由 \(E\) 保证。固定 \(e\) 的每一排皆为上一节整数行的平移，故 (4) 仍逐排限制所有仿射编码的保留比例。同时，真实容量的分块上界与已证统一放大给
\[
         \frac{D(N)}{8\ell}\le |A|
             \ll D(N)\ell^{\,1-2\gamma},\qquad \gamma=0.758076425.   \tag{5}
\]
第一式用至多 \(2p^2\) 个长度 \(\lfloor N/p^2\rfloor\) 的区间覆盖 \(I_N\)；第二式用 \(D(N)\gg p^{2\gamma}D(\lfloor N/p^2\rfloor)\)。因此这族宿主要在任意真实峰上保持 \(D(N)N^{-o(1)}\) 个点，必须取 \(\ell=N^{o(1)}\)，该条件由第一式也是充分的。这时 (4) 所能统一拒绝的 \(o(\ell^2)\) 模数仍是次幂。[真实容量的放大界](nested-interval-amplification.md) · [相同整数行的余类分布构造](fractional-column-payments.md)

更一般地，若一份真实集仅使用模 \(p\) 的 \(R\) 个余类，每个余类可分成 \(p\) 个模 \(p^2\) 余类，故只要 \(p^2\le N\)，就有
\[
       |A|\le RpD(\lceil N/p^2\rceil)\ll D(N) R p^{1-2\gamma}.
\]
取整误差由 \(D(\lceil N/p^2\rceil)\le2D(\lfloor N/p^2\rfloor)\) 吸收。若所用低位两两依靠模 \(p\) 排除两个方向的平方，进一步有 \(R\le\sqrt p\)。当 \(p\equiv3\bmod4\) 最多一个低位；当 \(p\equiv1\bmod4\)，选一个二次非剩余 \(n\)，则在低位集 \(C\) 上 \((x,y)\mapsto x+ny\bmod p\) 是单射：发生非平凡碰撞将迫使一个非剩余差等于非剩余乘以另一个非剩余差，在 \(-1\) 为平方时不可能。因此 \(R^2\le p\)。用任意多个这样受同一素数完全保护的行补点，仍须付 \(p^{-(2\gamma-3/2)}\) 的幂次因子。在 \(k>\sqrt N\) 时，(1) 的下界并未推广到一般的 \(k\) 点真集；多素数联合保护或不同的物理布置仍在其范围之外。
