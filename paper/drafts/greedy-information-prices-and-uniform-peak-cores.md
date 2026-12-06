# 平方纤维的贪心信息费用与真峰中的均匀子集

设 \(A\subset I_N\) 非空且无正平方差，\(M=|A|\)，\(X\) 均匀分布在 \(A\) 上。选取一族覆盖 \(A\) 的合法末端切片 \(\mathcal C\)，其中 \(C=I_N\cap(r+q^2\mathbb Z)\)，\(L_C=|C|\) 为环境长度。给定 \(s>0\)，写 \(t_C=(N/L_C)^s\)。允许每个点随机选择任意一个含它的切片，记最少信息费用
\[
 \Phi_s(A)=\inf\big\{ I(X;C)-\mathbb E\log t_C\big\}.
\]
商坐标上的平方差约束给 \(\log M\le I(X;C)+\mathbb E\log D(L_C)\)，故该量可用于上增长指数的递归估计。本稿给出一次确定性计算对 \(\Phi_s\) 的双向有界误差，同时把多项式级的信息障碍定位在一个实际的大子集中。[随机切片对偶与原问题](weighted-square-fibre-information-on-true-peaks.md)

## 贪心分配给出自身的下界证书

从剩余集 \(R=A\) 开始，每轮选使 \(t_C|C\cap R|\) 最大的切片，将 \(B_j=C\cap R\) 全部分配给它，然后从 \(R\) 删去 \(B_j\)。记 \(C_j\) 为该切片、\(k_j=|B_j|,\ p_j=k_j/M\)。所选组非空且分割 \(A\)，不同轮选择的切片不同。置
\[
 a_x=t_{C_j}p_j\quad(x\in B_j),\qquad
 G=-\frac1M\sum_{x\in A}\log a_x,\qquad
 \Lambda=\max_{C\in\mathcal C}\frac{t_C}{M}\sum_{x\in A\cap C}\frac1{a_x}.
\]
若 \(m=\max_C|C\cap A|\)、\(H_m=\sum_{r=1}^m1/r\)，则
\[
  G-\log H_m\ \le\ G-\log\Lambda\ \le\ \Phi_s(A)\ \le\ G.        \tag{1}
\]
贪心标签 \(W\) 是 \(X\) 的确定函数，\(I(X;W)-\mathbb E\log t_W=G\)，给出上界。对任意正权 \(\theta_x\)，加权切片对偶给
\(\Phi_s\ge\mathbb E\log\theta_X-\log\max_C t_C\mathbb E[\theta_X\mathbf1_{X\in C}]\)。取 \(\theta_x=1/a_x\)，得到含 \(\Lambda\) 的下界。第一轮所选切片的收费恰为一，故 \(\Lambda\ge1\)。

固定任一待检切片 \(C\)。设某轮之前 \(r_i=|C\cap R|>0\)，该轮摘掉其中 \(b_i\) 点。由贪心最优性，这些点上的 \(Ma_x\ge t_Cr_i\)。因此 \(C\) 的总收费至多为 \(\sum_i b_i/r_i\)。每项以 \(\sum_{j=r_i-b_i+1}^{r_i}1/j\) 为上界，各有贡献的区间无交，故总收费至多 \(H_{|C\cap A|}\)。这同时覆盖所有高素数幂和混合模数。若 \(\Lambda=1\)，一次贪心已精确算出所有随机通道的最优值。

若基准只取**任意确定函数** \(C=f(X)\) 的最小费用 \(G_{\rm det}\)，另有 \(G-1\le G_{\rm det}\le G\)。固定任意确定解的一组 \(B\subseteq C\)，大小为 \(r\)。按其成员被贪心摘下的先后为其编号，同一轮内任意排序，第 \(i\) 个成员的 \(a_x\ge t_C(r-i+1)/M\)。全组分数积至少 \((t_C/M)^r r!\)，而原确定解的分数积为 \((t_C r/M)^r\)。对所有组求对数平均，用 \(r!\ge(r/e)^r\) 即得一纳特的界。此处允许点先选自己属于哪组。例如检查“\(x\bmod q^2\) 是否等于某个指定值”时，一个否定答案可以合并所有其他余类。若必须公开每步的完整余数，所得查询树可能严格更弱。经典的无权最小熵集合覆盖已有一纳特的贪心近似；(1) 另外比较带尺度权重的随机互信息，并给出逐实例可算的下界。[Cardinal、Fiorini、Joret 原文](https://samuel.fiorini.web.ulb.be/papers/greedy.pdf)

在 \(N^\eta\le L_C\le N^{1-\eta}\) 的中间尺度带，\(\log H_m=O(\log\log(2M))=o(\log N)\)。沿任意给定的集合序列，\(\limsup_{N\to\infty}\Phi_s/\log N\le0\) 等价于 \(\limsup_{N\to\infty}G/\log N\le0\)。若可在每个充分大 \(N\) 选取一份精确极值集，使所得序列满足后一条件，则 \(b=\limsup\log_ND(N)\le s\)。给定 \(\epsilon>0\)，用至少 \(\eta\log N\) 的尺度收益吸收误差，随后在指数 \(s+\epsilon\) 上强归纳。有限区间上的成功不保证任意大纪录上的条件。

## 信息障碍必在实际大子集上可见

取 \(0<\alpha\le1\)，定义
\[
 \beta_\alpha(A)
 =\min_{\substack{B\subseteq A\\|B|\ge\alpha M}}\,
       \max_{C\in\mathcal C}\frac{t_C|C\cap B|}{|B|}.
\]
对同一贪心过程有
\[
     \Phi_s(A)\le G
       \le 1+\log^+(1/\beta_\alpha(A))+\alpha\log M.                \tag{2}
\]
写 \(r_j=|R_j|/M\) 为第 \(j\) 轮前的剩余概率。在 \(r_j\ge\alpha\) 的各轮，\(a_x\ge\beta_\alpha r_j\)。而 \(\sum_jp_j(-\log r_j)\le\int_0^1-\log r\,dr=1\)，因为 \(r_{j+1}=r_j-p_j\)。其余各轮总质量小于 \(\alpha\)，每个 \(a_x\ge1/M\)，证明完毕。

如果沿一列精确峰值有 \(\Phi_s(A)\ge\delta\log N\)，则取 \(\alpha=1/\log N\)，(2) 给出一个真正的 \(B\subseteq A\)，其 \(|B|\ge M/\log N\)，且对**每个**允许的平方余类均有
\[
 |B\cap C|\le e^{O(1)}N^{-\delta}|B|(L_C/N)^s.                    \tag{3}
\]
反过来，(3) 以均匀点权直接给 \(\Phi_s(B)\ge\delta\log N-O(1)\)。这里反向结论针对 \(B\) 自身。在 \(A\) 上有许多无法按低成本分流的点，不推出 \(A\) 在每一列也稀少。(3) 保住点数指数，未保证 \(B\) 是精确最大集或与 \(A\) 只差 \(o(M)\) 个点。欲保住固定比例 \(\alpha\)，(2) 给出的对数损失另有 \(\alpha\log M\)。若 \(s<b\) 且仅考察上指数峰和相距固定幂次的子尺度，一部分稀疏性已经由 \(D(L_C)\le L_C^{b+o(1)}\) 直接得到。

**检验任意重加权的强度。** 把源分布从 \(A\) 上均匀推广到任意 \(\mu\)，相应最优值记 \(\Phi_s(\mu)\)。设
\(\kappa=\min_{\mu}\max_C t_C\mu(C)\)。有限矩阵博弈给 \(\kappa=\max_{\lambda}\min_{x\in A}\sum_{C\ni x}\lambda_Ct_C\)。将最优 \(\lambda\) 代入随机切片对偶的对数平均，得对所有 \(\mu\) 均有 \(\Phi_s(\mu)\le-\log\kappa\)。对达到 \(\kappa\) 的 \(\mu\)，统一点权给反向不等式，故 \(\max_\mu\Phi_s(\mu)=-\log\kappa\)。把此最优 \(\mu\) 的坐标降序排列为 \(w_1,\ldots,w_M\)，因 \(\sum_iw_i=1\)，至少一个 \(i\) 满足 \(iw_i\ge1/H_M\)。前 \(i\) 点构成的实际子集 \(B\) 满足
\[
 \max_C t_C|B\cap C|/|B|\le \kappa/(iw_i)\le\kappa H_M .
\]
故最坏的任意重权分布与最坏的实际均匀子集的信息障碍只差至多 \(\log H_M\)。这项单独的极小极大结论未对该子集强加近峰基数；要求后者时用 (2) 的出发假设。

## 全部真实极值集的有限分类

取 \(s=3/4\)，\(\mathcal C\) 包含下表长度带内、与 \(A\) 有交的**全部**平方余类。按 \(q\) 再按余数递增打破平局。正例以 \(G\le0\) 给出实现，负例以 \(G-\log\Lambda>0\) 排除一切随机通道。其余交给此检验时尚未判定。“查询树外正例”只计已获贪心实现、同时经完整余数树精确递推证明无法过线的个数。

| \(N\) | 长度带 | 全部极值集 | 贪心正例 | 严格负例 | 未决 | 查询树外正例 |
|---:|---|---:|---:|---:|---:|---:|
| 34 | 2–10 | 308 | 40 | 234 | 34 | 38 |
| 56 | 2–15 | 226 | 128 | 6 | 92 | 112 |
| 73 | 2–15 | 12 | 10 | 2 | 0 | 5 |

特别地，\(I_{73}\) 上的十二份二十点最大集已按全部随机通道的预算完成分类。字典序第 5、11 份严格不可行。第 1、6、7、9、12 份在完整余数树上不可行，却可以用确定性集合成员分配过线。第 1 份的贪心先取模 25 的八个两点组，再取模 36 的四个单点组；此时 \(\Lambda=1\)，实现精确最优。两种模数在最终分配中均出现，实际取到的信息费用为
\[
 -\tfrac{16}{20}\log\!\left(\tfrac{2}{20}(73/3)^{3/4}\right)
 -\tfrac4{20}\log\!\left(\tfrac{1}{20}(73/2)^{3/4}\right)
 =-0.01349060\ldots .
\]

运行 \(\texttt{python -B work/check\_greedy\_square\_information.py}\) 可复现。脚本按整数四次幂选择贪心组。对偶收费中涉及的 \((L_j/L_C)^{3/4}\) 采用整数四次方比较得出的向上有理包围；再用整数幂核对正负号。因此上表正反判定不依赖浮点舍入。[核验脚本](../../work/check_greedy_square_information.py) · [完整余数树的递推与核验](weighted-square-fibre-information-on-true-peaks.md)
