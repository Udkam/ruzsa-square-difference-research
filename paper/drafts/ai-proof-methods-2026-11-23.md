# 近期 AI 辅助数学证明及可复用方法

核验截点为 2026 年 11 月 23 日。下文依据公开原稿、作者披露、定理声明和核验凭据。外部 Lean 工程的核验结果按来源记载，本次未在本地重跑。

## Pilz 的加权扩展 1–2–3 猜想

Ben Cresswell 于 11 月 11 日在 Diderot 提交加权结果。令 \(X(a)=\prod_p X_p^{v_p(a)}\)。对任意域 \(K\)、整数 \(n\ge1\) 和非零权重 \(c_1,\ldots,c_n\in K\)，\(\sum_{a=1}^n c_aX(a)\) 的每个非零 Laurent 多项式倍数至少有 \(n\) 项，且界可取到。Holdridge–Pach 的 7 月论文给出了充分大 \(n\) 的二元版本。Diderot 披露 GPT‑5.6 Sol、GPT‑6 Astra、GPT‑6 Astra Pro 和 Claude Opus 5.5 实质参与，作者说明正文未经人类数学家逐行核查。配套公开仓库给出 Lean 证明，并记录了内核复核。 [加权原稿及披露](https://projectdiderot.com/papers/7a4dbcd9-54dd-4058-9d04-a79f9d0df491) · [Lean 仓库](https://github.com/odd-products/extended-1-2-3-conjecture-of-Pilz) · [Holdridge–Pach](https://arxiv.org/abs/2607.00934v1)

**可复用的引理。** 命题 5.1 给出了有限输入支撑 \(S\) 上的带权乘法卷积矩阵
\[
Q_{m,b}=
\begin{cases}
t_{m/b},&b\mid m,\ 1\le m/b\le n,\\
0,&\text{其他情形}.
\end{cases}
\]
列由 \(b\in S\) 索引，行由 \(m\in[n]S\) 索引。任删少于 \(n\) 行，剩余矩阵在 \(\mathbb Z[t_1^{\pm1},\ldots,t_n^{\pm1}]\) 上仍有左逆。另一个可用的步骤是以未出现的素因子变量标记乘积，按这些变量的指数分组，阻止不同组之间的项相消。若能把乘法词窗口的坏输出严格对应到少于 \(n\) 个卷积坐标，保留下来的坐标仍能区分不同输入权重。获得无平方差集还需要控制真实平方冲突，并证明相应的坐标对应。 [原文第 2–3 节和命题 5.1](https://open-author-production.up.railway.app/files/567644ab-5110-4573-808f-fc723b41e1ba.pdf) · [项目的乘法词窗口](multiplicative-word-windows.md)

## Erdős 相似性猜想的几何级数情形

OpenAI 的稿件日期为 10 月 5 日，于 10 月 6 日公开。给定 \(0<q<1\) 和 \(0<\varepsilon<1\)，它构造测度大于 \(1-\varepsilon\) 的紧集 \(E\subset[0,1]\)，使每个平移和任意非零实数缩放得到的 \(\{q^n:n\ge1\}\) 副本都有一点在 \(E\) 外。Alex Iosevich 与 Alexia Yavicoli 于 11 月 2 日给出详细的人类解释并明确将证明归功于 OpenAI。公开的配套 Lean 陈述覆盖 \(q=1/2\)，包含两种缩放符号。 [OpenAI 原稿](https://github.com/openai/math/tree/main/preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026) · [Iosevich–Yavicoli](https://arxiv.org/abs/2611.02454v1) · [官方 Lean 范围](https://github.com/openai/math/blob/main/lean/docs/084.md)

**可复用的引理。** 人类解释的引理 6.1 在固定基点的部分路由之后，对给定缩放参数得到 \((1-p/2)^{(M-1)r}\) 的局部联合失败概率，其中 \(p\) 是末端标记概率，\((M-1)r\) 是同时可用的测试数。第 7 节按网格边界划分缩放参数，取边界和区间代表点。代表点只由已固定的路由和网格决定，可以在剩余随机信息还未揭示时使用引理 6.1。对平方根见证，可借用这个次序，把同时控制许多伸缩参数的问题转成有限测试。还需证明本题的代表数上界，并处理平方边共享端点导致的依赖。 [引理 6.1 与第 7 节](https://arxiv.org/html/2611.02454v1#S7) · [项目的稀疏平方根见证](lacunary-square-witnesses.md)

## Green 第 64 题的固定平移

Igor Inozemtsev 的项目证明有无穷多个素数 \(p\) 使 \(\Omega(p-2)\) 为奇数，\(\Omega\) 按重数计素因子。Palomar v3 记录 11 月 14 日 20:37 UTC 机械核验成功，11 月 15 日登记。固定提交的 \(\texttt{Green64.green\_64}\) 经 Lean、nanoda 和 con-ron 检查，允许的公理为 \(\texttt{propext}\)、\(\texttt{Quot.sound}\) 和 \(\texttt{Classical.choice}\)。项目披露由 GPT‑6 Astra 开发证明并形式化。论证吸收了两篇 OpenAI 稿件，Jizhou Guo 的 10 月稿还引导了最终权重、算术条件和参数选择。Guo 原链接已返回 404，项目的溯源记录给出了手稿版本和哈希。首次原创归属尚未确立。 [Palomar 核验](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-13-000010&version=3) · [固定提交的证明范围](https://github.com/inozemtsev/formal-math/blob/43f0988e15c2e1b9fb28b931e6fbb0cf9f7a70cc/proofs/green64/formalization.yaml) · [项目溯源](https://github.com/inozemtsev/formal-math/blob/ffd879ad992b8b58f23c4cc095e2b3ba0004be01/proofs/green64/ACKNOWLEDGEMENTS.md)

**可复用的工具。** 方法在 \(\Omega(u)\) 为奇数的输入上赋非负权重，利用移位相关估计给出 \(u+2\) 为素数或两个大素数之积的合计权重下界，再用单独的筛上界扣去后一项。这给出了在乘法限制下提取所需对象的一个例子。若用于光滑层或素数乘积表，需要独立建立涉及 \(aq-bp=r^2\) 的加权相关估计，并对欲排除的平方冲突给出更小的上界。已核验的结论只涉及固定平移 \(u+2\)。 [原题及加权筛说明](https://aixiv.online/abs/2611.01509) · [项目的光滑层平方差图](smooth-layer-square-edges.md)

## Naslund 的平方差上下界

记 \(D(N)\) 为 \(\{1,\ldots,N\}\) 中无非零平方差子集的最大基数。

- **10 月 8 日下界。** Naslund 的定理 1.1 给出 \(D(N)\ge Q^{-1}N^{\alpha_0}\) 对每个 \(N\ge1\) 成立，其中 \(Q\) 为固定常数，\(\alpha_0=0.7580758318008816\)。证明的可复用部分是定理 3.4 的有序区间矩判据。模平方差约束由区间顺序表示，再用停止词、余数秩和 CRT 将有限数据变成可重复的整数块。作者报告完整下界和有限证书均已形式化，仓库所选声明包括一般判据和无附加证书假设的数值结论。原文披露 GPT‑6 Astra 在 Naslund 的提示和监督下撰稿，Claude Opus 5.5 修订，数值结论使用计算机辅助证书。 [10 月预印本](https://hexagonmath.org/2610.00151v1) · [定理 1.1 和定理 3.4](https://hexagonmath.org/pdf/2610.00151v1) · [Lean 证明与证书](https://github.com/enaslund/sarkozy-lower-bound-0.758)
- **11 月 13 日上界。** Naslund 公开的预印本报告 \(D(N)\ll N^{0.9999873}\)，沿用 OpenAI 的傅里叶框架，将所需的傅里叶评估位置从 \((24!)^{161}\) 减至 \(72\)，并改进相关局部估计。作者披露 Claude Opus 5.5、GPT Astra 6 和 ChatGPT Pro 查询参与研究，Claude Opus 5.5、GPT Astra 6 和 Muse Wonder-Full 1.0 在其提示和监督下写作，Lean 代码由 Claude Opus 5.5 和 GPT Astra 6 生成。 [11 月预印本](https://hexagonmath.org/2611.00293v1) · [原稿的 AI 披露](https://hexagonmath.org/pdf/2611.00293v1)
- **11 月上界的 Lean 范围。** 主声明 \(\texttt{Sarkozy.BudgetLinks.main\_goal\_rebased\_bl}\) 得到 \(D(N)\ll N^{0.99999}\)，以列明的五项解析输入、数值资料与 \(\texttt{CompanionObligationsBL}\) 为前提。五项输入为 Weil 字符和估计、BMOR 估计、Ramaré–Rumely 小范围估计、移动根矩估计和四圈估计，原稿第五部分还有若干证明义务需要作为假设提供。研究中可引用第 8 节按平方步长数列分解余类的换尺度方法，但其估计依赖有符号傅里叶泛函。仅有各子区间的 \(D(n)\) 无法替代该泛函的上界。 [配套 Lean 假设表](https://github.com/enaslund/sarkozy-upper-bound-0.9999875/blob/bddc800fadcb7efc3397d8a3dfe7a3ce2d7fbe84/lean/TRUST_MAP.md) · [项目的换尺度检查](fibre-upper-bound.md)

这些工作分别给出了可复用的有限代数、参数离散化和筛法步骤。平方差上、下界约束了 Ruzsa 问题中的指数范围，上下极限是否相等仍开放。

## Sidorenko 猜想的反例与重叠图案的相关性

OpenAI 9 月 23 日的原稿指定一个由 13 个点和 22 个三元组组成的关联图 \(H\)，共 35 个顶点、66 条边。定理 1.1 证明存在有限简单图 \(G\)，其中 \(H\) 的同态密度严格小于 \(G\) 的边密度的 66 次幂。作者的 Lean 范围说明涵盖这个有限宿主结论，文中另述的 forcing conjecture 推论在该声明范围之外。[原稿，定理 1.1 及构造说明](https://github.com/openai/math/blob/main/preprints/A-counterexample-to-Sidorenkos-conjecture-September-23-2026/paper.pdf) · [作者的形式化范围](https://github.com/openai/math/blob/main/lean/docs/161.md)

其中有一步与本题的混合矩直接相关。同一对点恰在两个面中出现。只在一个面上平均共享的随机符号，其贡献消失；对两个面一起取乘积再平均，会留下一个涉及四个关联位置的项。因此两张局部统计表分别正确，仍可能漏掉合并后的相关项。本项目在真实平方差图上找到了相应的诊断方式：对不同三元组的占用指示量同时作方差检验。Sidorenko 原稿中的有限宿主可以自由取样，而本题的宿主由整数平方固定，这一步采样无法直接给出 Ruzsa 问题的结论。[本项目的有限见证和大尺度条件矩界](conditioned-square-moments.md)

## 额外的反例方法：AdaBoost 的有限循环问题

Erik Y. Wang 于 2026 年 4 月发布、11 月 12 日修订的预印本，给出一个 2,500 个样本的显式实例：从均匀权重出发，穷举式 AdaBoost 对所有选择最大项的平局规则都不能收敛到有限周期。两个小系统的五步分支有共同的二周期，但它们线性化返回映射的主特征值的对数比无理，由此迫使获胜分支具有无理的渐近频率。作者披露 GPT-5.4 Pro 提供关键论证，Claude Opus 4.6 参与批评与改进，后续模型协助简化；有限计算使用 SymPy 有理数运算及 SageMath 复核。可借鉴的是主动更换优化规则、再用精确算术排除**所有**平局选择的研究方式。AdaBoost 的谱比证明依赖其特定的动力系统。[11 月 12 日 v3 原文及作者披露](https://arxiv.org/abs/2604.07055v3) · [本项目的两个目标与完整最优性证书](../../research/check_template_objectives.py)
