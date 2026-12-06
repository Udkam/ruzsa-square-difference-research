# 用同一小尺度控制多素数的点对统计

设 \(A\subseteq I_N=\{0,\ldots,N-1\}\) 非空，\(M=|A|\)，
\(\mu\) 为其均匀概率。令 \(d=y-x\)，\(x,y\) 独立服从 \(\mu\)。
记 \(D(U)\) 为长度 \(U\) 的无正平方差容量。以下估计允许把统计
局限在 \(d\) 的物理小尺度，所有分母共用同一个 \(D(U)\)。
点对傅里叶约定为 \(e(t)=\exp(2\pi i t)\)。

若 \(W(d)=\int_{\mathbb T}e(td)\,d\sigma(t)\)，令
\(V=\|\sigma\|_{\rm TV}\)，允许 \(\sigma\) 是复测度。写
\(\psi_U(d)=\exp(-\pi(d/U)^2)\)，\(U\ge1\)。下面所有界
对权重、模数族和集合一致，故可以看到 \(A\) 后再选它们。
只计 \(d\ne0\) 时，可以把 \(W\) 乘以
\(1-\mathbf1_{d=0}\)，其表示为
\(\sigma-\sigma(\mathbb T)\operatorname{Leb}_{\mathbb T}\)，
所以最多增加两倍的 \(V\)。

## 高斯小窗的大筛

若 \(\mathcal F\subseteq\mathbb T\) 中任意两点圆周距离至少
\(0<\Delta\le1\)，则对任意共同平移 \(\tau\)，
\[
 \sum_{\theta\in\mathcal F}
       \mathbb E\bigl[\psi_U(d)e((\theta+\tau)d)\bigr]
       \ll\frac{U+\Delta^{-1}}{M}.                         \tag{1}
\]
左侧的每一项都是非负实数。这一条无需 \(A\) 无平方差。
高斯乘积积分给出精确等式
\[
 \psi_U(y-x)=\frac2U\int_{\mathbb R}
        e^{-2\pi((x-v)/U)^2}e^{-2\pi((y-v)/U)^2}\,dv .
\]
因此只需对每个 \(v\) 的加权指数和作大筛。为保留局部长度，
将整数按 \(x-v\in[jU,(j+1)U)\) 分组。设
\(b_j=\exp[-\pi(\max\{0,|j|-1\})^2]\)，则
\(\sum_j b_j\ll1\)，且该组中
\(e^{-2\pi((x-v)/U)^2}/b_j\le e^{-\pi((x-v)/U)^2}\)。
按组使用带权 Cauchy–Schwarz，再在每组使用长度
\(\lceil U\rceil\) 的大筛，得到
\[
\begin{aligned}
&\sum_{\theta\in\mathcal F}
 \left|\sum_{x\in A} e^{-2\pi((x-v)/U)^2}e((\theta+\tau)x)\right|^2\\
&\hspace{2em}\ll (U+\Delta^{-1})
    \sum_{x\in A}e^{-3\pi((x-v)/U)^2}.
\end{aligned}
\]
对 \(v\) 积分，再乘 \(2/(UM^2)\)，即得 (1)。
这里使用的大筛可由不交短弧直接得到。对长度 \(J\) 的一组指数和
\(F\)，先平移整数指数到 \([0,J)\)。每个采样点处的 \(|F|^2\)
至多为邻近 \(\Delta\) 弧上的平均值，加上沿该弧的
\(\int|(|F|^2)'|\)。求和并用
\(\int|(|F|^2)'|\le2\|F\|_2\|F'\|_2\le4\pi J\|F\|_2^2\) 即可。
[同一短弧证明在平方步长根带上的应用](all-root-fourier-upper-bound-at-capacity-supports.md)

用 \(\sigma\) 积分、取绝对值，由 (1) 也得到
\[
 \sum_{\theta\in\mathcal F}
 \left|\mathbb E[\psi_U(d)W(d)e(\theta d)]\right|
       \ll V\frac{U+\Delta^{-1}}M .                        \tag{2}
\]
若 \(A\) 无平方差，则固定 \(x\) 后，按
\(jU\le |d|<(j+1)U\) 分段，每一侧可有至多 \(D(\lceil U\rceil)\)
个点。故
\[
             \mathbb E\psi_U(d)\ll D(\lceil U\rceil)/M.     \tag{3}
\]

## 去掉重复导子后的共同素数界

令 \(\mathcal P\subseteq[P,B]\) 为素数族，\(P\ge2\)，
\(\mathcal Q_k\) 为其中恰有 \(k\) 个不同素因子的乘积集。
定义 \(e_j=\sum_{q\in\mathcal Q_j}q^{-1}\)，其中 \(e_0=1\)。
有联合估计
\[
\left|\sum_{q\in\mathcal Q_k}
     \mathbb E[\psi_U W\mathbf1_{q\mid d}]
       - e_k\mathbb E[\psi_U W]\right|
 \ll \frac{V}M\sum_{j=1}^k e_{k-j}\left(\frac{U}{P^j}+B^j\right).
                                                               \tag{4}
\]
对每个 \(q\) 用模 \(q\) 正交性展开 \(\mathbf1_{q\mid d}\)。
去掉常量，再将频率约分到本原导子 \(s\mid q\)。对有 \(j\) 个
素因子的 \(s\)，每个本原频率的累计权为
\[
 \sum_{\substack{q\in\mathcal Q_k\\s\mid q}}\frac1q
      =\frac1s e_{k-j}(\mathcal P\setminus\{p:p\mid s\})
      \le\frac{e_{k-j}}s .
\]
在 \(Q\le s<2Q\) 的带内，各既约分数相距至少 \(1/(4Q^2)\)。
因此 (2) 给该带误差
\(O(V e_{k-j}(U/Q+Q)/M)\)。在全区间
\([P^j,B^j]\) 作二进求和，两项均是几何级数，得 (4)。

若希望专门计量 \(k\) 个不同素数的共同偏差，可以除去低阶导子：
\[
\sum_{q\in\mathcal Q_k}
\left|\mathbb E\!\left[
 \psi_U W \prod_{p\mid q}(\mathbf1_{p\mid d}-1/p)\right]\right|
 \ll \frac{V}M\left(\frac{U}{P^k}+B^k\right).             \tag{5}
\]
因为乘积的 Fourier 展开恰为
\(q^{-1}\sum_{(a,q)=1}e(ad/q)\)，每个导子只出现一次。
对奇素数族，也可用 Jacobi 特征 \(\chi_q(d)=\prod_{p\mid q}\chi_p(d)\)
得到
\[
\sum_{q\in\mathcal Q_k}\left|\mathbb E[
                \psi_U W\chi_q(d)]\right|
       \ll \frac{V}M\left(\frac{U}{P^{k/2}}+B^{3k/2}\right). \tag{6}
\]
这是因为 \(\chi_q\) 只在本原频率上有非零 Fourier 系数，且每个
系数的绝对值恰为 \(q^{-1/2}\)。素数情形由二次 Gauss 和得出，
互素乘积由 CRT 得出。再按相同二进带用 (2)。

**级别内使用同一个低尺度容量。** 若 \(A\) 无平方差，
\(\mathcal R\subseteq[Q,2Q)\) 是 \(T\) 个不同的奇平方自由分母，
则还有
\[
 \sum_{q\in\mathcal R}\left|\mathbb E[\psi_U W\chi_q(d)]\right|
  \ll \frac{\|W\|_\infty}{M}
       \sqrt{T(U+Q^2)D(\lceil U\rceil)}.                  \tag{6a}
\]
权重 \(W\) 在这里仅需逐点有界，无需 Fourier 测度条件。
记 \(r(d)=\mathbb P(y-x=d)\le1/M\)，
\(c(d)=r(d)\psi_U(d)W(d)\)。将 \(d\) 划成长 \(U\) 的组，
如 (1) 的证明用 Gaussian 权的 Cauchy–Schwarz 和局部大筛。
各组平方系数之和分别除以
\(b_j=\exp[-\pi(\max\{0,|j|-1\})^2]\)，
\(\psi_U(d)^2/b_j\le\psi_U(d)\)。因而
\[
   \sum_{\substack{q\in\mathcal R\\(a,q)=1}}
           |\widehat c(a/q)|^2
     \ll (U+Q^2)\|W\|_\infty^2\sum_d r(d)^2\psi_U(d)
     \ll (U+Q^2)\|W\|_\infty^2 D(\lceil U\rceil)/M^2 .
\]
最后用 Jacobi 的本原 Gauss 展开，并对所有 \((a,q)\) 作一次
Cauchy–Schwarz。Gauss 系数的平方和为
\(\sum_{q\in\mathcal R}\varphi(q)/q\le T\)，即得 (6a)。
第一条不等式也可以保留实际的平方差次数能量
\(\sum_d r(d)^2\psi_U(d)\)。它适用于事后指定的分母子族。

**实际平方主弧的负能量。** 令 \(K\ge1\)，\(U=N/K\ge1\)。
令 \(\mathcal R\subseteq[Q,2Q)\) 为 \(T\) 个不同分母，
准许偶分母和有平方因子的分母。记 \(h(u)=(1-2iu)^{-1/2}\)、
\(G(a;q)=\sum_{x\bmod q}e(ax^2/q)\)。对每个既约 \(a/q\)，
允许在 \(K/2\le |u|\le K\) 中取任意子弧 \(J_{a/q}\)，
当 \(K=1\) 时允许从 \(|u|\le1\) 中取。令
\[
 \mathcal E_{Q,K}=\sum_{\substack{q\in\mathcal R\\(a,q)=1}}
     \int_{J_{a/q}}|\widehat\mu(a/q+u/N)|^2
       \left(-\operatorname{Re}\frac{G(a;q)}q h(u)\right)_+du .
\]
这是 \(N\int\) 的归一化。则
\[
      \mathcal E_{Q,K}
       \ll \frac{\sqrt K}{M}\sqrt{T(U+Q^2)D(\lceil U\rceil)} .
                                                              \tag{6b}
\]
因为 \(|h(u)|\ll K^{-1/2}\)，并且区间指示可以用
常数倍的 \(\exp(-\pi(u/K)^2)\) 从上方控制。
对后者作 Fourier 反演，每条全弧的积分恰为
\(K\mathbb E[\psi_U(d)e(-ad/q)]\)，这是非负实数。
于是 \(\mathcal E_{Q,K}\) 至多为 \(\sqrt K\) 乘这个点对谱
关于 \(|G(a;q)|/q\) 的加权和。使用 (6a) 的同一个
大筛平方和推导及
\(\sum_{q\in\mathcal R,(a,q)=1}|G(a;q)/q|^2\le2T\)，
得 (6b)。Gauss 界 \(|G(a;q)|\le\sqrt{2q}\) 可通过展开平方并
在差变量求和得到。这里用同一正高斯包络覆盖了所有选用的子弧。

还可减去随机均匀点对的背景。写
\(m(d)=|\{(x,y)\in A^2:y-x=d\}|\)、
\(b(d)=M^2(N-|d|)_+/N^2\)，并记
\[
 V_U(A)=\sum_{d\ne0}\psi_U(d)\bigl(m(d)-b(d)\bigr)^2.
\]
若 \(Q\ge2\)，同一论证给
\[
 \mathcal E_{Q,K}
 \ll \frac{\sqrt K}{M^2}\sqrt{T(U+Q^2)V_U(A)}
     +\frac{\sqrt K\,T\sqrt Q}M
     +\frac{\sqrt K\,TQ^{3/2}}{N^2}
     +\sqrt K\,T\sqrt Q e^{-c(U/Q)^2}.                       \tag{6c}
\]
为证此式，在物理侧把
\(r(d)\psi_U(d)\) 分解为背景 \(b(d)\psi_U(d)/M^2\)、
对角差以及非对角偏差。对第三项应用 (6a) 的分组平方和，
其系数只付 \(M^{-4}V_U(A)\)。对角差的绝对值至多为 \(1/M\)，
且每个 \(q\) 的 Gauss 绝对值之和至多 \(O(\sqrt q)\)。
至于背景，去掉 \(\psi_U\) 后的 Fourier 和为
\(N^{-2}\left|\sum_{x\in I_N}e(x\theta)\right|^2\)。
再乘 \(\psi_U\) 等价于在圆周与宽约 \(U^{-1}\) 的归一高斯卷积。
在离零点距离 \(\|\theta\|\) 的一半以内卷积，三角背景
至多为 \(O(N^{-2}\|\theta\|^{-2})\)，窗外是
\(O(e^{-cU^2\|\theta\|^2})\)。将 \(\theta=a/q\) 代入，
用 \(\sum_{1\le a<q}\|a/q\|^{-2}=O(q^2)\) 以及
\(\|a/q\|\ge1/q\)，便得到 (6c) 的最后两项。

在 \(QK\ll N^h\)、\(h<1/2\)、\(M\ge N^\beta/C\) 且
\(\beta>3/4\) 时，\(U\gg Q^2\)，(6c) 后三项均小一个固定幂。
例如第一项对角误差至多 \(O(N^{3h/2}/M)\)。
因此若一段负主弧承担 \(N^{-o(1)}\) 的质量 \(\xi>0\)，有
\[
       T V_U(A)\gg \xi^2 M^4/N,\qquad
       T D(\lceil U\rceil)\gg \xi^2 M^2/N.                   \tag{6d}
\]
第二式也可直接用 (6b)。把上一轮的负主弧按 \(Q,K\) 的幂二块
划分，至多 \(O(\log^2 N)\) 块，故至少一块给
\(\xi=N^{-o(1)}\)。真实高斯减去主项的误差在原主弧中一致指数小，
对这一断言没有影响。这给实际差分方差一条跨分母的必要条件，
其右侧只用同一个物理小尺度。还缺足以压过 (6d) 的上界。

式 (6d) 中的 \(V_U(A)\) 甚至可以只计实际非平方的差。
若 \(|d|\) 为非零平方，则 \(m(d)=0\)，这些差对
\(V_U(A)\) 的贡献至多 \(O(\sqrt U M^4/N^2)\)，因为
\(\sum_{k\ge1}\exp(-\pi k^4/U^2)\ll\sqrt U\)。
和阈值 \(\xi^2M^4/(NT)\) 比较，
\(T\sqrt U/N\le Q/\sqrt{NK}\ll N^{h-1/2}\) 小一个固定幂。
所以反常方差不能完全来自禁止的平方位置本身。

也可以把三角背景换成真实差形状的低频平滑
\(\bar m_J=m*g_J\)，其中 \(g_J\) 是 \(\mathbb Z\) 上质量一、
宽度 \(J=Q\log N\) 的离散高斯。其 Fourier 变换满足
\(|\widehat g_J(\theta)|\ll e^{-cJ^2\|\theta\|^2}\)，
可由高斯 Poisson 求和获得。乘 \(\psi_U\) 后，
\(\bar m_J(d)/M^2\) 在 \(a/q\) 处的 Fourier 值至多
\(O(e^{-c(\min\{U,J\}/Q)^2})\)，因为
\(|\widehat m(\theta)|/M^2\le1\)，再按离 \(a/q\) 的
半间距分割高斯卷积。在原主弧 \(U\gg Q^2\) 且
\(U/Q\gg N^{1-h}\)，所以这项是超多项式小量。
对角的收费仍至多 \(1/M\)，因 \(0\le\bar m_J(0)\le M\)。
由此 (6d) 的第一式也适用于
\(\sum_{d\ne0}\psi_U(d)(m(d)-\bar m_J(d))^2\)。
这是尺度约 \(Q\log N\) 的真实短差变差，不要求整体分布接近均匀。

**单一 \(D(U)\) 的后果。** 对无平方差 \(A\)，令 \(P\asymp B\asymp
\sqrt U\)，取 \(k=1\)、\(W=\mathbf1_{d\ne0}\)。由 (3)、(4)，配合
Chebyshev 素数上界，有
\[
 \sum_{p\in\mathcal P}\mathbb E[
       \psi_U(d)\mathbf1_{0<|d|}\mathbf1_{p\mid d}]
       \ll\frac{D(\lceil U\rceil)}{M\log(2U)}
                         +\frac{\sqrt U}{M}.              \tag{7}
\]
对固定 \(k\) 取 \(P\asymp B\asymp U^{1/(2k)}\)，则 (5)、(6)
分别只付 \(O_k(V\sqrt U/M)\) 与 \(O_k(VU^{3/4}/M)\)。
项目已有 \(D(\lceil U\rceil)\gg U^\gamma\)，其中 \(\gamma>3/4\)。
所以 \(V=U^{o(1)}\) 时，这两项都比 \(D(\lceil U\rceil)/M\)
小一个固定幂。这个比较对应平方根分母带。对真平方核的原主弧
\(q(1+|u|)\le N^h\)、\(h<1/2\)，若 \(U=N/|u|\)，
\(q\asymp\sqrt U\) 则有 \(q|u|\asymp N/\sqrt U\ge\sqrt N\)。
故这个平衡带并不覆盖最难的较小分母。真实平方核还有随 \(u\)
变化的 Gauss 相位与时间因子，(7) 的无符号 \(q^{-1}\) 权重
不能直接代替它。[全尺度下界](nested-interval-amplification.md)
· [真实主弧的分母范围](rough-squareclasses-and-signed-square-arcs.md)

## 在真实局部平方点对上加入中等素数的测试

以下使用纪录条件
\(D(l)\le CM(l/N)^\beta\)、\(3/4<\beta<1\)。取
\(z=(\log N)^r\)、\(r<1/(2-2\beta)\)，并沿用局部平方定理中的
\(B_z=1+z^{2-2\beta+\nu}=o(\log N)\) 及固定允许素数组 \(S\)。
写 \(T_z(d)\) 为素数 \(p\le z,\ p\notin S\) 的偶赋值乘积核。
已有至少 \(M^2e^{-O(B_z)}\) 对正差 \(d\ge \eta N\) 同时通过
该偶赋值与 \(S\) 中的局部平方条件。这里可取
\(\eta=e^{-O(B_z)}\)，并要求每个 \(p\in S\) 的赋值小于
相应数位深度 \(v_p(L_p^E)\)，\(E=O(B_z)\)。
[点对定理与 Ramanujan 估计](rough-squareclasses-and-signed-square-arcs.md)

取 \(B_*=\prod_{p\in S}p^{J_p}\)，其中 \(J_p>v_p(L_p^E)+2\)，
\(J_p=O_S(B_z)\)。用 \(\rho_{B_*}(d)\) 记平方根余类的数量，
并令 \(W(d)\) 为 \(\rho_{B_*}(d)T_z(d)\) 乘上
\(\eta N\le d<N\) 及各个 \(L_p^E\nmid d\) 的指示函数。
通过这些条件的 \(d\) 在对应的局部域内确为平方。
取 \(U=N\)，由于 \(\psi_N(d)\ge e^{-\pi}\) 且保留的每个点对
有 \(\rho_{B_*}(d),T_z(d)\ge1\)，有
\[
                         \mathbb E[\psi_N W]\ge e^{-O(B_z)}.
\]

将 \(W\) 中的 \(T_z\) 换成 \(T_{z,L}=\sum_{q\le L}c_{q^2}(d)/q\)，
仍限制 \(q\) 的素因子。对 \(L=e^{C_0B_z}\)，新权重 \(W_L\)
具有 \(N^{o(1)}\) 的 Fourier 测度总变差。事实上 Ramanujan
截断的总变差至多 \(L^2\)，\(\rho_{B_*}\) 的总变差至多 \(B_*\)，
各个不整除条件各付常数，整数区间的指示函数可由 Dirichlet
核表示，付 \(O(\log(2N))\)。后者只需在可能出现的整数 \(d\)
上实现，并由短弧与余弧上的几何级数估计给出。
由真实点对的除数估计和
\(\rho_{p^{J_p}}(d)\le4\sum_{j\le J_p/2}p^j\mathbf1_{p^{2j}\mid d}\)，
有
\[
                    \mathbb E|W-W_L|
                        \ll L^{-\nu}e^{O(B_z)}.            \tag{8}
\]
固定素数的展开因子分别受
\(\sum_j p^{j(1-2\beta)}\) 控制。由于正差窗口排除 \(d=0\)，
这个比较没有对角项。

固定 \(k\ge1\)，并取
\(1-\beta<\alpha\le\sigma<\beta/k\)。
对任意 \(\mathcal P\subseteq[N^\alpha,N^\sigma]\)，
(4) 给 \(W_L\) 的误差 \(N^{-c+o(1)}\)，其中
\(c=\min\{\alpha+\beta-1,\beta-k\sigma\}>0\)。
即使只用 \(\sum_{p\in\mathcal P}1/p\le O(\log N)\)，也只会
多付亚幂因子。对每个非零 \(|d|<N\)，来自这段素数的因子
至多 \(1/\alpha\) 枚。因此换回 \(W\) 时，次 \(k\) 统计的截断
误差也至多固定倍数的 (8)，无需付分母族大小。取 \(C_0\)
足够大，可得
\[
 \frac{\mathbb E[\psi_N W\binom{\#\{p\in\mathcal P:p\mid d\}}k]}
      {\mathbb E[\psi_N W]}
                 =e_k+o(1).                               \tag{9}
\]
结论对观察 \(A\) 后自选的 \(\mathcal P\) 一致成立。
例如 \(k=1\) 且 \(\mathcal P\subseteq[P,2P]\)、
\(P=N^\alpha\)、\(1-\beta<\alpha<\beta\)，其倒数和趋零。
由 (9) 可在保留 \(1-o(1)\) 的权重下排除所有这些素数整除。
更一般地，只要倒数和被某个固定小于一的常数控制，仍可保留
固定正比例的权重。去掉 \(T_z(d)>Z=e^{C_1B_z}\) 的点对，
权重损失至多为 \(\sum_{q>Z}q\mathbb E[
\rho_{B_*}(d)\mathbf1_{d\ne0,\ q^2\mid d}]\)，其中 \(q\) 仍只含
指定的小素因子。展开 \(\rho_{B_*}\) 的逐素数上界后，对由
\(S\) 产生的平方因子 \(R\) 用
\(\mathbb P(d\ne0,\ Rq^2\mid d)\ll_C (Rq^2)^{-\beta}\)。
这是本节开头的纪录条件对平方数列的计数。
若 \(Rq^2\ge N\)，相应事件为空。由此再用 Rankin 尾估计，
权重损失为 \(e^{-\nu C_1B_z+O(B_z)}\)。余下每对权值为
\(e^{O(B_z)}\)，所以还能得到 \(M^2e^{-O(B_z)}\) 个实际点对。

式 (9) 把较大素数的整除测试接回真实纪录极值的局部平方信号，
而 (4)–(7) 在同一物理小窗中给出跨分母的联合统计。现有界
仍无法在较小分母主弧上控制真实平方核的总负量，也没有给出
上下增长指数的比较。

本地独立复算核验了 644 项有重复导子的展开等式和 4,830 项
精确居中除数恒等式，另直接枚举了 39 个有限域 Gauss 模式，
并数值积分核对了 27 组高斯乘积等式。渐近大筛及点对条件
由上述证明给出。
