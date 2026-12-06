# 循环平方纤维的条件碰撞预算

设 \(E\subseteq I_N\) 为非空无正平方差集，\(S=|E|\)，\(D(n)\) 为真实有限容量。对整数根 \(d\) 写
\[
Z_d=S^{-1}\#\{(x,y)\in E^2:d^2\mid x-y\}.
\]
对互异素数 \(p,q,r\)，记 \(d_1=pq,\ d_2=qr,\ d_3=rp\)，\(M_i=D(\lceil N/d_i^2\rceil)\)。循环联合矩为
\[
\Phi_{pqr}(E)=\frac1S\sum_{x\in E}
\prod_{i=1}^3\frac{|E\cap(x+d_i^2\mathbb Z)|}{M_i}.
\]
下文把一个联合矩见证分解成沿固定真实平方纤维的条件方差，可在看到集合和前两枚素数之后对全部第三枚素数同时收费。[此前的重叠纤维与 Finner 估计](overlapping-root-finner-capacity.md)

## 从循环矩到交纤维碰撞

将 \(p^2,q^2,r^2\) 的 CRT 占位表记为 \(n_{ijk}\)，边缘矩阵记为 \(A_{ij},B_{jk},C_{ki}\)。令 \(T=\sum n_{ijk}A_{ij}B_{jk}C_{ki}=S\Phi_{pqr}\prod_i M_i\)。有限 Cauchy–Schwarz 和矩阵的 Frobenius 范数给出
\[
\begin{aligned}
T^2
&\le \left(\sum n_{ijk}^2\right)\sum_{ijk}(A_{ij}B_{jk}C_{ki})^2,\\
\sum_{ijk}(A_{ij}B_{jk}C_{ki})^2
&\le \left(\sum A_{ij}^4\sum B_{jk}^4\sum C_{ki}^4\right)^{1/2}\\
&\le S^{3/2}(M_1M_2M_3)\bigl(Z_{d_1}Z_{d_2}Z_{d_3}\bigr)^{1/2}.
\end{aligned}
\]
第二行是对逐元素平方的三个矩阵用 \(\operatorname{tr}(XYZ)\le\|X\|_F\|Y\|_F\|Z\|_F\)。最后一行使用 \(\sum A_{ij}^4\le M_1^2\sum A_{ij}^2=M_1^2SZ_{d_1}\)，另外两个矩阵同理。因而
\[
\Phi_{pqr}(E)^2\le
\frac{Z_{pqr}\sqrt{S Z_{d_1}Z_{d_2}Z_{d_3}}}{M_1M_2M_3}
\le \frac{Z_{pqr}\sqrt S}{\sqrt{M_1M_2M_3}}.
\tag{1}
\]
式 (1) 要求实际交纤维发生碰撞，超出了交纤维最大容量的单个上界。若峰值处的 \(\Phi\) 仅有亚幂损失，则有 \(Z_{pqr}\ge D(U)N^{-o(1)}\)，其中 \(U=\lceil N/(pqr)^2\rceil\)。确切地说，成立条件是 \(D(U)\sqrt S/\sqrt{M_1M_2M_3}\le N^{o(1)}\)，在中间尺度达到上指数且各长度为固定正幂时由上指数定义推出。

## 固定一对素数后的条件方差

固定 \(p,q\)，令 \(L_{pq}=\lceil N/(pq)^2\rceil\)。对任意有限族互异素数 \(r\in[P,2P]\setminus\{p,q\}\)，有
\[
\sum_r \bigl(r^2 Z_{pqr}-Z_{pq}\bigr)\ll L_{pq}+P^4 .
\tag{2}
\]
各被加项非负。证明将每个模 \((pq)^2\) 的实际纤维除以该步长，得一份位于 \(I_{L_{pq}}\) 的商坐标集 \(E_c\)。因 \(r\) 与 \(pq\) 互素，模 \(r^2\) 下商坐标相等和真实位置相等是同一个条件。对每个 \(c\) 有精确等式
\[
\sum_{a=1}^{r^2-1}
 \left|\sum_{z\in E_c}e^{2\pi iaz/r^2}\right|^2
 =
r^2\sum_{j\bmod r^2}|E_c\cap(j+r^2\mathbb Z)|^2-|E_c|^2.
\]
由固定 \(r\) 的有限 Fourier 正交得到等式。对不同 \(r\) 的非零频率约分后，分母为 \(r\) 或 \(r^2\)，所有频率相异，且分母至多 \(4P^2\)。应用经典加性大筛，先对 \(r,a\) 求和，再对 \(c\) 求和，得到 \((L_{pq}+O(P^4))\sum_c|E_c|\)。除以 \(S\) 即得 (2)。大小和真实小尺度空间分布均可依赖 \(p,q\)，无需将不同 \(r\) 的事件视为独立。[Montgomery–Vaughan 的大筛](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

联立 (1)、(2) 给出精确归一化的预算
\[
\sum_r
\left[
r^2\,\frac{M_1M_2M_3}{\sqrt{S Z_{d_1}Z_{d_2}Z_{d_3}}}\,
\Phi_{pqr}(E)^2-Z_{pq}
\right]_+
\ll L_{pq}+P^4 .
\tag{3}
\]
可以在式 (3) 中用 \(\sqrt{M_1M_2M_3/S}\) 代替分式系数，得到不必测量三个边缘碰撞数的较弱版。

例如，沿 \(D(L)=L^{b+o(1)}\) 的上指数序列取 \(P=\lfloor L^{1/4}\rfloor\)，\(N=\lceil LP^4\rceil\)。在 \([P,2P]\) 中固定任意两枚素数 \(p,q\)。对任意真独立集 \(E\subset I_N\) 和固定 \(0\le \sigma<1-b\)，使 \(\Phi_{pqr}(E)\ge P^{-\sigma}\) 的第三枚素数至多有
\[
                 P^{\,2(1-b)+2\sigma+o(1)}.                 \tag{4}
\]
确实 \(M_i=P^{4b+o(1)}\) 一致成立，\(S\le P^{8b+o(1)}\)，而 \(Z_{pq}\le M_1\)。每枚这样的 \(r\) 在 (3) 中贡献至少 \(P^{2+2b-2\sigma-o(1)}-P^{4b+o(1)}\)，前项严格主导。右侧为 \(O(P^4)\)。误差一致于 \(E,p,q\)，因而可以在看过 \(E\) 后指定第一对。式 (4) 约束每份真实集合上各前缀对的全部延续素数，仍允许某个个别延续。

## 共同宿主的小编辑

给相同的 \(N,p,q,r\)，令 \(E,F\subset I_N\) 为两份非空合法集。每个被删点在四元组 \(T(E)\) 的任意一个固定位置至多出现 \(\prod_i M_i\) 次。若它是中心，这由三个臂直接给出。若它是第 \(i\) 条臂的末端，与之同纤维的中心至多有 \(M_i\) 个，每个中心再选另两条臂。通过共同子集删除、添回各自差集，得到
\[
|\Phi_{pqr}(E)-\Phi_{pqr}(F)|
\le 5\,\frac{|E\triangle F|}{\max\{|E|,|F|\}} .
\tag{5}
\]
归一化的额外一项来自 \(\Phi\le1\)，用规模较大者为比较分母。于是若从某个固定 \(E\) 编辑至多 \(P^{-\sigma}|E|/10\) 个点，那么所有这样的真集合 \(F\) 能达到 \(\Phi_{pqr}(F)\ge P^{-\sigma}\) 的 \(r\) 仍须属于同一张大小由 (4) 控制的短名单。允许对每个 \(r\) 独立选择编辑方案。

同样，若阈值为 \(u=P^{-o(1)}\)，编辑半径至多 \(u|E|/10\)，则全部这样的 \(F\) 在全部高矩三组中用到的素数轴，均属于 \(E\) 在阈值 \(u/2\) 的例外集合。结合对整张轴表的估计，在 \(N\asymp P^8\) 时这些轴总数仍至多为 \(P^{2(1-b)+o(1)}\)。这里允许每组素数有不同的编辑，并可自适应选择整组三轴。[自适应素数轴集的全局界](adaptive-prime-axis-exceptions-for-overlapping-moments.md)

这里的开口仍是真峰值是否必然产生高矩的例外素数，以及能否以不依赖近满重叠占位的新论证替代它。大筛给的是条件证书的总费用，不能仅由候选很少便排除那个可能有效的自适应证书。

## 核验

循环矩到交纤维的三次有限 Cauchy–Schwarz 步骤使用等价的四次幂形式写入 Lean，保留三个臂各自的四阶矩。渐近大筛和指数估计由上面的纸笔证明给出。独立整数程序用真实无平方差集和穷举得到的 \(D\) 检查了 1,280 个循环矩、CRT 交纤维及条件方差值，还有 640 次编辑稳定性比较，其中有 61 对不同且互不包含的宿主。[Lean](../../MathlibResearch/CyclicCellCollisions.lean) · [复算脚本](../../work/check_conditional_cyclic_collisions.py)
