# 真容量平台上的全局二阶半正定松弛仍有幂次缺口

设 \(D(n)\) 为 \(I_n=\{0,\ldots,n-1\}\) 的真实无正平方差容量。取一份精确极值集 \(A\subset I_N\)、\(S=|A|=D(N)\)，再取满足 \(D(B)=S\) 的真实容量平台，其中 \(B=N+q^2(U-1)\)，\(q,U\) 是正整数。令
\[
    V=\bigcup_{i=0}^{U-1}(A+q^2i),\qquad G=G_B[V],\qquad M=|V|.
\]
这里 \(V\) 按实际整数坐标去重，\(G_B\) 的边为真实正平方差。每层都是 \(S\) 点独立集，且平台性给 \(\alpha(G)=S\)。一个实际点 \(x\in V\) 的命中层集合 \(\{i:x-q^2i\in A\}\) 本身无正平方差。于是
\[
                 M\ge \frac{US}{D(U)}.                               \tag{1}
\]
先前的[平台分数团覆盖障碍](incoherent-permutations-on-square-capacity-plateaus.md)只考察团覆盖。这里改为全局非负二阶矩矩阵，并同时要求精确基数等式和真实整层加权不等式。

## 检验的全部约束

给整数 \(k\ge1\) 和候选基数 \(n\)，变量 \(x_v\) 和 \(X_{vw}\) 分别记录占位的一阶、二阶矩，\(v,w\) 遍历全部真实位置 \(V\)。要求
\[
\begin{gathered}
  0\le x_v\le1,\qquad X_{vv}=x_v,\qquad
  \max(0,x_v+x_w-1)\le X_{vw}\le\min(x_v,x_w),\\
  X_{vw}=0\quad(vw\in E(G)),\qquad X\succeq xx^{\mathsf T},\qquad
  \sum_v x_v=n,\qquad X\mathbf 1=nx .
\end{gathered}
\tag{2}
\]
这些等式保留「恰有 \(n\) 点」及其乘以每个占位或空位指示量的版本。对任何由不超过 \(k\) 个完整平移层所成并集的子域 \(Y\)，要求下列三个向量均属于 \(G[Y]\) 的稳定集多面体：
\[
 x|_Y,\qquad
 \left(\frac{X_{iv}}{x_i}\right)_{v\in Y}\quad(x_i>0),\qquad
 \left(\frac{x_v-X_{iv}}{1-x_i}\right)_{v\in Y}\quad(x_i<1).
\tag{3}
\]
这里条件点 \(i\) 可以任取 \(V\) 中的位置，包括 \(Y\) 之外。式 (3) 等价于同时检验域上所有带任意实权重的真实独立集不等式，再乘以一个占位或空位指示量的版本。包括使用整个层、层之间重叠，以及在知道条件点后择域的情形。式 (3) 只指定每个条件的单点边际，未指定多个完整层配置的完整联合分布。

## 以一个矩阵满足全局和局部约束

设 \(\gamma_B\) 为归一化非负余弦多项式在频率限于 \(B\) 以内的平方时，常数项的最小值。由[局部加权核的构造](square-graph-theta.md)可在 \(I_B\) 上构造实相关核 \(K_0\)，满足对角为一、正平方边上为零，且 \(K_0\succeq\gamma_B J\)。该构造使用非负泛函的测度表示及常数原子。取逐项平方 \(K=K_0^{\circ2}\)，再限制到 \(V\)。Schur 乘积给
\[
        K\succeq \gamma_B^2J,\qquad 0\le K_{ij}\le1,\qquad
        K_{ii}=1,\qquad K_{ij}=0\quad(ij\in E(G)).
\tag{4}
\]
例如写 \(K_0=\gamma_BJ+H\)，则 \(2\gamma_BH+H^{\circ2}\succeq0\)。Fan–Lott 定理 1.3 给 \(\gamma_B\ge\exp[-C\sqrt{\log B\log\log B}]\)。[Fan–Lott 原文](https://arxiv.org/html/2610.07765v2#S1)

从 \(V\) 中取一个非空子集 \(W\)，最大化
\[
 \rho(W)=\frac1{|W|}\sum_{i,j\in W}K_{ij}.
\]
写 \(\rho=\rho(W)\)，由 (4) 有 \(\rho\ge\gamma_B^2M\)。对 \(i\in W\)，记 \(R_i=\sum_{j\in W\setminus\{i\}}K_{ij}\)，则
\[
           R_i\ge(\rho-1)/2,\qquad R=\sum_{i\in W}R_i=|W|(\rho-1).
\tag{5}
\]
第一式由删去 \(i\) 后的平均不能上升得到。以下只需 \(\rho>1\)，所以 \(W\) 至少两点。令
\[
 n=\left\lfloor\frac{\rho-1}{4k}\right\rfloor,\qquad
 \lambda=\frac{n(n-1)}R,\qquad
 x_i=\frac{nR_i}R,\qquad X=\lambda K|_W+\operatorname{diag}(x_i-\lambda).
\tag{6}
\]
当 \(n\ge2\) 时，按零扩张到 \(V\)。由 (5)，对角修正非负，故 \(X\succeq0\)。直接相加得到 \(\operatorname{diag}(X)=x\)、\(\sum x_i=n\)、\(X\mathbf1=nx\)。PSD Cauchy–Schwarz 产生 \(z^{\mathsf T}Xz\ge (z^{\mathsf T}X\mathbf1)^2/(\mathbf1^{\mathsf T}X\mathbf1)=(z^{\mathsf T}x)^2\)，所以得到 (2) 的全局半正定要求。

对不同 \(i,v\in W\)，由 (5)–(6) 及 \(R_i\le |W|-1\)，有
\[
\begin{aligned}
 x_v &\le \frac{n}{\rho-1}\le \frac1{4k},\\
 \frac{X_{iv}}{x_i}
   &=\frac{(n-1)K_{iv}}{R_i}\le\frac{2(n-1)}{\rho-1}\le\frac1{2k},\\
 0\le\frac{x_v-X_{iv}}{1-x_i}
   &\le \frac{x_v}{1-x_i}\le\frac1{3k}.
\end{aligned}
\]
这也给 (2) 的全部两点概率不等式。已占条件强制在图中与 \(i\) 相邻的位置为零，且 \(i\) 本身在 \(Y\) 时必占。若 \(i\notin W\)，只需检验空位条件，其余边际仍为 \(x\)。

因为每个层都是独立集，把 \(Y\) 的每个点归到包含它的一层，即可给 \(G[Y]\) 作至多 \(k\) 色的真着色。任何逐点概率不超过 \(1/k\) 的向量都可用「等概率取一色，再按所需比例薄化」实现。已占条件下，先排除 \(i\) 及它的邻点，在剩余图中用同一方法；如果 \(i\in Y\)，最后加回 \(i\)。空位条件直接降低该点保留率为零。由此全部 (3) 同时成立。这个证明对任意分数色数不超过 \(k\) 的 \(Y\) 一样适用，只需把等概率取色换为归一化分数着色。

具体而言，域 \(Y\) 还可由完整平移层和任意平方步长窗口的并指定。一个长 \(u\) 的平方步长窗口有分数色数至多 \((2u-1)/D(u)\)，按其位于各平移极值集中的次数平均即可。若选用 \(k_0\) 层以及长度 \(u_1,\ldots,u_t\) 的平方步长窗口，只要 \(k_0+\sum_j(2u_j-1)/D(u_j)\le k\)，同一份矩阵就同时满足这些域的条件加权不等式。窗口和条件点均可在矩阵确定后选择。[窗口的分数着色](fractional-square-sampling.md)

## 与真实平台容量比较

结合 (1) 和 (6)，同一个全局二阶解给
\[
          \frac n S\ \ge\ \frac{\gamma_B^2 U}{4kD(U)}
                              -\frac{1+1/(4k)}S.
\tag{7}
\]
若 \(B\asymp N\)、\(U\ge N^{\epsilon-o(1)}\)，并用 \(D(U)\ll U^{1-\eta}\) 的真实固定幂上界，则对任意固定 \(0<\delta<1\) 以及 \(k\le(U/D(U))^{1-\delta}\)，右端为 \(N^{\epsilon\eta\delta-o(1)}\) 或更大。在[共同容量平台搬运](dyadic-crossings-on-common-capacity-plateaus.md)中可选取这样的 \(U\)。因此，即使完整二阶矩的协方差为半正定、全部两点分布合法、候选基数在任意一个点的条件下精确守恒，而且可同时查多项式数量的真平移层并集，这些约束仍可能漏掉固定幂。跨尺度增长问题需要这些约束之外的联合信息。[真实固定幂上界](https://hexagonmath.org/pdf/2611.00293v1)

## 有限核验

有限程序使用真平台上的实际平移层和由若干独立集着色平均得到的有理核。它核对了 6 组系统中式 (2) 的全部等式、边约束及精确半正定性，再为各实际整层子域与单点条件显式构造独立集分布，共核验 2,671 项式 (3)。这些小尺度实例检验变换及条件化，式 (7) 的渐近缺口由上面的算术核证明。[整数有理数复核](../../work/check_plateau_semidefinite_conditioned_layers.py)
