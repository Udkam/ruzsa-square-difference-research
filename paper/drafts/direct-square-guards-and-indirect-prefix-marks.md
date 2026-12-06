# 直接平方卫点的标记与间接旧点的信息

对有限整数宿主 \(V=\Lambda\sqcup T\) 的真实平方差图，旧样本服从 \(P=\mu_\Lambda\)，新样本旧部分的边际为 \(Q\)。除有限例子单列指定活度的情形，所有点使用同一固定活度 \(z>0\)。令 \(F(B)=\{y\in T:\Gamma(y)\cap B=\varnothing\}\)，\(M=\mathbb E_P|F|\)，\(H=|T|>0\)，\(\Delta=\log Z(V)-\log Z(\Lambda)\)。对 \(S\subseteq\Lambda\) 仅将已占据的 \(S\) 中位置以概率 \(p\) 独立作标记。写 \(D_S(p)\) 为这种标记在旧、新两种模型之间的相对熵，方向为旧对新。设 \(D_*=D_\Lambda(1)\)，\(G=\Lambda\cap\bigcup_{y\in T}\Gamma(y)\) 为直接平方卫点。[全前缀随机标记及局部熵导数](marked-prefix-tail-divergence.md)

## 知道直接标记后的剩余信息

由于 \(dQ/dP=e^{-\Delta}Z(F(B))\) 只依赖于 \(B\cap G\)，也只依赖于 \(F(B)\)，有精确相等
\[
 D_*=D_G(1)=\Delta-\mathbb E_P\log Z(F(B)).
\]
给定直接标记结果 \(C\subseteq G\)，记 \(T_C=T\setminus\Gamma(C)\)。其余旧点处的未标记活度在 \(G\) 上为 \(z(1-p)\)，在 \(\Lambda\setminus G\) 上为 \(z\)。由似然比的条件期望与相对熵链式法则，
\[
 0\le D_*-D_G(p)
 =\mathbb E_P\left[\log\mathbb E_P(Z(F)\mid C)-\log Z(F)\right]
 \le\log(1+z)\left(\mathbb E_P|T_C|-M\right).                 \tag{1}
\]
末步使用 \(F\subseteq T_C\) 和每删去一个尾点使对数配分函数最多减 \(\log(1+z)\)。若同一概率还给其他旧点作标记，增加的相对熵恰是条件于直接标记后的间接标记相对熵的旧域均值。它介于零与 (1) 的上界之间。

对 \(y\in T\) 记 \(n_y=|\Gamma(y)\cap B|\)、\(q_y=P(n_y=0)\)。每一个可能占据的实际邻点都在 \(G\)，故
\[
   M=\sum_{y\in T}q_y,qquad
   \mathbb E_P|T_C|=\sum_{y\in T}\mathbb E_P(1-p)^{n_y}.
\]
令 \(\chi\) 为至少一、且至少为各个单独图 \(\Lambda\cap\Gamma(y)\) 色数的整数。平方和表示数、平方差的因子分解给 \(\chi\le1+16\max_{m\le N}\tau(m)\)，其中 \(V\subseteq I_N\)。这个色数只涉及一个尾点的邻域，而整个旧图可以有很大的度数。[单个平方邻域的着色估计](occupation-and-available-square-sites.md)

令 \(\varepsilon=1-p\)，置
\[
 B_z=2\log\frac{e z\chi}{\log(1+z)},\qquad
 \theta=\min\left\{
 \frac{\chi\log(1+\varepsilon z)}{\log(1+z)},+ \varepsilon^{1/B_z}
 \right\}.
\]
对 \(0\le p\le1\)，有
\[
 \mathbb E_P|T_C|\le H(M/H)^{1-\theta},\qquad
 D_*-D_G(p)\le\log(1+z)\,M\big((H/M)^\theta-1\big).             \tag{2}
\]

固定一个 \(y\)，并在旧测度下条件于其旧邻域以外的配置。剩余允许的邻点诱导图记为 \(S\)，写 \(L(t)=\log Z_S(t)\)、\(v=|S|\)。条件空缺概率为 \(e^{-L(z)}\)，条件未见标记卫点的概率为 \(\exp(L(\varepsilon z)-L(z))\)。着色给 \(L(t)\ge(v/\chi)\log(1+t)\)，而总子集计数给 \(L(\varepsilon z)\le v\log(1+\varepsilon z)\)，获得 \(\theta\) 中第一项。

对第二项，设 \(v>0\)，\(m=tL'(t)\) 是平均占据数。占据指示的熵次可加以及二元熵上界给出 \(L(t)\le m\log(e t v/m)\)。结合着色下界，\(r=L(t)/m\) 满足
\[
 r\le\log\big(e t\chi/\log(1+t)\big)+\log r
 \le\log\big(e z\chi/\log(1+z)\big)+r/2
 \quad(0<t\le z).
\]
此处 \(t/\log(1+t)\) 递增。于是 \(tL'(t)/L(t)\ge1/B_z\)，积分给 \(L(\varepsilon z)\le\varepsilon^{1/B_z}L(z)\)。空图和端点取连续极限即可。合并两项，用 \(x^{1-\theta}\) 的凹性对各种外部条件、继而对 \(y\) 求平均，即得 (2)。

若 \(H\le N\)、\(M\ge N^{-A}\)（\(A\) 固定），取 \(\varepsilon=1/[\chi(\log(2N))^{1+\delta}]\)、任意固定 \(\delta>0\)。由第一项 \(\theta\log(H/M)=O_{A,z}((\log N)^{-\delta})\)，故 (2) 的信息余项为 \(O_{A,z}(M(\log N)^{-\delta})\)。平方图上这个可不标记的比例是 \(N^{-o(1)}\)。即使 \(M<N^{-A}\)，右端也可直接使用任意选定的幂次截断：当 \(M<N^{-A-2}\) 且 \(\theta=O((\log N)^{-1-\delta})\) 时，\(H^\theta M^{1-\theta}=O_A(N^{-A-2})\)。这些结论适用于普通和固定左端点后剩余的完整前缀。

反之，若 \(s_0=\log(H/M)\) 已经很大，第二项提供弱标记估计。因 \(B_z\ge1\)，有 \(1-(1-p)^{1/B_z}\ge p/B_z\)，故
\[
 \Delta-D_G(p) =\mathbb E_P\log\mathbb E_P(Z(F)\mid C)
 \le\log(1+z)\,H\exp(-p s_0/B_z).                               \tag{3}
\]
当 \(p s_0/B_z-\log H\to+\infty\)，仅标记直接卫点就已取得 \(\Delta-o(1)\) 的信息。此前的实际删点旧域构造有 \(s_0\gg_z H^\kappa\)，所以在 \(H\to\infty\) 时，只要 \(pH^\kappa\gg_z\log(2\chi)\log(2H)\) 就足够；在 \(H=N^\beta\) 时可取趋零的标记概率。对于真正的连续完整旧域，(3) 给出这种结论的条件，原问题中的 \(M\) 仍须控制。[连续尾窗上的稀有配置](rare-old-configurations-and-contiguous-square-tail-pressure.md)

## 完整前缀中不与尾部相邻的点也可识别全部领先信息

取 \(\Lambda=I_{92},V=I_{97},T=[92,97)\cap\mathbb Z\)。旧域有 4 个大小 23 的最大集；完整域有 13 个大小 24 的最大集，皆恰占两个尾点。此前已核验全部新旧极值对在尾点 94、96 之间的交替路。这里另逐点核验四个具体位置
\[
                  13,\quad78,\quad26,\quad65.
\]
四个点都在全部旧最大集内，且都不在任何新最大集内。13 与 94 相差 \(9^2\)，78 与 94 相差 \(4^2\)。26 到各尾点的差在 \([66,70]\)，65 到各尾点的差在 \([27,31]\)，这两段都无平方。因此前两点属于直接卫点，后两点与整个尾窗没有平方边。17 个极值集都含 0，此例亦适用于两边都固定 0 的模型。[完整极值与分量证书](rooted-updates-and-tail-component-variance.md)

**齐次活度。** 四点中任取 \(k\ge1\) 个组成 \(S\)。对每个固定 \(0<p\le1\)，当同一活度 \(z\to\infty\) 时，
\[
         \frac{D_S(p)}{D_*}\longrightarrow 1-(1-p)^k .             \tag{4}
\]
事实上 \(\Delta=\log z+O(1)\)，旧最大集没有可直接加入的尾点，旧样本偏离最大集的概率为 \(O(1/z)\)，故 \(D_*=\log z+O(1)\)。对 \(p<1\)，每个非空标记图样在完整模型的概率是 \(\Theta_p(1/z)\)：所有大小 24 配置都缺上述四点，而大小 23 的旧最大集在完整域中仍合法，且能以正概率给出每个图样。相应的旧标记非空总概率趋于 \(1-(1-p)^k\)，空图样的 KL 贡献有界。对 \(p=1\)，旧模型以 \(1-O(1/z)\) 给出全选，完整模型给全选的概率 \(\Theta(1/z)\)，再结合数据处理上界 \(D_S(1)\le D_*\) 得到 (4)。

因此单个间接点 26 的完全观察就携带 \(D_*\) 的 \(1-o(1)\) 比例。仅对两个间接点 26 与 65 作标记，其领先比例 \(2p-p^2\) 对全部 \(0<p<1\) 均超过 \(p\)。直接点 13、78 给出同一比例。四点一起观察的比例为 \(1-(1-p)^4\)，体现两组信息的重叠。

**有界压力的分区活度。** 旧活度取 \(t^2\)，尾活度取 \(at\)，\(a^2=60/13\)。当 \(t\to\infty\)，完整模型的领先项给旧最大集总质量 \(1/16\)、新最大集总质量 \(15/16\)，\(D_*,\Delta\to\log16\)。记纯间接两点 \(S=\{26,65\}\)，在 \(p=1/2\) 时，旧标记全空概率趋于 \(1/4\)，完整边际趋于 \(15/16+(1/16)(1/4)=61/64\)。每个非空图样的新旧概率比趋于 \(1/16\)。所以
\[
        D_S(1/2)\longrightarrow
        \tfrac34\log16+\tfrac14\log(16/61)
        =\tfrac12\log16+\tfrac14\log(256/61).
\]
这严格超过 \(pD_*\) 的极限。两个直接点给出相同结果。这个有界压力例在两个空间区域取不同活度；(4) 的齐次例在固定有限尺度检验高活度极限。它们都没有推出固定齐次活度下的无限尺度指数振荡。

有限核验命令为 `python -B work/check_direct_square_guard_marks.py`。[单点卫图、标记数和完整极值标签核验](../../work/check_direct_square_guard_marks.py)
