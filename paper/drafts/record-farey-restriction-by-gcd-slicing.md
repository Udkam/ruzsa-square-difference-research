# 纪录尺度上按分母素因子数控制有理频率的能量

以下是一个无条件的有限尺度估计。将它用于平方核时，若上极限大于 \(6/7\)，可以排除多项式大小的分母，也可以排除所有素因子都充分大的分母。它还不能推出增长指数收敛。

## 两个限制估计

固定 \(0<\alpha<1\)，取整数 \(N\ge2\) 满足
\[
 M=D(N),\qquad C_N=M/N^\alpha=\max_{1\le X\le N} D(X)/X^\alpha .
\]
以后 \(X\) 总是整数。记
\[
 d=\log(N/M)/\log N,\qquad T=1+\log(N/M),\qquad
 s_0=\max\{2-2\alpha,4d/(1+d)\},\qquad s_1=4(1-\alpha)/(2-\alpha).
\]
因 \(C_N\ge1\)，有 \(d\le1-\alpha\)、\(s_0\le s_1\)。写 \(I_X=\{0,\ldots,X-1\}\)、\(m_X=C_N X^\alpha\)、\(e(u)=\exp(2\pi i u)\)。对 \(X\le N\) 总有
\[
 D(X)\le m_X,\qquad m_X\ge X^{1-d},\qquad X/m_X\le N/M.
\]
记 \(\Omega,\omega\) 分别为计重和不计重的素因子个数，两者在 1 处均为 0。取 \(v=\Omega\) 或 \(\omega\)，相应取 \(s=s_0\) 或 \(s_1\)。设 \({\cal F}_k(Q)\) 是 \(\mathbb R/\mathbb Z\) 中最简分母 \(q\le Q\)、\(v(q)\le k\) 的全部有理数。对 \(A\subset I_X\) 无非零平方差，\(1\le Q\le\sqrt X\)，任意复权重 \(c_n\) 和共同偏移 \(\beta\)，有
\[
 \sum_{\theta\in{\cal F}_k(Q)}
 \left|\sum_{n\in A} c_n e(n(\theta+\beta))\right|^2
 \le m_X Q^s [C\max(1,T/k)]^k\sum_{n\in A}|c_n|^2.              \tag{1}
\]
当 \(k=0\) 把方括号的幂视为 1。计重版的 \(C\) 是绝对常数，不计重版的 \(C\) 可依赖于 \(\alpha\)。在任意固定范围 \(\sqrt X<Q\le L\sqrt X\) 内，右边乘上 \(O_L(1)\) 即可，见下文的大筛界。

## 按一对分母的最大公因子分组

对任意 \(Q\ge1\) 令
\[
 U_k(X,Q)=\sup_{A,\ \|f\|_2=1}\frac{1}{m_X}
 \sum_{n\in A}\left|\sum_{\theta\in{\cal F}_k(Q)}f_\theta e(n\theta)\right|^2,\qquad
 V_k=\sup_{X\le N,\,1\le Q\le\sqrt X}Q^{-s}U_k(X,Q).
\]
对偶性和替换点权重 \(c_n\mapsto c_n e(n\beta)\) 给出 (1) 所需的算子范数。\(V_0=1\)，各 \(V_k\ge1\)。有理频率间距至少 \(Q^{-2}\)，所以
\[
 U_k(X,Q)\ll (X+Q^2)/m_X,\qquad V_k\ll N/M.                    \tag{2}
\]
例如对支撑在 \(I_X\) 的三角多项式 \(P\)，在每个频率两侧长 \(1/(2Q^2)\) 的弧上以 \(|P|^2\) 的平均值加总变差控制中心值。各弧内部不交，求和后变差不超过 \(2\|P'\|_2\|P\|_2\le4\pi X\|P\|_2^2\)。这样便直接得到 (2)。由于 \(s\ge2d\)，这也证明了所述 \(L\sqrt X\) 范围的扩展。

先处理 \(Q\le\sqrt X\)。若 \(Q\ge X^{(1+d)/4}\)，则 \(U_k(X,Q)\ll X^d\le Q^s\)。其余情况展开平方，对每对分母 \(q_1,q_2\) 记
\[
 t=(q_1,q_2),\qquad d_i=(q_i,t^2),\qquad u_i=q_i/d_i ,
\]
括号表示最大公因子。固定 \(t\) 时，条件 \((q_1,q_2)=t\) 等价于
\[
 t\mid d_i\mid t^2,\qquad (d_1,d_2)=t,\qquad (u_1,u_2)=1 .
\]
对 \(p\mid t\)，两指数中较小者须恰等于 \(v_p(t)\)，截断到 \(2v_p(t)\) 不改变这一判据。对 \(p\nmid t\)，由剩余分母互素来检验。

按 \(n=r+t^2 z\) 分组，\(0\le r<t^2\)。每组的 \(z\) 构成 \(I_{X'}\) 中无平方差的集合 \(A_r\)，其中 \(X'=\lceil X/t^2\rceil\)。特别地 \(|A_r|\le m_{X'}\)。对 \(t\mid a\mid t^2\) 合并频率
\[
 g_{a,r}(\phi)=\sum_{\substack{\theta\in{\cal F}_k(Q),\,t^2\theta=\phi\\ (q_\theta,t^2)=a}}
 f_\theta e(r\theta),
 \qquad
 \sum_r\|g_{a,r}\|_2^2=t^2\sum_{\theta:(q_\theta,t^2)=a}|f_\theta|^2.
\]
最后一个等式是同一 \(\phi\) 的原像间的正交性。固定 \(d_1,d_2,r\)，只保留 \(u_1,u_2\) 互素的项。频率 \(\phi_1-\phi_2\) 的分母恰为 \(u_1u_2\le Q'=(Q/t)^2\)。给定差频率，给定分母的有序互素拆分便唯一确定两频率，因为两个循环子群的交只有零。拆分数至多 \(2^{2k}\)。于是这些项合并后的系数向量的二范数不超过
\[
 2^k \|g_{d_1,r}\|_2\,\|g_{d_2,r}\|_2 .
\]
差频率的素因子数上界可取 \(j(t)=2k-2\Omega(t)\)（计重版）或 \(j(t)=2k\)（不计重版）。仅讨论 \(t\mid q_\theta\) 的非空情形。对 \(z\in A_r\) 求和，并用 Cauchy–Schwarz，其贡献的绝对值至多
\[
 m_{X'}\sqrt{U_{j(t)}(X',Q')}\,2^k\|g_{d_1,r}\|_2\|g_{d_2,r}\|_2 .
\]
用 \(2xy\le x^2+y^2\) 对 \(d_1,d_2\) 求和，每个平方的重复次数至多 \(\tau(t)\)，即 \(t\) 的正约数个数。对 \(r\) 求和后，每个 \(|f_\theta|^2\) 只需支付 \(t\mid q_\theta\) 的项。

具体地，归一化后上述每个约数的尺度因子为
\[
 Q^{-s}t^2(m_{X'}/m_X)\sqrt{U_{j(t)}(X',Q')}.
\]
若 \(Q'\le\sqrt{X'}\)，它至多 \(2t^{2-2\alpha-s}\sqrt{V_{j(t)}}\)。若 \(Q'>\sqrt{X'}\)，用 (2) 和 \(X'\le2X/t^2\)，得到上界
\[
 O\big(Q^{2-s}m_X^{-1/2}t^{-\alpha}\big)\ll t^{-\alpha}
\]
因为 \(Q<X^{(1+d)/4}\)、\(s\ge4d/(1+d)\)。令 \(h=\min(\alpha,s-2+2\alpha)\)。归纳所需的不等式为
\[
 V_k\le K\,2^k\sup_{v(q)\le k}\sum_{t\mid q}\tau(t)t^{-h}\sqrt{V_{j(t)}}.       \tag{3}
\]
这里 \(K\ge1\) 是绝对常数。

## 计重时的统一常数

这里 \(h\ge0\)，直接略去 \(t^{-h}\)。取足够大的绝对常数 \(B\)，令
\[
 F(0)=1,\qquad F(x)=(BT/x)^x\exp(-x^2/T)\quad(0<x\le T).
\]
当 \(T/2\le k\le T\) 时，\(F(k)\ge \exp(T)\)（例如 \(B\ge e^4\)），由 (2) 得 \(V_k\ll F(k)\)。令 \(H=\max_{0\le k\le T}V_k/F(k)\)，只取整数。若 \(0<k<T/2\)，在 \(0<x\le2k\) 上有 \((\log F)'(x)\ge\log(BT/(2k))-3\)。因此
\[
 \sqrt{F(2k-2\Omega(t))/F(2k)}
 \le z^{\Omega(t)},\qquad z=2e^3 k/(BT).
\]
对 \(\Omega(q)\le k\)，当 \(z\le1/2\) 时
\[
 \sum_{t\mid q}\tau(t)z^{\Omega(t)}\le (1-z)^{-2k}
 \le\exp(8e^3 k^2/(BT)).
\]
而 \(2^k\sqrt{F(2k)}/F(k)=\exp(-k^2/T)\)。选 \(B\ge8e^3\)，(3) 给出 \(H\ll\max(1,\sqrt H)\)。这避免了对更大素因子数直接使用下降归纳。若 \(k>T\)，(2) 已足够。增大绝对常数便得到 (1)。

## 不计重时的估计

此时 \(0<h<1\)。按素数展开约数和，
\[
 \sum_{t\mid q}\tau(t)t^{-h}\le\prod_{p\mid q}(1-p^{-h})^{-2}
 \le\exp(O_\alpha(k^{1-h})).
\]
最后一步以第 \(i\) 个素数至少为 \(i+1\) 估计。对 \(k\ge1\)，将 (3) 取对数，迭代 \(J=\lceil\log_2\max(1,T/k)\rceil\) 次。因 \(j(t)=2k\)，有
\[
 \log V_k\le kJ\log 2+O_\alpha\left(1+k^{1-h}\sum_{i=0}^{J-1}2^{-ih}\right)
   +2^{-J}\log V_{2^J k}.
\]
末项由 (2) 至多 \(O(k)\)。这给出 (1) 的不计重版。

## 用于平方核时对偏移积分

取固定的 \(w\in C_c^\infty((0,2))\)。设 \(A\subset I_N\) 是任意大小为 \(M\) 的合法集，记
\[
 P(\xi)=M^{-1}\sum_{n\in A}e(n\xi),\qquad
 K_N(\xi)=N^{-1/2}\sum_{\ell\in\mathbb Z} w(\ell/\sqrt N)e(\ell^2\xi).
\]
因 \(w(0)=0\)，正交性给出 \(N\int_{\mathbb T}|P|^2K_N=0\)。取 \(B_N=\lceil16\sqrt N\rceil\)，按阶 \(B_N\) 的 Farey 分数分割圆周，分界点取相邻分数的中间分数 \((a+a')/(q+q')\)。相邻分母之和超过 \(B_N\)，行列式绝对值为 1。因此每个单元满足 \(|\xi-a/q|\le 1/(qB_N)\)，且包含半径 \(1/(2qB_N)\) 的中心弧。

写 \(\xi=a/q+u/N\)。按根的模 \(q\) 余类作 Poisson 求和得到
\[
 K_N(\xi)=q^{-1}\sum_{j\in\mathbb Z}G(a,j;q)
   \int_{\mathbb R} w(x)e(ux^2-j\sqrt N x/q)\,dx,\quad
 G(a,j;q)=\sum_{r\bmod q}e((ar^2+jr)/q).
\]
展开 \(|G|^2\) 并按两根之差分组，只有 \(q\mid 2a(r-r')\) 的项可贡献，故 \(|G|\le\sqrt{2q}\)。当 \(j=0\) 时换元 \(y=x^2\) 得到关于 \(u\) 的任意幂衰减。对 \(j\ne0\)，在支撑上 \(|2ux|\le\sqrt N/(4q)\)，一阶导数绝对值 \(\gg |j|\sqrt N/q\)，二阶导数 \(\ll\sqrt N/q\)。分部积分 \(L\ge2\) 次并对 \(j\) 求和，全部非零项为 \(O_{w,L}(q^{-1/2}(q/\sqrt N)^L)\)。因 \(q\le17\sqrt N,\ |u|\le\sqrt N/(16q)\)，整个核满足
\[
 |K_N(a/q+u/N)|\ll_{w,L} q^{-1/2}(1+|u|)^{-L}.
\]
对于 \(Q\le q<2Q\)、\(v(q)\le k\) 的单元并集 \(\mathcal E\)，先在共同偏移 \(u/N\) 上求和，并以全体相应频率的非负能量控制仍在单元中的那些项。用 (1) 后再对 \(u\) 积分，得
\[
 N\int_{\mathcal E}|P|^2 |K_N|\ll_w Q^{s-1/2}
 [C\max(1,T/k)]^k .                                             \tag{4}
\]
对 \(k=0\) 沿用前述约定。远离根 0 的平滑截断确保偏移因子可积。

## 推论及缺口

若 \(b=\limsup\log D(N)/\log N>6/7\)，固定 \(6/7<\alpha<b\)，则纪录尺度无界且 \(s_1<1/2\)。在这些尺度上有以下结论。

1. 对每个固定 \(\epsilon>0\)，分母 \(q\ge N^\epsilon\) 的单元在 (4) 中的绝对贡献之和趋于零。在不计重版取 \(k=O(\log N/\log\log N)\) 即可覆盖所有分母，由 \(q\ge(\omega(q)+1)!\) 可见。因 \(T\le1+\log N\)，方括号的幂至多 \(\exp(o(\log N))\)，求二进带的和即得。
2. 取 \(L>1/(1/2-s_1)\)，令 \(Y\to\infty\) 且 \(Y\ge T^L\)。所有 \(q>1\) 的素因子都大于 \(Y\) 的单元合计绝对贡献趋于零。对每个非空带在计重版取 \(k=\lfloor\log(2Q)/\log Y\rfloor\ge1\)。方括号的幂至多 \((2Q)^{1/L+o(1)}\)，且 \(Q>Y/2\)。再求几何级数即可。
3. 可选非负 \(w\) 使分母 1 的有符号贡献一致为正。令 \(w\ge1\) 于 \([\eta,1]\)，其中固定 \(\eta>0\) 足够小。将该单元的 \(j=0\) 项延长到整条 \(u\) 轴，任意幂衰减和 \(|P|\le1\) 使延长误差趋于零。非零 \(j\) 的误差亦趋于零。Fourier 反演给出贡献
\[
 M^{-2}\sum_{x<y,\ x,y\in A}
 \frac{w(\sqrt{(y-x)/N})}{2\sqrt{(y-x)/N}}+o(1).
\]
每个 \(x\) 的距离小于 \(\eta^2N\) 的点数至多 \(D(\lceil2\eta^2N\rceil+1)\le (3\eta^2)^\alpha M\)（\(N\) 充分大）。选择 \((3\eta^2)^\alpha<1/2\) 即得正下界。

所以沿上述纪录尺度，抵消分母 1 正贡献的负实部必须有常数量来自 \(1<q<N^\epsilon\) 且至少带一个不超过 \(Y\) 的素因子的单元。结论没有要求这些分母的其他素因子较小。当前既不能将这一部分限制到某个固定模数，也没有证明它能产生足够大的可重复模构造。当 \(b\le6/7\) 时，(4) 中的基本幂 \(s_1-1/2\) 也无法保证衰减。
