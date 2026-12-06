# 真实平方图的局部软边费用

在任意有限真实平方图中，令每个点的活动度为 \(0<z_x\le z_*\)。指定一些平方边为待变化的软边，边 \(e\) 在两个端点同时被占据时乘上 \(0<\lambda_e<1\)。其余边可预先固定为硬边或软边。这里给出针对一组变化边的局部配分界，并在拼接问题中给出从期望冲突数到零冲突概率的一步估计。

## 按实际承担边的端点计费

考虑一个星形，中心为 \(x\)，叶集 \(C\) 是 \(x\) 的一些待变化邻点，并且 \(C\) 在**完整**平方图内独立。条件于 \(C\cup\{x\}\) 外部全部位置，中心占据的条件赔率为
\[
 \frac P{1-P}=a\prod_{y\in C}\frac{1+\lambda_{xy}t_y}{1+t_y},
 \qquad 0\le a\le z_x,\quad 0\le t_y\le z_*.
\]
给定中心已占，各叶独立，其条件占据率为 \(\lambda_{xy}t_y/(1+\lambda_{xy}t_y)\)。这里 \(a,t_y\) 已吸收全部外部相互作用，受硬边阻挡者取零。利用
\(\log((1+t)/(1+\lambda t))\ge(1-\lambda)t/(1+t)\)，乘 \(P\) 后平均，并对凹函数 \(p\log(z_x(1-p)/p)\) 用 Jensen 不等式，得
\[
 \sum_{y\in C}\frac{1-\lambda_{xy}}{\lambda_{xy}}\Pr(x,y\in A)
 \le (1+z_*)p_x\log\frac{z_x(1-p_x)}{p_x},
 \qquad p_x=\Pr(x\in A).
\]
左侧是星形所负责的边费用。允许为星形分配非负权重，使每条待变化边收到至少一单位总权重。记中心 \(x\) 的星形权重总和为 \(\rho_x\)，同步设 \(\lambda_e=\lambda\)，则对数配分的 \(\lambda\) 导数至多为上式右边的 \(\rho_x\) 加权和再除以 \(1-\lambda\)。若边权分别以非负速率变化，在上述加权和内可将每个星形的右端乘以该星形边上的最大 \(\lambda'_e/(1-\lambda_e)\)。这些有限覆盖权重可用线性不等式逐边核对。

取常活动度 \(z>0\)。将各中心分成互不相交的集合 \(W\)，使 \(W\) 内的真平方边一直保持硬约束。记 \(D(W)\) 为 \(W\) 内的真容量。令
\[
 B_*=(1+z)\sum_W
       \bigl(\max_{x\in W}\rho_x\bigr)D(W)
       \log\frac{\mathrm e(1\vee z)|W|}{D(W)}.
\]
若 \(m_W=\sum_{x\in W}p_x\)，则未乘 \(1+z\) 的熵和至多为 \(m_W\log(z|W|/m_W)\)。把 \(z\) 换成 \(\mathrm e(1\vee z)\) 后此式在 \([0,|W|]\) 单调，故可代入 \(m_W\le D(W)\)。积分给 \(F_\lambda-F_0\le-B_*\log(1-\lambda)\)。若 \(Z_\lambda=\sum_j a_j\lambda^j\)，每个整数 \(s\ge1\) 满足
\[
       \frac{\sum_{j\le s}a_j}{a_0}\le
       \left(\mathrm e\left(1+\frac{B_*}{s}\right)\right)^s.
\]
用正系数先上界为 \(\lambda^{-s}(1-\lambda)^{-B_*}\)，再取 \(\lambda=s/(B_*+s)\)。当没有待变化边时，左端直接等于 \(1\)。

例如只变化一段长 \(H\) 的尾窗与长旧区间之间的平方边。将每条边的费用放到尾窗，用完整平方邻域的着色上界 \(k_N=N^{o(1)}\)，便可取 \(B_*\ll_z k_N D(H)\log(2H)\)，其中 \(N\) 是宿主跨度。容量因子只依赖于尾窗。该论证扩展了全宿主的条件着色估计。[邻域着色与全宿主计数](low-square-conflict-tails-by-conditioning-on-neighbors.md)

## 精确注入与绝对零冲突概率

若每条待变化边至少有一个端点落在 \(S\)，将每条此类边定向，使起点落在 \(S\)。对任意软配置，删去每条已占冲突边的起点。所得无待变化冲突的配置与删点集唯一确定原配置。每个所删点至少有一条互不相同的冲突边付款，因为每条边只有一个起点。保留 \(S\) 上一直为硬的边，记其配分为 \(Z_S^h\)，则
\[
          Z_\lambda/Z_0\le Z_S^h(z\lambda)
          \le(1+z\lambda)^{|S|}.
\]
这里 \(Z_S^h(t)\) 表示以 \(t\) 为活动度的配分。更一般地，用上式的注入处理各边自己的因子 \(\lambda_e\)，所删点 \(x\) 可按 \(\max\{\lambda_e:e\text{ 起自 }x\}\) 收费。这一上界与星形界可逐个 \(\lambda\) 取小。

把所有块间真平方边作为待变化边，设各块独立硬采样后的期望冲突数为 \(B\)，块内对数配分和为 \(V\)，全硬对数配分为 \(F_0\)。Jensen 不等式给 \(F_\lambda\ge V+B\log\lambda\)。因此每个覆盖 \(S\) 和 \(0<\lambda\le1\) 均有
\[
    -\log\Pr(J=0)=V-F_0
      \le \log Z_S^h(z\lambda)+B\log(1/\lambda).
\]
若总顶点数为 \(K\ge1\)，可取 \(S\) 为所有顶点及 \(\lambda=1/K\)，得到 \(V-F_0\le z+B\log K\)。因此低冲突期望只需比总配分少一个固定幂，即可在多项式规模下证明绝对低损失。这条估计适用于任意有限图分块。它在真实平方窗的跨尺度用途来自另证的均匀低占据率。[从相邻长度还原全部尺度的稀疏平方交界](translated-hard-core-prefixes-and-sparse-square-interfaces.md)

定向删点后的并集恢复、删除数界和逐配置权重不等式均已用 Lean 核验。对数配分求和与极限估计由本文的纸面证明承担。[有限注入的 Lean 引理](../../MathlibResearch/OrientedConflictRepair.lean#L10)

OpenAI 的欧氏张量论文按共享标签实际出现的站点计量。这里逐边把费用分到可核对的端点和独立叶集上。强多项式 LP 论文提供的启发是分开写可行性证书和成本估计，本稿的分数星覆盖由简单线性不等式作证。这些份额在真实平方图中可以优化，公式本身不依赖两篇论文的主定理。[欧氏张量定理 1.1](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) · [LP 的证书陈述](https://github.com/openai/math/blob/main/preprints/Strongly-polynomial-linear-programming-November-24-2026/build/introduction.tex)
