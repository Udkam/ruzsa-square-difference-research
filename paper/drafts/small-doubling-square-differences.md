# 倍增常数受限时，无平方差极值与广义等差数列的对应

取 \(I_N=[0,N)\cap\mathbb Z\)，记 \(\mathcal Q=\{1,4,9,\ldots\}\)。在 \(D(N)\) 的定义中加上 \(|A+A|\le K|A|\)，所得极值记为 \(D_K(N)\)。记 \(F_d(N)\) 为所有满足下述条件的 \(Q\) 的最大基数：
\[
 Q=\Big\{\sum_{i=1}^r q_i v_i:\ v_i\in\mathbb Z,\ |v_i|\le H_i\Big\}
 \subseteq [-N,N],\qquad Q\cap\mathcal Q=\varnothing,\qquad 0\le r\le d .
\]
步长及边长均为整数，可取 \(q_i>0,H_i\ge1\) 并允许零维单点。按不同整数计数，允许一个整数有多个表示。\(Q\) 自身仅要求不含正平方。

**命题 1。** 固定 \(d\ge1\) 及 \(2^d\le K<2^{d+1}\)。对所有正整数 \(N\)，有
\[
                           D_K(N)\asymp_{d,K}F_d(N).                 \tag{1}
\]
这比较的是每个尺度上的两个极值。特别地，固定 \(2\le K<4\) 时 \(D_K(N)\asymp_K \sqrt N\)。固定 \(4\le K<8\) 时，\(D_K(N)\ll_{K,\varepsilon} N^{20/27+\varepsilon}\)。后一个范围已严格低于不限制倍增时已知的全尺度下界。[Dietmann–Elsholtz，定理 2](https://arxiv.org/html/2605.11104v1) · [Naslund 的下界与有限证书](https://hexagonmath.org/2610.00151v1)

### 从一个平方步长计数

若 \(B\) 为有限无平方差整数集，\(q\ne0\)，\(L\ge1\)，则
\[
         L|B|\ \le\ D(L)\,\big|B-q^2 I_L\big|.                     \tag{2}
\]
按 \(y=x-q^2j\) 对 \((x,j)\in B\times I_L\) 分组。给定 \(y\)，合法 \(j\) 构成无平方差集，因为 \(j-j'=t^2>0\) 会在 \(B\) 内产生平方差 \((qt)^2\)。取和得 (2)。对任意包含这些起点的有限集也有同一上界。[Lean 中的有限计数](../../MathlibResearch/SquareStepFibres.lean)

设 \(P=u+\sum q_i I_{h_i}\) 是秩至多 \(d\) 的整数数列，参数体积 \(W=\prod h_i\)。用
\[
       Q_L(P)=\Big\{\sum_i q_i v_i:\ |v_i|\le
                          \lfloor(h_i-1)/L\rfloor\Big\}.
\]
由逐坐标用短区间覆盖长区间，\(P\) 可被至多 \((2L)^d\) 个 \(Q_L(P)\) 的平移覆盖。事实上每个短区间的长度至少为 \(h_i/L\) 的一半，取整后所需个数至多 \(2L\)。若 \(q^2\in Q_L(P)\)，用它的一种表示计算 \(P-q^2 I_L\)。每个系数所处区间含至多 \(2h_i\) 个整数，所以 \(|P-q^2 I_L|\le 2^d W\)。于是对每个无平方差 \(B\subseteq P\)，
\[
       |B|/W>2^d D(L)/L\quad\Longrightarrow\quad
       Q_L(P)\cap\mathcal Q=\varnothing,\qquad
       |Q_L(P)|\ge |B|/(2L)^d .                                    \tag{3}
\]
右端的基数界由覆盖得到，即使原参数化出现重合也成立。

### 把数列放回原区间

删去零步长的坐标，将负步长通过反向编号吸收到平移中，使 \(q_i>0\)。令 \(B\subseteq P\cap I_N\) 有 \(\delta W\) 个不同整数。每个点选取一种参数表示。沿第 \(i\) 个坐标切成直线，每条线上至多有 \(1+N/q_i\) 个表示落在 \(I_N\)。因此
\[
        \delta\le h_i^{-1}+N/(q_i h_i).
\]
同时固定所有 \(h_i\le2/\delta\) 的坐标，选取所占比例最大的一片。该片给出 \(B'\subseteq P'\cap I_N\)，其密度 \(|B'|/W'\ge\delta\)，且 \(|B'|\ge(\delta/2)^d |B|\)。未固定的坐标满足 \(q_i h_i\le 2N/\delta\)，故 \(Q_L(P')\subseteq[-2dN/(\delta L),2dN/(\delta L)]\)。这个步骤允许最初的覆盖数列远远伸出 \(I_N\)。

### 证明 (1)

给定 \(A\subset I_N\)，\(S=|A|\ge3\)，\(|A+A|\le KS\)。Green–Tao 的定理 1.7 给出 \(O_{d,K}(1)\) 个平移数列覆盖 \(A\)，每个数列的参数体积至多 \(S\)，秩至多 \(d\)。这里选固定 \(\eta>0\) 使 \(\log_2 K+\eta<d+1\)。至少一块有 \(|B|\ge c_{d,K}S\)，从而 \(\delta\ge c_{d,K}>0\)。按上一节得到 \(P',B'\)。由 Sárközy 定理 \(D(L)/L\to0\)，可固定 \(L=L(d,K)\) 使 \(2^dD(L)/L<c_{d,K}\) 及 \(L\ge 2d/c_{d,K}\)。式 (3) 给出 \(Q_L(P')\subseteq[-N,N]\) 不含正平方，且含 \(\gg_{d,K}S\) 个不同的整数。这证明了上界。\(S\le2\) 时调整常数即可。[Green–Tao，定理 1.7 及数列 size 的定义](https://arxiv.org/pdf/math/0511069) · [Sárközy，关于差集的定理](https://doi.org/10.1007/BF01896079)

反过来，取达到 \(F_d(N)\) 的 \(Q\)，用相同的步长，令 \(B=\sum q_i[0,\lfloor H_i/2\rfloor]_{\mathbb Z}\)。则 \(B-B\subseteq Q\)，且 \(0\le x\le N/2\) 对 \(x\in B\) 成立。逐坐标覆盖表明 \(Q\) 可被至多 \(5^d\) 个 \(B\) 的平移覆盖，\(B+B\) 可被至多 \(2^d\) 个 \(B\) 的平移覆盖。故 \(B\subseteq I_N\) 无平方差，\(|B|\ge5^{-d}|Q|\)，\(|B+B|\le 2^d|B|\)。这也说明为何 (1) 的左端允许 \(K=2^d\)。

### 一维与二维的指数

一维时，若 \(Q=q[-H,H]_{\mathbb Z}\) 避开正平方，则 \(H<\operatorname{sf}(q)\le q\)，其中 \(\operatorname{sf}(q)\) 是 \(q\) 的平方自由部分。结合 \(qH\le N\) 得 \(H\le\sqrt N\)。取 \(p\asymp\sqrt N\) 且 \(p\le\sqrt N\) 的素数，\(Q=p[-(p-1),p-1]_{\mathbb Z}\) 给出下界。

二维时，Dietmann–Elsholtz 定理 2 对表示唯一的对称数列给出 \(O_\varepsilon(N^{20/27+\varepsilon})\)。下面补足 (1) 允许表示重合的情形。设两个步长为 \(gu,gv\)，其中 \((u,v)=1\)，边长为 \(H_1,H_2\)。先把两边长改成 \(\lfloor H_i/4\rfloor\)。若得到的数列表示唯一，原数列可被常数个缩小数列的平移覆盖，应用该定理即可；退化为一维时用上一段。否则，两个不同表示之差是 \((v,-u)\) 的非零整数倍，故 \(v\le H_1/2,\ u\le H_2/2\)。交换坐标可设 \(Y=uH_1\ge vH_2\)。每个 \(|k|\le Y/2\) 的整数均可写成 \(ui+vj\)，其中 \(|i|\le H_1,|j|\le H_2\)。取 \(vj\equiv k\bmod u\) 且 \(|j|\le u/2\)，就有 \(|vj|\le Y/4\) 及 \(|i|\le3H_1/4\)。于是原数列包含 \(g[-\lfloor Y/2\rfloor,\lfloor Y/2\rfloor]_{\mathbb Z}\)。它避开正平方，故 \(\lfloor Y/2\rfloor<\operatorname{sf}(g)\le g\)。另一方面 \(gY\le N\)，所以原数列至多有 \(4Y+1\ll\sqrt N+1\) 个不同整数。

### 当倍增常数逼近 8

**命题 2。** 对每个 \(\sigma>0\)，存在 \(c_\sigma>0\)。若 \(A\subseteq I_N\) 无平方差且 \(S=|A|\ge N^{20/27+\sigma}\)，则在所有充分大的 \(N\) 上
\[
                          |A+A|\ \ge\ (8-N^{-c_\sigma})S.            \tag{4}
\]
定性的 \(8-o(1)\) 已由 (1) 和二维界推出，只用 \(D(L)=o(L)\)。下面的幂次误差还用到已公布预印本给出的某个固定 \(\lambda>0\) 满足 \(D(L)\ll L^{1-\lambda}\)。[固定幂上界原文](https://github.com/openai/math/tree/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026) · [Naslund 的定量改进及形式化范围](https://hexagonmath.org/2611.00293v1)

设 \(A\) 能被 \(J\) 个参数体积至多 \(S\) 的至多二维数列覆盖。择一块有 \(|B|\ge S/J,\delta\ge1/J\)。固定短坐标后，\(|B'|\ge S/(4J^3)\)，且 \(Q_L(P')\) 在半径 \(4NJ/L\) 内。设 \(\kappa'=20/27+\varepsilon<1\)，\(1\le L\le N\)。若 \(4D(L)/L<1/J\)，由 (3) 及二维界得
\[
          S\ll_\varepsilon J^{3+\kappa'}\, N^{\kappa'} L^{2-\kappa'}.
\]
因此
\[
  J\gg_\varepsilon \min\left\{\frac L{D(L)},\
       \left(\frac{S}{N^{\kappa'}L^{2-\kappa'}}\right)^{1/(3+\kappa')}\right\}. \tag{5}
\]
取 \(0<\varepsilon<\min(\sigma/2,1-20/27)\)，再取固定的 \(\tau>0\) 使 \(\varepsilon+\tau(2-\kappa')<\sigma\)，令 \(L=\lfloor N^\tau\rfloor\)，其中 \(\tau<1\)。式 (5) 两项均大于 \(N^{c'}\) 的常数倍，其中 \(c'>0\) 依赖 \(\sigma\) 及固定的幂上界。若实际倍增常数 \(K_A\le8-z\)，\(0<z\le1\)，Green–Tao 定理 1.7 中取 \(\eta=z/16\)，因 \(\log_2(8-z)+z/16<3\)，得到 \(J\ll z^{-C}\)，其中 \(C\) 是绝对常数。取 \(z=N^{-c_\sigma}\) 且 \(0<c_\sigma<c'/C\)，即得矛盾。

已知不受限的 \(D(N)\ge N^{0.7580758-o(1)}\)，所以 (4) 适用于每个充分大尺度的每个极值集，也适用于大小超过相同门槛的子集。这里只给出了和集的下界。要排除增长指数振荡，还需要由这种加法膨胀导出对跨尺度的 \(D\) 或可迭代构造的估计；(1) 本身没有给出这一步。
