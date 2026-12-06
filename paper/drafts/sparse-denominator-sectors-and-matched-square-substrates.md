# 固定比例重纤维的分母筛与两端共同平方模

写 \(D(L)\) 为 \([0,L)\) 的无平方差容量。以下用[一致放大](nested-interval-amplification.md)给出的任意固定 \(1/2<\gamma<0.758076425\) 和常数 \(c_\gamma>0\)，使 \(D(XM)\ge c_\gamma X^\gamma D(M)\)。分析对象是同一份真实点集，无需就不同分母更换极值样本。

## 高次素因子不产生增长级损失

设 \(Z\subset[0,L)\) 为无平方差集，\(m=|Z|\ge vD(L)\)，\(K=\lceil L/m\rceil\)。定义
\[
 F_Z(a/q)=m^{-1}\sum_{x\in Z}e^{2\pi i ax/q},\quad
 A_Z(q)=\sum_{\substack{0\le a<q\\(a,q)=1}}|F_Z(a/q)|^2,\quad
 P_Z(q)=\mathbb P[q\mid X-X'],
\]
其中 \(X,X'\) 独立均匀于 \(Z\)，\(A_Z(1)=1\)。令 \(s(q)\) 为 \(q\) 的全部奇赋值素因子的乘积，则 \(qs(q)\) 是 \(q\) 的最小平方倍数。对充分大的 \(L\)，\(K^2\le L\)。对 \(q\le K\) 有
\[
 \frac{A_Z(q)}q\le P_Z(q)
 \le \frac{s(q)}m D\!\left(\left\lceil\frac{L}{qs(q)}\right\rceil\right)
 \ll_{\gamma,v} q^{-\gamma}s(q)^{1-\gamma}.                         \tag{1}
\]
第一步是模 \(q\) 正交性，只保留既约频率。一个模 \(q\) 类拆成 \(s(q)\) 条模 \(qs(q)\) 的纤维，每条约去平方步长后仍然合法，故单类占位具有式 (1) 的容量界。对 \(u=\lceil L/(qs(q))\rceil\)，取 \(X=\lfloor L/u\rfloor\gg qs(q)\) 后应用一致放大。至于 \(K^2\le L\)，取 \(M=1\) 的放大式即给 \(m\gg_{\gamma,v}L^\gamma\)。

固定实数 \(2\le y\le Y\) 和整数 \(T\ge0\)。设 \(\omega_{(y,Y]}^{[1]}(q)\) 为 \((y,Y]\) 内在 \(q\) 中赋值恰好为一的素数数目。令
\[
    M_y=\left\lfloor\frac{\log L}{\log y}\right\rfloor,\qquad
    M_Y=\left\lfloor\frac{\log L}{\log Y}\right\rfloor .
\]
则
\[
 \sum_{\substack{1\le q\le K\\\omega_{(y,Y]}^{[1]}(q)\le T}}\frac{A_Z(q)}q
 \ll_{\gamma,v}
    \exp\!\big(C_\gamma y^{2-2\gamma}\big)\,2^{M_Y}
             \sum_{j=0}^{\min(T,M_y)}\binom{M_y}j
       +\frac Km.                                                    \tag{2}
\]
先把 \(q\) 唯一拆成 \(q_0q_1q_2\)。\(q_1\) 是 \((y,Y]\) 内赋值恰为一的素数之积，\(q_2\) 是 \(Y\) 以上赋值恰为一的素数之积，其余素幂留在 \(q_0\)。忽略 \(q_0,q_1,q_2\) 的互素性以及乘积的上界，仍可对每个非零差 \(k\) 和每个固定 \(q_0\mid k\) 计数。至多有 \(\sum_{j\le T}\binom{M_y}j\) 个 \(q_1\) 和 \(2^{M_Y}\) 个 \(q_2\)，因为 \(k<L\)。相等点对对原和贡献至多 \(K/m\)，故只需用 (1) 估计所有 \(q_0\) 的权重和。乘法权 \(q^{-\gamma}s(q)^{1-\gamma}\) 在素数 \(\ell\) 的全赋值 Euler 因子为
\[
    1+\sum_{a\ge 1}\ell^{-a\gamma+(1-\gamma)(a\bmod2)}
    =\frac{1+\ell^{1-2\gamma}}{1-\ell^{-2\gamma}}.
\]
对 \(\ell>y\) 去掉 \(a=1\) 后，因子为
\[
    1+\frac{\ell^{-2\gamma}+\ell^{1-4\gamma}}{1-\ell^{-2\gamma}}.
\]
后者的无穷积因 \(\gamma>1/2\) 而有界。前者的有限积取对数，用 \(\sum_{n\le y}n^{1-2\gamma}\ll_\gamma y^{2-2\gamma}\) 即得 (2)。

特别地，所有平方丰满分母（素因子赋值至少为二）在 \(q\le K\) 的能量总和为 \(O_{\gamma,v}(1)\)。所有赋值为一的素因子均不超过 \(y\) 的分母，能量总和为 \(\exp(O_{\gamma,v}(y^{2-2\gamma}))\)，即使其余高次素因子任意大。这两个直接推论可在 (1) 上取 Euler 积得到。

令 \(j=\log L\)。在[严格接触点](strict-log-capacity-contacts-at-shrinking-widths.md)的参数 \(G=\log[D(L)^2/(D(N)D(U))]\gg j^{1-2\kappa}/(\log j)^{1+\delta}\) 下，取
\[
 y=j^c,\quad c(2-2\gamma)<1-2\kappa,\qquad
 Y=\exp(j^\theta),\quad 2\kappa<\theta<1,\qquad
 T=\left\lfloor j^{1-2\kappa}/(\log j)^{3+\delta}\right\rfloor.
\]
式 (2) 给出 \(\exp(o(G))\)。因此在[符号筛的低分母表](root-sign-filters-for-heavy-fibre-matching.md)里，只有含超过 \(T\) 枚 \((y,Y]\) 内赋值恰为一素因子的分母，才可能留下 \(\exp(c_0G)\) 级能量，任意固定 \(c_0>0\) 都适用。限制 \((q,J)=1\) 只降低左侧，所以这一排除对所有根符号筛同时有效。若某原始平方伸缩例使用的素数全都不超过 \(y\)，其所依赖的分母在真实固定比例重端中已落入这个受控部分。对含很多中档一次素因子的分母，式 (2) 尚不给出可吸收的界。

## 两端的短窗容量各自适应平方模

沿用[重纤维联合匹配](aggregate-matchings-in-a-heavy-square-fibre.md)的物理坐标 \(B,C\subset I_N\)、宽度 \(H\)、基根 \(p\)、根和区间 \([R_-,R_+]\) 和相位集合 \(\mathcal H\)。设 \(Z\in\{B,C\}\) 各自落在一条模 \(p^2 d_Z^2\) 的纤维中，\(d_Z\ge1\)，两翼加强后的余类可不同。令
\[
 U_Z=\left\lceil\frac{H}{p^2d_Z^2}\right\rceil,\qquad
 \Xi_Z(J)=\sum_{\{x,x'\}\subset Z}\#
   \{e\mid (|x-x'|/p^2): R_-\le e\le R_+,\ (e,J)=1\}.
\]
按[根符号分组](root-sign-filters-for-heavy-fibre-matching.md)取保留的总边数 \(E_J\)。其中 \(J\) 为 \(p\) 以外 \(s\) 个奇素数之积，\(J=1\) 允许空筛。下界可写成
\[
 \sum_{h\in\mathcal H}\nu_h
 \ \ge\ \frac{2^{-(s+1)}E_J^2}
      {E_J+2D(U_B)\Xi_C(J)+2D(U_C)\Xi_B(J)}
 \quad(E_J>0).                                                        \tag{3}
\]
固定右端两源的根和，则两根固定，且对所有相位共用的左目标都在同一个物理长 \(H\) 的窗口。该目标实际上位于模 \(p^2d_B^2\) 类中，约去新的平方步长即知总目标数至多 \(D(U_B)\)。固定左端两目标时，使用右端的 \(D(U_C)\)。相位分组中的共同邻点计数不再用同一个 \(D(U)\) 上界，其他 Cauchy–Schwarz 步骤不变。这里只使用已知的平方同余，无需按更多根余类分色。

对于不额外筛边 \(J=1\) 的情况，若 \(Z_0\) 为 \(Z\) 约去 \(p^2d_Z^2\) 后的标签集，并写 \(\mathcal X_{Z_0}\) 为[归一化截断约数统计](truncated-divisor-energy-at-heavy-square-fibres.md)，则
\[
   \frac{\Xi_Z(1)}{|Z|^2}
     \ \le\ \sum_{t\mid d_Z^2}
        \mathcal X_{Z_0}\!\left([R_-/t,R_+/t]\cap\mathbb N\right).       \tag{4}
\]
对任意该统计的非零标签差 \(k'\) 和 \(e\mid d_Z^2k'\)，令 \(t=(e,d_Z^2)\)。因为 \(e/t\) 与 \(d_Z^2/t\) 互素，\(e/t\mid k'\)。映射 \(e\mapsto(t,e/t)\) 为单射。由此逐对计数即可，端点不需整齐取整。

若 \(d_B=d_C=d\)，且 \(d^2\le U=\lceil H/p^2\rceil\)，由一致放大得 \(D(U_Z)\ll_\gamma d^{-2\gamma}D(U)\)。设约去共同平方模后的两翼在式 (4) 的每一带都满足 \(\mathcal X_{Z_0}=O(1)\)，则式 (3) 分母的两项共同邻点预算至多
\[
       O_\gamma\big(D(U)(|B|^2+|C|^2)\,d^{-2\gamma}\tau(d^2)\big).
\]
这一费用随 \(d\to\infty\) 而降到 \(o(D(U)(|B|^2+|C|^2))\)。对于平方自由的 \(d\)，此处 \(\tau(d^2)=3^{\omega(d)}\)，即使不筛任何符号，已知的共同平方伸缩所带入的每素数约数因子也有短窗容量来抵消。对两翼不同的 \(d_B,d_C\)，式 (3) 表明右端的约数损失要由左端的短窗容量承担，反方向同理。现有估计没有给出从一翼的约数能量推出对翼相应平方同余的理由。

## 任意共同模数的短窗费用

式 (3) 也可利用非平方附加模数。设翼 \(Z\) 落在一个模 \(p^2d_Z\) 类中，这里的 \(d_Z\) 是任意正整数。写 \(s_Z=\operatorname{sf}(d_Z)\)。固定同组两根和相应的源端点后，目标仍在一个长度 \(H\) 的窗口内；这个模类可拆成 \(s_Z\) 条真平方纤维。于是把 (3) 中对应的 \(D(U_Z)\) 换成
\[
 C_Z=s_Z D\!\left(\left\lceil\frac{H}{p^2d_Zs_Z}\right\rceil\right)
\]
仍成立。若 \(d_Zs_Z\le U\)，一致放大给出 \(C_Z\ll_\gamma D(U)W(d_Z)\)，其中 \(W(d)=d^{-\gamma}\operatorname{sf}(d)^{1-\gamma}\)。

例如对两翼都位于某个模 \(p^2P\) 类的平方自由 \(P\)，共用的短窗因子至多 \(O(D(U)P^{-(2\gamma-1)})\)。将商距离写成 \(Pk\)，把每个根和约数 \(e\mid Pk\) 映入 \(((e,P),\,e/(e,P))\)，可以将同一 \(P\) 新增的约数预算拆成至多 \(2^{\omega(P)}\) 条残余带。故仅由这个模数新增的计数费用，可被小窗容量补偿。结论仍要求控制残余带能量，或者在同一份真实集合的两翼找出可共同使用的大模数。[逐模信息的混合反例](mixtures-obstruct-residue-capacity-control-of-divisor-energy.md)
