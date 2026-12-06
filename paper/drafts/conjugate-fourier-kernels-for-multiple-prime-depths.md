# 不同素数深度上的共轭傅里叶核与同一整数极值集的远距离配对

用 \(S(M)\) 表示模 \(M\) 上不同点对在两个方向均无模平方差的最大点数。设 \(M\) 为奇数，对每个 \(p\mid M\) 写 \(h_p=\lceil v_p(M)/2\rceil\)。记 \(P_-\) 为模四余三的素因子集合，其余素因子组成 \(P_+\)。本节将平方自由情形的奇偶消去推广到各素数可有任意不同深度的模数。[单向扇形核与平方自由奇偶筛](sector-bounds-for-mixed-square-difference-moduli.md)

**定理。** 假定 \(P_-\ne\varnothing\)。取 \(t_p\in(0,1]\) 满足 \(\sum_{p\in P_-}\arctan t_p\le\pi/2\)，定义
\[
 R_p^\pm=\frac{1\pm\sqrt p\,t_p}{1\pm t_p/\sqrt p},\qquad
 \lambda_p=\frac{\sqrt p-t_p}{\sqrt p+t_p},\qquad
 \Lambda=\prod_{p\in P_-}\lambda_p .
\]
则
\[
 S(M)\le
 \frac{M}{\displaystyle\prod_{p\in P_+}p^{h_p/2}
                      \prod_{p\in P_-}(R_p^+)^{h_p}}
 \cdot
 \frac{1-\Lambda}
 {1-\Lambda\displaystyle\prod_{p\in P_-}(R_p^-/R_p^+)^{h_p}} .
 \tag{1}
\]
这里 \(0<\Lambda<1\)，且 \(|R_p^-|\le R_p^+\)。例如将 \(\sqrt p\) 记为 \(d\)，比较 \((1+dt)(1-t/d)\) 和 \(\pm(1-dt)(1+t/d)\)，两种相减分别给 \(2t(d-d^{-1})\ge0\) 与 \(2(1-t^2)\ge0\)。

### 保持共同方向的两个局部核

把模 \(p^{v_p(M)}\) 的全部奇编号数位固定，从零号最低位开始计数，留下 \(h=h_p\) 个自由位。内向差的首个非零自由位 \(j\in\{0,\ldots,h-1\}\) 若为平方单位，则整个物理差为模平方；反之亦然。这是因为该物理差的赋值恰为 \(2j\)，其单位部分的非零平方根可以在奇素数处提升。可用逐坐标加法群 \(\mathbb F_p^h\) 对组内核作傅里叶分解。

固定 \(p\in P_-\)，写 \(t=t_p,\ d=\sqrt p\)。对两个符号取实卷积核 \(K^\pm\)，对角均为一，首个非零位 \(j\) 是非平方时取零。首个非零位是平方的整个壳中，均分质量
\[
 z_j^\pm=(p-1)\frac{\pm t}{d\pm t}\,T_j^\pm,\qquad
 T_j^\pm=1+\sum_{\ell>j}z_\ell^\pm=(R_p^\pm)^{h-1-j}.
\]
最后的等式通过从末位向前递推得到。负号核的条目允许带符号，其非零支撑仍只在同一个正平方方向。其行和为 \((R_p^\pm)^h\)。

对于最后非平凡频率位是 \(j\) 的字符，早于 \(j\) 的壳在该自由位消去平均，晚于它的壳得到全质量，\(j\) 位的均值为 \((-1+i\sigma d)/(p-1)\)，其中 \(\sigma\in\{-1,1\}\) 取决于频率。写 \(\widehat K^\pm\) 为此处特征值，便得到
\[
 \widehat K^+=T_j^+\frac{d}{d+t}(1+i\sigma t),\qquad
 \widehat K^-=T_j^-\frac{d}{d-t}(1-i\sigma t).
\]
因此在每个非平凡频率上恰有
\[
 \lambda_p\widehat K^-=
     (R_p^-/R_p^+)^{h-1-j}\overline{\widehat K^+}.
 \tag{2}
\]
幂零次为一，包括 \(R_p^-=0\) 的末位情形。在常数频率，两者的相同比例为 \(\lambda_p(R_p^-/R_p^+)^h\)。两种比例都是 \([-1,1]\) 中的实数。

对全部方向素数取张量后，构造
\[
 H=\operatorname{Herm}
   \left(\bigotimes_{p\in P_-}K_p^+
            -\bigotimes_{p\in P_-}(\lambda_p K_p^-)\right),
 \qquad \operatorname{Herm}(L)=(L+L^*)/2 .
\]
记一组频率上所有正号局部特征值的乘积为 \(z\)。由 (2) 可知负号张量的特征值为 \(w\bar z\)，其中 \(w\in[-1,1]\) 是该组局部实比例的乘积。故 \(H\) 的特征值为 \((1-w)\operatorname{Re}z\ge0\)。最后一步用 \(\lvert\arg z\rvert\le\sum_p\arctan t_p\)。两个未对称化张量均只在所有分量同时为正平方时非零，系数的正负不会改变这一点；取 Hermitian 部也只增加全体同时反向。其对角为 \(1-\Lambda\)，其行和为
\[
 \prod_{p\in P_-}(R_p^+)^{h_p}
 \left(1-\Lambda\prod_{p\in P_-}(R_p^-/R_p^+)^{h_p}\right)>0.
\]
对模四余一素数的每个自由位另取单位对角、行和 \(\sqrt p\)、支撑在零与平方处的实半正定 Paley 核，再作张量。在固定数位的一组 \(n\) 个顶点中，安全集指示向量的二次型等于安全集大小乘对角值，且不小于行和乘大小的平方除以 \(n\)。将各组的界相加即得 (1)。

### 三个相近的素数与不相等的幂次

设 \(r=|P_-|\ge2\) 固定。取 \(t_p=t=\tan(\pi/(2r))\)，写 \(P=\min P_-\)。若 \(P>t^{-2}\)，所有负号行和 \(R_p^-\) 均严格为负。当 \(E=\sum_{p\in P_-}h_p\) 为奇数时，(1) 的最后分母至少为一，最后分子的上界为
\[
 1-\Lambda\le \sum_{p\in P_-}(1-\lambda_p)
        \le 2t\sum_{p\in P_-}p^{-1/2}\le 2rt/\sqrt P .
 \tag{3}
\]
这一个额外因子与各个方向素数的幂次无关，并可与任意个数、任意深度的对称奇素数分量共用。偶数 \(E\) 仍可使用 (1)，但最后的分子与分母可能完全相消。

例如，取三个不同的模四余三素数 \(p,q,v\in[L,2L]\)，并令 \(M=p^2q^4v^4\)。平方模数的三个自由深度是 \(1,2,2\)。由 \(R_i^+\ge t\sqrt i\)、\(E=5\) 得到
\[
                     S(M)\ll M^{3/4}L^{-1/2}\ll M^{7/10}.
 \tag{4}
\]
这适用于所有这样的素数三元组；素数在模四余三类的素数定理保证 \(L\) 足够大时有这样的选择。对任意固定深度 \(h_1,\ldots,h_r\) 及 \(p_i\in[L,2L]\)，在 \(M=\prod p_i^{2h_i}\) 和奇数 \(E=\sum h_i\) 时，同理有 \(S(M)\ll_{h_1,\ldots,h_r}M^{3/4-1/(4E)}\)。该推论对互不相同的素数成立。

两个方向素数 \(p,q\) 时还可取 \(t_p=t_q=1\)。此时 \(R_i^\pm=\pm\sqrt i\)，若 \(h_p+h_q\) 为奇数，(1) 的最后因子准确地是
\[
 \frac{1-\lambda_p\lambda_q}{1+\lambda_p\lambda_q}
           =\frac{\sqrt p+\sqrt q}{\sqrt{pq}+1}.
\]
这计算的是本证书的改进因子。单纯两个方向素数、尤其是两素数大小很不相同的情形，还有先前以前缀模块限制公共诱导锦标赛的界，应与之分别比较。[已有前缀模块估计](mixed-prime-prefix-modules.md)

### 真正整数极值集的三个尺度

取任意 \(N\ge M\) 及长 \(N\) 区间的任一真正最大无平方差集 \(A\)。在 \(A\) 上连边，要求实际距离大于 \(H\)，且差乘任一预先选定的模 \(M\) 单位后，在某方向为非零模平方。某个平方可以绕模数一圈以上，故这些边可以是纯粹的模冲突。

任一极大匹配的未配点数至多为 \(D(H+1)D(\lceil N/M\rceil)S(M)\)。按物理顺序给未配点贪心着色，任意相距至多 \(H\) 的点颜色不同，只需 \(D(H+1)\) 色。同色的点投影为模安全表，每个余类容纳的点数至多是 \(D(\lceil N/M\rceil)\)，因为 \(M\) 是平方。此即该界。[完整匹配论证](large-directional-prime-powers-and-exact-peak-transport.md)

用已有统一估计 \(D(N)\gg (N/\ell)^\gamma D(\ell)\)，其中 \(\gamma=0.758076425\)，从 (4) 得未配点占比
\[
             \ll (H+1)M^{\,7/10-\gamma}.
\]
因此对每一个固定 \(0<\eta<\gamma-7/10\)，可以取 \(H=\lfloor M^{\gamma-7/10-\eta}\rfloor\)，使匹配覆盖 \(1-O(M^{-\eta})\) 比例的原集。此断言对同一份任意精确整数极值集和每个 \(N\ge M\) 成立，不需要随机选宿主。它约束将整数峰值直接投影到这些混合模数时必须处理的长距离冲突；仍缺少用真实小尺度 \(D(U)\) 为所有大 \(N\) 控制增长的上界。[统一放大](nested-interval-amplification.md)

有限复算使用 `python -B work/check_conjugate_prime_depth_kernels.py`，从实际有向差支撑逐项求傅里叶系数，并覆盖负号行和的三种符号、非平凡频率的末位、偶数与奇数总深度。[复算脚本](../../work/check_conjugate_prime_depth_kernels.py)
