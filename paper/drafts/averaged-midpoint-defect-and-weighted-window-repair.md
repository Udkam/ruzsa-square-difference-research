# 平滑中点亏损与平方窗的加权修补

2026 年 11 月 26 日研究更新。记 \(D(N)\) 为整数区间 \(I_N=[0,N)\cap\mathbb Z\) 的无非零平方差容量，\(F(z)=\log D(\lfloor e^z\rfloor)\)。本文证明两个充分条件和一个候选集修补引理，并用真实平方窗检验全秩判据。原指数极限目前未定。

## 只需控制尺度带上的有符号平均

Alpöge–Claude 的黎曼猜想证明先估计平滑过的素数幂和，再用单侧解析论证排除零点。这里可分离出一个独立的实变量操作，先证明平滑后增长率收敛，再由容量单调性反推原增长率。以下推导仅使用容量单调性和既有中点准则。[原版独立核验](https://math.mit.edu/~drew/grh/) · [11 月 26 日短版独立核验](https://math.mit.edu/~drew/shortgrh/) · [Rubinstein 的解读，§I.1、§I.7–8](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf)

令 \(B(z)=z/(\log z)^{1+\delta}\)，其中 \(\delta>0\)。取任意固定的 \(0<\rho,\eta<1\)，定义
\[
  G(s,w)=2F(s)-F(s-w)-F(s+w).
\]
如果存在 \(C<\infty\)，使所有充分大的 \(z\)、所有 \(0\le w\le\eta z\) 满足
\[
  \frac1{1-\rho}\int_{\rho}^{1} G(tz,tw)\,dt\le C B(z),                    \tag{1}
\]
则 \(\log D(N)/\log N\) 收敛。证明允许带内正负亏损相消。逐点中点判据蕴含 (1)，因为 \(B(tz)\ll_\rho B(z)\)。

置 \(S_\rho(z)=(1-\rho)^{-1}\int_\rho^1 F(tz)\,dt\)。它非降且 \(0\le S_\rho(z)\le z\)。式 (1) 正是 \(S_\rho\) 的局部中点超差界，所以[较短跳步的判据](local-midpoint-criterion-after-the-occupancy-obstruction.md#局部近凸性已经足够)给出 \(S_\rho(z)/z\to s\)。定义 \(P(z)=\int_0^z F(t)\,dt\)。把积分拆成 \([\rho^{j+1}z,\rho^jz]\)，得到
\[
 \frac{P(z)}{z^2}=(1-\rho)\sum_{j\ge0}\rho^{2j}
     \frac{S_\rho(\rho^jz)}{\rho^jz}\longrightarrow \frac{s}{1+\rho}.
\]
级数的尾项由固定的几何级数一致控制，因为每个比值在 \([0,1]\)。令 \(0<\varepsilon<1\)，单调性给出
\[
 \frac{P(z)-P((1-\varepsilon)z)}{\varepsilon z}
 \le F(z)\le
 \frac{P((1+\varepsilon)z)-P(z)}{\varepsilon z}.
\]
除以 \(z\) 并令 \(z\to\infty\)，上下界分别趋于 \((2-\varepsilon)s/(1+\rho)\) 和 \((2+\varepsilon)s/(1+\rho)\)。再令 \(\varepsilon\to0\)。最后一个有限区间的积分夹逼由 Lean 核对。[Lean 引理](../../MathlibResearch/DiscreteGrowthPath.lean)

## 可把目标写成平均的截断占位亏损

**后续反证。** 以下平均占位条件 (3) 的逻辑推论成立。其前提已被[短跳高阶矩反证](high-moment-obstruction-to-short-jump-square-occupancy.md)排除。在一条固定宽度的上指数带内，即使跳步选得任意短且保持固定相对比例，最佳平均占位也按固定幂衰减。式 (1) 的真实有符号中点条件保留，且有[只用一个比例的积分版本](a-fixed-proportional-midpoint-integral-criterion.md)。修补引理还可用于[两个指定互素根](two-selected-roots-and-weighted-fibre-collision.md)。

对 \((s,w)=(tz,tw)\)，令 \(U=\lfloor e^{s-w}\rfloor\)、\(L=\lfloor e^s\rfloor\)、\(N=\lfloor e^{s+w}\rfloor\)，取 \(Q=\lfloor\sqrt{N/L}/4\rfloor\)。记 \(p_*(s,w)\) 为所有非空真独立集 \(E\subset I_N\) 所能取得的最大 \(\mathbb E_{x,q}T_E(x,q)\)。其中 \(x\) 从 \(E\) 均匀取，\(q\) 从 \([Q,2Q)\cap\mathbb Z\) 均匀取，\(T_E\) 是含 \(x\) 的最密长 \(L\)、步长 \(q^2\) 真窗口的占位除以 \(D(L)\)。当 \(Q=0\) 时约定 \(p_*=0\)，并令 \(-\log 0=+\infty\)。

由单调和分块 \(G(s,w)\le w+O(1)\)。[交窗上界](concentration-across-square-step-windows.md#大根的交窗用小尺度-du-计量)给出 \(p_*\le C(e^{-w/4}+e^{-G(s,w)/4})\) 当 \(w\) 大于固定常数，故 \(p_*\le C' e^{-G(s,w)/4}\)。在较小的 \(w\) 上直接用分块界，因而统一有
\[
 G(s,w)_+\le C_0+\min\{w,4\log(1/p_*(s,w))\}.                            \tag{2}
\]
所以平均截断亏损
\[
 \frac1{1-\rho}\int_\rho^1
     \min\{tw,4\log(1/p_*(tz,tw))\}\,dt=O(B(z))                          \tag{3}
\]
也足以证明收敛。即使在尺度带中的某些位置没有可用构造，只要例外 \(t\) 的长度为 \(O(B(z)/w)\)，且其余位置的占位至少为 \(e^{-O(B(z))}\)，仍能验证 (3)。例如 \(w\asymp z\) 时，例外比例可为 \(O((\log z)^{-1-\delta})\)。

**误差量级检验。** 对[已有的慢振荡模型](power-defect-criterion.md)，在充分大的 \(z\) 上写 \(F_0(z)=z(c+\epsilon\sin(\log\log z))\)，取 \(\gamma<c<1\) 和足够小的 \(\epsilon>0\)。有 \(\gamma<F_0'(z)<1\) 及 \(F_0''(z)=O(1/(z\log z))\)。于是对固定相对短跳，逐点及平均中点超差均为 \(O(w^2/(z\log z))\)，最坏为 \(O(z/\log z)\)，但 \(F_0(z)/z\) 振荡。将 \(e^{F_0(\log N)}\) 向上取整只带来有界对数误差。这个标量模型说明把 (1) 的误差直接放宽到 \(O(z/\log z)\) 不足以得到一般结论。

## 无需先找到独立候选集

Alpöge–Buckmaster 的无外力 Navier–Stokes 稿将近似剖面的构造和把它修成真解的步骤分开。原稿 §1.3、§7 用有限特征模的约束及逆误差控制连接这两步。仓库所述的 Appendix B 数值数据和区间算术验证代码仍未公开。在本题有限部分，可以独立证明下面的修补定理。[作者论文](https://github.com/tristanbuckmaster/navier-stokes/blob/main/paper/finite-time-blow-up-navier-stokes.pdf) · [公开证明范围](https://github.com/tristanbuckmaster/navier-stokes#what-is-and-is-not-here)

任取非空 \(B_0\subset I_N\)，允许有真平方冲突。令 \(d_x\) 为 \(x\in B_0\) 在该真冲突图中的度，\(a_x=1/(1+d_x)\)。对每个 \(q\in[Q,2Q)\) 和 \(x\in B_0\)，预先选定含 \(x\) 的一个长 \(L\) 真窗口 \(J_{q,x}\)。定义
\[
 R(B_0)=\frac1{Q\sum_{x\in B_0}a_x}
 \sum_q\sum_{x\in B_0}
 \sum_{\substack{y\in B_0\cap J_{q,x}\\ y=x\ \text{或}\ |x-y|\ \text{非平方}}}
       a_x a_y .                                                        \tag{4}
\]
则存在非空的真独立集 \(E\subset B_0\) 使
\[
             \mathbb E_{x,q} T_E(x,q)\ \ge\ R(B_0)/D(L).                  \tag{5}
\]

证明。为每个点独立取均匀的优先数，保留优先数小于一切冲突邻点的点。得到真独立集 \(E\) 且 \(\Pr(x\in E)=a_x\)。给不相邻的两个不同点 \(x,y\) 的优先数取值 \(u,v\)，令 \(c\) 是共同冲突邻点数。二者同被保留的条件概率为
\[
 (1-u)^{d_x-c}(1-v)^{d_y-c}(1-\max(u,v))^c
 \ \ge\ (1-u)^{d_x}(1-v)^{d_y}.
\]
不等式来自 \(1-\max(u,v)\ge(1-u)(1-v)\)。积分得到同时保留概率至少 \(a_xa_y\)。对角项也成立，因为 \(a_x\ge a_x^2\)。于是，修补后保留的有序窗对的期望至少为 (4) 的分子，而 \(\mathbb E|E|=\sum_x a_x\)。任意优先顺序都保留全局最小者，所以 \(E\ne\varnothing\)。按 \(|E|\) 加权比较所有可能输出，至少一份输出的窗对数除以 \(Q|E|\) 达到 \(R(B_0)\)。原定义允许为每个点重选最密窗口，故得 (5)。

还可在 (4) 的内层先计全部 \(y\) 的权重，再从最终 \(R(B_0)\) 减去 \(2\lfloor\sqrt{L-1}\rfloor\)。因为 \(q^2\) 是平方，窗内冲突距离约去 \(q^2\) 后仍为平方，每个锚点至多有该数目的内部冲突邻点，且 \(a_y\le1\)。在目标尺度 \(D(L)e^{-O(B(\log L))}\gg\sqrt L\)，这项显式减法可以吸收。真正待估的是候选集在**全区间的冲突度**加权以后，长度 \(L\) 的真平方窗能否保持足量联合占位。只控制候选集大小或修补后点数，无法给出 (4) 所需的量。

对所有候选 \(B_0\) 和窗口选择取最大值时，\(R(B_0)/D(L)\) 恰等于 \(p_*(s,w)\)。式 (5) 给出一边。反向只须让 \(B_0\) 等于达到 \(p_*\) 的真独立集，其所有 \(a_x=1\)，再逐锚选最密窗口。

还可消去窗口选择，用同一候选集的全部平方余数纤维计算。令 \(A_0=\sum_x a_x\)、\(a_{q,r}=\sum_{x\equiv r\bmod q^2} a_x\)，并定义
\[
 Z(B_0)=\frac{\sum_q\sum_{r\bmod q^2}a_{q,r}^2}{QA_0}
       =\frac1{QA_0}\sum_q\frac1{q^2}\sum_{h\bmod q^2}
          \left|\sum_x a_x e^{2\pi ihx/q^2}\right|^2.                    \tag{6}
\]
对既定 \(B_0\)，任意窗口选择下 \(R(B_0)\le Z(B_0)\)。反向，根带取 \(q\asymp\sqrt{N/L}\) 且每个纤维的长度介于 \(L\) 与 \(C_1 L\) 之间时，将纤维分成至多 \(\lceil C_1\rceil\) 个长度不超过 \(L\) 的段，并把末段伸至长度 \(L\) 以作窗口。该段内所有锚点均用同一窗口。由 Cauchy–Schwarz，各段质量平方和至少为纤维质量平方除以 \(\lceil C_1\rceil\)。扣去内部冲突对后，得到某个选择满足 \(R(B_0)\ge Z(B_0)/\lceil C_1\rceil-2\sqrt L\)。因此只要构造一个候选集，使 (6) 在足够多的中间尺度超过 \(D(L)e^{-O(B(\log L))}\)，就达到平均占位判据所要求的量级。式 (6) 用单一明确的二次和同时记录所有根，不须先猜哪些窗口最密。另一方面，对任一真实平方纤维子区间，\(\sum_x a_x\) 至多为该子区间的容量，因为它等于随机真独立集在其中的期望占位。原大筛上界仍可作用于这些权重。

例如直接取 \(B_0=I_N\)，每点在左右较长一侧有 \(\gg\sqrt N\) 个冲突邻点，故 \(R(B_0)\ll L/\sqrt N\)。在 \(N\ge L\) 时，归一后的证书至多 \(O(\sqrt L/D(L))\)。[一致放大定理](nested-interval-amplification.md)已给 \(D(L)\gg L^{0.75807627}\)，所以该最密候选集给出的证书已经损失固定幂。

有限复算遍历了至多五点的全部 1,099 张带标号无向图和 5,325 对相容点，以精确分数核对随机优先次序的联合概率下界。下一节的窗口差分和能量界另在 250 组真实整数窗口上做了有限复算。

## 全窗口秩自动满列，不能代替占位量

黎曼路线的另一关键是获得足够多的独立形式并控制它们的大小。把这个思想用于平方窗时，只计算全部窗口的秩会漏掉大小条件。[短版证明导读 §1、§4](https://github.com/lsernau/grh-lean/blob/main/grh/GUIDE.md)

固定真独立集 \(E\subset I_N\)、平方步长 \(q^2\) 及**平方数**窗口长度 \(L\)。设每个模 \(q^2\) 纤维包含至少 \(2L\) 个位置。把全部长度 \(L\) 真窗口的指示向量限制到 \(E\)，以它们为行得到矩阵 \(W\)。在任一纤维，前后相邻窗口的行差为 \(e_{i+L}-e_i\) 在 \(E\) 上的限制。两端相距 \(Lq^2\)，至多一端属于 \(E\)。每个 \(E\) 中的点至少是一个这样的差的端点，所以所有列坐标向量都能由行差生成。对任意实向量 \(v\)，所有行差在 \(v\) 上的平方和至少为 \(\|v\|_2^2\)，又至多为 \(4\|Wv\|_2^2\)。故 \(W^{\mathsf T}W\succeq I/4\)。

这个真窗口结论与[远跳下所有集合的占位幂次衰减](all-root-fourier-upper-bound-at-capacity-supports.md)可同时发生。大筛论证所用的上指数峰值可以把 \(L\) 向上取至相邻平方数。单调和分块只改变 \(D(L)\) 常数倍，峰值指数不变。取原根带时各纤维的长度至少 \(2L\)。所以连每个根的全列秩及统一的谱下界都不足以提供近满窗。若用秩法，行应限制到达到给定占位门槛的窗口，并估计这些行覆盖的真实点质量。

## 近期矩阵方法的两个定量边界

Doğan、Lysikov、Sakabe 与 Walter 在 11 月 6 日的独立改写中，用分数对称张量值证明部分直和的超可加性。关键前提是三个因子中有两个占据彼此独立的子空间。平方窗中最小的跨割检验已能显示必须区别的表示。取 \(q\ge2\)、\(2\le h\le q\)，比较 \(x=i\) 和 \(y=q^2+j\)，其中 \(0\le i,j<h\)。两窗间的实际平方边恰好是 \(i=j\)，故相容矩阵是 \(J_h-I_h\)，任何域上秩至少 \(h-1\)。但其严格实符号由 \((i-j)^2-1/2\) 给出，符号秩最多 \(3\)。对一般相隔 \(s\) 的同宽窗，把落在 \([s-h+1,s+h-1]\) 的平方差写为 \(s+k\)，对这些 \(k\) 取多项式 \(\prod_k(z-k)^2-1/2\)，代入 \(z=j-i\)。其符号恰标出相容性，矩阵秩至多 \(2\#\{k\}+1\)。因此相隔 \(s\)、宽至多 \(O(\sqrt{s})\) 的一对窗有常数符号秩。许多不同间距的表示未必共用同一低维因素，也没有从符号约束直接给出真实跨窗容量的张量乘法。[部分直和原文 §1.2、§3–4](https://arxiv.org/html/2611.09716v1#S1.SS2) · [OpenAI 精确局部过滤模型](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/plane.tex#L10-L31)

Google Cogentic 11 月 25 日的 log-rank 预印本声称实秩 \(r\) 的布尔矩阵有密度至少 \(2^{-2^{38}r^{1/2-0.000005}}\) 的单色矩形。公司研究仓库说明 Lean 文件将另行公布。把这一界直接用于两份真正极值集的短平移平方冲突矩阵，所得保证已小到低于单格，而且没有指定颜色。令 \(M=D(L)\)，对两份任意指定的长 \(L\) 真极值集，已有短平移构造给出一个有序二部冲突矩阵 \(X\)，具有边数 \(e\gg M^2/\sqrt L\)、最大度 \(d=O(\sqrt L)\)、两行共邻数至多 \(T=L^{o(1)}\)。于是
\[
 \|XX^{\mathsf T}\|_F^2\le d(1+T)e,\qquad
 \|X-Y\|_F^2\le e/2\ \Longrightarrow\
    \operatorname{rank}(Y)\ge \frac{e}{4d(1+T)}
                             \ge \frac{M^2}{L^{1+o(1)}} .
\]
第一项用对角平方和至多 \(de\)，非对角的共邻数平方至多 \(T\) 乘共邻数，并按共同列计数。第二项用最佳秩 \(k\) 近似保留的奇异值平方和至多 \(\sqrt{k}\|XX^{\mathsf T}\|_F\)。与此相对，两个具名正点把单个平方邻域的候选中心缩到至多 \(T\) 个，可由两个正点和 \(\lceil\log_2 T\rceil\) 个附加位恢复整行。这个局部压缩与整张真矩阵的近似实秩下界可以同时成立。[Google 矩形主张与形式化发布范围](https://raw.githubusercontent.com/google-research/google-research/master/cogentic_research_papers/logrank_conjecture/README.md) · [Google 的 VC 样本压缩](https://raw.githubusercontent.com/google-research/google-research/master/cogentic_research_papers/vc_sample_compression/README.md) · [两份真极值载体的平移和共邻界](long-square-exchange-paths-from-two-true-extremal-sets.md)
