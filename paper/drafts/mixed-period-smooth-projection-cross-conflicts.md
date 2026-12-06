# 混合周期向小素数部分投影的跨行冲突

记 \(D(N)\) 为 \([0,N)\cap\mathbb Z\) 内真实无平方差容量。取 \(3/4<\gamma<0.758076425\)，用[一致放大](nested-interval-amplification.md)给出的 \(D(XM)\gg_\gamma X^\gamma D(M)\)。记 \(\sigma=2\gamma-1\)，\(\Delta=\sigma-\tfrac12>0\)。本文把[大素数的实际冲突下界](ordered-square-conflicts-on-common-radicals.md)移到两个不同的小素数类型之间。

对每一对点直接展开其公共粗糙部分，可把原冲突的系数降至 \(2^k\)，并进一步控制短物理区间造成的误差。[逐点对的统一展开](small-part-cost-in-mixed-ordered-renewal.md)

设 \(Z\subset[0,N)\) 无平方差，\(S=|Z|\)。将 \(Z\) 分为不交的非空行 \(Z_i\subset c_i+m_i\mathbb Z\)，其中 \(m_i=s_i r_i\)。所有 \(s_i\) 的素因子小于给定 \(p_*>2\)，所有 \(r_i\) 的素因子至少为 \(p_*\)，且每个 \(r_i\) 至多有 \(k\) 个不同素因子。允许 \(s_i\) 或 \(r_i\) 为 1。对正整数 \(t\)，写 \(b(t)=\operatorname{sf}(t)\)、\(Q(t)=t b(t)\)，分别表示平方自由核和最小平方倍数。假设 \(Q(m_i)\le N\)。在[分位截取判据](ordered-variable-period-renewal-and-quantile-cuts.md)所用 \(M_i>b(m_i)\) 的条件下，实际有 \(Q(m_i)<N\)，因为若 \(Q(m_i)\ge N\)，每个模 \(Q(m_i)\) 子类在 \(I_N\) 中至多含一点。

以 \(g=(s_g,c_g\bmod s_g)\) 为小素数类型，合并这一类型的全部行成 \(Z_g\)。其物理容量上界为
\[
 C_g=b(s_g)D\!\left(\left\lceil N/Q(s_g)\right\rceil\right).
\]
原冲突数 \(U\) 是在不同原行中取 \(x<y\)，令 \(y-x\) 为模两行 \(m_i\) 的最大公因数的平方的点对数。投影冲突数 \(U_{\rm sm}\) 在不同合并类型中取 \(x<y\)，令 \(y-x\) 为模对应 \(s_g\) 的最大公因数的平方。两个检验都计入零余类。

## 同一物理方向上的转移

若 \(k\ge1\) 且 \(2k p_*^{-\Delta}\le1\)，则
\[
 \boxed{\quad U_{\rm sm}\ \le\ \exp(O_\gamma(k^2))
 \left[\,U+k p_*^{-\Delta} S\log(2N)\sum_g C_g\,\right]. \quad} \tag{1}
\]
当 \(k=0\) 时，直接有 \(U_{\rm sm}\le U\)。式 (1) 只对不同合并类型计数。同一小素数余类内的粗糙部分限制是另一项问题。

先取 \(X\subset Z_g\)、\(Y\subset Z_h\)，\(g\ne h\)。假定 \(x<y\) 对 \(X\times Y\) 全部成立，且这一方向满足小素数平方检验。因 \(X,Y\) 各自属于固定同余类，后一个检验在整个矩形上恒定。设某个奇平方自由 \(P\) 的每个素因子都整除两侧全部原行模数的粗糙部分。记 \(V_P(X,Y)\) 为 \(y-x\) 在每个 \(\ell\mid P\) 上都是非零平方的点对数。

对于 \(d\mid P\)，固定一侧的模 \(d\) 余类，再利用模 \(s_g\) 的约束，可把点拆成 \(b(s_g)d\) 条模 \(Q(s_g)d^2\) 的真正平方纤维。因为 \(Q(s_g)d^2\mid Q(m_i)\) 对保留的任意原行成立，故 \(Q(s_g)d^2\le N\)。一致放大将每个模 \(d\) 类的占位界控制为
\[
 b(s_g)dD\!\left(\left\lceil N/(Q(s_g)d^2)\right\rceil\right)
 \ll_\gamma C_g d^{-\sigma}.
\]
因此非归一化的模 \(d\) 占位向量的二范数平方至多 \(O_\gamma(C_gd^{-\sigma}|X|)\)。右侧同理。

把单位平方指示的两倍展开成 \(1+\chi_\ell-\mathbf 1_{\ell\mid\cdot}\)，在选取特征或零类指示的各素因子上应用 CRT。对应核的卷积范数为二次特征所在素数的平方根乘积，零类指示贡献范数 1。[Gauss 和](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/13.0_pp_282_325_Primitive_characters_and_Gauss_sums.pdf)显示每个非零频率特征值绝对值为 \(\sqrt\ell\)。由此
\[
 \left|2^{\omega(P)}V_P(X,Y)-|X||Y|\right|
 \ll_\gamma \sqrt{C_g C_h |X||Y|}
 \left[\prod_{\ell\mid P}(1+\ell^{-\Delta}+\ell^{-\sigma})-1\right]. \tag{2}
\]
方括号至多 \(4k p_*^{-\Delta}\)。

取 \(c_k=2^{-k-2}\)、\(a_k=c_k/(4k)\)。若原矩形满足
\[
 \sqrt{|X||Y|}\ \ge\ B_\gamma a_k^{-k}k p_*^{-\Delta}\sqrt{C_g C_h} \tag{3}
\]
且 \(B_\gamma\) 足够大，则原矩形内至少有 \(c_k a_k^{2k}|X||Y|\) 个真正的混合模平方冲突。具体地，始于 \(P=1\)。每轮保留原行（与矩形的两侧取交），使两侧点数至少分别为原侧点数的 \(a_k^k\) 倍。由 (2)，在当前矩形中至少 \(2c_k\) 比例的点对满足全部已固定粗糙单位平方检验。若其中有 \(c_k\) 比例是原冲突则结束。否则有至少 \(c_k|X'||Y'|\) 个遗漏点对。每个遗漏点对的两行共享一个不整除 \(P\) 的额外粗糙素因子，因为若无额外素因子，则小素数条件与所有粗糙单位平方条件经 Hensel 提升合成原平方条件。

记 \(A_\ell,B_\ell\) 为当前左右侧在一枚额外粗糙素数 \(\ell\) 上的占位。于是 \(\sum_\ell A_\ell B_\ell\ge c_k |X'||Y'|\)，同时 \(\sum_\ell A_\ell\le k|X'|\)、\(\sum_\ell B_\ell\le k|Y'|\)。删去所有 \(A_\ell<a_k|X'|\) 或 \(B_\ell<a_k|Y'|\) 的素数，丢掉的积和至多 \(2k a_k|X'||Y'|\)。故能固定一个额外公共粗糙素因子，同时保留至少 \(a_k\) 比例的两侧点数。至多 \(k\) 轮后已没有额外公共素因子可用于遗漏。由于 (3) 确保每一轮仍可使用 (2)，结论成立。[两侧占位选择的 Lean 引理](../../MathlibResearch/SimultaneousCellSelection.lean)

## 汇总所有物理次序

把物理区间补到一个二次幂长区间，反复二分。每一对 \(x<y\) 唯一落入一对同节点左右子区间。再按不同小素数类型细分每个节点的左右侧。小素数平方检验在每个有序矩形上恒定，因此正好将 \(U_{\rm sm}\) 分解成互不重复的矩形面积和。满足 (3) 的矩形总面积，由原冲突数乘 \(c_k^{-1}a_k^{-2k}\) 上界控制。

设 \(T_0=B_\gamma a_k^{-k}k p_*^{-\Delta}\)。不满足 (3) 的一个矩形的面积至多 \(T_0\sqrt{C_g C_h |X||Y|}\)。在同一节点，以 Cauchy–Schwarz 对所有类型计和，得到
\[
 \sum_{g,h}\sqrt{C_g C_h |X_g||Y_h|}
 \le \left(\sum_g C_g\right)\sqrt{|X_*||Y_*|}
 \le \frac12\left(\sum_g C_g\right)(|X_*|+|Y_*|),
\]
其中 \(X_*,Y_*\) 是该节点未按类型细分的两侧。每层的面积误差至多 \(T_0 S\sum_g C_g/2\)。求和至全部层即得 (1)。

也可保留粗层本身的有向邻接关系。记 \(g\to h\) 表示 \(g\ne h\) 且 \(c_h-c_g\) 通过两类型小素数部分的平方检验。令
\[
 W=\sum_{g\to h}\sqrt{C_g |Z_g|\,C_h|Z_h|}
 \ \le\ \left(\sum_g\sqrt{C_g|Z_g|}\right)^2\ \le\ S\sum_g C_g.
\]
对固定的 \(g\to h\)，先在同一物理深度的所有节点间用 Cauchy–Schwarz，左右两侧的类型 \(g,h\) 点数和分别至多 \(|Z_g|,|Z_h|\)。因此每层的误差也至多 \(T_0 W\)，式 (1) 可将 \(S\sum_g C_g\) 换成 \(W\)。

式 (1) 在 \(\sum_g C_g\) 可控时给出保留全部点的粗糙因子消去法。若合并后的最小行大小为 \(M_{\rm sm}\)，两部分分别满足 \(\exp(O_\gamma(k^2))U\le S M_{\rm sm}N^{o(1)}\) 和 \(\exp(O_\gamma(k^2))k p_*^{-\Delta}\log(2N)\sum_g C_g\le M_{\rm sm}N^{o(1)}\)，则小素数投影继承稀疏冲突条件。还需对小素数部分本身检查分位截取判据的占位与周期下界。

若 \(N\) 是指数 \(\beta>3/4\) 的左纪录，则同一论证可改用 \(\sigma_\beta=2\beta-1\)、\(\Delta_\beta=2\beta-\tfrac32\) 与 \(C_g^{(\beta)}=D(N)b(s_g)Q(s_g)^{-\beta}\)。因为 \(Q(s_g)d^2\le N\)，左纪录定义直接对平方纤维给出 \(D(\lceil N/(Q(s_g)d^2)\rceil)\le 2^\beta D(N)Q(s_g)^{-\beta}d^{-2\beta}\)。以这一式代替一致放大，亦得到 (1) 和 (2) 的对应版本。在 \(p_*\ge\exp((\log N)^\theta)\)、\(\theta>0\) 时，加性项里的 \(\log(2N)\) 可并入 \(p_*^{\varepsilon}\)，其中 \(\varepsilon>0\) 任意固定。

## 亚幂衰减的真实反例

给定奇素数 \(p\)、平方 \(s=4^d\) 和 \(T\ge1\)，记 \(M=s p^2\)、\(N=2MT\)。取 \(B\subset[0,T)\) 达到 \(D(T)\)。将 \(i\in\{0,\ldots,p-1\}\) 分成大小分别为 \(\lfloor p/2\rfloor,\lceil p/2\rceil\) 的两份，用 \(e_i=0,1\) 标记。由 CRT 取 \(a_i\in[0,M)\)，满足 \(a_i\equiv e_i\bmod s\) 和 \(a_i\equiv pi\bmod p^2\)。令
\[
                           Z_i=e_i MT+a_i+MB .
\]
同一行的平方差由 \(B\) 排除，因为 \(M\) 是平方。不同 \(i\) 的所有点对的差在 \(p\) 处赋值恰为一，故原模 \(M\) 上没有任何平方冲突。左侧的 \(e_i=0\) 行与右侧的 \(e_i=1\) 行分别是两个小素数类型，跨类型真方向差为 \(1\bmod s\)，全数计为小素数投影冲突。因此
\[
 S=pD(T),\qquad U=0,\qquad
 U_{\rm sm}=\lfloor p/2\rfloor\lceil p/2\rceil D(T)^2.
\]
分块给 \(S/D(N)\ge1/(2sp)\)。可令 \(\log p\asymp(\log N)^\theta\)、\(\log s\asymp(\log N)^\phi\)，其中 \(0<\theta<\phi<1\)，并保留 \(S\ge D(N)N^{-o(1)}\)。两侧小素数容量均为 \(D(2p^2T)\)，一致放大还给 \(S_g/C_g\ll_\gamma p^{-\sigma}\)。因此全局指数近最优与极少的原冲突可以共存，而投影冲突仍占点对的固定比例。该例的两个投影类型确实相异，冲突完全来自不同投影行。[整数复算](../../work/check_mixed_period_smooth_projection.py)

整数程序核查了 2,312 个有序跨类型矩形、3,972 项 CRT 展开、5,708 个平方纤维占位上界和 711 个非空公共粗糙素数选择。对逐点对统一展开又核对了 5,624 项，其中包含 419 个公共粗糙素因子数随点对变化的矩形。36 个真实 CRT 反例的原冲突均为零，小素数投影合计产生 24,750 个跨类型冲突。
