# 纪录极值集中粗糙的平方类与真实平方核的负主弧

记 \(D(N)\) 为 \(I_N=\{0,\ldots,N-1\}\) 上的无正平方差容量。
固定 \(3/4<\beta<1\)、\(C\ge1\)，设 \(A\subseteq I_N\) 无正平方差，
点数为 \(M\)，且
\[
             D(l)\le CM(l/N)^\beta\qquad(1\le l\le N).             \tag{1}
\]
当 \(N\) 是 \(D(N)/N^\beta\) 的左纪录且 \(A\) 是精确极值集时，
(1) 以 \(C=1\) 成立。对 \(0<r<1/(2-2\beta)\)，令
\(z=(\log N)^r\)。记 \(\kappa=2\beta-1\)，固定足够小的
\(\nu>0\) 使 \(\nu<\kappa\)、\(r(1-\kappa+\nu)<1\)，置
\(B_z=1+z^{1-\kappa+\nu}=o(\log N)\)。

**点对结论。** 设 \(S\) 是任意固定、满足扇形核辐角条件的
素数集，允许为空。对充分大的 \(N\)，至少有
\(e^{-O(B_z)} M^2\) 个 \(x<y\) 满足
\[
 y-x\ge N e^{-O(B_z)},\qquad
 y-x\in(\mathbb Q_p^\times)^2\ (p\in S),\qquad
 v_p(y-x)\ \text{为偶数}\ (p\le z).
\]
这里可以同时要求 \(y-x\) 的平方自由部分大于
\(N^{2\beta-1-\varepsilon}\)，其中 \(\varepsilon>0\) 固定。
因而所得平方自由部分既无小素因子，又通常数值很大。
[固定素数组的扇形辐角条件](sector-kernels-for-joint-prime-square-bias.md)

**真平方频谱结论。** 再假设 \(2\in S\)，固定
\(2-2\beta<h<1/2\)。在下面定义的实平方高斯核中，取分母和弧宽
满足 \(d(1+|u|)\le N^h\) 的主弧 \(\theta=a/d+u/N\)。
只取有素因子 \(p>z\) 或平方自由部分含 \(S\) 之外素因子的分母。
在这些主弧的并 \(\mathfrak B\) 上，真平方核的负贡献满足
\[
 \int_{\mathfrak B}|\widehat\mu(\theta)|^2
                  (-\operatorname{Re}\Theta_N(\theta))_+\,d\theta
     \ge N^{-1}e^{-O(B_z)} .
\]
允许的素因子 \(p>z\) 可以在分母里有
偶指数，因此该断言没有推出残余分母的平方自由部分必然很大。

## 以乘积大小截断 Ramanujan 展开

写 \(e(t)=\exp(2\pi i t)\)，令 \(\mu\) 为 \(A\) 上均匀概率，
\(d=y-x\)。Ramanujan 和 \(c_b(d)=\sum_{a\bmod b,\,(a,b)=1}e(ad/b)\)
在互素的模数间可乘，这是中国剩余定理。除去可被 \(p\) 整除的
分子后得到
\[
 \frac{c_{p^{2j}}(d)}{p^j}
   =p^j\mathbf1_{p^{2j}\mid d}-p^{j-1}\mathbf1_{p^{2j-1}\mid d}.
 \tag{2}
\]
加总到第 \(e\) 层并补常数一，留下的是各个偶赋值层的
\(p^j\) 和末层 \(p^e\mathbf1_{p^{2e}\mid d}\)。
令 \(\mathcal Q_z\) 为只含 \(p\le z,\ p\notin S\) 的正整数，
包括一。对 \(d\ne0\)，有有限展开
\[
 T_z(d):=\sum_{q\in\mathcal Q_z}\frac{c_{q^2}(d)}q
  =\prod_{\substack{p\le z\\p\notin S}}
     \bigl(p^{v_p(d)/2}\mathbf1_{v_p(d)\ {\rm even}}\bigr)\ge0.
 \tag{3}
\]
若右侧某赋值为奇，整个乘积取零。记 \(T_{z,L}\) 为仅取
\(q\le L\) 的和。它在共同有限周期上的 Fourier 系数全部非负，
常数系数为一。且
\(T_{z,L}(0)=\sum_{q\le L,\ q\in\mathcal Q_z}\varphi(q^2)/q\ll L^2\)。
有限的逐素数望远镜恒等式已由 Lean 核验。
[有限除数恒等式](../../MathlibResearch/RamanujanParity.lean)

以下绝对估计允许随 \(z\) 扩大截断范围。若 \(R\) 是平方数、
\((R,q)=1\)，对 \(0<\delta\le1\) 有
\[
 \iint_{\substack{0<|d|\le\delta N\\R\mid d}}
         |c_{q^2}(d)|/q\,d\mu(x)d\mu(y)
       \ll_C 2^{\omega(q)} R^{-\beta}q^{-\kappa}\delta^\beta.
 \tag{4}
\]
由 (2)，左侧被
\(\sum_{b\mid\operatorname{rad}(q)}(q/b)
  \mathbb P(0<|d|\le\delta N,\ Rq^2/b\mid d)\)
控制。若 \(Rq^2\le\delta N\)，固定 \(x\) 后，每条模 \(Rq^2/b\)
的数列可分成 \(b\) 条平方步长数列，窗口长度约为
\(\delta N/(Rq^2)\)。套用 (1)，每个 \(b\) 给
\(O_C(q(\delta/(Rq^2))^\beta)\)。若 \(Rq^2>\delta N\)，
则可用非零倍数的实际位置计数，至多 \(2\delta Nb/(Rq^2)\)
个 \(y\)。因 \(M\ge N^\beta/C\)，除以 \(M\) 后同样得到
所需的界。这个第二分支也覆盖 \(q^2>N\)。

对 \(v=\kappa\) 或 \(\kappa-\nu\)，Euler 乘积给
\[
 \sum_{q\in\mathcal Q_z}2^{\omega(q)}q^{-v}
      \le\exp(O_v(z^{1-v})).
\]
因此 \(q>L\) 的 (4) 之和至多为右端的
\(R^{-\beta}\delta^\beta L^{-\nu}e^{O(B_z)}\)。这一步按整个
\(q\) 截断。它保留了所需正性，同时避免要求分别截断每个素数的幂深。

## 共同赋值与定向平方的点对

用固定 \(S\) 的数位核 \(K_S(x,y)\)，每个轴取 \(E\) 层。
记其一层平方模数为 \(L_p\)，单层对角为 \(d_p<L_p^\beta\)。
该核非负，归一化行和为一，且逐点可由
\[
 K_S(x,y)\ll_S
  \prod_{p\in S}\sum_{j=0}^E d_p^j\mathbf1_{L_p^j\mid d}
 \tag{5}
\]
上界。这里行和一指均匀测度下的核作用，矩阵普通行和等于阶数。
非退化的正条目保证 \(d\in(\mathbb Q_p^\times)^2\)。

令 \(w_{a,T}=w_a*g_T\)，其中
\(w_a(t)=\pi^a\mathbf1_{t>0}t^{a-1}e^{-\pi t}/\Gamma(a)\)、
\(g_T(t)=T e^{-\pi T^2t^2}\)。取 \(a>1-\beta\)，并使
空间扇形的半角加上 \(a\pi/2\) 小于 \(\pi/2\)。
由于 \(T_{z,L}\) 的每个有限周期 Fourier 系数非负，且其周期与
\(K_S\) 的空间周期互素，张量后仍在原扇形内，常量系数仍是一。
按有向 Gamma 核的同一 Plancherel 计算，
\[
 \iint K_S(x,y)T_{z,L}(d)w_{a,T}(d/N)\,d\mu(x)d\mu(y)\ge c_a>0 .
 \tag{6}
\]
常量空间模态在 \(|\xi|\le1/8\) 上给此下界；其他模态的实贡献非负。
该下界不依赖 \(E,L,z,N,T\)，只要求 \(T\ge1\)。
[空间特征与实轴方向](sector-kernels-for-joint-prime-square-bias.md)

对 \(d\ne0\)，有 \(w_{a,T}(d/N)\ll_a |d/N|^{a-1}\)。
用二进距离层将 (4) 与此上界结合，累计到 \(|d|\le\delta N\)
多付的因子为 \(O_{\beta,a}(\delta^{a-1})\)，因为
\(\beta+a-1>0\)。按 (5) 展开并求和，所有固定素数的
\(\sum_j(d_p/L_p^\beta)^j\) 有界。取
\(L=N^\lambda\)，\(0<\lambda<\beta/2\)，把 (6) 中非对角的
\(T_{z,L}\) 替换为 \(T_z\)，误差至多 \(L^{-\nu}e^{O(B_z)}=o(1)\)。

取 \(E=\lceil C_1 B_z\rceil\)、\(\eta=e^{-C_2B_z}\)、
\(Z=e^{C_3 B_z}\)、\(T=\eta^{-1}\log N\)。常数依次取得足够大。
对角在 (6) 中的质量为
\(O(M^{-1} L^2 T^{1-a}\prod_{p\in S}d_p^E)=o(1)\)。
若某个 \(L_p^E\mid d\)，(4) 中该坐标的因子可替换成
\(L_p^{-\beta E}\)，因此这些退化点对合计至多
\(e^{O(B_z)}\sum_p(d_p/L_p^\beta)^E\)。
短差 \(0<|d|\le\eta N\) 的质量至多
\(e^{O(B_z)}\eta^{\beta+a-1}\)。在 \(d\le-\eta N\) 上，单侧卷积
给 \(O(T^{1-a}\exp(-cT^2\eta^2))\)，而 \(K_S\le e^{O(B_z)}\)、
\(0\le T_z(d)\le\sqrt N\)，故负方向质量也为 \(o(1)\)。
最后，若 \(T_z(d)>Z\)，则它等于某个 \(q>Z\)，
\(q\in\mathcal Q_z\)、\(q^2\mid d\)。使用 (4) 的
\(b=1\) 数列计数直接估计 \(q\mathbf1_{q^2\mid d}\)，这一部分
至多 \(Z^{-\nu}e^{O(B_z)}\)。

所余积分有固定正下界，每一对的被积值至多
\(e^{O(B_z)} Z\eta^{a-1}=e^{O(B_z)}\)。
由此得到所述点对数。平方自由部分至多 \(J\) 的差至多有
\(\sum_{s\le J}\sqrt{N/s}\ll\sqrt{NJ}\) 种，每种在 \(A\) 中
至多有 \(M\) 个表示。取 \(J=N^{2\beta-1-\varepsilon}\)
时可去掉这些点对，损失至多 \(O_C(M^2N^{-\varepsilon/2})\)。
更一般的平方类秩计数见独立推导。
[平方类秩与多组自适应修正](rank-of-locally-square-record-differences.md)

## 真平方核的分母切除

令
\[
 \Theta_N(\theta)=N^{-1/2}\sum_{k\in\mathbb Z}e^{-\pi k^2/N}e(k^2\theta).
\]
由于 \(A\) 无平方差，有精确恒等式
\(N\int |\widehat\mu|^2\Re\Theta_N=\sqrt N/M\)。
使用原记录里的高斯 Poisson 计算。主弧
\(d(1+|u|)\le H=N^h\) 上，\(\theta=a/d+u/N\) 且分数已约分，
\(\Theta_N\) 的主项为 \(G(a;d)(1-2iu)^{-1/2}/d\)，
余项一致指数小。主弧外为 \(O(H^{-1/2})\)，因此其归一化贡献
为 \(O(N^{1-\beta-h/2})\)，比 \(e^{-O(B_z)}\) 小一个固定幂。
[高斯核真平方恒等式与主弧展开](record-square-spectrum.md)

这里可改进原本的单分母估计。令 \(s_d=\operatorname{sf}(d)\) 为
平方自由部分，\(d s_d\) 为整除意义下最小的平方倍数。
模 \(d\) 一类只需分为 \(s_d\) 条公差 \(d s_d\) 的平方数列。
代入原证明的高斯平滑及模 \(d\) 正交性，得
\[
 \int_{|u|\le K}\sum_{a\bmod d}|\widehat\mu(a/d+u/N)|^2\,du
 \ll Kd\,s_d\,D(\lceil N/(Kd s_d)\rceil)/M
 \ll_C (Kd s_d)^{1-\beta}.
\]
用于 \(K d s_d\le N\) 时有效。对 \(K\) 的二进距离层配合 Gauss
上界，主项的绝对贡献因而至多为
\[
 O\!\left(\sqrt d\,s_d\sqrt K\,
            \frac{D(\lceil N/(Kd s_d)\rceil)}{M}\right).
\]
在纪录条件下，这进一步给
\[
       O_C\bigl(d^{1/2-\beta}s_d^{1-\beta}K^{1/2-\beta}\bigr).
 \tag{7}
\]
在全部主弧上有 \(Kd s_d\ll H^2=o(N)\)，故可用 (7)。
这保留了分母的平方部分带来的额外节省。

设 \(2\in S\)。考虑分母族 \(d=sq^2\)，其中 \(s\) 只含 \(S\)
中的素数、\(q\in\mathcal Q_z\)。平方自由部分 \(s_d\) 被
\(\prod_{p\in S}p\) 控制，故 (7) 关于 \(s,q,K\) 的界可写为
\(O_{C,S}(s^{1/2-\beta}q^{-\kappa}K^{1/2-\beta})\)。
取 \(B=\prod_{p\in S}p^J\)，其中 \(J=\lceil C_4 B_z\rceil\)；
取 \(Q_0=e^{C_5B_z}\)。用 \(\rho_B(v)=\#\{x\bmod B:x^2=v\bmod B\}\)
构造以下有限分母的平滑有符号和：
\[
 \iint \rho_B(d)T_{z,Q_0}(d)\,w_{1/2,T_0}(d/N)\,d\mu(x)d\mu(y).
 \tag{8}
\]
先在非对角用 \(T_z\) 替换 \(T_{z,Q_0}\)。因为
\(\rho_{p^J}(d)\le4\sum_{j\le J/2}p^j\mathbf1_{p^{2j}\mid d}\)，
(4) 与 Euler 乘积给误差 \(O(Q_0^{-\nu}e^{O(B_z)})\)。
对角本身非负。上述点对在模 \(B\) 有根，且
\(T_z(d)\ge1\)，在 \([0,1]\) 内 \(w_{1/2,T_0}\) 有绝对正下界，
对一切 \(T_0\ge1\) 一致。故选 \(C_5\) 足够大时，
(8) 至少为 \(e^{-O(B_z)}\)。

展开 (8)。模 \(B\) 的根计数在约分分母 \(s\mid B\) 上的系数
是 \(G(a;s)/s\)。另一方面 \(q\) 为奇数，在本原频率处有
\(G(b;q^2)/q^2=1/q\)，正是 \(T_{z,Q_0}\) 的系数。
CRT 使两系数乘积成为分母 \(sq^2\) 的真实二次 Gauss 系数。
时间 Fourier 因子恰是
\((1-2iu)^{-1/2}e^{-\pi(u/T_0)^2}\)。因此 (8) 是目标主弧族的
有限分母、高斯平滑的表达式，归一化与 \(N\int\) 一致。

用 (7) 去掉这两项截断。漏下的 \(s\nmid B\) 由固定素数几何尾
控制，漏下的 \(q>Q_0\) 由 Rankin 尾控制。把
\(|u|>U=e^{C_6B_z}\) 的部分用 (7) 控制，再取
\(T_0>Ue^{C_7B_z}\)，则 \(|u|\le U\) 上的平滑系数与一的差
可以忽略。对无限平滑积分中 \(K d s_d>N\) 的尾部，用
\(d,T_0=N^{o(1)}\)、\(|\widehat\mu|\le1\) 和高斯余尾处理。
依次增大固定常数，可让这些误差都比 (8) 的正下界小任意固定比例。
所有保留的有限分母和 \(|u|\le U\) 也都位于真正主弧内。
所以分母族 \(d=sq^2\) 在 \(N\int\) 中的净贡献为正，且至少
\(e^{-O(B_z)}\)。结合真实平方的零边恒等式及次弧小误差，
该族以外必须承担同量级的负贡献，证毕。

这个结果使用了真实无平方差集的零边恒等式，并缩小了可承担
抵消的分母范围。原指数问题仍缺对残余分母联合能量的上界，
尤其是包含大素因子平方部分的分母，以及包含未获扇形预算的小
定向素数的分母。

有限核验用 Möbius 除数和独立重算了 2,880 个精确赋值乘积，
直接枚举了 215 个 CRT Gauss 模式，并检查了 1,440 次整数
平方数列分解。复算命令为
`python -B work/check_rough_squareclasses.py`。
另一份构造可对真平方根本身加周期权，并将误差控制在稀疏峰值
的主量级之下。[有限复算](../../work/check_rough_squareclasses.py)
· [周期根权与剩余负弧](periodic-root-weights-and-negative-square-arcs.md)

在真实极值集 \(M=D(N)\) 上，后续的平方类二阶矩把可保证的
平方自由部分提高到 \(M N^{-\varepsilon}\)。这些点对还可抽取
端点与平方自由核都互不重复的 \(M N^{-o(1)}\) 条边。
[平方类二阶矩与匹配](joint-ramanujan-bounds-and-signed-tail-obstruction.md#平方类二阶矩与端点互异匹配)
