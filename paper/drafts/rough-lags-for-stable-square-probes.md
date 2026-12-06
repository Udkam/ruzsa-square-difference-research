# 用粗数间距构造稳定的具名平方差探测

记 \(I_L=[0,L)\cap\mathbb Z\)，\(J=[L,L+H)\cap\mathbb Z\)。对旧位实权重 \(w_a\) 与外点 \(y<y'\)，记
\[
 K_w(y,y')=\sum_{\substack{a\in I_L\\ y-a,\,y'-a\text{ 为正平方}}} w_a.
\]
宽度 \(O(\sqrt L)\) 的具名点对已足以通过三角递推恢复各 \(w_a\)，该方法的已证逐点误差上界为 \(O(\epsilon L^{3/4})\)。这里在更宽的尾窗中选出公共旧邻恰为一个指定位置的点对，使每个权重直接可读，并可用多个互异探测行抵抗坏数据。[短探测区和带权反演](square-incidence-short-block-probes.md)

## 单个具名点对恰隔离一个旧位

**定理。** 取充分大的 \(L\)。用 Iwaniec 的 1978 年粗数区间定理，可以取 \(H=\lceil C L^{3/4}\rceil\)，并为每个 \(a\in I_L\) 预先选出至少
\[
 m\gg \frac{L^{1/4}}{(\log L)^2}
\]
个互异的点对 \(\{y,y'\}\subset J\)，使得 \(y'-y\equiv3\bmod4\)，且其在整个 \(I_L\) 中的唯一共同正平方差邻点就是 \(a\)。特别地，各探测值恰为 \(w_a\)，对任意实权重同时成立。不同旧位的探测行也互不相同。

**算术构造。** 对每个 \(a\) 考虑所有奇根 \(r=2t+1\)，满足
\[
 y=a+r^2\in [L+H/2,L+3H/4),\qquad y'=a+(r+1)^2 .
\]
满足条件的 \(t\) 构成一个长度至少 \(cH/\sqrt L\) 的连续整数区间，绝对常数 \(c>0\) 对 \(a\) 一致。这来自区间端点开平方后作差，以及 \(H\gg\sqrt L\)。也由 \(H\gg\sqrt L\) 可知 \(y'\in J\)，因为 \(y'-y=4t+3=O(\sqrt L)\)。这个奇差模四余三，两个外点彼此无平方差。

置 \(Z=4\sqrt{L/H}\)。限制 \(4t+3\) 与所有小于 \(Z\) 的奇素数互素。若 \(b\in I_L\) 是另一个共同旧邻，写 \(y-b=u^2,\ y'-b=v^2\)，其中 \(v>u\ge1\)。于是
\[
 4t+3=(v-u)(v+u).
\]
因子 \(v-u=1\) 时，\(u=r\) 且 \(b=a\)。否则 \(v-u\ge Z\)，所以
\[
 u=\frac{v+u-(v-u)}2\le\frac{2r+1}{2Z}
 \le\frac{r+1}{Z}\le\frac{\sqrt H}{2}.
\]
最后一步使用 \(H\le L/2\) 和 \(r+1\le2\sqrt L\)，对所取充分大 \(L\) 成立。由于 \(y-L\ge H/2\)，这将推出 \(b=y-u^2>L\)，与其位置矛盾。故任何满足互素条件的 \(t\) 都得到所需探测。对同一个 \(a\)，改变 \(r\) 会改变点对的较小坐标。一个只有一名共同旧邻的点对无法同时用来读取另一个坐标。

**粗数计数。** 将 \(Z\) 以下的奇素数相乘得 \(P\)，其素因子数 \(k\asymp Z/\log Z\)。取整数 \(b\) 使 \(4b\equiv3\bmod P\)，互素条件等价于 \((t+b,P)=1\)。Iwaniec 的原定理表明在长度
\[
 O\!\left(k^2\log k\prod_{p\mid P}(1-1/p)^{-1}\right)=O(Z^2)
\]
的任意整数区间中，至少有 \(k^2\) 个整数与 \(P\) 互素。等号阶来自素数定理和 Mertens 乘积。当 \(H=\lceil C L^{3/4}\rceil\) 且 \(C\) 足够大时，允许的 \(t\) 至少为 \(cH/\sqrt L\)，而 \(Z^2=16L/H\)，所以能容下该定理所需的区间。代入 \(k^2\asymp Z^2/(\log Z)^2\) 就得到所述 \(m\)。[Iwaniec，1978 年原文，第 226 页的定理](https://www.degruyterbrill.com/document/doi/10.1515/dema-1978-0121/pdf?licenseType=open-access#page=2)

## 2026 年 Jacobsthal 界给出的较窄尾窗

OpenAI 于 2026-09-25 发布的 Jacobsthal 结果把尾窗压到
\[
 H=\left\lceil\frac{C L^{3/4}}{\log L\log\log L}\right\rceil .
                                                                            \tag{1}
\]
其定理 1.1 表明任意给定的不超过 \(k\) 个素数，在长度 \(O(k^2/(\log\log k)^2)\) 的每个整数区间内都留下一个同时互素的整数。对于上述 \(P\)，这一长度为
\[
 O\left(\frac{Z^2}{(\log Z)^2(\log\log Z)^2}\right)
 = O\left(\frac{L}{H(\log L)^2(\log\log L)^2}\right),
\]
因为按 (1) 取 \(H\) 时 \(\log Z\sim \frac18\log L\)。取绝对常数 \(C\) 足够大，右端不超过允许的 \(t\) 数下界 \(cH/\sqrt L\)。单个稳定探测已由此成立。[2026-09-25 论文，定理 1.1](https://mathcommunity.github.io/oai-math-revised/papers/A-quadratic-bound-for-Jacobsthals-function-September-25-2026/paper.pdf#page=2) · [发布版本的 Lean 证明范围](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/021.md)

同一宽度还能保证每个旧位有
\[
 m\gg\frac{H}{\sqrt L}\frac{\log\log L}{(\log L)^2}
   \gg \frac{L^{1/4}}{(\log L)^3}
                                                                            \tag{2}
\]
个互异的探测。计数使用论文第 11.2 节对定理 1.1 的证明。对一般 \(k\)，该节取筛界 \(z_0=A_0 k\log k/\log\log k\)，以及区间长 \(Y=\lfloor z_0^2/(\log z_0)^2\rfloor\asymp k^2/(\log\log k)^2\)。式 (11.6) 先给出 \(\gg Y\log\log k/(\log k)^2\) 个保留整数。式 (11.9) 和 (11.10) 表明，加大固定的 \(A_0\) 可将余下的素因子造成的损失限制为这一保证量的一半。因而在每个这样的 \(Y\) 长区间中，仍保留 \(\gg Y\log\log k/(\log k)^2\) 个互素整数。选取 \(t\) 区间中最前面的 \(\lfloor cH/\sqrt L\rfloor\) 个整数，再按 \(Y\) 分成完整子区间。取 \(C\) 足够大使该长度至少为 \(2Y\)，并把各完整区间的下界相加，即得 (2)。[2026-09-25 论文，定理 1.2 的计数和第 11.2 节](https://mathcommunity.github.io/oai-math-revised/papers/A-quadratic-bound-for-Jacobsthals-function-September-25-2026/paper.pdf#page=73)

## 对任意候选外集的费用误差

对固定候选外点集 \(E\)，令 \(\Gamma(B)\subset I_L\) 是 \(B\subseteq E\) 的实际平方邻域。给定非负旧权重，固定 \(B\) 的加权旧点删减费用为 \(\sum_{a\in\Gamma(B)}w_a\)。因此权重近似 \(\widetilde w\) 的任意误差都满足
\[
 \sup_{B\subseteq E}\left|\sum_{a\in\Gamma(B)}(w_a-\widetilde w_a)\right|
 \le\|w-\widetilde w\|_1.
\]
在所有合法 \(B\) 中取最优净增，变化也至多为这个量。\(E\) 可位于任意给定的外窗，费用计算本身使用实际整数平方边。

在每个旧位选 \(m\) 行。对任意 \(1\le s<\infty\)，各组使用算术平均时，若 \(e_{aj}\) 为输入误差，则
\[
 \|w-\widetilde w\|_{\ell^s(I_L)}\le m^{-1/s}
         \left(\sum_{a\in I_L}\sum_{j=1}^m |e_{aj}|^s\right)^{1/s}.
\]
逐行误差在 \(\epsilon\) 以内时，逐点误差也在 \(\epsilon\) 以内。对二值旧集，若其余行准确而至多 \(R\) 行任意损坏，可逐坐标按过半数恢复，至多误判 \(2R/m\) 个位置。因此全部候选集的费用与最优净增均误差至多 \(2R/m\)。

## 预先给定少量候选时的随机探测数

令 \(A\subset I_L\) 为真实二值旧集。在抽样前给定候选族 \(\mathcal F\)，每个 \(B\in\mathcal F\) 合法、外部且大小至多 \(s\)，其中 \(1\le s\le L\)。将空集放进 \(\mathcal F\)。记真实共享费用 \(C_A(B)=|A\cap\Gamma(B)|\)。只用
\[
 q=O\!\left(\epsilon^{-2}\frac{L}{s}\log\frac{2|\mathcal F|}{\delta}\right)
\]
个均匀随机的具名探测，就能以至少 \(1-\delta\) 的概率，将每个截断费用 \(\min(s,C_A(B))\) 同时估至加性误差 \(\epsilon s\)，其中 \(0<\epsilon,\delta<1\)。在候选族内的最大净增也能估至同样误差。

从 \(I_L\) 中有放回均匀取 \(q\) 个旧坐标 \(a_i\)。用一条隔离点对读取 \(w_{a_i}={\bf1}_{a_i\in A}\)。对每个 \(B\)，计算
\[
 \widehat C(B)=\min\left(s,\frac{L}{q}
               \sum_{i=1}^q w_{a_i}{\bf1}_{a_i\in\Gamma(B)}\right).
\]
固定 \(B\) 时，和式中的独立二值变量均值为 \(p=C_A(B)/L\)。若 \(p\le s/L\)，Bernstein 不等式给出绝对误差超过 \(\epsilon s\) 的概率至多 \(2\exp[-c q\epsilon^2s/L]\)。若 \(p>s/L\)，只需控制估计值跌到 \((1-\epsilon)s\) 以下的概率。将二值变量与均值为 \(s/L\) 的变量用相同的独立均匀随机数生成，得到同一上界。再对 \(\mathcal F\) 作并集界。若 \(C_A(B)>s\)，该候选的净增在截断前后均至多零。由于空集给零，截断保持真实最优值。逐候选费用的精度因此也传到最优净增。

例如 \(\mathcal F\) 可以包括一份给定短模板在同一尾窗中的全部合法平移。此时 \(\log|\mathcal F|=O(\log L)\)，当 \(s\) 为固定正幂且 \(\epsilon,\delta\) 固定时，探测数为 \(o(L)\)。若直接把所有大小至多 \(s\) 的合法外集纳入候选族，简单计数只有 \(\log|\mathcal F|\le O(s\log L)\)，代入不能推出亚线性探测。用于增长指数的下一项实质输入是从精确极值条件获得足够少、同时能见到所需净增的候选，或证明能够直接控制具名计数的估计。[由具名数据求实际共享费用](reconstructing-shared-square-neighbours-from-local-moments.md)
