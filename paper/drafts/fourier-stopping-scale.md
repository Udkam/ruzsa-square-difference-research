# 在指定尺度截停平方差的傅里叶递推

令 \(D(N)\) 是长度为 \(N\) 的整数区间中无非零平方差集合的最大大小。OpenAI 的固定幂证明控制一个非负的 \(d\) 线性泛函 \(Y(n,A)\)。在递推首次越过给定尺度 \(U\) 时停止，可以得到一个显含 \(D(U)\) 的估计。另有一族实际整数禁差问题，满足相同的递推与混合切片估计，却在 \(K\) 和 \(K^2\) 之间发生固定幂的偏离。

## 首次越过 \(U\) 时的上界

沿用原证明的参数 \(\beta=10^{-5}\)，\(\gamma=1/64\)，\(\tau=\beta\gamma/[1000(d+1)]\)，\(\sigma=\gamma\tau/4\)；\(M_0\ge8\) 是固定整数，\(a=a_0\) 是原证明选取的收缩指数，满足 \(0<a<\sigma\)。所有隐常数均与 \(U,N\) 无关。对充分大的整数 \(U\) 和任一 \(N\ge U\)，有
\[
 \frac {D(N)}N\ll
 \left(\frac UN\right)^{a/d}
 \left(U^{2\beta+2\tau}\frac{D(U)}{U}+U^{-\sigma/d}\right).       \tag{1}
\]
下面说明第一项如何来自实际小区间的基数，以及第二项如何随递推传递。[原稿的参数与泛函定义](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/transfer.tex#L31-L54)

记 \(\mathcal Y(n)=\max_A Y(n,A)\)，其中 \(A\) 遍历长度 \(n\) 区间中的无平方差集合。原稿的递推为
\[
 \mathcal Y(n)\le C n^{-\sigma}+(1+u_n)
 \left((1-\rho)\mathcal Y(n_\varnothing)+
 \rho\!\!\sum_{\substack{B\ne\varnothing\\q_B\le n^\tau}}
 \eta_B\mathcal Y(n_B)\right),\qquad
 n_B=\left\lceil\frac n{(M_0q_B)^2}\right\rceil.                 \tag{2}
\]
这里 \(B\) 遍历原稿选择的有限素数集的子集，\(q_B\) 是其素数乘积，\(q_\varnothing=1\)，\(\eta_B\ge0\)，\(0<\rho\le1\)，且 \(u_n=(1+M_0^2 n^{2\tau-1})^d-1\to0\)。原稿对这个 \(a\) 证明 \(\sum_{B\ne\varnothing}\eta_B q_B^{2a}\le1/4\) 及 \(\theta=M_0^{2a}(1-\rho+\rho/4)<1\)。所以对所有充分大的 \(n\)，把 (2) 乘以 \(n^a\)，再写作 \(H(m)=m^a\mathcal Y(m)\) 的递推后，全部子项系数之和至多是同一个 \(\theta'<1\)。这里用的是 \(n^a/n_B^a\le(M_0q_B)^{2a}\)。[原稿的递推系数](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/induction.tex#L17-L50) · [收缩指数与加权质量界](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/induction.tex#L196-L238)

取 \(U\) 大于上述阈值。从 \(N\) 开始向较短区间递推，遇到第一个 \(m<U\) 即停止。因每个父尺度 \(n\ge U\) 满足 \(q_B\le n^\tau\)，其子尺度至少为 \(M_0^{-2}n^{1-2\tau}\)。每条分支都严格缩短，故末端尺度属于
\[
           M_0^{-2}U^{1-2\tau}\le m<U.                            \tag{3}
\]
记这些整数上的 \(H\) 最大值为 \(H_*\)。因 \(a-\sigma<0\)，任意未停止节点的加性项至多为 \(C U^{a-\sigma}\)。由强归纳，
\[
                 H(N)\le H_*+\frac{C}{1-\theta'}U^{a-\sigma}.     \tag{4}
\]
事实上若所有子项都已被右边控制，代回递推得到的上界至多为 \(\theta'H_*+C U^{a-\sigma}/(1-\theta')\)。[原稿中的子尺度取整与严格缩短](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/induction.tex#L244-L275)

尺度 \(m\) 的每个傅里叶系数是 \(m^{-1}\sum_{n\in A}e(-n\xi)\)，其绝对值至多为 \(|A|/m\)。至多保留 \(2m^{2\beta}\) 个频率，而定义 \(Y\) 的联合分布总质量为一。于是
\[
        0\le\mathcal Y(m)\le\left(2m^{2\beta}D(m)/m\right)^d .
\]
由 (3)、\(D(m)\le D(U)\) 和 \(m^a\le U^a\)，得 \(H_*^{1/d}\le 2M_0^2 U^{a/d}U^{2\beta+2\tau}D(U)/U\)。原证明的均值不等式给出 \(D(N)/N\le\mathcal Y(N)^{1/d}\)。对 (4) 开 \(d\) 次方，便得 (1)。[傅里叶提升的系数](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/lifts.tex#L27-L43) · [频率个数、概率质量和最后的均值不等式](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/induction.tex#L241-L298)

固定 \(U\) 后让 \(N\to\infty\)，式 (1) 给出的上增长指数仍为 \(1-a/d\)。取 \(N=U^2\) 后，即使第一项足够小，第二项单独仍为 \(U^{-(a+\sigma)/d}\) 的密度上界项。因此 (1) 的推导没有得到 \(D(U^2)\le U^{o(1)}D(U)^2\)。

另一条可能的补强是在真实集合中寻找某个短模数下占比明显较高的余类。其量词有实际限制。给定任一预先指定的 \(Q(N)=N^{o(1)}\)，可取素数 \(p=N^{o(1)}\) 且 \(Q=o(p)\)。令 \(B\) 为长 \(\lfloor N/p^2\rfloor\) 区间的真极值集，构造
\[
                  A=p^2B+p\{0,\ldots,p-1\}\ \subset I_N,
                  \qquad I_N=\{0,\ldots,N-1\}.
\]
不同低位的差有 \(p\)-进赋值一；相同低位则由 \(B\) 的无平方差条件保护。因此 \(A\) 真无平方差。分块给出 \(|A|=pD(\lfloor N/p^2\rfloor)\ge D(N)/(3p)\)（充分大 \(N\)）。对任意整数窗口 \(J\)、任意 \(1\le q<p\) 与余类 \(c\)，若 \(s=|A\cap J|\)，则
\[
       \big||A\cap J\cap(c+q\mathbb Z)|-s/q\big|\le s/p+2 .
\]
每个源点贡献一段长 \(p\) 的步长 \(p\) 数列，按模 \(q\) 计数与段长除以 \(q\) 相差小于一，至多两段被窗口截断。特别地，所有 \(q\le Q\) 及 \(s/Q\to\infty\) 的窗口相对误差一同趋零。该构造覆盖预定的亚幂模数范围，而 \(q=p\) 会立即检测到偏置。写 \(b=\limsup\log_ND(N)\)，若希望抵抗任意事后挑选的亚幂模数，可沿峰值 \(n\) 取 \(M=p^2n\)、\(p=M^{t+o(1)}\)，其中 \(0<t<1/2\) 固定，得到 \(|A|=M^{b-(2b-1)t+o(1)}\)。若上下指数有差，取充分小的固定 \(t\) 后该幂仍高于下指数。

## 保留同一解析递推的整数禁差族

设 \(F\) 是一个包含所有正平方的禁差集，并且对每个 \(r,d\ge1\) 都满足 \(d\in F\iff r^2d\in F\)。以 \(D_F(n)\) 表示这一族的独立数，并将 \(\mathcal Y_F(n)\) 定义为同一个 \(Y(n,A)\) 在无 \(F\) 差集合上取最大。对这个新的最大值，(2) 的各个常数和系数仍然有效，(1) 也可整体换成 \(D_F\)。

为核对这里的限制，回到原证明中的实际切片 \(A'_j=\{n':D^2n'+c_j\in A\}\)，其中 \(D\) 是该切片的模数。若两个切片点相差 \(f\in F\)，原集合便有差 \(D^2 f\in F\)，因此每个 \(A'_j\) 都无 \(F\) 差。原稿先得到这些实际切片的 \(Y(n',A'_j)\) 上界，再放宽为最大值。这里可以在无 \(F\) 差集合中取这个最大值。混合泛函的估计由同一个 Hölder 不等式得到。对有序区间的抵消只要求集合无平方差，仍适用于每个 \(F\) 合法集合。把这两条估计代回原稿的非负系数递推，即得上述结论。这一检查保留了所有原有限域测度和实际整数切片。[切片的定义及其平均](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/transfer.tex#L229-L296) · [切片泛函与混合估计](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/transfer.tex#L314-L372) · [有序区间的平方差假设](https://github.com/openai/math/blob/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/contraction.tex#L63-L76)

**平方尺度上的偏离。** 存在满足上述条件的单个 \(F\) 和无穷多个 \(K\)，使
\[
       \frac{D_F(K^2)}{D_F(K)^2}
       \ge K^{1/2-2\log_{25}2-o(1)}
       =K^{0.06932344\ldots-o(1)}.                                \tag{5}
\]
下面对已有禁差构造中的阈值依赖作显式估计。令 \(\operatorname{sf}(d)\) 是 \(d\) 的平方自由核，即 \(d=\operatorname{sf}(d)r^2\)。令 \(\mathcal C_0\) 为模 5 余 2 或 3 的平方自由数，\(\mathcal C_*\) 为 \(\mathcal C_0\) 再并上所有被 5 整除的平方自由数。对 \(\mathcal C_0\subseteq\mathcal C\subseteq\mathcal C_*\)，禁止 \(\operatorname{sf}(d)\notin\mathcal C\) 的距离。这样必禁真平方，并且乘以任何非零整数平方都不改变合法性。已有构造证明，若 \(\mathcal C\setminus\mathcal C_0\) 有限，则对每个 \(\varepsilon>0\) 有 \(D_F(n)\ll_{\mathcal C,\varepsilon}n^{\alpha+\varepsilon}\)，其中 \(\alpha=\log_{25}2\)。证明按五进制偶数位至多两个子分枝给叶子编号，同编号点之间的所有差只有有限多个允许核，再按等平方自由核的差对使用除数界。[有限核的完整证明](homogeneous-counterexample.md)

取 \(N=25^k\)，用 \(E\) 表示五进制偶数位只能为 \(0,2\)、奇数位任意的 \(N\) 以内整数，记 \(H=10^k\)。将 \(E\) 在模 \(N\) 下乘以均匀随机的 \(a^{-1}\)，其中 \(a\equiv1\pmod5\)。选最小非负代表。此过程保留对 \(\mathcal C_*\) 的合法性。若 \(d<N,\ j=v_5(d)\)，则对每个 \(x\in E\)，有
\[
             \mathbb P(x+ad\in E\bmod N)\ll (H/N)(5/2)^{j/2}.
\]
事实上 \(ad\) 在模 \(5^{j+1}\) 的指定余类中均匀，而每个模 \(5^j\) 余类占据的 \(E\) 点至多为 \(H/(10^{\lfloor j/2\rfloor}2^{\,j\bmod2})\)。[五进制构造与余类抽样](homogeneous-counterexample.md#adding-a-large-set-while-preserving-all-earlier-scales)

要排除平方自由核至多为 \(L\) 的全部差，只需计数 \(d=cr^2<N,\ c\le L\) 的边，允许对同一距离重复计数。对 \(R\ge1\) 有 \(\sum_{r\le R}(5/2)^{v_5(r)}\le 2R\)。另按 \(j=v_5(c)\) 分组，得
\[
 \sum_{c\le L}c^{-1/2}(5/2)^{v_5(c)/2}
 \le 2\sqrt L\sum_{j\ge0}\left(\frac{\sqrt{5/2}}5\right)^j
 \ll\sqrt L .
\]
将两个估计代回逐差概率并对 \(x\in E\) 求和，得边数期望至多
\[
 \ll \frac{H^2}{N}\sum_{c\le L}(5/2)^{v_5(c)/2}
             \sum_{r\le\sqrt{N/c}}(5/2)^{v_5(r)}
 \ll H^2\sqrt{L/N}.
\]
取一个不超过平均值的乘子。在有 \(H\) 个顶点、\(e\) 条边的图中，独立数至少为 \(H^2/(H+2e)\)。因 \(H\ge\sqrt N\)，对每个 \(1\le L\le N\) 都能得到同一绝对常数 \(c_*>0\) 及大小至少为 \(c_*\sqrt{N/L}\) 的集合 \(B\)，其所有正差的核都属于 \(\mathcal C_*\) 且大于 \(L\)。

从 \(\mathcal C_0\) 开始，在第 \(j\) 轮只保留此前准许的有限多个额外核。由有限核界，选择 \(K_j=25^{m_j}\) 足够大，超过此前全部尺度，且当前 \(D_F(K_j)\le K_j^{\alpha+1/j}\)。在刚才的构造中取 \(N=K_j^2,L=K_j\)，得 \(|B_j|\ge c_*\sqrt{K_j}\)。把 \(B_j\) 的正差中此前未准许的全部核加入；这些核都大于 \(K_j\)。下一轮要求 \(K_{j+1}>K_j^2\)。取全体准许核的并集。它在 \([0,K_j)\) 上保持当时的独立数，因为该区间中所有差的核都小于 \(K_j\)；\(B_j\) 仍给出最终 \(D_F(K_j^2)\) 的下界。相除即得 (5)。

因此，平方步长切片、已有的多线性抵消和递推 (2) 可以同时适用于一个在平方尺度间损失固定幂的整数问题。若要对原题建立 \(D(K^2)\le K^{o(1)}D(K)^2\)，额外论据须能利用原题允许哪些非平方差，或以别的方式把原题与上述 \(F\) 区分开来。式 (5) 涉及的类比问题额外禁止若干非平方差；真正 \(D(K^2)/D(K)^2\) 的行为仍未判定。
