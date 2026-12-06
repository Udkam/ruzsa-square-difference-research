# 无平方差增长指数的有限证书条件

设 $D(N)$ 为 $I_N=[0,N)\cap\mathbb Z$ 的无平方差容量，记 $a=\liminf\log_N D(N)$、$b=\limsup\log_N D(N)$。公开目录仍把 $a=b$ 列为开放。本次针对 RH、Dirichlet GRH 和 Paley 图猜想的检索没有找到从这些标准猜想推出 $a=b$ 的公开证明。Lê 的综述第 6 页同时列出了平方差极限与移位素数差的幂次界，GRH 出现在后一个问题的表述中。GRH 能控制给定二次非剩余条件的最小见证素数，单个差的见证还需合成足以保留极值增长指数的周期布局。[Tao 的目录第 4b 项](https://teorth.github.io/optimizationproblems/constants/4b.html) · [Lê，问题 3、4](https://home.olemiss.edu/~leth/papers/problems_on_intersective_sets.pdf#page=6) · [Lamzouri–Li–Soundararajan，第 1.1–1.2 节](https://arxiv.org/html/1309.3595#S1.SS2)

以下证明一个可以在有限整数图上检验的充分条件。它只要求在一列高尺度上为一些真实余类提供证书。选中有限证书之后，其增长下界会自动传递给全部尺度。

## 条件定理与定量结论

设 $0<s<1$，且 $N$ 为左纪录，即 $D(j)/j^s\le D(N)/N^s$ 对 $1\le j\le N$ 成立。记 $M=D(N)$，取一份精确极值集 $A\subset I_N$ 和平方模数 $4\le Q\le M/2$。在每个至少含两点的模 $Q$ 余类 $r$，取 $A$ 的最左与最右点 $x_r,y_r$，令

$$
d_r=(y_r-x_r)/Q,\quad
w_r=(d_r/(N-1))^s,\qquad
J_r=[x_r,y_r].
$$

建立一张图 $G$。若 $t-r$ 是模 $Q$ 的平方且 $y_t>x_r$，就将 $r,t$ 连边。互换 $r,t$ 后满足该条件也连边。另取任意余类子族 $V$，令 $e_V(r)$ 为 $r$ 在诱导图 $G[V]$ 中的度数，记

$$
\Gamma(V)=\sum_{r\in V}\frac{w_r}{1+e_V(r)} .
$$

**有限结论。** 若 $V$ 非空，每个满足

$$
0<v<s-\frac{\max\{0,-\log\Gamma(V)\}}{\log Q}
\tag{1}
$$

的 $v$ 都给出对所有整数 $X,L\ge1$ 成立的放大 $D(XL)\ge c_v X^vD(L)$。

**充分条件。** 取任意 $s_j\uparrow b$，从对应的左纪录尺度中取 $N_j\to\infty$。如果能在其中一列选择极值集、平方模数 $N_j^\eta\le Q_j\le D(N_j)/2$ 和子族 $V_j$，其中 $\eta>0$ 固定且 $\Gamma(V_j)\ge N_j^{-o(1)}$，那么 $a=b$。条件中的 $V_j$ 可按整个集合选取，模数也可随尺度改变。

**证明。** 给 $V$ 的顶点取一个均匀随机排列，只保留在自身邻居之前出现的顶点。保留集独立，每个顶点保留概率是 $1/(1+e_V(r))$，所以有一份独立集 $U$ 满足 $\sum_{r\in U}w_r\ge\Gamma(V)$。对 $r\in U$，令标准化区间的长度 $\lambda_r=(y_r-x_r)/(N-1)$。任意两条模 $Q$ 余类都不相交。若 $t-r$ 为模平方，独立性给出 $y_t\le x_r$，恰是有秩区间构造所需的顺序。

由于 $d_r/(N-1)\le1/Q$，将指数从 $s$ 降至 $v$ 会让每个非零分量至少乘上 $Q^{s-v}$。式 (1) 因此给出 $\sum_{r\in U}(\lambda_r/Q)^v>1$。以固定出现次数组成长词可将这些区间变成一个有限有秩块，得到所述全尺度放大。取 $L=1$ 得 $a\ge v$，再让 $j\to\infty$，由 $Q_j\ge N_j^\eta$ 得 $a\ge b$。左纪录不限于一条固定序列，因为每个 $s_j<b$ 都使 $D(n)/n^{s_j}$ 无界。 [有秩块提取与迭代](ranked-type-homogenization.md)

全体余类的权重本身已有下界。若某余类有 $n_r$ 个点，减去最小点并除以 $Q$ 得 $n_r\le D(d_r+1)\le1+D(d_r)$，而左纪录给 $n_r-1\le M(d_r/N)^s$。把所有非空余类相加后，$\sum_r w_r\ge1-Q/M\ge1/2$。因此，如果可以保留亚幂权重的一批余类且其按权平均度为 $N^{o(1)}$，Cauchy–Schwarz 就给充分条件所需的 $\Gamma(V)$。这把待证输入限定在模平方与真实端点次序的冲突图上。[原始跨度计数与 Lean](ranked-pair-period-budget.md)

## 对一类常见模数的联合反检验

采用已有一致放大指数 $\gamma>3/4$，即 $D(XL)\gg X^\gamma D(L)$，记 $\delta=2\gamma-3/2>0$。设 $X_0,Y_0\subset A$ 各含至少 $\rho M$ 个点，并使全部 $x\in X_0$ 在全部 $y\in Y_0$ 左侧。取互异奇素数集合 $\mathcal P$，$m=\prod_{p\in\mathcal P}p$，$m^2\le N$。令 $R$ 为在每个 $p\in\mathcal P$ 下 $y-x$ 均为非零二次剩余的点对比例，则

$$
\left|2^{|\mathcal P|}R-1\right|
\ \ll\ \frac1\rho\left[
 \prod_{p\in\mathcal P}\bigl(1+(1+p^{-1/2})p^{-\delta}\bigr)-1
 \right].
\tag{2}
$$

对任一子乘积 $q\mid m$，模 $q$ 的一类分解为 $q$ 个步长 $q^2$ 的真平方纤维。每类至多有 $qD(\lceil N/q^2\rceil)\ll M q^{1-2\gamma}$ 个点。两侧各自投影到模 $q$ 的概率向量 $f,g$ 因而有 $\|f\|_2\|g\|_2\ll\rho^{-1}q^{1-2\gamma}$。

对每个 $p$，把非零平方指示函数的两倍写成 $1+g_p$，其中 $g_p=\chi_p-\mathbf1_{\{0\}}$。相乘并按非空子集展开。子集乘积为 $q$ 时，对应卷积核在 CRT 坐标上是这些 $g_p$ 的乘积，算子范数至多 $\prod_{p\mid q}(\sqrt p+1)$。这里 $\chi_p$ 的非归一化 Fourier 变换在非零频率的模为 $\sqrt p$，零频为零。可由 $\sum_x\chi_p(x)\chi_p(x+h)=-1$ 对 $h\ne0$ 直接验证，后者通过计数 $z^2=x(x+h)$ 并因式分解得到。分别对每个子乘积套用 Cauchy–Schwarz，所有误差求和即得 (2)。这项推导不要求跨素数的投影分布独立。 [一致放大](monotone-time-changes-for-joint-prime-alphabets.md)

这里可以接在已有的单素数分离块定理之后。先取两份在指定素数下全部跨差均为局部平方的真子集，再用 (2) 添加一批足够大的素数。所得相容点对在各奇素数下仍可逐级开平方，并经 CRT 给指定素数幂乘积下的平方根。只要物理平移窗口长到能纳入根的完整同余进程，仍可用根计数恢复真实平方匹配。[单素数分离块与实际平移](ordered-p-adic-rectangles-and-real-square-matching.md)

式 (2) 也检验一个过强的条件。如果 $Q=m^2\le M/12$，并且所有素数满足 $\sum_{p\in\mathcal P}p^{-\delta}$ 小到使 (2) 右侧不足 $1/2$，那么**全体余类的按权平均度**至少是 $\gg 2^{-|\mathcal P|}Q^{2s-1}$。先删掉至多 $Q$ 个单点余类，再取最左与最右各至少 $M/4$ 个存留点作 $X_0,Y_0$。每个满足 (2) 的点对产生一条 \(G\) 的冲突边，因为非零平方根可提升到模 $Q$，同时 $y>x$。一方面这类点对有 $\gg2^{-|\mathcal P|}M^2$ 个。另一方面，每个余类的点数至多 $D(\lceil N/Q\rceil)\ll M Q^{-s}$，且非单点类的 $n_r\le2Mw_r$。所以点对总数至多 $O(M^2Q^{-s}\sum w_r e_G(r))$。最后用 $\sum w_r\le Q^{1-s}$ 除出平均度下界。

由于素数互异，若 $Q\to\infty$，有 $2^{|\mathcal P|}=Q^{o(1)}$。因此在满足上述假设的模数上，$Q$ 若为 $N$ 的固定正幂且 $s>1/2$ 固定在其上方，整图的平均度就有正幂下界。余下可检验的结构假设是能挑出保留足够权重、内生冲突较少的子族。另一个独立的充分条件直接要求跨窗拼接的对数平均亏损为 $o(\log K)$。两条条件的推导均已完成，尚未证明实际无平方差极值满足其中任一渐近假设。有限复算核对了 75 份 CRT 展开，以及宽 34、56、73 的精确极值所给出 558 张模冲突图与它们的 11,018 个非空诱导图上的加权独立集估计。[平均拼接条件](logarithmic-frequency-of-square-packing-deficits.md) · [有限核验程序](../../work/check_modular_hull_condition.py)
