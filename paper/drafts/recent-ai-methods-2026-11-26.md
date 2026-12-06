# 近期 AI 数学成果对无平方差增长指数的影响

本次跟踪截至 2026 年 11 月 26 日。这是主稿原文献截止日之后的研究更新。记 $D(N)$ 为 $[0,N)\cap\mathbb Z$ 上的无非零平方差容量。这里核对的公开证明中，尚未发现 Ruzsa 所问 $\log D(N)/\log N$ 收敛的证明或反例。原问题需要控制同一指数在所有充分大尺度的表现。已有 $D(N)\ll N^{1-c}$ 的形式化定理，Naslund 十一月预印本给出纸面指数 $1-1814179/141970826000$，其配套 Lean 有解析及数值假设。[Ruzsa 原文](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4) · [OpenAI 九月定理](https://github.com/openai/math/blob/main/lean/OAI/Combinatorics/SquareDifference/Main.lean) · [Naslund 预印本定理 1.1](https://hexagonmath.org/pdf/2611.00293v1#page=9) · [形式化信任图](https://github.com/enaslund/sarkozy-upper-bound-0.9999875/blob/bddc800fadcb7efc3397d8a3dfe7a3ce2d7fbe84/lean/TRUST_MAP.md)

## Waring 的同余纤维法

Chow 和 Dietmann 的预印本证明 $G(k)\asymp k$。论文声明由 GPT-6.2 Astra 完成研究，作者重写。第 3 至 5 节对映射 $\alpha\mapsto m^k\alpha$ 的每个纤维计算 Weyl 相位向量的 Gram 矩阵，限制同时取大值的分支数，再自适应剥去根变量的素因子，降低求和区间的长度。该框架有一部分能直接用于本题的真实外窗。[论文第 1、3 至 5 节](https://arxiv.org/html/2611.29821v1)

**平方根窗的有限估计。** 设 $I$ 是长 $R$ 的任意连续整数根窗，$M>1$ 为奇数，$\beta\in\mathbb R$。给定权重 $w:I\to\mathbb C$，记 $\|w\|_{2,I}^2=R^{-1}\sum_{r\in I}|w(r)|^2$ 及
\[
  S_a(w)=\frac1R\sum_{r\in I}w(r)e\bigl((\beta+a/M)r^2\bigr),
  \qquad a\bmod M.
\]
若所比较的相位两两相干度至多 $\delta\le 1/(2W^2)$，且 $w$ 不为零，则至多 $2W^2$ 个 $a$ 满足 $|S_a(w)|\ge\|w\|_{2,I}/W$。

设 $p_{\min}(M)$ 为 $M$ 的最小素因子。对全部相位可取
\[
   \delta=p_{\min}(M)^{-1/2}
              +O\bigl(\sqrt M\log(2M)/R\bigr).
\]
若 $M=p^2$，并在每个模 $p$ 的类最多选一个 $a$，可将第一项换成 $1/p$。证明如下。对 $a\ne b$，相位列的内积消去 $\beta$，并将模数约为 $m'=M/\gcd(M,a-b)$。模 $m'$ 的原始二次 Gauss 和即使带任一线性项，绝对值也为 $\sqrt{m'}$。求平方模可先按两变量的差求线性和，只留差为零的一项。把 $I$ 分成完整周期和一段余窗，余窗的区间指示 Fourier 系数绝对值之和为 $O(\log(2m'))$，用几何级数逐频求和即得。因此内积绝对值至多 $m'^{-1/2}+O(\sqrt{m'}\log(2m')/R)$。设有 $s$ 个大值，Gram 矩阵的最大行绝对值和至多 $1+(s-1)\delta$。对 $w$ 用算子范数，得到 $s/W^2\le 1+(s-1)\delta$。

对外点 $y$ 和真实旧集 $A$，可令 $w(r)=1_A(y-r^2)$，写 $\rho_y=R^{-1}\sum_{r\in I}w(r)>0$。要在自然尺度 $\rho_y/2$ 列出大相位，取 $W=2/\sqrt{\rho_y}$。在模 $p^2$ 的**全部**相位上，上述完成法要 $p\gg\rho_y^{-2}$ 且 $R\gg p\log(2p)/\rho_y$。取合适素数得到充足条件 $R\gg \rho_y^{-3}\log(2/\rho_y)$。若限制每个模 $p$ 类只取一个相位，则充足条件降为 $R\gg \rho_y^{-2}\log(2/\rho_y)$，因而可控制达到阈值的模 $p$ 类数。两者均只给出 $O(1/\rho_y)$ 的上界。在同一个模 $p$ 类内仍可能有多个一致的大值。例如取真平方差独立集 $A=\{y-p^2,y-4p^2\}$ 和包含 $p,2p$ 的根窗，$\beta=0$ 时每个模 $p^2$ 的相位值都为 $\rho_y$。

**应用于同一个实际中心集。** 在 $H=\lfloor L^{3/4}\rfloor$ 的宽窗中，[三进中心构造](ternary-centres-with-many-true-square-neighbours.md)给出一份共同合法中心集 $Y$。除例外集外，其根窗长 $R_y$ 介于 $c\sqrt H/\log L$ 和 $C\sqrt H$，每点至少有 $D(H)H^{-1/2}\exp(-O(d))$ 个邻点，其中 $d=o(\log H)$。因此 $\rho_y\ge H^{\gamma-1-o(1)}$，$\gamma=0.75807627$。固定一个 $p\asymp H^{1/4}$ 的奇素数，对每个 $y$，不同模 $p$ 类的代表相干度至多 $O(H^{-1/4}(\log L)^2)=o(\rho_y)$。故至多有 $8/\rho_y$ 个模 $p$ 类容许某个模 $p^2$ 提升达到 $\rho_y/2$。所占比例至多 $H^{3/4-\gamma+o(1)}$。这是同一个 $Y$ 和同一个 $p$ 对每个非例外外点的结论，且对基频 $\beta$ 一致。给定一份实际外集及每点基频后，还可平均选出一个共同的模 $p$ 类，使上述稀少比例之外的外点在该类的全部提升均低于阈值。原来的 $Y$ 和例外集无需随外集变化。

下一项解析检验是对属于同一个低分母的分支先合并，再在**精确极值**旧集与真外部极值集上控制总权重。当前估计针对构造的 $Y$，其本身容量至多 $D(V)=o(D(H))$。大相位数的下降还没有转化为删点的绝对节省。[原有局部主弧判据](local-residue-major-arc-dichotomy.md) · [宽窗精确阈值](wide-window-signed-exterior-exchanges.md)

## Thue 列表选择数和整数窗的状态数下界

Rosenfeld 的预印本证明每列三种选择时总可构造无重复块的无限字。作者公开记录 Claude 给出的状态合并和保守记忆方式，并说明自己简化了状态、改写了证明和计算代码。对应到本题，可以问能否将旧集归并成少数状态，同时保留所有合法的后续选择。[预印本及 AI 说明](https://arxiv.org/html/2611.26768v1)

**精确合并的限制。** 取 $H=\lfloor L^{3/4}\rfloor$、$q=\lfloor\sqrt{L/2}\rfloor$，令 $T\subset[0,q)$ 是一个大小为 $D(q)$ 的合法集。对 $t\in T$，置 $x_t=L+4-q^2+t$、$y_t=L+4+t$。充分大时全部 $x_t$ 在旧区间，全部 $y_t$ 在外窗，两组各自合法。跨组正差为 $q^2+t-s$，严格介于 $(q-1)^2$ 与 $(q+1)^2$，所以平方差边恰为每个 $t\in T$ 的 $x_t y_t$。旧组每个子集都具有不同的合法外续语言，因为查询单点 $y_t$ 就能读出是否保留了 $x_t$。即使限定所有旧选择点数都等于 $\lfloor D(q)/2\rfloor$，也至少需要 $\binom{D(q)}{\lfloor D(q)/2\rfloor}$ 个状态，状态信息至少 $\Omega(D(q))=\Omega(L^{0.379038135})$ 位。

这个下界适用于精确保存所有合法续接的状态。它给按短边界或少数同余统计合并状态的方案一个真整数检验。其旧集来自指定小窗，精确极值 $A\subset[0,L)$ 上允许近似、最优值或单侧误差的合并依然可以研究。[全尺度下界](nested-interval-amplification.md)

## 超图复制和固定花瓣向日葵

Mubayi 11 月 24 日提交的预印本通过逐类复制局部连接模式、Hölder 不等式和图案计数，证明固定正密度的 $k$ 图模式有各部分大小为 $\Omega((\log n)^{1/(k-1)})$ 的扩张。论文声明 GPT-6.2 Astra 给出主证明思路，作者独立校对。真平方边有一个额外的算术上界。两个不同的旧点 $x,x'$ 若共有外点 $y$，则两根满足 $(r-r')(r+r')=x'-x$。因此其共同外邻点至多 $\tau(|x-x'|)$ 个。任意两侧至少两点的完全二分平方边图，其外侧大小至多 $L^{o(1)}$。故稠密复制的输出不能原样充当幂次规模的外点分配，较可能的可移植部分是对**稀疏互异证书**计数和排除重合。[论文第 2、3 节和 AI 披露](https://arxiv.org/html/2611.33108v1)

OpenAI 11 月 24 日公开的向日葵定理，对固定花瓣数 $r$，给 $k$ 元集合族一个 $C_r^k$ 的阈值。Lean 证明了这条固定底数的等大小版本，纸面稿还给至多 $k$ 元集合族及更精细的底数。若可构造 $L^\eta$ 份支持互异的冲突证书，且每份支持不超过 $c\log L$，满足 $c\log C_r<\eta$ 后可补成等大小来应用定理，补位各证书私有。现有宽窗不交路径的大小上界为 $O(D(L)/|B|)$，在下穿参数中并未给出对数支持。先要找到短证书，还需说明共同核与不交花瓣怎样给出实际删点收益。[OpenAI 发布记录](https://github.com/openai/math/blob/main/history.md#november-24-2026) · [Lean 覆盖范围](https://github.com/openai/math/blob/main/lean/docs/379.md#sunflowers) · [已有宽窗路径](layout-independent-paths-in-the-wide-exterior-window.md)

同批发布的精确有限 Fourier 变换结果衡量电路运算量。进一步使用仍需要单独的二次指数和消去或带任意稀疏权重的主弧估计。[第 379 组的定理范围](https://github.com/openai/math/blob/main/lean/docs/379.md)

## Dirichlet GRH 和素数见证

Lean 社区的 11 月 21 日声明确认了 Alpöge–Claude 黎曼猜想证明的陈述和形式验证。Sutherland 的独立记录另外给出 Dirichlet $L$ 函数的 GRH 等五项陈述及核验结果。可以据此在相关辅助论证中使用以 Dirichlet GRH 为假设的经典小非剩余定理。对一个非平方高差 $h$，在 $(\mathbb Z/4|h|\mathbb Z)^\times$ 上取对应的二次特征，再对其核应用最小子群外素数的界，可在 $O((\log(2+|h|))^2)$ 内找到奇素数 $p\nmid h$，使 $h\bmod p$ 为非剩余。它缩小逐个高差找见证的搜索范围。现有构造的瓶颈是所有高差和所有低位共用同一倍率或同一删除预算，已知的共同倍率下界仍然生效。[Lean 社区声明](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Sutherland 的验证记录](https://math.mit.edu/~drew/grh/) · [Lamzouri–Li–Soundararajan 定理 1.1](https://www.math.ksu.edu/about/personal/xiannan/papers/QuaResL1ver2Sound.pdf) · [共同倍率下界](quantitative-norm-denominators.md)

## 本轮优先级

1. 继续研究真正的跨尺度量，把平方根窗的共振估计和精确旧集的绝对删点做在同一个模型中。和只记录高阶统计相比，先解决同一个低分母内的分支与重合标签。
2. 作为独立的反方测试，逐项尝试压缩整数边界状态。允许近似的压缩必须给出误差代价，并用同点数、不同续接语言的构造校验。
3. 当实际强制路径能压到对数支持时再引入向日葵。宽窗当前可以让同一个真正独立的中心集服务绝大部分外点，但这些外点可共用中心，因此还不能压低绝对换点成本。[单一合法中心集](one-independent-guard-set-for-a-wide-window.md)
