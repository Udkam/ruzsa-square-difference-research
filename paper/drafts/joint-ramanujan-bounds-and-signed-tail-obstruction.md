# 负主弧的联合 Ramanujan 界与全素数截断障碍

记 \([N]=\{0,\ldots,N-1\}\)，令 \(A\subset[N]\) 为无正平方差集，
\(M=|A|>0\)，\(\mu\) 为 \(A\) 上均匀概率。记 \(D(L)\) 为长度
\(L\) 的整数区间内无平方差集的最大大小，\(\operatorname{sf}(t)\)
为正整数 \(t\) 的平方自由部分。不必假设 \(A\) 是极值集，只有
将结果用到纪录指数时才需要纪录条件。

## 一整个分母段的谱上界

令 \(e(t)=\exp(2\pi i t)\) 及
\(\widehat\mu(\theta)=\sum_x\mu(x)e(x\theta)\)。取
\(\mathcal D\subset[Q,2Q)\cap\mathbb Z\)、\(1\le K\le N\) 和
\(X=N/K\)。对 \(|u|\le1\) 或 \(K/2<|u|\le K\) 中落入原
主弧的频率部分，按 \(N\int_{\mathbb R/\mathbb Z}\) 归一化。二次
Gauss 主项的加权绝对能量有联合上界
\[
 \ll_\varepsilon
 \frac{\sqrt{QK}}{M}\left(|\mathcal D|+
                      N^\varepsilon D(\lceil X\rceil)\right).       \tag{1}
\]
第一种频率区域在此取 \(K=1\)。该界也控制负主项，只需把
负部放大到绝对值。它与使用 \(d\operatorname{sf}(d)\) 的
单分母上界使用不同的小尺度。两式均对真实 \(D\) 有效。
[原单分母估计](rough-squareclasses-and-signed-square-arcs.md#真平方核的分母切除)

事实上，所在频率层的 Gauss 乘子绝对值为
\(O((QK)^{-1/2})\)。将 \([-K,K]\) 的示性函数放大到
\(e^\pi e^{-\pi(u/K)^2}\)，再做高斯 Fourier 变换，给出
\[
 \sum_{d\in\mathcal D}\sum_{(a,d)=1}
    \int_{|u|\le K}|\widehat\mu(a/d+u/N)|^2\,du
 \le e^\pi K\,\mathbb E_{x,y\sim\mu}
       \left[e^{-\pi((y-x)/X)^2}\sum_{d\in\mathcal D}c_d(y-x)\right].
\]
这里 \(c_d(t)=\sum_{(a,d)=1}e(at/d)\) 为 Ramanujan 和。
对角量由 \(\sum_{d\in\mathcal D}\varphi(d)\le 2Q|\mathcal D|\)
控制。对 \(t\ne0\)，Möbius 除数公式给
\[
 \sum_{d\in\mathcal D}|c_d(t)|
 \le \sum_{\substack{b\le 2Q\\b\mid t}}
      b\,\#\{d\in\mathcal D:b\mid d\}
 \le 2Q\,\tau(|t|).
\]
固定 \(x\) 后，在高斯距离层中按长度 \(\lceil X\rceil\) 的
整数区间切分，\(\sum_{y\in A}e^{-\pi((y-x)/X)^2}\ll
D(\lceil X\rceil)\)。结合 \(\tau(|t|)\ll_\varepsilon N^\varepsilon\)
即得 (1)。对 \(\mathcal D\) 不需要连续性、素性或事先固定。

亦可先对整个 \(\mathcal D\) 保留符号。令
\(W_{\mathcal D}(b)=\sum_{m:bm\in\mathcal D}\mu_{\mathrm{Mob}}(m)\)，
其中 \(\mu_{\mathrm{Mob}}\) 为 Möbius 函数。则
\(\sum_{d\in\mathcal D}c_d(t)=\sum_{b\mid t}bW_{\mathcal D}(b)\)。
对 \(b\mid(y-x)\) 使用 \(b\operatorname{sf}(b)\) 的平方步长
切片后，(1) 的括号可以由相应的绝对估计替代为
\[
 |\mathcal D|+\frac1Q\sum_{b\le2Q} b\,|W_{\mathcal D}(b)|
 \min\!\left\{
  \operatorname{sf}(b)D\!\left(\left\lceil
              \frac{X}{b\operatorname{sf}(b)}\right\rceil\right),
  \frac{X}{b},D(\lceil X\rceil)\right\}.                             \tag{2}
\]
第一个上界来自模 \(b\) 的一类拆为 \(\operatorname{sf}(b)\)
条平方步长数列，再按长度 \(X\) 的高斯距离层计数。第二个上界
对非零 \(b\) 的倍数直接求高斯和。第三个上界忽略整除条件。

若 \(N\) 是 \(\beta>3/4\) 的左纪录且 \(M=D(N)\)，(1) 的
非对角项至多 \(O_\varepsilon(N^\varepsilon\sqrt Q\,K^{1/2-\beta})\)。
对主弧截断 \(QK\le N^h\)、\(h<1/2\)，对角项至多
\(O(N^{3h/2-\beta})\)。因此可丢弃
\(K\ge Q^{1/(2\beta-1)}N^\eta\) 的全部二进层，\(\eta>0\)
固定并取足够小的 \(\varepsilon\)。在 \(K\) 有界时，(1)
的联合界仍给出约 \(\sqrt Q\) 的代价，而且涉及
\(D(\lceil N/K\rceil)\)。式 (2) 要在小 \(K\) 时继续改进，
需控制接近 \(Q\) 的约数项的总贡献或证明这些项的符号抵消。

## 全素数的 Ramanujan 尾项必须保留有符号质量

令 \(T_L(t)=\sum_{1\le q\le L}c_{q^2}(t)/q\)，对整数 \(L\ge1\)。
每项都是正半定的平移核，因为它在圆周上的成分是非负的点质量。
\(T_L-1\) 仍然正半定。对 \(t\ne0\)，全素数的有限乘积展开给
\[
 T_\infty(t):=\sum_{q\ge1}\frac{c_{q^2}(t)}q
    =\sqrt{|t|}\,\mathbf1_{|t|\text{ 是完全平方}}.                    \tag{3}
\]
事实上，\(c_{p^{2j}}(t)/p^j =
p^j\mathbf1_{p^{2j}\mid t}-p^{j-1}\mathbf1_{p^{2j-1}\mid t}\)。
从 \(j=0\) 开始求和，偶赋值 \(v_p(t)\) 给出
\(p^{v_p(t)/2}\)，奇赋值给出零。各 \(p\) 相乘即得 (3)。
每个非零项都满足 \(q^2/\operatorname{rad}(q)\mid t\)，
故 \(q\le |t|\)，展开在所有 \(A\) 的非对角差上一致有限。
等价的有限式为
\[
 T_L(t)=\sum_{\substack{a\le L\\a^2\mid t}}
            a\!\!\sum_{\substack{b\le L/a\\b\mid t/a^2}}\!
                \mu_{\mathrm{Mob}}(b).
\]
[有限素数幂恒等式的 Lean 核验](../../MathlibResearch/RamanujanParity.lean)

在真无平方差集上，(3) 的非对角值全为零。由
\(\mathbb E_{\mu\times\mu} T_L(y-x)\ge1\)，得
\[
 -\sum_{q>L}\mathbb E_{\mu\times\mu}
     \left[\mathbf1_{x\ne y}\frac{c_{q^2}(y-x)}q\right]
 \ge 1-\frac{T_L(0)}M
 \ge 1-\frac{L(L+1)}{2M}.                                         \tag{4}
\]
最后用了 \(T_L(0)=\sum_{q\le L}\varphi(q^2)/q\le
\sum_{q\le L}q\)。因此若 \(L=o(\sqrt M)\)，全素数展开的绝对
尾项有正的常数下界，且有符号尾项必须为负。这对任何真实
无平方差集成立，包括每一份精确纪录极值集。它排除了在此范围内
直接把原光滑素数截断的绝对尾界推广到全素数的办法。
[光滑截断所用的绝对尾界](rough-squareclasses-and-signed-square-arcs.md)

此结论也可用于任意整数 \(1\le U\le N\)。写
\(g_U(t)=e^{-\pi(t/U)^2}\)，将 \([N]\) 分成连续的长度 \(U\)
的块，末块可更短。\(g_U\) 及其与 \(T_L-1\) 的逐点乘积
均为正半定。故
\[
 -\sum_{q>L}\mathbb E_{\mu\times\mu}
    \left[\mathbf1_{x\ne y}g_U(y-x)\frac{c_{q^2}(y-x)}q\right]
 \ge e^{-\pi}\sum_I \mu(I)^2-\frac{L(L+1)}{2M}.                   \tag{5}
\]
同一块内 \(g_U\ge e^{-\pi}\)，且 Cauchy–Schwarz 给
\(\sum_I\mu(I)^2\ge 1/\lceil N/U\rceil\ge U/(2N)\)。
因此当 \(L=o(\sqrt{MU/N})\) 时，尾质量的尺度仍至少是 \(U/N\)。
式 (4)–(5) 指的是实际整数点对的 Ramanujan 截断。
较大 \(q\) 的尾项不都属于真平方核原来的主弧分母范围。

## 平方类二阶矩与端点互异匹配

对整数 \(1\le X\le N\) 及平方自由的 \(s\ge1\)，令
\[
 R_s(X)=\#\{(x,y)\in A^2:0<y-x\le X,\ \operatorname{sf}(y-x)=s\}.
\]
则对每个 \(\varepsilon>0\) 有
\[
             \sum_s R_s(X)^2\ll_\varepsilon
                    N^\varepsilon M^2D(X+1).                     \tag{6}
\]
证明时令 \(g_s(y)\) 为满足条件的前端点 \(x\) 数。对角部分
\(\sum_{s,y}g_s(y)\) 至多 \(M(D(X+1)-1)\)。对固定的不同前端点
\(x<x'\)，若同属某个 \(g_s(y)\) 的计数，则
\[
 y-x=s j^2,\quad y-x'=s(j')^2,\quad
 x'-x=s(j-j')(j+j'),\qquad j>j'>0.
\]
每个可能的 \(s\) 是 \(x'-x\) 的约数。固定 \(s\) 后，每种
因式分解至多确定一个 \(j,j'\)，继而至多确定一个 \(y\)。
因此这个前端点对跨全部 \(s,y\) 的共同后端点总数至多
\(\tau(x'-x)^2\)。这来自两个根的直接因式分解，公差中没有
引入需要另行平均的平方自由系数。可有共同后端点的两个前端点
相距至多 \(X\)。这样的前端点对至多 \(M(D(X+1)-1)\)。
把顺序的两种选择都计入后，
\(\sum_{s,y}g_s(y)^2\ll_\varepsilon N^\varepsilon M D(X+1)\)。
最后逐平方类用
\((\sum_y g_s(y))^2\le M\sum_y g_s(y)^2\)，再对全部平方类求和，
即得 (6)。

设 \(M=D(N)=N^{\beta+o(1)}\)。在 \(X=N\) 时，
\(D(N+1)\le M+1\)，所以 \(\sum_s R_s(N)^2\le M^3N^{o(1)}\)。
任取一个大小为 \(M^2N^{-o(1)}\) 的正差点对族。Cauchy–Schwarz
表明该族包含至少 \(MN^{-o(1)}\) 个不同平方自由核。
对每个固定 \(\eta>0\)，还可以丢弃全部
\(s\le M N^{-\eta}\) 的点对，损失至多 \(M^2 N^{-\eta/2+o(1)}\)。
这可用于之前同时经过多对数范围内赋值检验的点对族。
[共同赋值点对定理](rough-squareclasses-and-signed-square-arcs.md)

取一个在原点对族中按包含极大的匹配，要求端点与平方自由核
均互不重复。若取到了 \(J\) 条边，则每条原始点对要么碰到
这 \(2J\) 个已用端点，要么它的平方自由核已被使用。前一部分
至多 \(2JM\)，后一部分由 (6) 和 Cauchy–Schwarz 至多
\(\sqrt J\,M^{3/2}N^{o(1)}\)。原始点对族有 \(M^2N^{-o(1)}\)
条边，故 \(J\ge MN^{-o(1)}\)。这一匹配可在丢弃上述小平方自由核
之后取得，不需要选择固定的空间布局。

同一推导保留短距容量。若点对族的距离至多 \(X\)，且点对数
至少 \(\eta M D(X+1)\)，则任一端点至多碰到 \(2D(X+1)\)
条边。由 (6)，极大匹配的大小 \(J\) 满足
\[
 \eta M D(X+1)
   \ll_\varepsilon J D(X+1)
              +N^\varepsilon M\sqrt{J D(X+1)}.
\]
由点对族至多有 \(M^2/2\) 条边，得 \(\eta D(X+1)\le M/2\)。
因此无论上式右边哪一项较大，均有
\(J\gg_\varepsilon \eta^2N^{-2\varepsilon}D(X+1)\)。

有限整数复算枚举了 \(1\le N\le16\) 的 2,237 个非空
无平方差集。逐项核验 28,727 个窗口的二阶矩及对角展开、
85,015 个不同前端点的共同后端点计数和 30,964 个分数
运算下的截断尾项，全部通过。渐近结论由以上证明给出。

## 全素数负尾的维数

对真实无平方差集合 \(A\)，定义 \(M\) 阶实对称矩阵 \(B_L\)。
它的对角为零，在 \(x\ne y\) 时取
\(\sum_{q>L}c_{q^2}(y-x)/q\)。逐差计算的全素数展开为零，
故若 \(\mathcal T_L\) 是矩阵 \((T_{\le L}(y-x))_{x,y\in A}\)，有
\[
                 B_L=T_{\le L}(0)I-\mathcal T_L,\qquad
                 T_{\le L}(0)\ll L^2 .                         \tag{8}
\]
有限核的各项非负半定。式 (8) 也说明，即使只研究负尾的低秩
近似，代价也不能由一个标量的负贡献估计完全描述。

**一条素数轴与短区间的容量。** 若 \(A\) 位于长 \(U\) 的整数
区间、\(p\le L\) 是素数，设
\(m_0=D(\lceil U/p^2\rceil)\)。称至少含 \(M/(2p^2)\) 个点的模
\(p^2\) 类为重类。它们合计含至少 \(M/2\) 个点，因每类均为一条
真实平方纤维，重类数至少 \(M/(2m_0)\)。令
\(\mathcal K_p=(c_{p^2}(y-x)/p)_{x,y\in A}\)。
对于在各重类内常值、在其余类取零且在每个模 \(p\) 类内总和为零
的向量 \(v\)，有
\[
 v^*\mathcal K_p v
 =p\sum_{r\bmod p^2}\left|\sum_{x\equiv r\ (p^2)}v_x\right|^2
 \ \ge\ \frac{M}{2p}\|v\|_2^2.
\]
等式由 \(c_{p^2}(d)/p=p\mathbf1_{p^2\mid d}-\mathbf1_{p\mid d}\)。
这些向量的维数至少为 \(\lceil M/(2m_0)\rceil-p\)。由
\(\mathcal T_L\succeq\mathcal K_p\) 和 (8)，若 \(L^2\) 小于
\(M/p\) 的足够小的常数倍，\(B_L\) 至少在这个维数上具有
小于 \(-M/(4p)\) 的特征值。当短尺度 \(m_0\) 较小时，要求
同时抵消的方向相应增加。

**同时使用一批素数。** 固定 \(\beta>3/4\) 且 \(M\ge N^\beta\)。
取 \(P=\lfloor(M/\log(2N))^{1/3}\rfloor\)、\(L=2P\)，并令
\(\mathcal P\) 是 \([P,2P]\) 中的素数，\(k=|\mathcal P|\asymp
P/\log P\)。构造 \(\mathcal K=\sum_{p\in\mathcal P}\mathcal K_p\)。
这是 \(\mathcal T_L\) 的正半定下界，且
\(\operatorname{tr}\mathcal K=M\sum_p(p-1)\asymp MPk\)，
\(\operatorname{rank}\mathcal K\le4P^2 k\)。

对 \(x\ne y\)，\(|y-x|<N\) 至多同时被 \(O_\beta(1)\) 个
\(\mathcal P\) 中的素数整除。故 Cauchy–Schwarz 给出
\[
 |\mathcal K(x,y)|^2\ll_\beta
     \sum_{p\in\mathcal P}(p^2\mathbf1_{p^2\mid y-x}
                                    +\mathbf1_{p\mid y-x}).
\]
全体 \(p^2\) 项由模 \(p^2\) 正交性控制。用 \(\mu\) 为 \(A\)
上的均匀概率，所有非零 \(a/p^2\) 在化成最简分数后互不相同，
间隔至少 \(1/(16P^4)\)。大筛给
\[
 \sum_{p\in\mathcal P}p^2\mathbb P(p^2\mid y-x)
 = k+\sum_{p\in\mathcal P}\sum_{a=1}^{p^2-1}|\widehat\mu(a/p^2)|^2
 \ll k+(N+P^4)/M\ll_\beta k.
\]
也可将这些频率放入长度 \(\asymp P^{-4}\) 的不交弧，以弧平均加
\(\int|(|\widehat\mu|^2)'|\) 控制取值。二者给出的平方和界相同。
最后一步用了 \(P^3\log N\le M\) 及
\(N/M=o(P/\log P)\)，后者来自 \(\beta>3/4\)。
加上对角的 \(O(MP^2k^2)\)，即
\(\operatorname{tr}(\mathcal K^2)\ll_\beta M^2 k\)。
[同类平方模大筛与归一化](square-radix-equidistribution.md)

低于 \(cM/P\) 的特征值合计至多 \(4cMPk\)。取 \(c>0\) 足够小，
其余特征值承担至少固定比例的迹。由平方和上界和 Cauchy–Schwarz，
至少有 \(\gg_\beta P^2 k\) 个特征值不小于 \(cM/P\)。而
\(T_{\le L}(0)\ll P^2=o(M/P)\)，所以 (8) 给出
\[
 \#\{\lambda(B_L)\le-c_\beta M/P\}
       \ \gg_\beta\ P^2 k
       \ \gg_\beta\ M/(\log N)^2 .                             \tag{9}
\]
任何秩小于此下界的矩阵都无法以 \(o(M/P)\) 的算子误差近似负尾。
这是因为其核与上述负特征空间必有非零交。此处的截止 \(q>L\)
是 Ramanujan 展开的平方分母索引。结论约束真实整数差矩阵，
没有将它等同于高斯真平方核的某一片有理主弧。

平方类二阶矩的整数共同端点计数已在 Lean 核对。每个固定正间距
的 \((s,j,j')\) 由 \(s,j-j'\) 两个约数唯一确定。
[共同端点的约数界](../../MathlibResearch/SquareclassCodegrees.lean)

在宽度 \(32,64,96,160,256\) 的四十个真实整数例上，用分数运算
核对了 (8) 的 14,064 项非对角尾、1,196 个在模 \(p\) 类内
总和为零的向量，并验证其中 156 个向量给严格负值。
渐近的联合维数下界由 (9) 的迹和平方迹论证给出。
