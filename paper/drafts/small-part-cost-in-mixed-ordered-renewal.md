# 混合模数递推的小素数部分至少需要多少区分能力

令 \(D(N)\) 为整数区间 \(I_N=[0,N)\) 的真无平方差容量。取 \(3/4<\beta<1\)，假定 \(N\) 是左纪录，即
\[
                  D(n)\le D(N)(n/N)^\beta\qquad(1\le n\le N).
\]
写 \(\sigma=2\beta-1\)、\(\Delta=\sigma-1/2>0\)。若上增长指数为 \(b>\beta\)，这类纪录有无穷多个。给一份真实合法集的互不相交子集 \(Z_i\) 指定行模数 \(m_i\ge2\)，每行位于一个模 \(m_i\) 类。记 \(S=\sum_i |Z_i|\)，\(U\) 为来自不同行、正差在两行模数的最大公因数上为平方的实际点对总数，允许模平方为零。这是[有序变模数判据](ordered-variable-period-renewal-and-quantile-cuts.md)使用的冲突数。

令 \(p_*\ge3\)，把 \(m_i=s_i r_i\) 分为只含小于 \(p_*\) 素因子的部分 \(s_i\) 和只含不小于 \(p_*\) 素因子的部分 \(r_i\)。假定每个 \(r_i>1\) 及 \(|Z_i|>\operatorname{sf}(m_i)\)，其中 \(\operatorname{sf}(n)\) 是 \(n\) 的平方自由部分。令 \(\mathcal S\) 为实际出现的不同 \(s_i\) 的集合，并记
\[
 Q_s=s\operatorname{sf}(s),\qquad
 {\cal C}=\sum_{s\in\mathcal S}s,\qquad
 {\cal V}_\beta=\sum_{s\in\mathcal S}Q_s^{1-\beta}.
\]
以下结果把上一轮[纯大素数冲突下界](ordered-square-conflicts-on-common-radicals.md)延伸到小素数部分可以随行选择的情形，并以一次共同素因子展开替代逐素数选取。

## 同一小素数余类中的有序卷积估计

固定一个小素数部分 \(s\) 和模 \(s\) 余类。设 \(T\) 是落在此类中的某个真实合法点集的大小，\(q\) 为奇平方自由整数，\((q,s)=1\) 且 \(Q_sq^2\le N\)。令 \(K\) 为模 \(q\) 卷积核，非归一化 \(\ell^2\) 算子范数至多 \(B\)。则
\[
 \left|\sum_{x<y}K(y-x\bmod q)\right|
 \ll_\beta B T\,B_s q^{-\sigma},\qquad
 B_s=D(N)\operatorname{sf}(s)Q_s^{-\beta}.                        \tag{1}
\]
沿用物理区间二分。子区间长 \(H\) 时，一个模 \(q\) 类在固定的模 \(s\) 类里至多占据
\[
 \min\!\left(
 \left\lceil\frac{H}{sq}\right\rceil,\
 q\operatorname{sf}(s)D\!\left(\left\lceil\frac{H}{Q_sq^2}\right\rceil\right)
 \right)
\]
个点。两条同余合成模 \(sq\) 类，其最小平方倍数来自 \(Q_s q^2\)。因此该类可分成 \(q\operatorname{sf}(s)\) 条真平方步长纤维。每层的卷积双线性型总量至多 \(BT/2\) 乘这个占位上界。

当 \(H\ge Q_sq^2\)，左纪录使占位上界至多 \(O_\beta(B_s q^{-\sigma}(H/N)^\beta)\)，求和收敛。当 \(H<Q_sq^2\)，只需数 \(2H>s\) 的层，因为更短的父区间无法同时容纳同一模 \(s\) 类的两个点。用 \(\lceil H/(sq)\rceil\) 求和给 \(O(\operatorname{sf}(s)q)\)。又由 \(D(N)\ge N^\beta\) 和 \(Q_sq^2\le N\) 得 \(B_s q^{-\sigma}\ge \operatorname{sf}(s)q\)，故亦可吸收。这一证明直接在模 \(s\) 类上求和，无需先拆成 \(Q_s\) 个余类。

若两个点集 \(X,Y\) 分属模 \(s,t\) 的余类，并且 \(Q_s q^2,Q_t q^2\le N\)，不必预设两集合的物理次序。按每层的左右子区间和再用 Cauchy–Schwarz，得到
\[
 \left|\sum_{\substack{x\in X,\,y\in Y\\x<y}}K(y-x\bmod q)\right|
 \ll_\beta B\sqrt{|X||Y|B_sB_t}\,q^{-\sigma}
                       (1+\log(2N)/q).                            \tag{2}
\]
具体地，用每个子区间中的占位平方和上界，把一层的估计写为
\(B\sqrt{|X||Y|}\) 乘两侧该层单类容量上界的几何平均。再对层数求和时，用两侧单独的容量和的几何平均控制。各侧的 \(H\ge Q_s q^2\) 部分与 (1) 相同，较短部分直接求和得到 \(O(\operatorname{sf}(s)q+\log(2N))\)。这里无需两侧的短窗口交点确有相同的小素数余类，故保留额外的 \(\log(2N)\)。由于 \(B_s q^{-\sigma}\ge\operatorname{sf}(s)q\)，即可得 (2)。

## 一次性展开每一对点的共享素因子

给每个点 \(x\) 记其原行的不同粗素因子为 \(R_x\)，并令
\[
 \psi(x)=\prod_{\ell\in R_x}(1+\ell^{-\Delta}+\ell^{-\sigma})-1,
 \qquad \Psi(X)=\sum_{x\in X}\psi(x).
\]
令 \(W(X,Y)\) 为 \(x\in X,y\in Y,x<y\) 的带权计数。若 \(y-x\) 在每个 \(\ell\in R_x\cap R_y\) 上都是非零平方，则计权 \(2^{|R_x\cap R_y|}\)，其余计权零。空交集计权一。每对点的权重恰好为
\[
 \prod_{\ell\in R_x\cap R_y}
                  \bigl(1+\chi_\ell(y-x)-\mathbf 1_{\ell\mid y-x}\bigr).
\]
展开后，每个非空的已选素因子集合 \(L\) 只作用在 \(X_L,Y_L\)，即原行粗素因子集包含 \(L\) 的点。令 \(q=\prod_{\ell\in L}\ell\)。因 \(|Z_i|>\operatorname{sf}(m_i)\)，每行的平方补全 \(Q(m_i)<N\)，故 \(Q_sq^2\le N\) 在该细胞内成立。更一般地，以下估计只需 \(Q(m_i)\le N\)。若一组因子来自二次特征，其余来自零类指示，CRT 给出对应卷积范数至多前者各 \(\sqrt\ell\) 的乘积。对全部选法求和，得到 \(L\) 的权重正是
\(w(L)=\prod_{\ell\in L}(\ell^{-\Delta}+\ell^{-\sigma})\)。[Gauss 和的计算](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/13.0_pp_282_325_Primitive_characters_and_Gauss_sums.pdf)

对 \(X=Y\) 使用 (1)，余项的和由
\(\sum_{L\ne\varnothing}w(L)|X_L|=\Psi(X)\) 控制。对不同细胞用 (2)，再用
\(\sum_{L\ne\varnothing}w(L)\sqrt{|X_L||Y_L|}\le\sqrt{\Psi(X)\Psi(Y)}\)。所以
\[
 \begin{split}
 \big|W(X,X)-\binom{|X|}2\big|&\ll_\beta B_s\Psi(X),\\
 \big|W(X,Y)-\#\{(x,y)\in X\times Y:x<y\}\big|
 &\ll_\beta (1+\log(2N)/p_*)\sqrt{B_sB_t\Psi(X)\Psi(Y)}.
 \end{split}                                                       \tag{3}
\]
每一对点的共享素因子集可以不同。求和费用由每个点自己的粗素因子集决定，因而无需在每一轮重新缩小两侧集合。若每行至多有 \(k\) 个粗素因子且 \(2kp_*^{-\Delta}\le1\)，则 \(\Psi(X)\le 4kp_*^{-\Delta}|X|\)。

## 逐细胞收费，再加总

写 \(\rho=k p_*^{-\Delta}\)，假定 \(2\rho\le1\)。在同一个细胞 \((s,c\bmod s)\) 内，差是模 \(s\) 的零。任何被 \(W\) 计入的点对，通过了共享的全部粗素因子的单位平方检验，由 Hensel 提升与 CRT 即成为完整的模平方冲突。同一原行的点对差在每个粗素因子上为零，由 \(r_i>1\) 可知它们不会计入。因单对权重最多 \(2^k\)，若细胞点数 \(T\ge\max\{2,C_\beta\rho B_s\}\)，用 (3) 得该细胞内至少 \(2^{-k-3}T^2\) 个冲突，其中 \(C_\beta\) 充分大。

点数低于该阈值的细胞合计至多 \(2{\cal C}+C_\beta\rho D(N){\cal V}_\beta\) 点。其余细胞的冲突相加，再以至多 \(\mathcal C\) 个细胞求 Cauchy–Schwarz，得到
\[
 \boxed{\displaystyle
 U\ \ge\ \frac{2^{-k-3}}{\mathcal C}
   \left(S-2{\cal C}-C_\beta\rho D(N){\cal V}_\beta\right)_+^2 .}     \tag{4}
\]
使用每个细胞的实际 \(\Psi\) 时，也可直接以 \(2^{-k}(\binom T2-O_\beta(B_s\Psi))_+\) 加总。若某些原行 \(r_i=1\)，式 (4) 可用在去掉这些行后的点集上。[细胞阈值相加的 Lean 验证](../../MathlibResearch/MixedModulusConflict.lean)

## 接近纪录时的小因子下界

令 \(J=\log p_*\)。考虑一列这样的左纪录，且 \(J\to\infty\)、\(k=o(J)\) 和 \(S\ge D(N)\exp(-o(J))\)。若有固定 \(\varepsilon>0\) 使
\[
            {\cal C}\le p_*^{\sigma-\varepsilon},
       \qquad
            {\cal V}_\beta\le p_*^{\Delta-\varepsilon},
\]
则式 (4) 括号内扣除的点数为 \(o(S)\)。其中第二项的相对值至多 \(\exp(-\varepsilon J+o(J))\)。第一项也可吸收，因每行的平方补全小于 \(N\) 且含一个粗素数平方，从而 \(p_*\le\sqrt N\) 和 \({\cal C}/D(N)\le N^{-1/2}\)。另一方面，以任意一个行内粗素数 \(\ell\ge p_*\) 拆出 \(\ell\) 条模 \(\ell^2\) 的真纤维，左纪录给
\[
                       M_{\min}\ll_\beta D(N)p_*^{-\sigma}.
\]
结合 (4) 得 \(U/(S M_{\min})\ge p_*^{\varepsilon-o(1)}\)。故想达到 \(U\le S M_{\min}\exp(o(J))\)，两项小素数部分的总预算中至少一项必须超出上述阈值。取 \(p_*=\exp((\log N)^\theta)\)，任意 \(\theta>1/2\) 时，由 \(k\le \log N/(2J)\) 自动有 \(k=o(J)\)。特别地，纯粗素数时 \(\mathcal C=\mathcal V_\beta=1\)，把此前量化的 \(2/3\) 阈值改进为 \(1/2\)。这个结论容许不同的行选择不同的小素数和大素数组合。

还能定位那些小素数部分太小的行。固定
\(0<\delta<\min\{\sigma/2,\Delta/(3-2\beta)\}\)，记 \(S_{\rm light}\) 为 \(r_i>1\) 且 \(s_i\le p_*^\delta\) 的各行的点数。在上述左纪录、\(k=o(J)\)、总体 \(S\ge D(N)\exp(-o(J))\) 并且 \(U\le S M_{\min}\exp(o(J))\) 下，有
\[
                           S_{\rm light}\ \le\ S\,p_*^{-c_{\beta,\delta}+o(1)}
\]
其中 \(c_{\beta,\delta}>0\)。只对这些行用 (4)，此时 \(\mathcal C\ll p_*^{2\delta}\)、\(\mathcal V_\beta\ll p_*^{(3-2\beta)\delta}\)，并解出 \(S_{\rm light}\) 上界。若存在这样的行，则可由它的粗素因子给总体 \(M_{\min}\ll D(N)p_*^{-\sigma}\)。于是冲突项形成至多 \(S p_*^{\delta-\sigma/2+o(1)}\) 的质量损失，而其余两项也各有固定负幂。

若初始布局还包括一些 \(r_i=1\) 的行，只对粗部分非空者使用 (4)，得到这部分的总质量
\[
 S_{\rm rough}\ \le\
   2\mathcal C+C_\beta\rho D(N)\mathcal V_\beta+
                         2^{(k+3)/2}\sqrt{\mathcal C\,U}.
\]
这里 \(\mathcal C,\mathcal V_\beta\) 可以用总体预算。于是总体小素数预算满足上述两个严格界，且总体冲突满足 \(U\le S M_{\min}\exp(o(J))\) 时，\(S_{\rm rough}=o(S)\)。删去这些行会保留 \(1-o(1)\) 的点，原冲突数不会增加，各保留行的既有周期与占位条件也仍成立。因而低预算、低冲突的混合分组，可以先归约为同一极值样本上的纯小素数分组。

## 去掉大素因子后，跨细胞冲突增加多少

令 \(Z_g\) 为原行合并后小素数细胞 \(g=(s_g,c_g\bmod s_g)\) 的点集。对不同的 \(g,h\)，令 \(g\to h\) 表示 \(c_h-c_g\) 在 \(\gcd(s_g,s_h)\) 上为模平方。\(U_{\mathrm{sm}}\) 为所有这些方向上的实际 \(x<y\) 点对数。若又通过共享粗素因子的单位平方检验，则该点对由 CRT 计入 \(U\)。不同细胞自动确保两个点来自不同原行，此处可保留 \(r_i=1\) 的行。因此 (3) 给
\[
 \boxed{\displaystyle
 U_{\mathrm{sm}}\ \le\ 2^k U+
 O_\beta(1+\log(2N)/p_*)\!
     \sum_{\substack{g\ne h\\ g\to h}}
           \sqrt{B_{s_g}B_{s_h}\Psi(Z_g)\Psi(Z_h)} .}               \tag{5}
\]
若忽略可能较少的实际方向，式 (5) 的加性项至多
\(O_\beta((1+\log(2N)/p_*)\rho S D(N)\mathcal V_\beta)\)。因此在大素数起点超过 \(\log(2N)\) 时，转移只付 \(2^k\) 倍的原冲突和相应的容量误差。式 (5) 可替代[逐素数抽取的转移证明](mixed-period-smooth-projection-cross-conflicts.md)。该文的真实反例表明，如果小素数细胞相对于容量太稀，删掉粗部分后仍可能产生固定比例的冲突。

[同一细胞的整数复算](../../work/check_mixed_modulus_conflicts.py) · [跨细胞的整数复算](../../work/check_mixed_period_smooth_projection.py)
