# 最小平方修补、配分和真实短交界

把实际整数宿主分成不交块 \(B_i\)。块内仍要求无平方差。一份块内合法的配置 \(A\) 可能有跨块平方冲突。记 \(\tau(A)\) 为其已占跨边图的最小顶点覆盖数，\(J(A)\) 为该图的边数。删掉最小覆盖后能留下 \(|A|-\tau(A)\) 个点，且最大可能保留量恰为此数。有两个块时，\(\tau(A)\) 等于最大匹配数。

## 最小删点惩罚的配分

令 \(L(z)\) 为全宿主的真硬对数配分，\(V(z)=\sum_i\log Z_{B_i}(z)\) 为块乘积对数配分。定义
\[
 Z_\tau(z,\lambda)=\sum_{A\text{ 块内合法}}z^{|A|}\lambda^{\tau(A)},\qquad
 F_\tau(z,\lambda)=\log Z_\tau(z,\lambda).
\]
取 \(0\le\lambda\le1\)，并约定 \(0^0=1\)。有
\[
 \max\{L(z),V(z\lambda)\}\le F_\tau(z,\lambda)
       \le L(z)+V(z\lambda).                                          \tag{1}
\]
下界分别保留全部真合法配置和使用 \(\tau(A)\le |A|\)。上界给每份 \(A\) 选取一个确定的最小覆盖 \(R\)，记 \(I=A\setminus R\)。原配置由 \(I,R\) 唯一恢复，且权重恰是 \(z^{|I|}(z\lambda)^{|R|}\)。允许 \(I\) 取任一全局硬配置，允许 \(R\) 独立取任一块内硬配置，就得到上界。这个注入也给每个 \(s\ge0\) 的系数和
\[
   \frac{\Pr(\tau\le s)}{\Pr(\tau=0)}
      \le \sum_{\substack{R\text{ 块内合法}\\ |R|\le s}}z^{|R|},
\]
其中概率取各块独立的真实硬核模型。

权重的精确分解、恢复用的注入及有限求和上界已用 Lean 核验。对数、概率和极限估计在下文单独证明。[有限权重夹逼的 Lean 引理](../../MathlibResearch/OrientedConflictRepair.lean#L23)

记 \(\bar\tau\) 为乘积模型的平均删点数。Jensen 不等式与 (1) 给所有 \(0<\lambda\le1\) 的绝对估计
\[
 -\log\Pr(\tau=0)=V(z)-L(z)
       \le V(z\lambda)+\bar\tau\log(1/\lambda).                        \tag{2}
\]
若只能在预定端点覆盖 \(S\) 中删除，则可定义这一限制下的最少删除数 \(\tau_S\)。同一证明把右侧换为 \(\sum_i\log Z_{B_i\cap S}(z\lambda)+\mathbb E\tau_S\log(1/\lambda)\)。特殊地，公式 (2) 中 \(V(z\lambda)\le Kz\lambda\)，\(K=\sum_i |B_i|\)。若 \(0<\bar\tau\le Kz\)，取 \(\lambda=\bar\tau/(Kz)\) 给 \(\bar\tau[1+\log(Kz/\bar\tau)]\) 的上界。若 \(\bar\tau=0\)，冲突不出现。

在完整 \(I_N\) 中，若每个块只有一点，则 \(V(z\lambda)=N\log(1+z\lambda)\)。固定 \(z>0\)，所以 (1) 给出
\[
 F_\tau(z,\lambda)\asymp_z\max\{L(z),N\lambda\}.
\]
因此 \(\lambda=N^{-t}\) 时，\(\log F_\tau(z,\lambda)/\log N\) 与 \(\max\{\log D(N)/\log N,1-t\}\) 的差为 \(O_z(\log\log(2N)/\log N)\)。固定正惩罚因子给出线性软压强。在逐平方边的固定惩罚模型上，真实无平方差的上下增长指数仍保留；把惩罚按最小删点数计量时，要重新检查惩罚尺度。[逐边惩罚比较](finite-penalties-for-real-square-edges.md)

## 两块的匹配见证和条件增广多项式

给定真实合法的 \(I\)，记 \(C_i(I)\) 为 \(B_i\) 内尚未选中、且与 \(I\cap B_i\) 无块内平方冲突的位置。令
\[
 P(z,t)=\sum_{I\text{ 全局合法}}z^{|I|}
                 \prod_{i=1}^{2}Z_{C_i(I)}(zt).
\]
这是块内增广的精确求和。对每份块内合法的 \(A\)，其贡献为 \(z^{|A|}\sum_{I\subseteq A,\ I\text{ 全局合法}}t^{|A|-|I|}\)。取 \(A\) 的跨边图的一份最大匹配，其 \(\tau(A)\) 条边互不相交。每条匹配边至少有一个端点被增广集 \(A\setminus I\) 选中，该边的删点多项式为 \(2t+t^2\)。丢弃其余跨边后，其他点各贡献 \(1+t\)。另一方面，保留一个最大合法子集给 \(t^{\tau(A)}\) 的下界。因此
\[
 Z_\tau(z,t)\le P(z,t)
 \le Z_\tau\!\left(z(1+t),\,1-(1+t)^{-2}\right) \qquad(0\le t\le1).    \tag{3}
\]
这个公式用全局硬样本的条件块内可添加容量控制修补多项式。对每个 \(I\)，有 \(D(C_i(I))\le D(B_i)-|I\cap B_i|\)；任一残余独立集都能与 \(I\cap B_i\) 合并。需要估计的是这些真实残余容量在硬测度下的指数矩。

一次项也有确切公式。记 \(a_0=Z_\tau(z,0)\)，\(a_1=[\lambda]Z_\tau(z,\lambda)\)，\(b_1=[\lambda]\sum_Az^{|A|}\lambda^{J(A)}\)。在全局硬样本 \(I\) 下，令 \(S(I)\) 为所有块内可加、但至少有一个已占跨块邻点的位置。则
\[
             a_1/a_0=z\,\mathbb E|S(I)|-b_1/a_0.                     \tag{4}
\]
一次修补的非空跨边必共用某个端点。枚举 \(I\) 和一个 \(x\in S(I)\) 得到其所有一次修补表示。多边星有唯一的中心；单边有两个可删端点。因此恰好多计一次的配置正是 \(J=1\) 的配置。式 (4) 适用于任意块数。

即使只有一组对齐平方匹配，修补系数也未必对数凹。取真实窗口 \(\{0,1,2\}\) 和 \(\{4,5,6\}\)，跨边恰为相同标签之间的匹配。其 \(\lambda\) 多项式三个系数依次为 \(1+6z+8z^2+2z^3,\ 3z^2+4z^3,\ z^4\)。在固定 \(z=16\) 时得到 \(10337,17152,65536\)，中项平方严格小于首尾乘积。利用单块稳定集的多项式性质来推断修补费用的集中性，需要额外假设。[两个多项式夹逼、一次系数与有理数复算](../../work/check_minimum_square_repair_pressure.py)

## 几乎相邻的真实长短窗口

取一份长度 \(n\) 的长窗和一份长度 \(H=\lfloor n^\theta\rfloor\) 的短窗。令 \(\gamma>1/2\) 是一条已证放大指数，使 \(D(XM)\gg X^\gamma D(M)\)。任取 \(1/(2\gamma)<\theta<1\) 和固定活动度 \(z>0\)。可在短窗起点 \(h\in[n,n+\lceil 8\sqrt n\rceil)\) 中选出一个位置，使两真硬样本满足
\[
 \frac{\mathbb E J}{D(n)}\gg_z
           \frac{n^{\gamma\theta-1/2}}{\log^2(2n)},\qquad
 \frac{\bar\tau}{D(n)}\ll n^{-\gamma(1-\theta)}.                        \tag{5}
\]
确实，记 \(M_t\) 为长 \(t\) 的硬样本平均点数。由
\(\log Z_t(z)=(\log z)M_t+\operatorname{Ent}(A)\)、\(M_t\ge z/(1+z)\) 和
\(\operatorname{Ent}(A)\le M_t\log(\mathrm e t/M_t)\)，以及
\(\log Z_t(z)\ge D(t)\log(1+z)\)，得 \(M_t\gg_z D(t)/\log(2t)\)。
固定任意两岸相对位置 \(x\in I_n,y\in I_H\)，遍历这些 \(h\) 时，正差 \(h+y-x\) 至少命中一个正平方，因为相关范围内的最大平方间隔至多 \(2\sqrt{3n}+1\)。平均跨边数至少为 \(M_n M_H/\lceil8\sqrt n\rceil\)，故存在所需 \(h\)。删掉整个短样本总可以修复，故 \(\bar\tau\le D(H)\ll (H/n)^\gamma D(n)\)。物理总跨度为 \(n+H+O(\sqrt n)=(1+o(1))n\)。[使用的无条件放大定理](nested-interval-amplification.md)

如果目标是在短窗也保有一个固定比例的近峰值容量，则须把 \(\bar\tau\) 比较到 \(D(H)\)。当 \(n\) 是一处支持尺度，满足对 \(0\le u\le C H\) 有
\(D(n+u)\le D(n)+K uD(n)/n\)，任取两岸精确极值集及 \(h\in[n,n+(C-1)H]\)，必有
\[
           \tau\ge D(H)-KC H D(n)/n.                                \tag{6}
\]
删点后可得真正独立集，直接用全宿主容量即得。特别地，若 \(D(n)\ll n^\beta\) 且 \(\theta(1-\gamma)<1-\beta\)，则在这种支持尺度上修补数为 \((1-o(1))D(H)\)。当前构造在原问题允许的近线性跨度里能把平均边数与实际修补量严格分开，且 (6) 显示原题需要处理切口位置和支持尺度的相关性。[支持尺度的真实容量上界](overlapping-nearly-saturated-intervals-at-supporting-scales.md)

## 定向稀疏时同时保留任意指定的各窗极值模板

设 \(D(t)\ll t^{1-\eta}\)。给定 \(k\) 个互不相交的窗口，各长 \(n_i\ge n\)，各指定一份精确极值模板 \(A_i\)。若实际物理跨边存在最大出度不超过 \(n^c\) 的定向，其中 \(c<\eta\)，则可使全部模板经过小于 \(n^\theta\) 的整体位移和删点后合并为真独立集，且总点数至少 \((1-O(n^{-\epsilon}))\sum_iD(n_i)\)。这里 \(c/\eta<\theta<1\)，常数与模板和窗口数无关。若 \(k=n^{o(1)}\)，可同时在每个窗口达到 \((1-O(n^{-\epsilon'}))D(n_i)\) 的保留量。这个定向在物理点上选取，一个高入度星形也可满足。

取 \(H=\lfloor n^\theta\rfloor\)，各模板去掉最后 \(H-1\) 个位置上的点，再独立均匀右移 \(0,\ldots,H-1\)。每个窗口的固定位置被命中概率至多 \(D(H)/H\)，因为其可能原像所在区间长 \(H\)。对每条冲突仅删其起点。给定某窗的位移，每个已占起点仍至多有 \(n^c\) 个出邻点；这些邻点均在其它独立位移的窗口中。故该窗额外删除的期望至多 \(D(n_i)n^c D(H)/H\)。截短损失至多 \(D(H)\ll (H/n_i)^\gamma D(n_i)\)。期望求和给总量保留；对各窗用 Markov 不等式并作并集界给亚幂数量时的逐窗保留，只需取 \(\epsilon'<\min\{\gamma(1-\theta),\eta\theta-c\}\)。这和窗口层带权退化度给出的逐窗移位估计使用相同的平滑步骤。这里的额外条件只对每条实际物理边分配一个起点。[窗口层退化度](weighted-degeneracy-for-joint-square-window-capacity.md) · [原整窗 Gibbs 的零冲突概率](occupied-cross-square-covers-and-one-sided-information.md)

## 相关取样、信息代价和峰值传递

记 \(\mu\) 为真实块模型的独立乘积。可另取任意联合分布 \(\pi\)，要求其每份局部样本仍是块内合法配置。给定这些样本 \(A\)，允许选一个布局 \(H\)，把块放入同一长 \(W\) 的实际整数区间，再删最小覆盖 \(R\) 得到全局合法集 \(I\)。令 \(R\) 使用原块标签，以便由 \(I,R,H\) 恢复 \(A\)。对数配分满足
\[
 V(z)-L_W(z)\le
      {\rm KL}(\pi\Vert\mu)+
      {\mathsf H}_\pi(H)+{\mathsf H}_\pi(R\mid I,H)+
      (\log z)\mathbb E_\pi |R|.                                     \tag{7}
\]
确实，\(V(z)-{\rm KL}(\pi\Vert\mu)=\mathsf H_\pi(A)+(\log z)\mathbb E_\pi |A|\)。由可恢复性，\(\mathsf H_\pi(A)\) 至多是 \(\mathsf H_\pi(I,H,R)\)。按 \(I,H,R\) 的顺序分解，再用 \(L_W(z)\ge\mathsf H_\pi(I)+(\log z)\mathbb E_\pi|I|\)。布局菜单若只有 \(M\) 项，第二项至多 \(\log M\)。同样
\[
 {\rm KL}(\pi\Vert\mu)=
  \sum_i {\rm KL}(\pi_i\Vert\mu_i)
            +\left(\sum_i\mathsf H_\pi(A_i)-\mathsf H_\pi(A)\right).
\]
在给定一个共享随机量 \(S\) 后各块条件独立时，括号内恰为
\(\sum_i I(A_i;S)-I(A;S)\)，至多 \((K-1)\mathsf H(S)\)，因为 \(I(A;S)\ge\max_i I(A_i;S)\)。这允许分别估计改变单块分布的代价和引入相关性的代价。

对另一方向，设少修补事件 \(E\) 在原独立乘积分布下的概率至多 \(e^{-v}\)。任何相关分布 \(\pi\) 满足
\[
             {\rm KL}(\pi\Vert\mu)\ge \pi(E)\,v-\log2.               \tag{8}
\]
把熵归并到事件及其补集，由二元熵至多 \(\log2\) 即得。真实峰值短带上的自适应摆放定理给 \(v\gg K F_z(n)\)，其中 \(E\) 已允许看完样本再挑位置、朝向和小幅裁边。在其允许跨度内，若要求这种少修补结果的概率有固定正下界、边际仍为原整窗硬核模型，则总相关信息至少为 \(\Omega(KF_z(n))\)。若各块在给定一个公共随机量后条件独立，该公共量必须有 \(\Omega(F_z(n))\) 的熵。该下界仅用于子临界跨度 \(W/n=K^s,\ s<1/b\)，与已知上增长指数的容量限制一致。要推进原问题，需要在临界或稍大跨度中找出不同的相关构造，使修补量和信息代价同时受到控制。[自适应布局的真实概率下界](adaptive-placement-and-occupied-square-covers-near-every-peak.md)
