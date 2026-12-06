# 真极值集的长平方近差可同时到达许多商尺度

设 \(D(N)\) 是 \(I_N=[0,N)\cap\mathbb Z\) 中的无平方差容量。本文估计真实旧点对的差落到长平方附近的次数。短尺输入是同一个 \(D(H)\)，大尺宿主可以是一份保持原样的精确极值集。结果对每个合格模平方以及每个合格的短余差窗口同时成立。

## 平滑的整数平方与连续平方

记 \(e(u)=\exp(2\pi i u)\)。固定非负 \(\phi\in C_c^\infty((-1,1))\)，使其积分和在 \([-1/2,1/2]\) 上的下界均为正。选光滑函数 \(u,v\) 取值在 \([0,1]\)，其中 \(u(t)=0\) 当 \(t\le1\)，\(u(t)=1\) 当 \(t\ge2\)，而 \(v(t)=1\) 当 \(t\le\sqrt{5/4}\)，\(v(t)=0\) 当 \(t\ge2\)。对 \(1\le K\le L/16\) 令
\[
                W(t)=u(t/\sqrt K)v(t/\sqrt L).
\]
因而 \(W=1\) 于 \([2\sqrt K,\sqrt{5L/4}]\)，其支撑在 \([\sqrt K,2\sqrt L]\)。\(\|W\|_\infty+\|W'\|_1+\|W''\|_1\) 有一致常数上界。

对任意实数 \(\alpha\)，有
\[
 \left|\sum_{r\in\mathbb Z}W(r)e(\alpha r^2)-\int_{\mathbb R}W(t)e(\alpha t^2)\,dt\right|
                       \ll 1+\sqrt{L|\alpha|}.                         \tag{1}
\]
用 Poisson 求和将左侧差写为所有非零整数 \(j\) 的积分 \(I_j=\int W(t)e(\alpha t^2-jt)\,dt\) 之和。对 \(|j|>8\sqrt L|\alpha|\)，相位的一阶导绝对值至少 \(|j|/2\)。分部积分两次给出
\[
 |I_j|\ll\frac{\|W''\|_1}{j^2}
       +\frac{|\alpha|\|W'\|_1}{|j|^3}
       +\frac{|\alpha|^2\|W\|_1}{|j|^4}\ll |j|^{-2}.
\]
余下 \(O(\sqrt L|\alpha|)\) 个非零 \(j\)，每个积分为 \(O(|\alpha|^{-1/2})\)。确实，一阶导绝对值不超过 \(\sqrt{|\alpha|}\) 的地带长 \(O(|\alpha|^{-1/2})\)。在两侧各积分一次，利用导数单调及 \(\|W'\|_1\ll1\)，得到同一上界。

对 \(X\subset I_L\) 和 \(H\ge1\)，定义其短差能量
\[
             \mathcal E_H(X)=\sum_{x,y\in X}e^{-\pi((y-x)/H)^2}.
\]
设 \(P(X)\) 为 \(\sum_{x,y\in X}\sum_{r\in\mathbb Z} W(r)\phi((y-x-r^2-\tau)/H)\)，并以 \(r\) 上的实积分取代整数和记所得为 \(J(X)\)。则对任意实 \(\tau\)，
\[
             |P(X)-J(X)|\ll (1+\sqrt{L/H})\mathcal E_H(X).              \tag{2}
\]
为证，设 \(F_X(\alpha)=\sum_{x\in X}e(x\alpha)\)。由 Fourier 反演和 (1)，误差至多为常数乘以
\[
 H\int_{\mathbb R}|F_X(\alpha)|^2|\widehat\phi(H\alpha)|
                            (1+\sqrt{L|\alpha|})\,d\alpha.
\]
对 \(j\ge0\)，在 \(|H\alpha|\le 2^j\) 上用 Gaussian 主控示性函数，得到
\[
  \int_{|H\alpha|\le2^j}|F_X(\alpha)|^2\,d\alpha
        \ll \frac{2^j}H\sum_{x,y\in X}e^{-\pi(2^j(y-x)/H)^2}
        \le \frac{O(2^j)}H\mathcal E_H(X).
\]
将该界施于二进频带并用 \(\widehat\phi\) 的任意次幂衰减，即得 (2)。若 \(X\) 无平方差，固定 \(x\) 后将 \(y\) 按长度 \(\lceil H\rceil\) 分窗，各窗至多有 \(D(\lceil H\rceil)\) 个点，因此
\[
                         \mathcal E_H(X)\ll |X|D(\lceil H\rceil).       \tag{3}
\]
这用实际短差能量取代了全频 Parseval 给出的 \(H|X|\)。

## 同一个极值集的全部平方商

取任何无平方差集 \(A\subset I_N\)，令 \(S=|A|\)。给定正整数 \(q\) 并令 \(L=\lceil N/q^2\rceil\)，将同余纤维压成
\[
     X_c=\{(x-c)/q^2:x\in A,\ x\equiv c\bmod q^2\},
                     \qquad 0\le c<q^2.
\]
各 \(X_c\subset I_L\) 仍无平方差。记 \(S_c=|X_c|\)、\(B_q=\sum_c S_c^2\) 和 \(P_q(\tau)=\sum_c P(X_c)\)。现假设
\[
    1\le H,\quad |\tau|+H\le K\le L/16,\qquad
                      S\bigl(D(5K+1)+1\bigr)\le B_q/8,                 \tag{4}
\]
其中 \(K\) 取整数。每条纤维内，正差至少 \(5K\) 的点对总数在对 \(c\) 求和后至少为 \(B_q/4\)。这是因为所有正差点对恰有 \((B_q-S)/2\) 对，而每个左端点至多有 \(D(5K+1)\) 个短差右端点。对其中任一差 \(d\ge5K\)，在连续平方积分中换元 \(z=t^2\)。凡 \(|d-z-\tau|<H\) 都有 \(4K\le z\le L+K\le5L/4\)，故 \(W(\sqrt z)=1\) 且 \(dt=dz/(2\sqrt z)\gg dz/\sqrt L\)。由 (2) 得到有限下界
\[
  P_q(\tau)\ \ge\ c\frac{H B_q}{\sqrt L}
        -C(1+\sqrt{L/H})\sum_c\mathcal E_H(X_c).                        \tag{5}
\]
常数与 \(q,K,L,H,\tau,A\) 无关。粗化 \(B_q\ge S^2/q^2\)，用 (3)，并注意 \(H\le L\)，使误差相对于主项趋零的充分条件为
\[
                          \frac{H^{3/2}}{D(\lceil H\rceil)}
                                    \ggg \frac NS,                      \tag{6}
\]
其中 \(X\ggg Y\) 表示 \(X/Y\to\infty\)。特别地，该条件没有随 \(q\) 增长而变强。指定一组参数时也可直接用 (5) 中未经粗化的两项。

每项正权重都来自同一原集中的真实点 \(x<y\) 和正整数 \(r\)，满足
\[
    q^2\mid(y-x),\qquad r\ge\sqrt K,
             \qquad \left|\frac{y-x}{q^2}-r^2-\tau\right|<H.             \tag{7}
\]
在 (4)、(6) 下，每个余差窗的这种三元组数至少为常数倍 \(H S^2/(q\sqrt N)\)。固定一根与一个左端点后，右端点在真实商纤维的短窗中，至多 \(D(\lceil2H\rceil+1)\) 个。因此该窗实际出现的不同根至少为常数倍
\[
                       \frac{H S}{q\sqrt N\,D(\lceil2H\rceil+1)}.       \tag{8}
\]
如果 \(H=o(\sqrt K)\)，各根的差计数带在同一个余差窗内彼此不交，(7) 的三元组下界也是不同真实点对的下界。取间隔至少 \(2H\) 的 \(\tau\)，给每个 \(q\) 同时得到 \(\gg K/H\) 个互不相交的余差窗口。根间距条件只在把同窗三元组去重成点对时需要。

## 上指数峰值的幂次范围

设 \(b=\limsup_{N\to\infty}\log D(N)/\log N\) 满足 \(3/4<b<1\)，取任意峰值序列 \(S=D(N)=N^{b+o(1)}\)，以及其中每一宽度的任意精确极值集。定义
\[
         \theta_b=\frac{1-b}{3/2-b}<\frac12.
\]
取任意 \(0<\eta<1/2-\theta_b\) 及 \(\theta_b<\theta<1/2-\eta\)。可选 \(\theta<\kappa<1-2\eta/b\)。确实，\(1-2\eta/b-\theta>((2-b)\theta-(1-b))/b>0\)。设 \(H=\lfloor N^\theta\rfloor\)、\(K=\lfloor N^\kappa\rfloor\)，同一参数可用于**每个** \(q\le N^\eta\)。有 \(K=o(N/q^2)\) 且 \(D(5K+1)\le N^{\kappa b+o(1)}=o(S/q^2)\)，所以 (4) 成立。由 \(D(H)\le H^{b+o(1)}\) 及 \((3/2-b)\theta>1-b\)，(6) 也成立。无需规定 \(q\) 为素数，故还覆盖不同素数之积。对于 \(q=1\)，由[一致相对容量界](repacked-interval-exponent.md)可单独取 \(K=\lfloor c_0N\rfloor\)，\(c_0>0\) 足够小，此时所有被计主根皆为 \(\Theta(\sqrt N)\)。

若 \(\eta<b(1/2-\theta_b)\)，还可取 \(\theta_b<\theta<1/2-\eta/b\)，并选 \(2\theta<\kappa<1-2\eta/b\)。这样 \(H=o(\sqrt K)\)，所以结论对每个这样的 \(q\) 同时给出不同真实点对的计数。这里的窄窗是相对于主根被限制为 \(q\) 的倍数之后的平方间距，物理余差窗宽为 \(2q^2H\)。

式 (5) 说明，短尺度容量较小时，长平方附近的整数点对在这些窗口中反而更易达到连续预测给出的下界。精确旧集的余差零恒为空。这里的余差窗仍需要幂次宽度，长平方附近点对的计数本身也不产生任一宽度 \(H\) 的近极值子集。若仅以每根、每个左端点的 \(D(H)\) 容量将 (5) 换回一个短尺度点数下界，在 \(q=1\) 只得到已有的分段量级 \(D(H)\gg H D(N)/N\)。仍须把不同根或商尺度上的近差见证变为同一个可用的低尺度集合。

使用此前的 [\(D(95)=23\) 真极值集](signed-square-sums-and-diagonals-in-reflection-cycles.md#真精确宿主上的两种零和现象) 对整数归一化作了有限复算。在 340 组模平方、窗宽、窗中心参数中，按压缩纤维枚举和按物理点对枚举得到完全相同的 11,433 个三元组。渐近界由 (1)–(8) 给出。
