# 随机标记前缀后的尾窗连通性与信息分解

令 \(V=\Lambda\sqcup T\subseteq[0,N)\cap\mathbb Z\)，取实际平方差图。固定活度 \(z>0\)，以 \(\mu_\Lambda,\mu_V\) 表示旧域和完整域的硬核测度，以 \(\Delta=\log(Z_V/Z_\Lambda)\) 表示尾压。给定一份独立配置，在其中已占据的旧点上独立以概率 \(p\in[0,1]\) 作标记，尾点不标记。分别在两种宿主取样，所得标记集 \(C\subseteq\Lambda\) 的分布记为 \(\nu_\Lambda^p,\nu_V^p\)。

## 条件图中的真实平方路径

给定标记集 \(C\)，删除它及其闭邻域，即在余下 \(V_C\) 上取一个硬核样本。旧点活动度变为 \(s=z(1-p)\)，尾点活动度仍为 \(z\)。记保留下来的旧点、尾点为 \(\Lambda_C,T_C\)，相应儿图的尾压为 \(\Delta_C\)，令 \(Q_C=e^{\Delta_C}\)。这些陈述直接从单配置与标记的联合权重 \((zp)^{|C|}s^{|A\cap\Lambda\setminus C|}z^{|A\cap T|}\) 得到。给定同一 \(C\) 后，独立取一个剩余旧样本和一个剩余全样本，对它们的对称差取真实平方边的连通分量。

令 \(d=2\lfloor\sqrt N\rfloor\)、\(t_*=\max_{1\le m\le N}\tau(m)\)，令 \(D_T\) 是仅在 \(T\) 上的独立数。若 \(ds<1\)，则对每种可能的 \(C\)，
\[
 \Pr(\text{有分量含两个尾点}\mid C)
 \ \le\ \frac{16t_*s}{1-(ds)^2}\binom{D_T}{2}
                    (1-e^{-\Delta_C}).                                    \tag{1}
\]
此处概率来自两个独立的剩余样本，非空尾的概率是 \(1-e^{-\Delta_C}\)。证明只依赖几何和条件硬核占用界。若同一连通分量含至少两个尾点，则沿简单路径取两个连续触尾点，二者之间的内部顶点全在旧域。两个端点都属全样本颜色，所以路径长度是偶数。设长度为 \(\ell\ge2\)，对固定有序起终点，前 \(\ell-2\) 个旧位各至多有 \(d\) 个选择，最后一个旧位是两个不同整数的共同平方邻居。由平方差因子分解、两平方和表示数界及两种符号的并集，此处至多有 \(16t_*\) 个选择。对于一个预定路径，即使条件于全样本同时占据两个尾端，其余 \(\ell-1\) 个指定旧位的交替占据概率至多为 \(s^{\ell-1}\)。逐次固定已要求占据的点导致删去邻域，单点占据率始终不超过该点的活动度。对路径长度求和即得 \(\frac{16t_*s}{1-(ds)^2}\)。对无序尾点对相加，用 \(\binom{|A\cap T_C|}{2}\le\binom{D_T}{2}1_{\{|A\cap T_C|>0\}}\) 得 (1)。[共同平方邻居的物理计数](disagreement-components-in-tail-pressure.md#两个尾点没有共同旧邻居仍可相连)

例如取 \(s=1/(4d)\)，令 \(T\) 为长度 \(H\le N^{1/4-\epsilon}\) 的区间或任意大小不超过 \(H\) 的尾集，其中 \(\epsilon>0\) 固定。则 (1) 的乘子为 \(N^{-2\epsilon+o(1)}\)。如果利用真 \(D(H)\) 代替 \(H\)，允许更宽的连续尾窗。这个相对界对所有标记集同时成立，即使条件尾压极小也保留同一相对误差。先前的两样本换色保持每个位置的活动度权重，无需同一常数活动度。因此写 \(\varepsilon_s=\frac{16t_*s}{1-(ds)^2}\binom{D_T}{2}\)，有
\[
 z\,\mathbb E(F\mid C,\,\text{旧样本})
     \ge (1-\varepsilon_s)(1-e^{-\Delta_C}),                               \tag{2}
\]
其中 \(F\) 是原尾窗内可立即加入的点数。已被标记点阻挡的尾点同时从两个剩余模型剔去。[双样本换色恒等式](disagreement-components-in-tail-pressure.md)

## 标记吸收了多少尾压

对每份允许的 \(C\)，精确似然比为
\[
 \frac{d\nu_V^p}{d\nu_\Lambda^p}(C)=e^{\Delta_C-\Delta}.
\]
因而若记 \(\mathcal D(p)=D_{\rm KL}(\nu_\Lambda^p\Vert\nu_V^p)\)，有
\[
 \Delta=\mathcal D(p)+\mathbb E_{\nu_\Lambda^p}\Delta_C,\qquad
 \mathbb E_{\nu_\Lambda^p}e^{\Delta_C}=e^\Delta .                            \tag{3}
\]
\(\mathcal D(0)=0\)，\(\mathcal D(p)\) 单调，因较少的标记可由较多的标记再独立删薄而得。即使剩余两份样本几乎没有两个尾点合并，(3) 仍允许尾压已被标记分布携带。这是直接平均 (2) 时所需控制的量。

具体有不依赖尾宽的估计
\[
 z\,\mathbb E_{\mu_\Lambda}F
 \ \ge\ (1-\varepsilon_s)
           \frac{\bigl(\Delta-\mathcal D(p)\bigr)^2}{e^\Delta-1}
 \quad(\Delta>0,\ \varepsilon_s\le1).                                     \tag{4}
\]
对 \(q\ge1\)，\(\log q\le \sqrt q-1/\sqrt q=\sqrt{(q-1)(1-1/q)}\)。以 \(q=Q_C\) 代入并用 Cauchy–Schwarz，再由 (3) 即得
\(\mathbb E(1-Q_C^{-1})\ge(\Delta-\mathcal D(p))^2/(e^\Delta-1)\)。将 (2) 对 \(\nu_\Lambda^p\) 平均得 (4)。当 \(\Delta\) 为常数量级时，只要 \(\mathcal D(p)\) 没有吸收几乎全部压力，便能从 (4) 得到普通旧样本的非退化下界。

另在 \(ds<1\) 时有一个直接的一阶版本。每个 \(T_C\) 中的点，在剩余旧样本下以至多 \(ds\) 的概率受阻，故 \(\mathbb E(F\mid C,\text{旧样本})\ge(1-ds)|T_C|\)。而 \(0\le\Delta_C\le |T_C|\log(1+z)\)。因此
\[
 \mathbb E_{\mu_\Lambda}F\ge
        \frac{1-ds}{\log(1+z)}\,\bigl(\Delta-\mathcal D(p)\bigr).
 \tag{5}
\]
对于同一标记集分布，完整样本旧部分的剩余边际，以 \(\varphi(R)=Z_{T_C\setminus\Gamma(R)}(z)\) 倾斜剩余旧域测度。相对熵的链式法则给出
\[
 0\le\mathcal D(1)-\mathcal D(p)
   =\mathbb E_{\nu_\Lambda^p}\!\left[
         \Delta_C-\mathbb E_{\Lambda_C,s}\log\varphi(R)\right]
   \le \frac{ds}{1-ds}\log(1+z)\,\mathbb E_{\mu_\Lambda}F .                \tag{6}
\]
最后一步用 \(\Delta_C\le\log Z_{T_C}(z)\)，删除每个受阻尾点至多损失 \(\log(1+z)\)，并用受阻点期望数至多 \(ds\,|T_C|\)。式 (6) 给出了进入低剩余活度后最多还能获得多少旧部分的区分信息。对 (5) 所需的反向下界，主要待控制的是进入该范围之前的标记信息。

## 局部占据率给出精确导数

对 \(0<p<1\)，给定某个合法 \(C\) 和仍可用的旧点 \(x\in\Lambda_C\)，记
\(a_{C,x}(p)=\Pr_{\Lambda_C,s}(x\in R)\)、
\(b_{C,x}(p)=\Pr_{V_C,s,z}(x\in R)\)。则
\[
 \frac{d}{dp}\mathcal D(p)=
  \frac{1}{1-p}\,
   \mathbb E_{\nu_\Lambda^p}\sum_{x\in\Lambda_C}
   \left[a_{C,x}\log\frac{a_{C,x}}{b_{C,x}}+b_{C,x}-a_{C,x}\right].
 \tag{7}
\]
两种概率在被求和的点上均为正。每个括号非负。

证明用每个旧占据点的一只独立均匀时钟，时钟至 \(p\) 前响过即标记。给定当前 \(C\)，在瞬时 \(dp\) 内只增加 \(x\) 的概率在两种测度下分别是 \(a_{C,x}dp/(1-p)\)、\(b_{C,x}dp/(1-p)\)，两点以上为 \(O(dp^2)\)。此外在固定 \(p\) 时，将已占的 \(x\) 从无标记改成有标记给出精确比
\[
 \frac{\nu_\Lambda^p(C\cup\{x\})}{\nu_\Lambda^p(C)}
        =\frac{p}{1-p}a_{C,x},\qquad
 \frac{\nu_V^p(C\cup\{x\})}{\nu_V^p(C)}
        =\frac{p}{1-p}b_{C,x}.
\]
写 \(r_C=\nu_\Lambda^p(C)/\nu_V^p(C)\)，边 \(C\to C\cup\{x\}\) 上的 \(r\) 比恰为 \(a_{C,x}/b_{C,x}\)。对 \(\sum_C\nu_\Lambda^p(C)\log r_C\) 微分，旧测度的流产生 \(a_{C,x}\log(r_{C+x}/r_C)\)，完整测度的流产生 \(b_{C,x}(1-r_{C+x}/r_C)\)，共同权重为 \(\nu_\Lambda^p(C)/(1-p)\)。相加即得 (7)。这里是有限一次标记通道的核算，与连续记数通道把相对熵写成局部占据估计差的结构相似。 [相关连续通道原论文](https://arxiv.org/abs/1101.0302)

由似然比换元，(7) 的括号也恰等于
\(a_{C,x}(\exp(\Delta_{C+x}-\Delta_C)-1-(\Delta_{C+x}-\Delta_C))\)。因此它只计算真实加钉 \(x\) 对条件尾压造成的变化。

## 只让任意小的固定幂比例不受标记

**少卫点诱导图。** 固定整数 \(k\ge0\) 和常数 \(\eta,P>0\)，从任意实际诱导宿主 \(V\subset I_N\) 在固定活动度 \(z>0\) 取样 \(A\)。令
\[
 U_k(A)=\{y\in V:|\Gamma(y)\cap A|\le k\}.
\]
则以至少 \(1-O_{k,z,\eta,P}(N^{-P})\) 的概率，整个 \(U_k(A)\) 的诱导平方图最大度至多 \(N^\eta\)。结论包括同一份样本的所有顶点，包括样本本来没有占据的点。

先固定 \(x\in A\)，条件占据概率记 \(q_x=\Pr(x\in A)\)，令 \(J_{x,k}\) 为 \(x\) 的邻域中至多还有 \(k\) 个额外被占邻点的那些位置。对 \(J_{x,0}\)，给平方星的实际邻域用 \(O(t_*)\) 色着色。每个颜色类内，删去 \(x\) 后可自由加入 \(J_{x,0}\) 中任意子集，从输出删去该类的全部点再加回 \(x\) 可唯一还原。带权求和及对各颜色 Hölder，给出每个固定整数 \(r\ge1\)
\[
 \bigl(\mathbb E[|J_{x,0}|^r\mid x\in A]\bigr)^{1/r}
              \ll_{z,r}t_*\bigl(1+\log(z/q_x)\bigr).
\]
这个开关也用于此前的可加入点最大度。 [单占据点的换取界](occupation-and-available-square-sites.md#唯一旧卫点的算术界)

对固定的 \(r\) 个邻点（允许有重复） \(y_1,\ldots,y_r\in\Gamma(x)\)，将 \(r\) 个额外旧卫点的候选邻域取并，记为 \(S\)。条件于占据 \(x\) 后，每个 \(y_i\) 都不在剩余宿主。故 \(S\) 中任一点与这些 \(y_i\) 均不同。逐个用共同平方邻居计数，\(S\) 的诱导图最大度至多 \(16r t_*\)。若各 \(y_i\in J_{x,k}\)，则 \(S\) 中占据点至多 \(rk\) 个。

对任意 \(0<\xi<1\)，在有 \(v\) 个点且最大度小于 \(D\) 的诱导宿主中，\(\log Z(z)\ge v\log(1+z)/D\)。取 \(u=\xi\log(1+z)/(zD)<1\)，有 \(Z(uz)\le Z(z)^\xi\)。若 \(X\) 为该宿主中占据点数，则
\[
 \Pr(X\le m)\le u^{-m}\Pr(X=0)^{1-\xi}.
\]
先条件于 \(S\) 外部占据后对剩余诱导图应用，再用凹性取平均，给出同一形式的 \(S\) 内计数界，取 \(D=1+16r t_*,\,m=rk\)。对至多 \(N^r\) 个邻接元组求和，用 Hölder 将 \(1-\xi\) 次幂移出求和。各元组的空缺概率之和恰为 \(\mathbb E(|J_{x,0}|^r\mid x\in A)\)。取 \(\xi=1/(2+\log N)\)，得到
\[
 \bigl(\mathbb E[|J_{x,k}|^r\mid x\in A]\bigr)^{1/r}
  \ll_{z,r} (C_z(1+16r t_*)(2+\log N))^k\,
       \max\{1,t_*(1+\log(z/q_x))\}.
\]
对 \(q_x\ge N^{-B}\) 的顶点，右侧为 \(N^{o(1)}\)，固定 \(k,r,B\) 后一致成立。对 \(q_x<N^{-B}\) 则直接用 \(q_x\) 界定占据 \(x\) 且坏的概率。取足够大的常数 \(r,B\)，可得 \(x\in A\) 且 \(|J_{x,k}|>N^\eta\) 的概率对每个 \(x\) 至多 \(O(N^{-P-k-3})\)。

若 \(x\notin A\) 而 \(x\in U_k(A)\)，移除 \(\Gamma(x)\cap A\) 的至多 \(k\) 个点，再加入 \(x\)，得到合法 \(A'\)。每个 \(U_k(A)\) 中与 \(x\) 相邻的 \(y\) 都在 \(J_{x,k}(A')\)。对给定输出 \(A'\) 至多有 \(1+\sum_{j\le k}\binom Nj=O_k(N^k)\) 个输入（含未变的 \(x\in A\) 情形）。输入和输出的硬核权重之比由 \(z,k\) 的固定常数界定。求和并对 \(N\) 个 \(x\) 取并集，即得最大度结论。

**推论。** 对固定 \(\delta>0\)、\(0<\eta<\delta\)，取 \(p=1-N^{-\delta}\)，于是剩余活动度 \(s=zN^{-\delta}\)。设 \(\Delta\le C_0\log(2N)\)。对任何固定 \(P>0\)，在标记集的旧域分布 \(\nu_\Lambda^p\) 下，除概率 \(O_{z,C_0,\delta,\eta,P}(N^{-P})\) 外，整个剩余宿主 \(V_C\) 的最大平方度至多 \(N^\eta\)。

理由是旧样本 \(B\) 恰可视作全样本条件于尾部全空，后者概率 \(e^{-\Delta}\ge(2N)^{-C_0}\)。在少卫点定理中预留这一多项式因子。再选一个固定且足够大的 \(k\)。对每个本来有超过 \(k\) 个已占邻点的位置，所有这些邻点均未作标记的概率至多 \(N^{-\delta(k+1)}\)。因为旧样本尾部为空，所有这些邻点都参加标记。对 \(N\) 个位置求并集便有 \(V_C\subseteq U_k(B)\)，从而余图最大度至多 \(N^\eta\)。

在这些通常的标记集上，条件双样本中每个已占据尾点以至少 \(1-zN^{\eta-\delta}\) 的概率为孤立分量。理由是独立的旧方剩余样本在其每个邻点的占据率至多 \(s\)。因此无需要求全部尾点同时孤立，也有
\[
 \mathbb E_{\Lambda_C,V_C} M_1
     \ge (1-zN^{\eta-\delta})\,\mathbb E_{V_C}|A\cap T_C|.
\]
用新的最大度代替 (5)、(6) 中的 \(d\)，再用 \(\Delta_C\le N\log(1+z)\) 控制少数坏标记集，可得
\[
\begin{split}
 \mathbb E_{\mu_\Lambda}F
  &\ge \frac{1-O_z(N^{\eta-\delta})}{\log(1+z)}
           (\Delta-\mathcal D(1-N^{-\delta}))-O(N^{-P}),\\
 0\le\mathcal D(1)-\mathcal D(1-N^{-\delta})
  &\ll_z N^{\eta-\delta}\,\mathbb E_{\mu_\Lambda}F+O(N^{-P}).
\end{split}                                                            \tag{8}
\]
其中失败概率可在上一步预先缩小一个 \(N\) 因子，所以余项保留任意固定 \(P\)。这样只需让任意小的固定幂比例仍未标记，余图就已稀疏。式 (8) 同时说明，在普通旧样本几乎不能加入尾点的情形，标记分布到这个时间前已经累积了几乎全部旧边际的区分信息。

以上对任意真实平方差诱导宿主成立，包括完整前缀和只删去左端平方邻域的前缀。原问题仍要求在足够多的真实短窗上估计 (7) 的积分，或比较 \(\mathcal D(p)\) 与实际 \(\Delta\)。旧域经过少量删点的稀有分支反例说明这一比较不能仅由 \(\Delta=O(1)\) 及短窗长度推出。 [连续尾窗的稀有分支](rare-old-configurations-and-contiguous-square-tail-pressure.md)

有限核验用精确有理数独立枚举原 Gibbs 样本和标记子集，验证了 2,889 个标记条件似然、10,080 个单点转移权重、32 个非空的两尾点路径比较，以及 7,164 项少卫点交换。Lean 核验了 (7) 的局部非负性及 (4) 所用对数平方不等式。 [计算复核](../../work/check_marked_prefix_information.py) · [Lean 引理](../../MathlibResearch/MarkedPrefixInformation.lean)
