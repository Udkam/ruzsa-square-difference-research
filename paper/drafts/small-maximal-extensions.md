# 少量指定点迫使所有无平方差扩张都较小

令 \(I_N=[0,N)\cap\mathbb Z\)，\(D(N)\) 为其中无正平方差集的最大大小。以下所说的极大集均指在 \(I_N\) 内不能再添加一个点的无平方差集。

**定理。** 假设存在常数 \(c_0>0\) 与 \(1/2<\gamma<1\)，对正整数 \(m\) 有 \(D(m)\ge c_0m^\gamma\)。对每个充分大的 \(N\)，存在无平方差集 \(S\subset I_N\)，满足
\[
 \sqrt N\ll |S|\ll\sqrt N\log N,
 \qquad
 \max_{\substack{S\subseteq A\subseteq I_N\\A\text{ 无平方差}}}|A|
 \ll N^{2/3}(\log N)^{1/(\gamma-1/2)}. \tag{1}
\]
隐常数可依赖 \(c_0,\gamma\)。因 \(I_N\) 有限，\(S\) 可以扩张为一个满足右端上界的极大集。只用模 \(25\) 的十字母构造即可取 \(\gamma=\log_{25}10>2/3\)。因此，对每个固定的 \(0<\eta<\log_{25}10-2/3\)，充分大时包含该 \(S\) 的每个无平方差集均至多有 \(N^{-\eta}D(N)\) 个点。[模 25 的直接证明](square-parts-and-dilations.md) [Ruzsa，定理 2 的数位构造](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf)

## 各柱独立地选取一个区间

选素数 \(N^{1/3}\le p\le2N^{1/3}\)、\(p\equiv3\pmod4\)，并置 \(K=\lceil N/p^2\rceil\asymp N^{1/3}\)。固定模 \(4\) 的等差数列素数定理保证充分大的 \(N\) 均可这样选择。在 \(p\mathbb Z\cap I_N\) 内，每个点都有唯一表示
\[
 z=bp+p^2t,\qquad 0\le b<p,\quad 0\le t<K.
\]
固定 \(b\) 的一组点称为一柱，最末的若干坐标可因 \(z\ge N\) 而缺失。不同柱的任意两点之差在 \(p\) 处的赋值恰为一，所以所有柱内的无平方差集可以合并。[Bennett、Martin、O’Bryant 与 Rechnitzer，等差数列素数计数界](https://arxiv.org/abs/1802.00085)

写 \(\delta=\gamma-1/2>0\)。取常数 \(a>0\)，其大小在覆盖估计中确定。令
\[
 u_0=\left\lceil\left(\frac{4a\log N}{1-2^{-\delta}}\right)^{1/\delta}\right\rceil.
\]
对每个二的幂 \(u\in[u_0,K]\)，固定一个无平方差模板 \(V_u\subseteq[0,u)\cap\mathbb Z\)，其中恰有 \(v_u=\lfloor c_0u^\gamma\rfloor\) 个点。可先减小 \(c_0\) 至多为一。充分大时，所有这里用到的 \(v_u\) 至少是 \(c_0 u^\gamma/2\)。

每柱独立地至多选一个“端点、尺度”组合。对左右两端中的每一端和每个上述 \(u\)，选中该组合的概率是 \(\pi_u=a\log N\,u^{-\delta}\)。这给出概率分布，因为
\[
 2\sum_u\pi_u\le\frac{2a\log N\,u_0^{-\delta}}{1-2^{-\delta}}\le\tfrac12.
\]
剩余概率留空柱。选中一个组合后，在整数 \(0,\ldots,2u\) 中均匀选 \(h\)。左端采用坐标 \(V_u+h\)，右端采用其镜像 \(K-1-(V_u+h)\)。最后均只保留实际属于该柱的点。平移、反射与平方伸缩 \(p^2\) 保持无平方差，故每次抽样得出的并集 \(S\) 都无平方差。

对于一柱内某个实际坐标 \(t\)，定义 \(d_b(t)=\min(t,K-1-t)\)。若 \(d_b(t)\ge2u_0\)，取一个最近端点和满足 \(u\le d_b(t)<2u\) 的二进尺度，则 \(u\ge u_0\)。条件于选中这个组合，\(V_u\) 的每个字母 \(v\) 唯一对应一个命中平移 \(h=d_b(t)-v\in[0,2u]\)。因此截断后该点的无条件命中概率至少是
\[
 \pi_u\frac{v_u}{2u+1}
 \ge \frac{a c_0\log N}{6\sqrt u}
 \ge \frac{a c_0\log N}{6\sqrt{d_b(t)}}. \tag{2}
\]

另一方面，每柱的期望点数至多为
\[
 2\sum_u \pi_u v_u\ll \log N\sum_{u\le K,\ u=2^j}\sqrt u\ll\sqrt K\log N.
\]
因 \(p\sqrt K\ll\sqrt N\)，总期望 \(\mathbb E|S|\ll\sqrt N\log N\)。

## 同时覆盖远离端点的所有非倍数

对 \(y\in I_N\) 记端深 \(d(y)=\min(y,N-1-y)\)，取 \(w=\lceil8p^2u_0\rceil\)。固定 \(p\nmid y\)、\(d(y)=D\ge w\)。因为 \(-1\) 模 \(p\) 为非平方，存在符号 \(\sigma\in\{1,-1\}\) 和 \(1\le r_0<p\)，使 \(y+\sigma r_0^2\equiv0\pmod p\)。在 \(r=r_0+jp\)、\(j\ge0\) 中保留满足 \(r\le\sqrt D/2\) 的根。充分大时至少有 \(\sqrt D/(4p)\) 个，因为 \(\sqrt D/p\ge\sqrt{8u_0}\to\infty\)。每个候选点
\[
 z=y+\sigma r^2
\]
都在 \(I_N\cap p\mathbb Z\)，且 \(3D/4\le d(z)\le5D/4\)。这里使用了 \(d\) 的变化量不超过两点的距离。

这些候选点分属不同柱。事实上，\(z/p\bmod p\) 等于 \((y+\sigma r_0^2)/p+2\sigma r_0 j\bmod p\)。斜率 \(2\sigma r_0\) 非零，而所用 \(j\) 的数量至多为 \(1+\sqrt N/(2p)<p\)。它们的命中事件因此相互独立。

若 \(z=bp+p^2t\)，则
\[
 \left|d_b(t)-d(z)/p^2\right|<2.
\]
这是因为左端的两种深度相差 \(b/p<1\)，右端的差由 \(K=\lceil N/p^2\rceil\) 及同一个 \(b/p\) 控制。由 \(D\ge8p^2u_0\) 得充分大时 \(2u_0\le d_b(t)\le2D/p^2\)。故式 (2) 给每个候选点至少 \(a c_0\log N/(6\sqrt{2D/p^2})\) 的命中概率。所有候选点都未被选中的概率至多为
\[
 \exp\!\left(-\frac{a c_0\log N}{24\sqrt2}\right).
\]
先固定 \(a\) 使指数中的系数大于三。对至多 \(N\) 个 \(y\) 求并集界，覆盖失败的概率至多为 \(N^{-2}\)。因 \(u_0\) 仅为对数幂，固定 \(a\) 后的所有大尺度条件仍然成立。再由 Markov 不等式，\(|S|\le2\mathbb E|S|\) 的概率至少为一半。故可同时实现上述覆盖和式 (1) 中的种子点数上界，各个 \(y\) 的成功事件之间不需要独立。

所覆盖的 \(y\) 均与 \(S\) 中某点相差正平方，不能属于任何包含 \(S\) 的无平方差集。因此任意这样的扩张只能落在两端宽度 \(w\) 的部分及 \(p\mathbb Z\cap I_N\) 中，其点数至多为
\[
 2w+\lceil N/p\rceil\ll N^{2/3}(\log N)^{1/(\gamma-1/2)}.
\]
最后，由于 \(w=o(N)\) 且 \(p\to\infty\)，被覆盖的非倍数有 \(N-o(N)\) 个，而一个种子点在 \(I_N\) 中最多与 \(2\lfloor\sqrt{N-1}\rfloor\) 个点相差正平方。这也给出 \(|S|\gg\sqrt N\)。

## 要迫使扩张损失一个固定幂，至少须指定多少点

固定 \(0<\eta<\log_{25}10-2/3\)，例如 \(\eta=0.04\)。令 \(T_\eta(N)\) 为以下无平方差集 \(S\subseteq I_N\) 的最小大小：每个包含 \(S\) 的无平方差集 \(A\subseteq I_N\) 都满足 \(|A|\le N^{-\eta}D(N)\)。对每个充分大的 \(N\)，有
\[
              c\sqrt N\le T_\eta(N)\le C\sqrt N\log N,
       \qquad \lim_{N\to\infty}\frac{\log T_\eta(N)}{\log N}=\frac12.
\]
上界由 (1)，因为模 \(25\) 已给出 \(D(N)\gg N^{\log_{25}10}\)，对数幂可由严格的指数余量吸收。下界由原位置延拓估计：存在固定的 \(c>0\)，使得 \(|S|\le c\sqrt N\) 时总能扩张到至少 \(D(N)/2\) 个点，充分大时这超过 \(N^{-\eta}D(N)\)。此处确定的是指定点数的增长指数，\(\log D(N)/\log N\) 的收敛问题仍开放。[原位置延拓估计 (2)](fixed-pattern-extension.md)

Eppstein 讨论了有限区间中极大无平方差集的根号下界，以及减平方游戏在自然数上给出的一个特定极大集。上文以每个 \(N\) 自行选择的种子控制其所有扩张，没有估计该游戏的特定集合。类似构造的文献优先权仍待确认。这里的随机覆盖及最终渐近定理采用纸笔论证；可以在项目根目录运行 `python research/fixed_pattern_checks.py` 核对小尺度原位植入、两端坐标和候选点的模平方类。[Eppstein，第 2–3 页](https://drops.dagstuhl.de/storage/00lipics/lipics-vol100-fun2018/LIPIcs.FUN.2018.20/LIPIcs.FUN.2018.20.pdf#page=2) [有限检查脚本](../../research/fixed_pattern_checks.py)
