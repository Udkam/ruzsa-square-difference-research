# 容量跳点的两尺度检验与平方平移的 Hall 亏损

令 \(D(N)\) 为长度 \(N\) 的完整整数区间的无平方差容量。两条推导分别来自 Alpöge–Claude 短版 RH／GRH 的“平滑估计再回到原计数”，以及 OpenAI 向日葵论文的“共同核只付一次，不交花瓣可相加”。以下结论可直接检验原 \(D\) 或其真实极值集。第一条需要新的解析输入，第二条无条件成立。[RH／GRH 短版证明指南](https://raw.githubusercontent.com/lsernau/grh-lean/main/grh/GUIDE.md) · [向日葵原稿定理 1.1](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/build/intro.tex#L14-L24)

## 容量跳点的两个实轴比值

取 \(D(0)=0\)，\(d_n=D(n)-D(n-1)\in\{0,1\}\)，以及 \(b=\limsup_N\log D(N)/\log N>0\)。定义
\[
  J(s)=\sum_{n\ge1}d_n n^{-s}.
\]
分部求和给出对每个实 \(s>b\) 的收敛。若 \(s<b\)，收敛将给出 \(D(N)\le N^s J(s)\)（\(s\ge0\)），与 \(b\) 的定义矛盾。负 \(s\) 时各个非零项至少为一，故绝对收敛横坐标恰是 \(b\)。

**两尺度判据。** 若存在同一个 \(\rho>0\)，使
\[
   \frac{J(b+\eta/2)}{J(b+\eta)}\longrightarrow 2^\rho,
   \qquad
   \frac{J(b+\eta/3)}{J(b+\eta)}\longrightarrow 3^\rho
   \quad(\eta\downarrow0),
   \tag{1}
\]
则 \(\log D(N)/\log N\to b\)。

证明。将固定个数的比值相乘，并通过改变量取倒数，得到对每个 \(\lambda=2^i3^j>0\)（\(i,j\in\mathbb Z\)），\(J(b+\lambda\eta)/J(b+\eta)\to\lambda^{-\rho}\)。因为 \(\log2/\log3\) 无理，这些 \(\lambda\) 在正实轴稠密。按 \(J\) 的单调性夹逼，结论扩展到全部 \(\lambda>0\)。

对每个 \(\eta>0\)，令 \(\nu_\eta\) 在 \(x=\eta\log n\) 放质量 \(d_n n^{-b-\eta}/J(b+\eta)\)。于是对所有整数 \(k\ge0\)，\(\int e^{-kx}\,d\nu_\eta\to(1+k)^{-\rho}\)。令 \(u=e^{-x}\) 后，这是 \([0,1]\) 上的普通矩收敛。利用多项式逼近连续函数，极限是形状 \(\rho\)、速率一的 Gamma 分布在 \(u=e^{-x}\) 下的像。特别地，对每个 \(0<\theta<1\)，有 \(\liminf_{\eta\downarrow0}\nu_\eta([\theta,1])>0\)。这里区间端点无极限原子。故
\[
 D(\lfloor e^{1/\eta}\rfloor)
   \ge e^{b\theta/\eta}J(b+\eta)\nu_\eta([\theta,1]).
\]
由 \(d_1=1\)，有 \(J(b+\eta)\ge1\)。取 \(\eta=1/\log N\)，再令 \(\theta\uparrow1\)，得到全部整数尺度的下指数至少是 \(b\)。

**允许形状缓慢变化的二阶判据。** 仍用 \(\nu_\eta\)，写 \(m_\eta=\mathbb E_{\nu_\eta}x\)。若对某 \(0<c<C<\infty\) 有 \(c\le m_\eta\le C\)，并且 \(\operatorname{Var}_{\nu_\eta}(x)-m_\eta\to0\)，则同样成立。逐项微分在 \(s>b\) 上由更靠左的收敛点控制。微分给出
\[
  \frac{d\log J(b+\eta)}{d\log\eta}=-m_\eta,\qquad
  \frac{dm_\eta}{d\log\eta}=m_\eta-\operatorname{Var}_{\nu_\eta}(x).
\]
沿任意 \(\eta_i\downarrow0\)，取子列使 \(m_{\eta_i}\to\rho\in[c,C]\)。第二式给出这条子列上 \(m_{v\eta_i}\to\rho\)，对任一固定紧区间的 \(v>0\) 一致成立。积分第一式即可复用上面的 Gamma 矩论证。每个序列都有这样的子列，且每个 \(\rho\in[c,C]\) 对固定 \([\theta,1]\) 的 Gamma 质量均有正的统一下界。容量指数依此收敛。该判据允许 \(m_\eta\) 在 \([c,C]\) 内无极限。

## 真实无平方差宿主也能通过单尺度检验

下面构造一份真实整数无平方差集合 \(A\)，其前缀计数 \(F(N)=|A\cap[1,N]|\) 的上下指数是 \(3/4,1/2\)。对每个固定 \(\rho>0\)，它的跳点级数却满足 \(J_F(3/4+\eta/2)/J_F(3/4+\eta)\to2^\rho\)。因此仅认证二倍尺度的精确比值，甚至同时认证所有固定整数次二倍尺度，仍不足以从加权跳点恢复原指数。

固定 \(b_0=3/4\)。Krachun 的下界给所有充分大的 \(W\) 一个 \(\gamma>b_0\)，使 \(D(W)\ge W^\gamma\)。取 \(b_0/\gamma<\zeta<1\) 并令 \(X_j=\lceil\exp(2^j)\rceil\)、\(W_j=\lfloor X_j^\zeta\rfloor\)、\(K_j=\lfloor X_j^{b_0}2^{j\rho}\rfloor\)。逐批在 \([X_j,X_j+2W_j]\) 放恰好 \(K_j\) 个点。源集取宽 \(W_j\) 的合法 \(2K_j\) 点，平移起点在 \(X_j,\ldots,X_j+W_j-1\) 均匀选择。任意一个源点与任意之前固定点发生平方差的平移至多有 \(O(1+W_j/\sqrt{X_j})\) 个，因为相关平方全在 \(X_j+O(W_j+X_{j-1})\) 附近，间距为 \(\gg\sqrt{X_j}\)。先前点总数 \(O(X_j^{b_0/2}2^{j\rho})\)，故被删源点的期望比例为 \(O(X_j^{b_0/2}2^{j\rho}(W_j^{-1}+X_j^{-1/2}))=o(1)\)。从足够大的 \(j\) 起总能选平移并保留 \(K_j\) 个点。令 \(H\) 为这些批次的并。[Krachun 定理 1](https://arxiv.org/pdf/2608.01325)

取 \(C=\{\sum_i 2\epsilon_i4^i:\epsilon_i\in\{0,1\}\text{ 且仅有限个非零}\}\)，并令 \(A=4C\cup(4H+2)\)。在 \(C\) 中，两个数从最低不同数位约掉四的幂后，差为 \(2\bmod4\)。两个组成部分之间的差也为 \(2\bmod4\)。因此 \(A\) 确实无平方差且含零，每个正元素自身也非平方。\(4C\) 的前缀计数为 \(\asymp\sqrt N\)。在第 \(j\) 批后 \(F\) 达到指数 \(b_0+o(1)\)，在第 \(j+1\) 批前，过去所有批次只有 \(X_{j+1}^{b_0/2+o(1)}\) 点，所以指数回到 \(1/2+o(1)\)。全尺度上两部合计至多 \(N^{b_0+o(1)}\)。

在第 \(j\) 批的实际位置 \(n\in 4H+2\) 上，\(\log n=2^j+\log4+O(X_j^{\zeta-1})\)。因此对 \(0<\eta\le1\)，逐批比较并求和得
\[
   J_F(b_0+\eta)=4^{-b_0-\eta}P(\eta)+O(1),\qquad
   P(\eta)=\sum_{j\ge j_0}2^{j\rho}e^{-\eta2^j}.
\]
误差一致有界，因为位置相对误差和 \(K_j\) 的取整误差乘多项式权后仍可和，\(4C\) 的级数在 \(b_0>1/2\) 也收敛。移位得到
\[
  P(\eta/2)=2^\rho P(\eta)+2^{j_0\rho}e^{-\eta 2^{j_0-1}},
\]
且 \(P(\eta)\to\infty\)。这就给出所需比值。该宿主不是完整区间的真实极值容量。它检验的是单一尺度解析规律的逻辑强度。特别地，真实 \(D\) 若要应用 (1)，仍需由极值性证明第二种尺度的规律，或直接证明二阶判据。

## 真平方平移的共同核与加权 Hall 亏损

取无平方差 \(A\subseteq I_N=[0,N)\cap\mathbb Z\)，写 \(e=D(N)-|A|\)。取非空 \(B\subseteq A\)、\(s=|B|\)。令 \(q\) 遍历所有合法有符号平移 \((\sigma,q)\)，其中 \(\sigma=\pm1,\ q\ge1,\ T_q=B+\sigma q^2\subseteq I_N\)。两平移符号分别计数。令 \(\nu_q\) 是 \(T_q\) 与 \(A\setminus B\) 之间实际平方边图的最大匹配数，\(\delta_q=s-\nu_q\)。写 \(\tau_*(N)=\max_{1\le h\le N}\tau(h)=N^{o(1)}\)。则
\[
   \sum_q \delta_q\le (s+e)\bigl(1+32s^2\tau_*(N)\bigr).
   \tag{2}
\]
对任意整数 \(1\le g\le s\)，还有
\[
 \#\{q:\delta_q\ge g\}
 \le \frac{s+e}{g}\left(1+16\tau_*(N)\bigl[s^2+s(s-g)\bigr]\right).
 \tag{3}
\]

对每个有正亏损的根，从 Hall 亏损公式选 \(U_q\subseteq T_q\)，使它在 \(A\setminus B\) 内的旧邻集 \(P_q\) 有大小 \(|U_q|-\delta_q\)。全份 \(T_q\) 在旧集之外，因为它的每一点与原始 \(B\) 中对应点相隔非零平方。将两根的整份复制重叠、存在交叉平方边，或 \(P_q\cap P_{q'}\ne\varnothing\) 记为冲突。若根族无冲突，删去 \(B\) 及所有 \(P_q\)，加入所有 \(U_q\)。新集仍无平方差，净增量为 \(\sum_q\delta_q-s\)，故每个无冲突根族上 \(\sum_q\delta_q\le s+e\)。

固定一根与一对 \(b,b'\in B\)，整份复制的重叠或跨边给出
\[
  (b+\sigma q^2)-b'=\sigma' p^2+\epsilon r^2,\qquad
      \epsilon\in\{-1,1\},\quad r\ge0.
\]
左侧非零。若为零，原来 \(B\) 就有一条平方边。它的绝对值小于 \(N\)。平方差按 \((p-r)(p+r)\) 分解，平方和的有序带符号表示数由 Jacobi 两平方公式至多是 \(4\tau(|h|)\)。合并符号及 \(r=0\) 的重叠，对固定非零左侧值至多 \(16\tau_*(N)\) 个带符号根 \((\sigma',p)\)。固定 \(a\in P_q\)、\(b'\in B\)，另份复制的某点以平方边接到 \(a\) 服从相同计数，此时左侧 \(a-b'\ne0\) 由 \(P_q\subseteq A\setminus B\)。对只留亏损至少 \(g\) 的根族，故冲突图最大度至多 \(16\tau_*(N)[s^2+s(s-g)]\)，因为 \(|P_q|\le s-g\)。贪心着色并在各颜色类相加即得 (3)。对全部正亏损根取 \(g=1\)，同样着色后直接对亏损相加给出 (2)。

尤其当 \(A\) 是精确极值集、\(s\le N^\kappa\)，且几何位置容许 \(\gg\sqrt{N}\) 个根时，若 \(\kappa<1/6\)，除 \(o(\sqrt N)\) 个根外，全部 \(s\) 个平移点可匹配到互异的 \(A\setminus B\) 中的旧点。若 \(\kappa<1/4\)，对每个固定 \(\epsilon>0\)，除 \(o(\sqrt N)\) 个根外，可匹配至少 \((1-\epsilon)s\) 个点。第二个结论用 \(g=\lceil\epsilon s\rceil\)。这条结论给出精确极值下共同核之外的实际冲突强度。它没有断言可从大区间恢复小尺度的容量指数。

少量例外确实存在。在 \(I_{11}\) 取 \(A=\{0,3,5,8,10\}\)、\(B=\{0,5\}\)、平移 \(+1\)。两个新点是 \(1,6\)，在 \(A\setminus B\) 内都只有旧邻点 \(10\)，所以 \(\nu_q=1<2\)。长度 11 的区间若取六个不相邻点，只能取之于 \(0,2,\ldots,10\)，其中已有平方差 4。因此 \(D(11)=5\)，该例确为精确极值大小。

对宽度 \(1\) 至 \(16\) 的全部精确极值解和差一解，独立程序枚举所有非空共同核和 22,786 个合法的带符号平移。计算匹配，再用穷举独立查找相应 Hall 见证，其中 11,920 个平移有正亏损。进一步对 522 个含多根的颜色类直接复算合并后的真实合法性、删点成本和净增量。[整数核验程序](../../work/check_sunflower_square_shifts.py)
