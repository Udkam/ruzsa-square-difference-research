# 在下增长指数子列上，随机平方步长窗的点条件占位按幂次衰减

设 \(I_n=[0,n)\cap\mathbb Z\)，记 \(D(n)\) 为 \(I_n\) 中无正平方差集的最大基数。给定 \(L\le N\)，写 \(M=D(L)\)，\(Q=\lfloor\sqrt{N/L}/4\rfloor\ge2\)。在非空独立集 \(E\subset I_N\) 中均匀选一点 \(x\)，独立地在 \(Q\le q<2Q\) 中均匀选一根。令 \(T(x,q)\) 为所有含 \(x\)、完全落在 \(I_N\) 中的长 \(L\) 步长 \(q^2\) 等差数列的最大占位数除以 \(M\)。若无可选数列取零。以下估计允许在看到整份 \(E\) 和 \((x,q)\) 后选择数列的起点。

记 \(a=\liminf_{n\to\infty}\log D(n)/\log n\)。使用两个现有输入：统一放大 \(D(ju)\ge c j^\gamma D(u)\) 对所有正整数 \(j,u\) 有效，其中 \(\gamma=0.75807627\)；以及严格幂次上界给出的 \(a<1\)。下述证明对任何满足统一放大的 \(1/2<\gamma<1\) 同样成立。[统一放大及有限证书](nested-interval-amplification.md) [幂次上界原文，Theorem 1.1](https://hexagonmath.org/pdf/2611.00293v1)

**定理。** 取任意 \(N\to\infty\) 的子列使 \(D(N)=N^{a+o(1)}\)。固定 \(0\le w<2\gamma-1\)，取整数尺度满足 \(N=L^{2-w+o(1)}\)。对 \(I_N\) 的每份真正极值集，一致有
\[
  \mathbb E_{x,q}T(x,q)\ll L^{-c(w)+o(1)},\qquad
  c(w)=\frac{(1-a)(2\gamma-1-w)}{3-2\gamma}>0.                  \tag{1}
\]
特别可取 \(L^2\asymp NU\)，其中 \(U=L^{w+o(1)}\)。当 \(w=0\) 时仍可让 \(U\to\infty\)，例如取 \(U=\lfloor\log N\rfloor\)、\(L=\lfloor\sqrt{NU}\rfloor\)。事实上，式 (1) 在上述子列上对每个非空独立集 \(E\subset I_N\) 一致成立。

## 平方分母的精细分组

事实上对任意非空独立集 \(E\subset I_N\) 和任意整数 \(1\le K\le Q\) 均有
\[
 \mathbb E T \ll \frac{D(N)}{M Q^2} K^{2-2\gamma}
                    +\frac{L}{MK}+\frac{Q}{M}.                    \tag{2}
\]
写 \(S=|E|\)，\(F(\theta)=\sum_{x\in E}\exp(2\pi i x\theta)\)，\(c_{q,r}=|E\cap(r+q^2\mathbb Z)|\)。对固定 \(q\)，以全纤维占位放大各个窗，并在 \(x\) 上求和，得到
\[
 M\sum_{x\in E}T(x,q)\le\sum_{r\bmod q^2}c_{q,r}^2
    = q^{-2}\sum_{j=0}^{q^2-1}|F(j/q^2)|^2 .
\]
把每个有理频率 \(\theta\in\mathbb R/\mathbb Z\) 写成既约分母 \(d\) 的形式（零频率取 \(d=1\)），并记
\[
 h(d)=\prod_{p\mid d}p^{\lceil v_p(d)/2\rceil},\qquad
 W_h=\sum_{h(\operatorname{den}\theta)=h}|F(\theta)|^2.
\]
频率出现在分母 \(q^2\) 的格点中当且仅当 \(h(d)\mid q\)。在 \(Q\le q<2Q\) 内，这样的 \(q\) 至多有 \(2Q/h\) 个。因此
\[
 \mathbb E T\le \frac{2}{SMQ^2}\sum_{h<2Q}\frac{W_h}{h}.          \tag{3}
\]
当 \(h\le K\)，全部相关频率属于 \(h^2\) 格点。每个 \(h^2\) 余类中的点除去余数再除以 \(h^2\)，得到一个跨度小于 \(\lceil N/h^2\rceil\) 的独立集。于是
\[
 W_h\le h^2\sum_r c_{h,r}^2\le h^2 S D(\lceil N/h^2\rceil)
      \ll S D(N) h^{2-2\gamma} .
\]
最后一步中，令 \(u=\lceil N/h^2\rceil\)、\(j=\lfloor N/u\rfloor\)，使用 \(j\gg h^2\)、\(ju\le N\) 和统一放大。因 \(1-2\gamma>-1\)，式 (3) 中这些项的总贡献即为式 (2) 首项。

对 \(J<h\le2J\)，各频率的既约分母不超过 \(4J^2\)，圆周上不同频率的距离至少 \((16J^4)^{-1}\)。取以这些频率为中心、长度 \(v=(16J^4)^{-1}\) 的互不重叠区间。在每个区间 \(I\) 内，由微积分基本定理，中心值 \(|F(\theta)|^2\le v^{-1}\int_I|F|^2+\int_I|(|F|^2)'|\)。求和并用 Parseval 得
\[
 \sum_{J<h\le2J} W_h\le 16J^4 S+2\|F\|_2\|F'\|_2
                    \le(16J^4+4\pi N)S .
\]
这是此处所需的大筛不等式的直接证明。按 \(J=K,2K,4K,\ldots<2Q\) 求和，可在末段保留截断或放大至整段，式 (3) 的剩余贡献为 \(O((N/K+Q^3)/(MQ^2))\)。因 \(N/Q^2\asymp L\)，式 (2) 得证。

## 选取尺度及反证的量词

沿定理的子列，有 \(M\ge L^{a-o(1)}\)，\(Q=L^{(1-w)/2+o(1)}\)，从而 \(D(N)/(MQ^2)\le L^{-(1-w)(1-a)+o(1)}\)。取 \(K=\lfloor L^{1-a+c(w)}\rfloor\)。因 \(a\ge\gamma\) 且 \(w<2\gamma-1\)，有
\[
 1-a+c(w)=\frac{(1-a)(2-w)}{3-2\gamma}
     \le\frac{(1-\gamma)(2-w)}{3-2\gamma}<\frac{1-w}{2}.
\]
式 (2) 前两项的指数至多均为 \(-c(w)\)。第三项的指数 \((1-w)/2-a\) 也小于 \(-c(w)\)，因为 \(c(w)\le c(0)\le (1-\gamma)(2\gamma-1)/(3-2\gamma)<\gamma-1/2\)。这就给出式 (1)，隐含常数和次幂误差均与 \(E\) 无关。

在[平方步长交窗的点质量研究](concentration-across-square-step-windows.md)中，式 (6) 假设所有充分大的、对数间距达到门槛的中点三尺度，均可择一份精确极值集使平均占位至少 \(\exp(-A\ell/(\log\ell)^{1+\delta})=L^{-o(1)}\)。给定任意固定 \(0<w<2\gamma-1\)，置 \(t=\log(N+1/2)\)、\(\ell=t/(2-w)\)、\(u=w\ell\)，取 \(U=\lfloor e^u\rfloor\)、\(L=\lfloor e^\ell\rfloor\)。则上尺度恰为 \(\lfloor e^{2\ell-u}\rfloor=N\)，开距 \(\ell-u=(1-w)\ell\) 达到该门槛。沿任一下增长指数子列，式 (1) 同时排除所有极值集上的该下界，无需假设上下增长指数有间隙。形式上的充分条件依然成立，但其前提为假。这里控制均匀随机根；现有证明没有控制每个点依其位置自适应选择的最佳根，亦未决定增长指数是否存在。

**自适应选根的熵代价。** 仍均匀选 \(x\)，但允许对每个 \(x\) 分别指定根的条件分布。固定 \(0\le\sigma<c(w)\)、\(0<\rho\le1\)，令成功事件为 \(T(x,q)\ge\rho L^{-\sigma}\)，其在新分布下的概率为 \(p\)。则
\[
 \log Q-H(q\mid x)\ge p\,[c(w)-\sigma-o(1)]\log L-\log2 .       \tag{4}
\]
这里的熵用自然对数。均匀独立选根时，Markov 不等式给出成功概率 \(p_0\ll\rho^{-1}L^{-c(w)+\sigma+o(1)}\)。新旧联合分布的相对熵恰为 \(\log Q-H(q\mid x)\)。在成功与失败两组分别使用对数和不等式，其下界为 \(p\log(1/p_0)-\log2\)，故得式 (4)。若两种分布下成功概率皆零，结论亦成立。因此，要让正比例的点达到固定正占位，根的条件熵须损失至少常数倍的 \(\log L\)。

有限核验使用 Möbius 反演与 Ramanujan 和分别计算各 \(W_h\)，并直接枚举所有窗起点。对长度 \(17,23,35,46\) 中的 33 份精确极值集及另两份独立集，560 次点占位与步长带比较均通过。有限核验针对分组恒等式，幂次衰减由上述不等式给出。[整数核验脚本](../../work/check_square_occupancy_frequency_sieve.py)
