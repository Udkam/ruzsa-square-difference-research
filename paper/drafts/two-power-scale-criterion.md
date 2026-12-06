# 两种固定幂次下的有限保留量与增长指数

令 \(D(X)\) 为整数区间 \([0,X)\) 上无正平方差集合的最大点数。给定两个固定实数 \(\lambda,\mu>1\)，满足 \(\log\lambda/\log\mu\notin\mathbb Q\)。写
\[
 E_h(X)=[h\log D(X)-\log D(\lfloor X^h\rfloor)]_+,\qquad t=\log\log X.
\]
若有 \(\varepsilon>0\)，使所有充分大的整数 \(X\) 都满足
\[
 E_\lambda(X)\ll \frac{\log X}{t^{1+\varepsilon}},
 \qquad E_\mu(X)=o(\log X),                                           \tag{1}
\]
则 \(\log D(X)/\log X\) 有极限。特别地，两种幂次都满足第一种可和误差便已足够。证明只使用 \(1\le D(X)\le X\) 以及单调性。此前的平方、立方判据可用第一步的积分平均和第二步的单条整数轨道，所需输入不同。[平方亏损与立方轨道](power-defect-criterion.md)

## 可和误差只需用于一个倍率

对实数 \(u\) 充分大，置 \(x=\exp(e^u)\)、\(f(u)=e^{-u}\log D(\lfloor x\rfloor)\)，则 \(0\le f\le1\)。对任意固定 \(h>0\)，令 \(n=\lfloor x\rfloor\)。因 \(\lfloor x^h\rfloor\ge\lfloor n^h\rfloor\)，有精确不等式
\[
 f(u+\log h)\ \ge\ f(u)-E_h(n)/(h e^u).
\]
又 \(\log n\sim e^u\)、\(\log\log n=u+o(1)\)，故假设 (1) 给出位移 \(a=\log\lambda\) 的归一误差 \(O(u^{-1-\varepsilon})\)，位移 \(b=\log\mu\) 的归一误差 \(o(1)\)。对于任意 \(v\ge u\)，单调性还给出 \(f(v)\ge e^{u-v} f(u)\)。实延拓的上下极限与整数指数相同，因为 \(\log\lfloor x\rfloor/\log x\to1\)。

对每个 \(\eta>0\)，存在有限的 \(J=J(\eta)\)，使每个充分大的 \(L\) 都可写为
\[
              0\le L-ia-jb<\eta,\qquad i\ge0,\quad 0\le j\le J        \tag{2}
\]
（\(i,j\) 为整数）。事实上，\(b/a\) 无理，故 \(jb\bmod a\) 的非负轨道稠密，取有限多项使圆周上的最大间隙小于 \(\eta\)。选取从左逼近 \(L\bmod a\) 的项并置 \(i=\lfloor (L-jb)/a\rfloor\)，则 \(L\ge Jb\) 时 \(i\ge0\)。轨道稠密的初等理由是，抽屉原理给出非零圆周位移 \(qb\bmod a\) 距零任意近，正倍数沿其较短方向以该小间距绕一圈即可。

从 \(u\) 出发，先走 \(j\) 次 \(b\)，再走 \(i\) 次 \(a\)。前者总误差是 \(o_\eta(1)\)（\(u\to\infty\)，\(\eta\) 固定），后者至多
\[
 C\sum_{r\ge0}(u+ra)^{-1-\varepsilon}=O(u^{-\varepsilon}).
\]
由 (2) 和单调性，所有充分大的 \(v-u\) 均有 \(f(v)\ge e^{-\eta}(f(u)-o_\eta(1))\)。先令 \(v\to\infty\)，再令 \(u\) 沿达到上极限的序列趋于无穷，最后使 \(\eta\downarrow0\)，即得结论。更一般地，第一步的归一误差可由最终非增、非负、在无穷远可积的函数控制。其等距级数的尾由积分比较控制。

如果允许实幂次 \(0<h<1\)，同一判据仍成立。两步均为负位移时，对正步长的绝对值使用 (2)，由较大的峰值 \(z\) 出发，把 \(z-v+\eta\) 从左逼近，终点即落在 \([v-\eta,v]\)。第二种步长的次数仍有统一上界，第一种步长的全部误差反向求和至多为 \(O((v-\eta)^{-\varepsilon})\)。先让 \(z\) 沿峰值趋于无穷，再令 \(v\to\infty\)，得相同结论。若一正一负，可用有限个第一步与一个第二步，组成新位移 \(ka+b\)，令其与 \(a\) 同号；比值 \((ka+b)/a\) 仍无理，新位移的归一误差仍是 \(o(1)\)。

## 周期容量需要保留多少点

令 \(h=1+\theta>1\)，\(Y=\lfloor X^h\rfloor\)。任选 \(m\in[X,2X)\cap\mathbb Z\)，取 \(K=\lfloor Y/m\rfloor\)。记 \(C_m(K)\) 为一期内最多可选的点数，要求整个 \(m\) 周期集避开不超过 \(Km\) 的正平方差。取 \(K\) 个完整周期，它们在 \([0,Km)\subset[0,Y)\) 内组成真实无平方差集，故
\[
 D(Y)\ge K C_m(K).
\]
因此，要得到误差预算 \(A_h(X)\)，只须每个充分大的 \(X\) 至少有一个这样的 \(m\) 满足
\[
 C_m(K)\ \ge\ \frac{D(X)^{1+\theta}}{K}\,e^{-A_h(X)}.                 \tag{3}
\]
第一种倍率可取 \(A_\lambda(X)=O(\log X/t^{1+\varepsilon})\)，第二种可取 \(A_\mu(X)=o(\log X)\)。每个尺度及倍率都允许更换周期。因为 \(K\asymp X^\theta\)，所需的保留比例 \(C_m(K)/D(X)\) 为 \(\asymp (D(X)/X)^\theta e^{-A_h(X)}\) 的门槛。它允许幂次损失。此前对大多数素数周期得到近无损保留，但已证的截断范围满足 \(\log(2K)\log\log(3K)=o(\log X)\)，不能取这里的固定正 \(\theta\)。以一个模数 \(Q\) 排除全部 \(km\) 更有有限障碍：若 \(Q\le K\)，仅 \(k=Q\) 已为模 \(Q\) 的零平方；若 \(Q>K\)，仅靠最重余类的平均值 \(D(X)/Q\) 与 (3) 的门槛相差至少 \(D(X)^\theta e^{-A_h(X)}\) 倍。[多数素数周期的估计](prime-period-hosts.md)

若要求 \(m\) 为奇素数，\(1\le K<m\) 时已有 \(C_m(K)\le(1+m^{-1/2})m/\sqrt K\)；\(K\ge m\) 则容量为零。记 \(\beta=\limsup\log_X D(X)\)。沿达到 \(\beta\) 的序列，(3) 与此上界相容的必要条件为
\[
 (1+\theta)\beta-\theta\le 1-\theta/2.
\]
用 Naslund 的全尺度下界 \(\gamma=0.7580758318008816\)，必要条件给出 \(\theta\le (1-\gamma)/(\gamma-1/2)=0.93741504778\ldots\)。若要求近无损保留 \(C_m(K)\ge D(X)X^{-o(1)}\)，相同上界早在 \(\theta>2(1-\gamma)=0.48384833639\ldots\) 就会排除它。这两个数只提供必要条件。尚无证明在剩下的固定正 \(\theta\) 范围内达到 (3)。[三角权谱上界](truncated-square-periods.md) · [Naslund，定理 1.1](https://hexagonmath.org/pdf/2610.00151v1#page=3)

## 单一倍率和临界误差的标量反例

下述模型取 \(F(1)=1\)，对整数 \(n>1\) 取 \(F(n)=\lceil f_0(n)\rceil\)，其中 \(f_0(x)=\exp((\log x)g(\log\log x))\)，\(f_0(1)=1\)。取 \(c=5/6\) 以及充分小的固定 \(d>0\)，让下述两例的 \(g+g'\) 在导数存在处都介于 \(0.77\) 和 \(1\) 之间。于是 \(f_0(x)\) 递增而 \(f_0(x)/x\) 递减，因为 \(d\log f_0/d\log x=g+g'\)。故 \(F\) 非降，取整数值，\(1\le F(n)\le n\)，且 \(F(n+m)\le F(n)+F(m)\)。后者由 \(f_0(n+m)/(n+m)\le\min(f_0(n)/n,f_0(m)/m)\) 并向上取整得到。固定实幂次 \(h>0\) 下，整数取整给对数等式增加的误差为 \(o(1)\)，因为 \(f_0(x)\to\infty\)，且其对数对 \(\log x\) 为一倍 Lipschitz。

* 只给定一个倍率 \(h\ne1\) 时，取 \(g(u)=c+d\sin(2\pi u/|\log h|)\)。精确有 \(f_0(x^h)=f_0(x)^h\)，而 \(\log_n F(n)\) 的上下极限仍是 \(c\pm d\)。
* 对全部固定 \(h>0\)，取 \(g(u)=c+d\sin(\log u)\)（\(u\ge1\)），在 \(u<1\) 时令 \(g=c\)。由 \(|g'(u)|\le d/u\) 得 \(|\log F(\lfloor X^h\rfloor)-h\log F(X)|=O_h(\log X/\log\log X)\)，同一个 \(F\) 的上下极限仍是 \(c\pm d\)。两例中均可在连续相位的极大、极小点取 \(x\)，再取最近的整数而保持所需极限。
* 更一般地，给定最终非增且趋零的正函数 \(\rho\)，若 \(\int_{u_0}^\infty\rho(v)\,dv=\infty\)，可取 \(g(u)=c+d\sin(\int_{u_0}^u\rho(v)\,dv)\)，并在 \(u<u_0\) 时令 \(g=c\)。这仍有两个不同的极限点。对每个固定正位移 \(b=\log h\)，实函数的归一误差为 \(O_h(\rho(u))\)；整数取整另加 \(O_h(e^{-u})\)。因此没有普遍理由把可积条件减为任意消失的误差，甚至 \(\rho(u)=1/(u\log u)\) 亦有反例。

这些反例满足区间容量的基本单调性和次可加性，但并没有在整数平方差图中实现。真实 \(D\) 的结论仍取决于 (1) 或 (3) 的算术输入。
