# 重平方纤维的截断约数统计与小分母能量

设 \(B\subseteq I_L=[0,L)\cap\mathbb Z\) 为一份非空整点集，\(M=|B|\)。给 \(R\ge2\)、固定 \(C>1\) 和任意整模数族 \(\mathcal E\subseteq[R,CR]\cap\mathbb N\)，定义
\[
   \mathcal X_B(\mathcal E)
   =\frac1{M^2}\sum_{\{x,y\}\subset B}
                     \#\{e\in\mathcal E:e\mid x-y\}.
\]
在[联合匹配的中点接口](aggregate-matchings-in-a-heavy-square-fibre.md)中，\(B\) 取模 \(p^2\) 一条纤维左端或右端点的商坐标，\(R\asymp p\sqrt L\)。两端大小相同时，式中的 \(\xi\) 就是两个这样的归一化统计量之和。

## 大模数的统计只剩小的既约分母

写 \(F(t)=M^{-1}\sum_{x\in B}e^{2\pi ixt}\)，并记
\[
 A_B(q)=\sum_{\substack{0\le a<q\\(a,q)=1}}|F(a/q)|^2,\qquad
 w_{\mathcal E}(q)=\sum_{\substack{e\in\mathcal E\\q\mid e}}\frac1e
\]
（\(q=1\) 的和含频率零）。对任何 \(1\le K\le R\)，有精确式及截断界
\[
 \begin{split}
 2\mathcal X_B(\mathcal E)+\frac{|\mathcal E|}{M}
    &=\sum_{q\le CR} w_{\mathcal E}(q)A_B(q),\\
 0\le\sum_{K<q\le CR} w_{\mathcal E}(q)A_B(q)
    &\ll_C \frac{L}{KM}+\frac RM .                                  \tag{1}
 \end{split}
\]
第一行由模 \(e\) 的正交性得到。它按有序点对计数，并扣去 \(M\) 个对角点对。将每个频率约为既约分数，分母为 \(q\) 的频率恰好出现于 \(q\mid e\) 的各项。第二行利用 \(w_{\mathcal E}(q)\ll_C 1/q\)。在一个二倍宽度的分母段 \(Q<q\le2Q\) 内，既约频率在单位圆上的间距至少为 \(1/(4Q^2)\)。对每个频率取等长不交小弧，中心函数值至多为弧内平均值加弧内总变差。对 \(|F|^2\) 求和得到
\[
 \sum_{Q<q\le2Q}A_B(q)
   \le 4Q^2\|F\|_2^2+\|(|F|^2)'\|_1
   \le (4Q^2+4\pi L)/M.
\]
最后按二倍宽度的分母段求和。

若 \(\mathcal E=[R,CR]\cap\mathbb N\)，对 \(q\le c_C R\) 还有 \(w_{\mathcal E}(q)\gg_C1/q\)。事实上其中至少有 \((C-1)R/q-1\) 个 \(q\) 的倍数。于是在 \(M\gg R\) 且 \(K=\lceil L/M\rceil=o(R)\) 时，
\[
       1+\mathcal X_B([R,CR]\cap\mathbb N)
        \ \asymp_C\ 
        \sum_{q\le K}\frac{A_B(q)}q.                                 \tag{2}
\]
在目标范围 \(p=L^{o(1)}\)、\(R\asymp p\sqrt L\)、\(M\gg D(L)\gg L^\gamma\)、\(\gamma>1/2\)，这些大小条件全部成立。完整约数带中多于常数量级的贡献，等价于不超过 \(L/M\) 的既约分母携带的加权质量。这个结论关于任意所指定的真极值集成立，不需在不同模数中更换样本。

对任意子族仍可使用 (1)。若 \(\mathcal E\) 的每个元素都与同一个 \(J\) 互素，则小分母和只遍历 \((q,J)=1\) 的 \(q\)。若 \(\mathcal E\) 只保留素数，或只保留所有素因子都大于 \(K\) 的模数，那么小分母中只留下零频项。因而即使 \(B\) 任意，只要 \(M\gg R+L/K\)，也得到 \(\mathcal X_B(\mathcal E)=O_C(1)\)。这是一个可筛选的充分条件。实际匹配估计还需核查筛选保留的平方边量。

有一个较弱的可检验充分条件。设 \(P_q=\Pr[q\mid X-Y]\)，其中 \(X,Y\) 为独立均匀于 \(B\) 的点。因为 \(A_B(q)\le qP_q\)，若 \(P_q\ll1/q\) 对 \(q\le K\) 一致成立，则 \(\mathcal X_B\ll\log(2L)\)。更一般地，\(\mathcal X_B\gg\log(2L)\) 必要求某个 \(q\le K\) 的 \(qP_q\gg\mathcal X_B/\log(2L)\)。真实重端满足 \(P_q\ll M^{-1}\operatorname{sf}(q)D(\lceil L/(q\operatorname{sf}(q))\rceil)\)，因为一个模 \(q\) 类拆成 \(\operatorname{sf}(q)\) 条真平方步长纤维。若 \(M\gg D(L)\)，一致放大给 \(qP_q\ll q^{2(1-\gamma)}\)，于是造成大损失的单个分母还必须至少达到 \((\mathcal X_B/\log(2L))^{1/(2-2\gamma)}\) 量级。这里的单模约束未提供所有小分母的统一平均分配。

随机整数的截断约数尾界不直接控制 (2)。例如 Ford、Gabdullin 和 Pratt 的定理 1.1 精确计量的是完整整数区间内的尾分布，阈值在对数幂范围。此处的待证量是一个特定稀疏集合的点对差分布。即使绝大部分整数没有某类约数，也不能在这个稀疏分布里直接弃掉它们。[截断约数尾界原文](https://arxiv.org/html/2611.15534v1#S1)

## 亚幂精度内的真实反例

固定 \(0<\kappa<1/2\) 和 \(1-2\kappa<\lambda<1-\kappa\)。写 \(j=\log L\)，令 \(s\) 为所有不超过 \(j^\lambda\) 的奇素数的乘积。取含 \(D(L')\) 个点的真实无平方差集 \(B'\subseteq I_{L'}\)，其中 \(L'=\lceil L/s^2\rceil\)，并令 \(B=s^2B'\subseteq I_L\)。平方伸缩保留合法性。分割原区间给
\[
 M=|B|\ge D(L)/s^2.
\]
对每个 \(q\mid s^2\)，全部既约频率都有 \(F(a/q)=1\)。若 \(R\asymp p\sqrt L\)、\(\log p\asymp j^{1-\kappa}\)，则 \(s^2=L^{o(1)}=o(R)\) 且 \(R=o(M)\)。由 (1) 的精确式和完整约数带的权重下界，
\[
 \begin{split}
   2\mathcal X_B([R,CR]\cap\mathbb N)+O_C(R/M)
   &\gg_C\sum_{q\mid s^2}\frac{\varphi(q)}q\\
   &=\prod_{\ell\mid s}\left(3-\frac2\ell\right)
   \ge \exp\big(c_\lambda j^\lambda/\log j\big).
 \end{split}                                                        \tag{3}
\]
用到的素数定理给 \(\log s=(1+o(1))j^\lambda\) 以及 \(\omega(s)\asymp j^\lambda/\log j\)。因为 \(\lambda<1-\kappa\)，集合大小保留了 \(D(L)p^{-o(1)}\)；因为 \(\lambda>1-2\kappa\)，对数损失可以超过 \(j^{1-2\kappa}\) 的比较余量。即使只使用轻微加强至 \(p^{-o(1)}\) 的重纤维门槛，也无法仅从点数获得可吸收的约数统计界。固定正比例 \(v D(L)\) 的假设不由此构造满足。

该反例可以保留实际的左右两端及其根和区间。取 \(B\) 最左和最右各四分之一的点。每一端和中间的一半在原商坐标里都必须占据 \(\gg L'\) 的跨度。否则，由全尺度放大导出的 \(D(t)\ll(t/L')^\gamma D(L')\) 会使相应区间容纳不了这些点。故在 \(B\) 中，两端各跨 \(\gg L\)，其间距介于 \(cL\) 与 \((1-c)L\) 之间。再把两端乘 \(p^2\) 放进 \(I_N\)、\(N=p^2L\)，取满足 \(4H\le g\)、\(H\le L\) 的相位宽度。实际根和带 \([2\lfloor\sqrt{g-2H}\rfloor,2\lfloor\sqrt{N-1}\rfloor]\) 的两个端点都是 \(\asymp\sqrt N\)，其宽度也为 \(\asymp\sqrt N\)。所以 (3) 同时适用于联合匹配中的真实两端统计。[一致放大](nested-interval-amplification.md)

## 有限核验

程序用各模占位的整数平方和和除数递推反推出既约能量，避免复数舍入。它在真实区间极值集上核对 90 次完整等式，包含完整带、互素带和素数带，再核对 45 组真实的平方伸缩或端点子集的欧拉函数乘积。[整数复算](../../work/check_truncated_divisor_energy.py)
