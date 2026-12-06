# 完整模平方检验的逐级展开与深位投影

记 \(D(N)\) 为 \(I_N=[0,N)\cap\mathbb Z\) 的无平方差容量。取 \(3/4<\beta<1\)，设 \(N\) 为左纪录，即 \(D(n)\le D(N)(n/N)^\beta\) 对 \(1\le n\le N\) 成立。记 \(\sigma=2\beta-1\)、\(\Delta=2\beta-3/2\)，\(Q(d)=d\operatorname{sf}(d)\) 为 \(d\) 的最小平方倍数。真实合法集 \(Z\subset I_N\) 被分成不交的行 \(Z_i\subset c_i+m_i\mathbb Z\)，设 \(Q(m_i)\le N\)。把每个行模写成 \(m_i=s_i r_i\)，其中 \(s_i\) 的素因子均小于 \(p_*>2\)，\(r_i\) 的素因子均不小于 \(p_*\)，且每个 \(r_i\) 至多有 \(k\) 个不同素因子。小素数细胞指 \((s_i,c_i\bmod s_i)\) 相同的行的并。

上一轮的[按点对 CRT 展开](small-part-cost-in-mixed-ordered-renewal.md)只计入在共享大素因子上全为单位平方的点对。下面对任意不同深度的素数幂，计入完整模平方检验，因而也计入靠零剩余类或正偶数赋值通过检验的点对。

## 一个素数的相邻两级

记 \(S_{p,a}(d)=\mathbf 1_{\{d\ \mathrm{is\ a\ square\ mod}\ p^a\}}\)，并定义
\[
 K_{p,0}=1,\quad K_{p,a}=2S_{p,a}\ (a\ge1),\qquad
 T_{p,a}=K_{p,a}-K_{p,a-1}.
\]
对奇素数 \(p\)，第一级 \(T_{p,1}=\chi_p+\mathbf 1_{p\mid d}\)，其模 \(p\) 卷积范数至多 \(\sqrt p+1\)。对 \(a\ge2\)，\(T_{p,a}\) 只取 \(0,-2\)，非零时必有 \(v_p(d)=a-1\)。当 \(a\) 为偶数，全部 \(p-1\) 个模 \(p^a\) 余类在这一层失败。当 \(a\) 为奇数，其中恰有 \((p-1)/2\) 个失败。理由是模 \(p^{a-1}\) 已非零的平方根由单位平方的 Hensel 提升决定，新增失败只能来自前一层中为零、这一层中非零的差。因而卷积范数等于 \(2(p-1)\) 或 \(p-1\)，分别对应偶数和奇数 \(a\)。

令 \(\nu_{p,a}\) 为以上范数上界，并取
\[
 \omega_\beta(q)=q^{-\beta}\operatorname{sf}(q)^{1-\beta},\qquad
 F_{p,a}=\nu_{p,a}\omega_\beta(p^a).
\]
于是
\[
 F_{p,1}=(\sqrt p+1)p^{-\sigma},\qquad
 \sum_{a\ge2} F_{p,a}\ll_\beta p^{-2\beta+1}=p^{-\sigma}.
\]
这表明粗素因子的深层效应比首层至少多一个 \(p^{-1/2}\) 的衰减。允许同一个素数在不同行上使用不同深度。

## 任意点对共享精度的完整展开

两个点 \(x,y\) 的原行记为 \(i(x),i(y)\)，写 \(r(x)=r_{i(x)}\)。设 \(g_r=\gcd(r(x),r(y))\)，\(d=y-x\)。精确恒等式为
\[
 2^{\omega(g_r)}\mathbf 1_{\{d\ \mathrm{is\ a\ square\ mod}\ g_r\}}
  =\prod_{p\mid g_r}\left(1+\sum_{a=1}^{v_p(g_r)}T_{p,a}(d)\right)
  =\sum_{q\mid g_r}\prod_{p^a\parallel q}T_{p,a}(d).               \tag{1}
\]
空项为一。每个非空项选出一个任意素数幂乘积 \(q\)。它只作用在行模数都含 \(q\) 的点对上，所以可先限制两侧的点集，再使用一个固定模 \(q\) 卷积核。对于细胞 \(s\) 内的任意 \(X\)，令
\[
 B_s=D(N)\operatorname{sf}(s)Q(s)^{-\beta},\qquad
 \Psi_{\rm pow}(X)=\sum_{x\in X}
 \left[\prod_{p\mid r(x)}\left(1+\sum_{a=1}^{v_p(r(x))}F_{p,a}\right)-1\right].
\]
若 \(C_\beta k p_*^{-\Delta}\le1\)，则
\(\Psi_{\rm pow}(X)\ll_\beta k p_*^{-\Delta}|X|\)。

对任意小素数细胞中的 \(X,Y\)，其小素数部分分别为 \(s,t\)。令 \(W_{\rm pow}(X,Y)\) 为 \(x\in X,y\in Y,x<y\) 的完整粗模平方点对权重之和，权重如 (1)。则
\[
 \boxed{\displaystyle
 \left|W_{\rm pow}(X,Y)-\#\{(x,y)\in X\times Y:x<y\}\right|
 \ll_\beta \left(1+\frac{\log(2N)}{p_*}\right)
                  \sqrt{B_s B_t\Psi_{\rm pow}(X)\Psi_{\rm pow}(Y)} .} \tag{2}
\]
证明中，当 \(q\mid r(x)\) 且 \(x\) 属于细胞 \(s\)，有 \(Q(s)Q(q)\mid Q(m_{i(x)})\) 和 \(Q(s)Q(q)\le N\)。因此在长 \(H\) 的物理子区间，每个模 \(q\) 类至多占
\[
 \min\!\left(\left\lceil H/(sq)\right\rceil,\
       \operatorname{sf}(s)\operatorname{sf}(q)
                      D\!\left(\left\lceil H/(Q(s)Q(q))\right\rceil\right)\right)
\]
个点。将 \(I_N\) 逐层物理二分。在 \(H\ge Q(s)Q(q)\) 的各层，左纪录给占位上界 \(O_\beta(B_s\omega_\beta(q)(H/N)^\beta)\)，可几何级数求和。其余各层的占位上界和为
\(O(\operatorname{sf}(s)\operatorname{sf}(q)+\log(2N))\)，其中 \(B_s\omega_\beta(q)\ge\operatorname{sf}(s)\operatorname{sf}(q)\)。

若 \(q\) 中有一个指数为一的素因子 \(p\)，则 \(\operatorname{sf}(q)\ge p_*\)，所以上述 \(\log(2N)\) 的相对费用至多 \(O(\log(2N)/p_*)\)。对占位的平方和及两侧的容量和分别用 Cauchy–Schwarz，可控制有序卷积型。若 \(q\) 的素因子指数全至少为二，各 \(T_{p,a}\) 均非正，核的乘积符号固定，限制 \(x<y\) 只能降低绝对值。对全矩形直接应用卷积范数和实际全窗占位上界，便无对数费用。最后，对 \(q\ne1\) 以权重 \(\prod_{p^a\parallel q}F_{p,a}\) 用 Cauchy–Schwarz 求和。所有含 \(q\) 的点在一侧的加权点数之和恰为 \(\Psi_{\rm pow}\)。常数项 \(q=1\) 是所有实际有序点对，得到 (2)。

若不同细胞之间已经通过小模数检验，(2) 就比较了粗模部分完全去掉前后的实际冲突，并且对保留的加权冲突给出双向误差。在同一细胞内，完整检验亦会计入同一原行中的所有点对，但其贡献恰是可以单独扣除的 \(\sum_i 2^{\omega(r_i)}\binom{|Z_i|}{2}\)。

## 只截断深层位时的未加权误差

对任意指定的一批素数 \(p\)，各自选阈值 \(E_p\ge1\)，把每行的指数 \(v_p(m_i)\) 换成 \(\min(v_p(m_i),E_p)\)。在新模数和新余类相同的行可以合并。令 \(U\) 为投影前不同行之间的实际模平方冲突数，\(U_{\rm cap}\) 为投影并合并后的相同计数。设
\[
 \begin{split}
 X_p&=\{x\in Z:\ v_p(m_{i(x)})>E_p\},\\
 d_p&=p^{E_p}\ (p\ {\rm odd}),\qquad
 d_2=2^{\max(E_2-2,0)},\\
 n_{p,c}&=|X_p\cap(c+d_p\mathbb Z)|,\qquad C_p=\max_c n_{p,c}.
 \end{split}
\]
则
\[
 \boxed{\displaystyle
 U_{\rm cap}\ \le\ U+\sum_p\sum_{c\bmod d_p}\binom{n_{p,c}}2
                  \ \le\ U+\tfrac12\sum_p |X_p|\,C_p.}           \tag{3}
\]
对每个新增冲突，某个 \(p\) 的共享指数必须较原来变小，两点因而均在 \(X_p\)。若 \(p\) 是奇素数且 \(v_p(d)<E_p\)，则在模 \(p^{E_p}\) 通过平方检验，已能判定赋值为偶数且单位部分可逐级提升。对 \(p=2\)，当 \(v_2(d)\le E_2-3\) 时，单位部分模 8 也已固定，平方判定同样可逐级提升。因此新增点对在至少一个 \(p\) 上同余于模 \(d_p\)。两个原行合并只会省去一部分原冲突，这证明 (3)。若保留所有原行标签，另有 \(U_{\rm cap}\ge U\)。

单位平方的提升可以直接验证。对奇素数，将模 \(p^j\) 的根 \(r\) 改为 \(r+c p^j\)，下一位由可逆的 \(2r\bmod p\) 调整。对 \(p=2\)，从模 8 的奇根起，在第 \(j\ge3\) 级用 \(r+c2^{j-1}\) 调整下一位。平方的二次校正项被 \(2^{j+1}\) 整除，而线性项恰能改变第 \(j\) 位。因此在 \(p=2\) 截断时需要为单位部分保留三位。

在真实左纪录，平方补全给 \(\displaystyle C_p\ll_\beta D(N)\omega_\beta(d_p)\)。对每个非空 \(X_p\)，这里 \(Q(d_p)\le N\) 由原行条件保证。特别地，把所有粗素数的指数截到至多二，可得
\[
                  U_{\rm cap}\ \le\ U+O_\beta\left(
                       D(N)\sum_{p\ge p_*}|X_p|p^{-2\beta}\right).
\]
截到偶数深度也保留原行的占位条件 \(|Z_i|>\operatorname{sf}(m_i)\)，因为投影后的平方自由核只可能变小。该估计只给实际有深位的点收费。因此可以少量保留很深的原行，不必让所有行承担同样的高位误差。

## 与有序点修复合用的有限判据

按投影和合并后的目标行 \(j\) 计费。令 \(U^{\rm old}_j\) 为投影之前已经冲突、且正差的右端点后来落在 \(j\) 的点对数。令 \(M_{j,p}=|Z'_j\cap X_p|\)。对投影后的实际冲突数 \(U'_j\)，逐个右端点在同余类中计数给出
\[
                    U'_j\le U^{\rm old}_j+\sum_p M_{j,p}C_p.      \tag{4}
\]
同一个新增冲突可用任一确实改变了检验的 \(p\) 支付。现将 (4) 代入[逐点修复引理](ordered-point-repair-and-moment-transfer.md)，至多删除
\[
                     \sum_j\sqrt{2\left(U^{\rm old}_j+\sum_p M_{j,p}C_p\right)}
\]
个点即可使各投影行的凸包满足全部有向模平方顺序。经过修复后的行可以直接应用[有序全尺度递推](ordered-variable-period-renewal-and-quantile-cuts.md)。如果在趋近 \(b=\limsup\log_N D(N)\) 的真纪录上，初始点数为 \((1-o(1))D(N)\)，总修复费用和投影后平方自由核的总和均为 \(o(D(N))\)，则逐点修复引理的指数时刻比较给出原收敛结论。尚未证明真极值集总能找到这样的行布局。式 (4) 将这一待证条件写成可直接复算的原冲突和深位占位。

Lean 核验了模平方向约数降级、深层增量的取值和逐级求和恒等式。整数复算使用真实无平方差点集和可变行模数，核对完整的逐点对展开、奇素数和二进深位截断，以及合并后各目标行的新增冲突预算。[Lean](../../MathlibResearch/PrimePowerConflict.lean) · [整数复算](../../work/check_full_prime_power_conflicts.py)
