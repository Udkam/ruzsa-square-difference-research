# 欧氏张量、线性规划与两项千禧年成果在 Ruzsa 问题中的用法

研究更新截至 2026 年 11 月 27 日。OpenAI 于 11 月 24 日发布两组共九份论文，精选结果附有 Lean 形式化。以下按原论文的证明工具拆解，重点是把可移植的数学部分写成可检验的命题。原问题仍是证明或反驳 $\log D(L)/\log L$ 收敛。[官方九篇发布记录](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/history.md#november-24-2026) · [张量组的形式化范围](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/379.md) · [线性规划组的形式化范围](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/380.md)

## 扩展复核后可直接使用的工具

**张量谱的逐点私模能量。** 欧氏张量组的独立轴乘性，结合 Paley 核和真平方步长缩回，可在任意顺序、任意相位的近满窗口中扣除行内能量。同一个点的模数可以随窗口改变。若每点使用奇模 \(m\le n^{1+o(1)}\)，各 \(m\) 至多含两个模四余三的素因子，并有 \(K\ge n^\lambda\) 个长 \(n\) 窗，总占位至少 \(KD(n)n^{-o(1)}\)，则不同低标签之间的两向证书失败至少有 \(K^2 D(n)n^{0.008076425-o(1)}\) 对。沿峰值，下界中的 \(0.008076425\) 可换为峰值指数减去 \(3/4\)。主计算是把两个不同模数的圆柱能量写成其最大公因数上的投影概率，再用真实整区间小容量控制每行内的投影。允许任意多个方向素数的可用范围由显式相角和判定。这个估计使用真窗口，但所计是模证书失败，只有在各模数的素因子均模四余一时同样约束单向漏认证。[论文原理](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) · [跨窗定理与适用范围](private-period-energy-and-cross-window-evidence.md) · [有限复算](../../work/check_private_period_window_energy.py)

**使约束在参数变化时恒成立。** Google DeepMind 等作者的 11 月 5 日 Grad 后续利用适应磁场的逆坐标表述，使部分磁流体平衡条件由参数形式自动满足，再解其余约束，得到任意整数场周期的显式族。作者说明 Gemini 4 参与发现与推导，符号计算经作者复核。在本题中，给组合构造的全部区间端点施加同一个递增变换，原端点先后约束自动保留。由 Jensen 及相对熵得到明确的改进步，最后保存整数端点，并逐一复算约束和九个有理预算。得到 \(D(XM)\gg X^{0.7580764250805}D(M)\)，旧指数的增量为 \(8.05\cdot10^{-11}\)。这里改善的是一致下界，峰值传递仍是独立的任务。[Grad 附录 A 与 AI 分工](https://arxiv.org/html/2611.07672v1#A1) · [可复算的端点变换](monotone-time-changes-for-joint-prime-alphabets.md)

**候选、正确性与误差分别验证。** Google DeepMind 的量子程序项目把程序语义和成本写成两项可核查量。Alpöge–Buckmaster 流体稿把有限数据条件与从条件到爆破的桥分别列出。对本题最贴近的组合是先在真实平方图上确定跨窗最小删点数，再证明从低阶具名边缘恢复该费用的适用跨度。已有一条精确恢复充分条件和一组真实星形例，后者在两侧完整边缘及许多阶联合数据相同的情况下仍有不同的期望修补费。下一步应针对真实最大性和最小修补去证明累计误差上界。[量子程序原文](https://arxiv.org/abs/2611.09822) · [量子程序 Lean 库](https://github.com/google-deepmind/formal-quantum-computation) · [流体附录的形式化对应](https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/README.md#appendix-b) · [真平方窗的充分条件与反例](finite-moment-repair-below-quadratic-window-spacing.md)

**固定计数表的 Walsh 变换。** 任取长 \(n\) 真区间的精确极值集，除去比例趋于零的根，几乎每个 \(n\le q^2\le n+n/\log n\) 都能提取 \(n^{1/2-o(1)}\) 个可独立选择的逐标签平方边。即使固定两岸点数及完整小模数计数表，跨边数奇偶仍含完整 Walsh–Hadamard 矩阵。对所有行同时计算任意权的奇偶加权和，直接落在 OpenAI 有限 Fourier 原文的计算模型内。最少删点数在这个族内始终介于 \(D(n)-n^{1/2+o(1)}\) 与 \(D(n)\) 之间，因此完整奇偶信息可以很复杂，而与修补费用变化的幅度不同。[固定计数表的推导与核验](walsh-transforms-on-near-extremal-square-windows.md) · [OpenAI 有限 Fourier 原文](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf)

**把分布差换成真实删除费。** Liu 的 11 月 23 日量子交互论文用采样器能否输出预先指定的均匀分布来验证多轮约束。对真实平方窗，用随机选窗的采样器表示低修补费用的配置，再把输出总变差 \(\delta_R\) 精确写成一个有限对偶。若 \(R\) 是修补阈值、\(M\) 是各窗最大占位总和，恢复到完全准确的各窗边缘只需将最优期望删点上界提高到 \(R+M\delta_R\)；把不同阈值的 \(\delta_R\) 求和又给出下界。长 15、间距 42 的两窗中，零修补的最近边缘缺额为 \(1/28\)，阈值一的缺额为零，真实最优期望为 \(1/7\)。这里可直接移植采样器与目标分布的表述，误差到删点的传递另作了真实整数证明。[Liu 原文第 3 节](https://arxiv.org/html/2611.31236v1#S3) · [定量定理与有限复算](total-variation-to-square-window-repair.md)

**外部证据的强度。** OpenAI 的公开版本只标注精选命题的形式化范围。Xie 针对该公司十月发布的 38 个问题族归纳 11 类工具，未做 Lean 内核复核。11 月 25 日 Cogentic 仓库另发布六篇，其发布说明将 Lean 库安排为单独交付。11 月 20 日 Alpöge–Claude 的 RH／Dirichlet GRH 有独立题意比较、公理审计和内核复算。Alpöge–Buckmaster 的无外力 Navier–Stokes 公开 Lean 接口仍以附录 B 证书条件为前提，原始数值数据未公开，RH 与该流体稿的验证覆盖程度分别记录。Anthropic 的 VP／VNP 是算术电路陈述，涵盖其自有 comparator 任务，作者 README 记载暂无人类数学家核对整份证明。Clay 题表还包括通常的 P 对 NP；它使用不同的计算模型。[Xie 综述](https://arxiv.org/html/2610.17090v1) · [Cogentic 原始发布提交](https://github.com/google-research/google-research/commit/4a7bc8ab0bc7) · [Waterloo 核验](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) · [Navier–Stokes 作者仓库](https://github.com/tristanbuckmaster/navier-stokes#what-is-and-is-not-here) · [Anthropic 形式化说明](https://raw.githubusercontent.com/anthropics/formal-math/main/vp-vnp/README.md)

## 11 月 27 日复核与新推导

**可在全部长度上使用的稀疏接口。** 真硬核分布平移前后在共同支撑上权重相同，因此总变差可精确计算。逐点占据先在短窗平均，再用真实配分控制平移损失。借助固定幂上界，每个大长度附近都有一份单点占据率具有负幂上界的真区间。若跨窗最大平方度低于相应阈值，在原位置上可保留各窗实际容量总和的 \(1-O(n^{-\epsilon})\)。切换到随 \(n\) 增长的活动度后才得到实际基数，固定活动度只能直接比较配分。在两相邻长窗中，降跨度至 \(o(\sqrt n)\) 需要清掉至少线性数量的候选位置，且这些位置的局部容量达到原容量的固定比例。故自然下一项是核算被占跨边图的最小覆盖费用。[稀疏接口及相邻窗障碍](translated-hard-core-prefixes-and-sparse-square-interfaces.md) · [带方向的局部软边费用](local-soft-square-edge-cover-certificates.md)

**张量等价可能抹掉要证明的容量。** 两种真平方布局在两个站点上可逆等价，任意张量幂均有同样的谱价格，但零冲突概率可分别为 \((7/16)^m\) 与 \((10/16)^m\)。另一对布局连 \(z=1\) 的配置数也相等，最大基数仍分别为 \(5m,6m\)。从任意真实精确极值集取出相近标签，就能让每个例子在物理整数轴上实现任意大的真实张量幂。若继续借用欧氏张量，应保留指定的子集基与基数权重，或显式估计改变这些数据的误差。[实际位置、两个反例与复算](locally-equivalent-tensor-interfaces-at-true-square-peaks.md)

**有限位移的对偶证书须保留量词。** 对预先指定的两份真极值集，在绝大多数短窗内，亚幂数目的位移见证就能将一份共同删点方案的总保留压至约 \(D(n)\)。复算的 115 个真实短窗中，最少恰需两个位移才有完美匹配证书，任何单一位移都不足。OpenAI 的 LP 论文适合借来安排可核对的证书，不能把多个相位的并图当作一个共同运行的相位。Hirsch 论文的困难也未出现于这里的两岸最优面。连通分量翻转可在至多 \(D(n)\) 步内连接任意两个最优解。[完整量词、证明与 115 窗口复算](sparse-phase-matching-certificates.md) · [LP 与 Hirsch 的形式化范围](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/380.md)

**其他开源工具的检索。** Ying Xie 对 OpenAI 十月发布的 38 个问题族提取了 11 类共同机制。其范围是方法提取、前作比较和证据盘点，未编译这些 Lean 证明。一个相关实例是 Erdős 倒数和论文中的有界整系数单位上三角重参数化。它让递归继续保留早先的公差约束，而真平方根序列对任意换元不闭合。另一例是二维面积律稿，沿随机扫描把条件互信息写进对数范数导数。它可启发在本题追踪每轮误差，但该稿的有限作用范围及全系统谱隙假设不能直接应用于真平方边。因此以上局部记账各自重新证明。[Ying Xie 原文 §7、§8.3.5、§9.2.3](https://arxiv.org/html/2610.17090v1) · [倒数和论文的重参数化](https://raw.githubusercontent.com/openai/math/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/08-iteration.tex) · [OpenAI 二维面积律原稿](https://github.com/openai/math/tree/main/preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026)

**公开验证更新。** Waterloo 在 11 月 26 日报告约 7.6 万行的 RH／Dirichlet GRH 短版通过对原挑战陈述的比较、六种检查和公理审计。MIT 另有独立复算。Alpöge–Buckmaster 无外力稿仍以 \(\texttt{CellSystemCondition}\) 为公开 Lean 主接口，作者仓库仍未附相应数据和区间算术复算。两项的实际工具分别是把平均量还原到目标尺度，以及把有限候选、可复核残差和定理传递分开。[Waterloo 记录](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) · [MIT 记录](https://math.mit.edu/~drew/shortgrh/) · [流体定理接口](https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/Solution.lean#L315-L330) · [流体作者仓库](https://github.com/tristanbuckmaster/navier-stokes#what-is-and-is-not-here)

## 欧氏张量价格精确表示共享删点费用

第一篇的基本工具是一个位置依赖的张量价格。谱点在线性局部限制下单调，对直和可加、对张量积可乘。取按平均宽度归一化的对数后，张量积的价格可加。一个在多站点共享的二值标签的价格等于这些站点凸包的归一化平均宽度。共线时其价格是最大坐标与最小坐标之差。相同坐标的张量腿可以合在同一站点。[欧氏张量几何定理 1.1](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)

**在真实平方图上的具体代入。** 固定旧独立集 $A$ 和候选新位置集 $U$，已有平方边由实际整数确定。为每个旧点 $a$ 建一个二值标签，在原点保留一份，并在 $a$ 的每个新邻点站位复制同一标签。将候选 $y$ 的站位置于直线坐标 $w_y\in[0,1]$，然后取所有旧标签张量的张量积。其精确价格为
\[
                  \mathcal C_A(w)=\sum_{a\in A}
                         \max\bigl(\{0\}\cup\{w_y:y\in N_U(a)\}\bigr).      \tag{1}
\]
在 $w=\mathbf1_B$ 时，这恰好等于真实删点数 $|N_A(B)|$。原点的统一锚标签使只接到一个外点的旧点也被计费。若省掉原点，单站点标签的宽度为零，会漏掉私人旧点成本。

式 (1) 是覆盖函数的 Lovász 延拓，也给一个确切的连续表达：
\[
\sum_{y\in U}w_y-\mathcal C_A(w)
         =\int_0^1\bigl(|B_t|-|N_A(B_t)|\bigr)\,dt,\qquad
         B_t=\{y:w_y>t\}.                                                \tag{2}
\]
当 $U$ 已经无平方差，所有阈值层都是真实合法选择，故这个连续优化有整数最优解，并与二部图的最大缺额相等。若 $U$ 有内部平方边，仅添加 $w_y+w_z\le1$ 不足。取 $A$ 为 $I_L$ 的精确极值集，$U=I_L\setminus A$，把全部 $w_y$ 置为 $1/2$。连续目标为至少 $(L-2D(L))/2$，实际最优净增量却等于零。因为 $D(L)=o(L)$，这个落差按 $L$ 增长。故张量价格已经精确解决**如何计费**，剩下的关键是给平方差独立限制构造更强的可行性证书。

**跨尺度乘法的前提。** 还需一个保留实际平方约束的局部限制映射，才能把张量乘法变成 $D(L)$ 的乘法关系。例取两层合法数字 $\{0,2\}$，平方步长 $q^2$ 的整数拼合含 $2,2q^2$。方程 $v^2-2q^2=-2$ 从 $(v,q)=(4,3)$ 通过 $(v,q)\mapsto(3v+4q,2v+3q)$ 给出无限多正解，故这一拼合会在无限多尺度出现正平方差 $v^2$。这是对朴素整数位拼接的实际检验。

## 同一张量组其余六篇

| 原论文 | 可拆出的工具与当前落点 |
|---|---|
| 路径、树、格网分离 Valiant 层级 | 图状态和把跨割矩阵的秩分解成两组共享标签，终端固定而中间站点可随割选取。可对真实换点给每个窗构造状态表，状态需记录跨窗仍会重复收费的旧点。现有最小换点长路径要求保留许多相关标签，尚无小分隔或闭合张量层。[原文](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf) · [真实长路径](minimal-partial-exchange-forests.md) |
| 哈密顿圈与 permanent 的算术电路下界 | 用随机游走熵找弱输运方向，再用外积的子式张量给下界。可用来问二阶平方数据被分解后跨割秩还有多大。若目标是大独立集，尚需把秩下界换成真实删点上界。[原文](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf) |
| 有限 Fourier 变换的对数指数 | 固定数位形成独立切片，进行批量路由，另对反馈和低秩或稀疏误差给电路下界。可用于批量计算 $d_A=1_A*1_{\square_{>0}}$ 或固定形状的统计。原极限需要 Fourier 振幅消去和旧点共享的信息，仅降低变换电路费用仍缺这些量。[原文](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf) |
| 磁带整数乘法的对数指数 | 以矩阵转置改排数据，用短 Fourier 变换和不同精度的 Newton 迭代在同一机器上组织计算。可用于设计离线有限检查，尤其减少访问顺序产生的时间。其 Weak ETH 条件下的计算下界与平方差容量的数学下界是不同命题。[原文](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/paper.pdf) |
| 矩阵乘法指数 $9/4$ | 把假设的小矩阵乘法转成张量网络压缩，同时追踪独立记录及标签碰撞。这个写法适合审查是否把不兼容的平方窗口当作可独立重复的记录。尚未在真整数边上得到这种跨尺度压缩。[原文](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) |
| 固定花瓣向日葵 | 用多站点共享标签和等值测试，把各列全同或全异变为计数约束。在本题中，若各新点的互异旧邻域本身是有非空核心的向日葵，则至多有一个空花瓣，任取子族的净增量都不为正。应考虑已经付清自身成本的多点块。若 $r$ 个互相兼容的块，其旧邻域形成核心 $K$ 的向日葵，则合并的净增量恰为各块净增量之和再加 $(r-1)|K|$。找到短支持块和同时证明块间无平方差仍是两个必要条件。[原文](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf) |

## 两篇线性规划论文的可用部分

强多项式 LP 把可行松弛与不可行性证书放入互相正交的子空间，用坐标重标度组合可信的符号，压缩行列式对数的比较数据，并最终恢复精确见证。本题里一个适合用原始、对偶证书组织的子问题，是给定两份精确旧集，在它们的并中寻找对所有指定外点同时低度的精确旧状态。用完美匹配统一配对后，状态变量服从偏序不等式，外部度数约束是显式仿射式。这里的小整数系数分数 LP 已在 Tardos 经典算法的范围内。若分数可行，左右两侧分别用弱、严格的 $1/2$ 阈值取整，给逐点至多两倍度数的真精确解。若分数不可行，可以用 Farkas 证书把失败落实到一组加权外点。零度或至多一度还可用偏序传播和 2-SAT 直接精确求解。真实有限例表明允许两度后，2-SAT 的坐标多数闭合已经失效。[强多项式 LP 原文](https://github.com/openai/math/blob/main/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf) · [显式偏序 LP、Farkas 与 2-SAT](linear-programming-and-the-geometry-of-exact-square-exchanges.md) · [两份精确旧集的同时低度检验](simultaneous-low-degrees-for-exact-old-sets.md)

多面体直径论文递归布置必须反复穿越的局部段，累加低维面路径的移动成本。直接对照本题，任意两份精确旧集的对称差分成左右等大的真平方二部连通分量。逐个翻转整分量仍精确，并且能由取紧该分量的全部平方边暴露为凸包的一条真边。由此两顶点间距离至多 $D(L)$。一条边仍可同时换掉许多位置，因此凸包边步数与实际旧点编辑预算是不同的成本。不能将通用多面体的超多项式直径直接转给本题，也不能从短路径直接读出便宜的旧点换位。[多面体原文](https://github.com/openai/math/blob/main/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf)

## Claude 的两条千禧年路线

**黎曼猜想及 Dirichlet GRH。** Alpöge 的发布说明从 Stepanov 重数和有限域模型出发，经数域的 theta lifts 组织长链。Lean 社区核准了 RH 的陈述和证明，Sutherland 的独立核验还覆盖全部模数的 Dirichlet 版本。对本题，一个可实际利用的结果是把平方类符号要求转为有限域 $\mathbb F_2$ 消元。给定一组非平方正差，一个素数要同时见证它们为非剩余，恰须不存在奇数个输入之积为平方的关系。若平方类秩为 $r$，可解时在已核验的 Dirichlet GRH 下有 $p\ll4^r(\log Q)^2$，其中 $Q$ 可取 $8\prod t$。进一步，所需测试素数的最少个数等于对应二元拟阵的临界指数。这个工具比逐个找素数更适合真实多差表。例 $\{0,2,5,8\}$ 的差含 $2,3,6$，三数之积是平方，禁止单个共同见证。若用共同模数认证整个 $n$ 点布局，已有 Paley 乘积界还强制模数至少为 $n^2$。[作者说明](https://alpo.ge/remark.pdf) · [Lean 社区核验](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Dirichlet GRH 独立核验](https://math.mit.edu/~drew/grh/) · [平方类与共同见证](prime-witnesses-and-the-binary-matroid-of-square-classes.md)

**无外力三维 Navier–Stokes。** Alpöge 和 Buckmaster 的纸稿第 1、7 节把论证分为从满足显式不等式的近似剖面构造真实后向离散自相似解，以及从该解得到光滑无外力初值的有限时爆破。作者仓库说明，证明所需的数值证书数据及 Arb/FLINT 验证未随库公布，当前 Lean 交付包含从相应假设到爆破的桥。该证明组织方式可转给 Ruzsa 项目：一层找含真实平方边的有限模板并核验，另一层证明允许跨任意大尺度的统一误差界。当前已有有限换点和二阶反演证书，尚缺能把它们的净增量统一传过最后达标尺度的引理。Clay 目前把两题列在 Active problems，同 RH 社区形式验证和 N–S 证书公开情况分别陈述。[作者论文](https://github.com/tristanbuckmaster/navier-stokes/blob/main/paper/finite-time-blow-up-navier-stokes.pdf) · [作者对形式化范围及未公开证书的说明](https://github.com/tristanbuckmaster/navier-stokes/blob/main/README.md) · [Clay 名单](https://www.claymath.org/millennium-problems/)

## 用本轮真整数结果检验可迁移性

在足够宽的连续外窗中，选一段长 $O(\sqrt L)$ 的探测区，恰用 $L$ 次具名二点查询即可逐点恢复旧集。每次查询的两个外点彼此无平方差。任意宽度的连续外窗，只要知道整个窗口的具名一阶数和合法二点交数，也可恢复每个合法外集的全部共享成本。对已经选定的四个外点，只给其内部完整二阶数据，仍可能得到不同的共享成本。这个差异明确了后续所需解析输入。欧氏张量的锚点价格能精确计费，LP 能在两个精确旧解的显式偏序内给可核验的分数对偶，Dirichlet GRH 能把部分非平方差的认证压缩为低秩符号系统。原极限仍需要一个统一的实际可行性估计，在精确极值背景下既得到足量真实低度且互相相容的外点，也把共同旧邻域控制进净增长预算。[连续外窗的具名二阶反演](square-incidence-short-block-probes.md) · [低相位质量的容量下界](low-degree-exterior-capacity-by-phase.md) · [任意窗宽的重构与已选外集反例](reconstructing-shared-square-neighbours-from-local-moments.md)

## 追加核对与具体推导

**尺度带平滑、候选修补与矩阵边界。** 受 Alpöge–Claude 的平滑统计启发，可将原中点判据改为尺度带的有符号平均，再从积分原函数恢复原指数。将无外力流体论文的候选构造与修补分离，落实为一个独立的加权窗对引理。以每点全区间冲突度的倒数权重为输入，随机优先次序给出一份保有显式联合占位的真无平方差子集。对照实验给出完整平方窗矩阵满秩仍可伴随固定幂占位损失，也定量检验了 11 月 25 日 Google Cogentic 的 log-rank 方法和 11 月 6 日矩阵乘法改写中的部分直和工具。[推导和核验](averaged-midpoint-defect-and-weighted-window-repair.md)

**相隔较远的窗可逐个接近饱和。** 将精确张量相容测试中的跨割负担具体化为实际平方邻点数，并优化已有短平移论证的顺序。最优顺序的最大负担可从所有窗口诱导子图的最小带权度计算。窗口间距至少为 \(cH^2\) 时，任意 \(k=o(H/D(H))\) 个长 \(H\) 窗都可同时各保留 \((1-o(1))D(H)\)。对间距 \(q^2\) 和 \(q^2+q\) 的两窗，\(q\ge H\) 时，联合容量差为 \(o(D(H))\)。连续平铺中负担已经超过短移位预算一个幂。[逐窗定理和 48 组复算](weighted-degeneracy-for-joint-square-window-capacity.md)

**高斯阈值净增量。** 将欧氏价格的归一化高斯平均宽度应用于同一个阈值过程。旧点的共享成本用带原点的凸包宽度，真外部平方边两端同时被选中的期望层厚为半个三角不等式缺口。逐边修复给真实净增量下界。连续窗中有 $\gg H^{3/2}$ 个真勾股三角形，每条边至多同时归进三次。这强制所有均匀单位向量赋值的逐边开销超过总点收益。固定低维嵌入的所有阈值候选仍可共用一份抽样，在自然窗将真实旧点费用同时估到 $o(D(L)H/L)$。待办是构造在精确极值背景下能获得足量真实收益的候选族。[阈值证书、勾股障碍和抽样](gaussian-width-square-exchange-certificates.md)

**Claude 的算术复杂度。** 11 月 23 日原稿的主张是每个域上的 $\mathrm{VP}\ne\mathrm{VNP}$，另有边界复杂度结论。形式化仓库列了供 Comparator 核对的陈述，仓库公开说明没有人类数学家通审。该陈述属于域上的算术电路，Clay 名单的 $\mathrm P$ 对 $\mathrm {NP}$ 属于一般计算复杂度。Claude 的四边形平方距离缺额可以精确落在本题。取 $v(S)=1_{\Gamma_A(S)}$，按 $\varnothing,B,B\cup C,C$ 顺序作四边形。四边平方和减两条对角平方和等于 $\|v(\varnothing)-v(B)+v(B\cup C)-v(C)\|^2=|\Gamma_A(B)\cap\Gamma_A(C)|$。在任一真实相容的分块及其二叉合并树中，将各节点缺额相加，恰为分开计费比合并多付的旧点数。几何缺额与真实共同费用于是有相同的一个计数，分块的无平方差相容性仍由整数本身决定。[Claude 原稿第 2 节](https://hexagonmath.org/pdf/2611.00954v1#page=5) · [Anthropic 陈述和核验范围](https://github.com/anthropics/formal-math/blob/main/vp-vnp/README.md)

**状态压缩的真整数检验。** OpenAI 论文把固定终端置于同一个位置空间，并对每个割核算共享指标的展平秩。以任意一份真极值旧集的两个远端平方伸缩副本为输入，本项目得到费用表 $z^{|S\cup T|}$，其展开为 $\left[\begin{smallmatrix}1&z\\z&z\end{smallmatrix}\right]^{\otimes D(L)}$，对 $z\ne0,1$ 有秩 $2^{D(L)}$。在该稀疏多项式跨度下，确定性边界摘要即使允许正比例绝对误差，仍需线性比特。另一构造把两侧菜单压到自然宽窗，得到真实净增量 $|S\cap T|$ 及其零判词的指数秩，该构造使用经过编辑的近极值旧集。在这些模型中，固定一层的秩下界只约束统一跨割的表示，由乘积结构仍可快速计算一个已知输入。[任意精确旧集、远端交互](multiwindow-square-costs-and-simultaneous-capacity.md#允许近似后的跨窗状态数) · [自然宽窗、近极值旧集](packing-certified-local-exchange-gains.md#物理切点两侧的收益表具有指数秩) · [OpenAI 固定提交](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/history.md#november-24-2026)

**同步下降及稀疏矩阵。** Shallit 的新无加性平方字论文用模标签和严格凸二次量消除进位，迫使禁例长度可除以代换宽度，因而最小禁例下降。本题中适合复制的是明确证明某一类真平方边的根被固定步长整除后递归下去。Shallit 的禁例定义为相邻等长等和的字块。对实际平方差，在任意奇素数 $p$ 上，若差低位本已是非零平方剩余，单位根可用 $2r\not\equiv0\bmod p$ 一层层提升，该分支不能只凭增加同一模数的数位消除。Alman–Vassilevska Williams 的 Claude 辅助预印本把若干算法的改进归约到薄矩阵的预选位置计算。对本题令 $C_{ya}=1_{y-a\in\operatorname{Sq}_{>0}}$，具名二阶数就是 $CC^{\mathsf T}$ 的指定条目。其论文的加速需要中间维度不超过外规模的 $1/18$ 次幂及稀疏的预先给定输出。原自然窗的全部旧点并不薄，还需先找到真实薄纤维，并控制没进入计算的共享费误差。运算提速本身尚未消除取样误差或提供跨尺度界。[Shallit 原文第 3、4 节](https://arxiv.org/pdf/2611.24441) · [Alman–Vassilevska Williams 原文第 2 节](https://arxiv.org/html/2610.06783v1#S2)

**流体论证的范围。** OpenAI 9 月公开的是可有外力的 C、D 陈述。Alpöge–Buckmaster 的 11 月无外力稿展示从显式证书条件到爆破的形式化，附录 B 对应的数值数据及区间算术验证未进入形式库。两稿可以共同用于设计本项目的有限证书接口。RH 的标准陈述已有 Lean 社区独立核验，Clay 的公告与奖项流程另有要求。[OpenAI 原始公告](https://openai.com/index/navier-stokes-solution/) · [无外力稿 Lean 接口](https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/README.md#appendix-b) · [Clay 奖项规则](https://www.claymath.org/millennium-problems/rules/)

## 短版 RH／GRH、Euler 与 Cogentic 的后续核对

**短版 RH／GRH 的二阶张成。** 11 月 25 日发布的约 7.6 万行和 30 万行两版，均证明与原版相同的五条陈述，已通过 Sutherland 的 `lake comparator --paranoid`。公开阅读指南把复合提升上界和二阶矩张成放在不同部分。直接迁移二阶矩的做法，在真实剪裁前的同表平移族，以 \(G_{st}=|F_s\cap F_t|\) 得到稳定秩至少 \(K/D(K)\)。拿到完整公共同余表后，若想对真实点指示函数以仿射维数 \(m\) 作平均平方误差不超过 \(\epsilon|F_t|\) 的重构，仍需 \(m\ge(1-\epsilon)K/D(K)-1\)。同一障碍保留到双平台上大区间精确极值解的旧前缀，哪怕旧段和外段各自的完整模表都固定。在放大问题里，这只排除低维仿射重构，尚未控制允许非线性编码时的局部相容性。[短版独立核验](https://math.mit.edu/~drew/shortgrh/) · [阅读指南](https://github.com/leanprover-community/riemann-hypothesis/blob/main/GUIDE.md#reading-guide) · [平方图上的 Gram 推导](equal-residue-tables-with-almost-complete-square-matchings.md#同表类内的二阶矩与低维表示误差)

**三维无外力 Euler 的伴随成果。** 第 1.3、5.6、5.7 节把旧残差、子波、局部修正和下一轮可接受的残差分别估计。余项获得固定负幂依赖于子尺度远高于控制旧解的参数，而极限仍保留早期区间的估计。对应本题，近满的同表真实继承可以在一段内维持，但不同候选之间的真匹配可能接近整个容量。若尝试移植逐级修正，必须把每一步的**真实删除量**与下一尺度占位收益共同记账，并给出足够稠密的可用尺度。单纯把相邻施工尺度放得很远只构造稀疏子列。[Euler 作者原文](https://cims.nyu.edu/~tristanb/cc.pdf#page=8) · [同表候选的真匹配与阈值价格](equal-residue-tables-with-almost-complete-square-matchings.md)

**Cogentic 六篇。** 11 月 25 日公开仓库列出 log-rank、边重构、两篇整数分解、固定特征离散对数及近似 Nash。边重构前提是完整边删除牌组，提供的信息远强于平方窗口的余类边缘数。可学的是先说明局部观测究竟含有哪类联合交数。本题已有由具名合法二点查询反演真实旧标签的正结果，及只给枚举内局部二阶数据的反例。二次非剩余算法以给定素数 \(p\) 为输入，输出一个模 \(p\) 的非剩余，而本题的共同素数见证反过来固定整数差的平方类、求素数。两者的量词不同。分解、有限域离散对数和近似 Nash 的论文目前也未给出真实平方占位跨尺度的不等式。公开发布说明对这些证明的 Lean 交付另有安排。[六篇公开提交](https://github.com/google-research/google-research/commit/4a7bc8ab0bc7) · [具名观测的精确重构](reconstructing-shared-square-neighbours-from-local-moments.md)

**矩阵积验证。** 11 月 25 日 Chen 的预印本从确定性实算术树验证提取待验证映射的边缘秩。它可以作为区分输入检查成本和跨割表示成本的参照。若已独立生成真实平方关联矩阵 \(C\)，随机二值向量 \(r\) 可用 \(Vr=C(C^{\mathsf T}r)\) 审查所报的 Gram 表 \(V\)。错误表每次通过的概率至多 \(1/2\)。这适用于发现有限运算错误。正式计算证书仍可直接整数复算或形式验证。一般实矩阵的确定性下界没有覆盖固定整数平方关系生成的稀疏矩阵输入。[Chen 原文，第 6 节](https://arxiv.org/html/2611.34814v1#S6)

## 后续整数检验与统一误差目标

**向日葵与真实极值布局。** 对完整区间精确极值 \(A\) 和任意 \(s\) 点子集 \(B\)，把 \(B\) 共同删除一次，比较不同的平方平移所需的额外旧邻域。真平方算术将不能同时修补的候选根度数压到 \(s^2N^{o(1)}\)。Hall 亏损在每个可同时修补的根族上之和至多 \(s\)。所以除 \(O_\delta(s^2N^{o(1)})\) 个根以外，平移后的 \(B\) 可以在 \(A\setminus B\) 中匹配到至少 \((1-\delta)s\) 个不同旧点。这里实际证明使用平方差分解和两平方和表示数，向日葵论文提供的是共同核心的组织方式。[共同核、Hall 亏损的加权界及有限核验](rh-tauberian-and-sunflower-square-shifts.md)

**RH 的平滑统计与原计数。** 原容量跳点的正 Dirichlet 级数可用两个实轴倍率检验。二倍、三倍均收敛到同一正幂即足以恢复原指数。二阶替代条件是缩放后的对数位置在倾斜分布下，方差与均值相差 \(o(1)\)，且均值上下有界离零。一份真实无平方差宿主满足任意固定正指数的二倍律，前缀指数仍在 \(1/2\) 和 \(3/4\) 之间振荡。该宿主检验单尺度信息的强度。两种条件均尚未在完整区间的真实 \(D\) 上得到。[判据和宿主构造](rh-tauberian-and-sunflower-square-shifts.md)

**流体证明的误差传递和平方端点。** 从真实端点递推证明，只要保留非平方处的真输入，任意改变平方处输入所造成并传播到全部后续位置的累计对数配分差至多 \(O(\sqrt N\log N)\)。此外，若长 \(t^\alpha\) 的每个移动窗内，双端联合概率之和为 \(t^{-\alpha+o(1)}\)，原指数就是 \(1-\alpha\)。此形式允许单点概率稀疏尖峰。当前已有的是倍长尺度带的质量下界和一列峰值接触处的逐窗结论。[稳定性上界及移动窗充分条件](stability-of-propagated-square-endpoint-errors.md) · [有序接触点](ordered-fixed-activity-contacts-and-local-square-voids.md)

**张量奇偶筛和模平方差界。** Hamiltonian/permanent 论文第 52 页按占用奇偶校正张量重排产生的符号。模平方差问题也可将两个张量积相减，筛出奇数个活跃方向的子张量。二次 Gauss 和的特征值给出半正定性。所得界在平方自由模数上保留 Ford–Gabdullin 奇数方向的最小素因子节省，同时降低乘法损失。它约束的是模模型。要转回整数峰值，仍须证明高容量整数集有足够便宜的模编码。[张量原文，第 52 页](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf#page=52) · [模平方的新推导](sector-bounds-for-mixed-square-difference-moduli.md#平方自由模数上的奇偶消去)

**构造方面。** Naslund 的有序区间乘法允许用总秩层把有向关系转成双向模平方隔离。十一项有理预算给出固定平方模数 \(P\) 和超过 \(P^{0.751624}\) 个相互隔离的余类。每个低位余类的高位可以独立选取任意真无平方差集。按余类独立平移可控制同一布局的所有足够长的窗口，将本项目的最大空隙幂改进到约 \(0.243495\)。这条规则能承接张量乘积的独立性要求。原极限还要求把任意高容量整数布局传到所有充分大尺度，当前的独立拼接从固定模层出发。[有理预算与全窗结论](equal-rank-modular-amplification-and-window-coverage.md)

**误差方面。** 单位移动的所有轮次可用同一张带权路径图核验。到达平方宽度时能保住的点数恰为原布局的最佳同长滑窗点数。近极值布局允许通过少量真整数编辑产生大量假跳点，因此近极值点数的误差界不足以控制点割积分。同一份无限真集合的前缀计数 \(M(n)\) 若在全尺度接近 \(D(n)\) 至多差一个对数幂因子，则替换三个对数点数后的中点缺额误差按 \(dz/z^2\) 绝对可积。由此可以仿流体构造把有限核验和极限误差落实到具体对象：固定一份近极值宿主，证明其三个比例前缀的中点正亏损具有有限加权积分。单位压缩尚未给出所需的亏损预算。[全层路径与滑窗](layered-unit-compression-and-square-gap-profiles.md) · [假跳点与前缀稳定性](false-unit-cut-atoms-in-near-extremal-square-free-hosts.md) · [充分的积分判据](a-fixed-proportional-midpoint-integral-criterion.md)
