# 固定活度下双端平方空缺的正相关总量与长度分布

取固定 \(z>0\)。设 \(Z_n\) 是 \(I_n=[0,n)\cap\mathbb Z\) 上平方差图的硬核配分函数，\(L_n=\log Z_n,\ u_n=Z_{n+1}/Z_n-1\)。在中间区间 \(\{1,\ldots,t-1\}\) 的硬核测度中，\(E_t,F_t\) 分别表示避开端点 0、\(t\) 的全部平方邻点。记
\[
 p_t=\Pr(E_t)=\Pr(F_t)=u_{t-1}/z,\quad
 c_t=\mathbf1_{t\ {\rm 非平方}}\Pr(F_t\mid E_t),\quad
 K_t=zu_{t-1}c_t .
\]
真实递推为 \(u_t=u_{t-1}(1+zc_t)/(1+u_{t-1})\)。特别地，每到平方 \(t\) 都有 \(u_t=u_{t-1}/(1+u_{t-1})\)。下文的相关性结论都只在非平方 \(t\) 上计数。[端点计数恒等式](square-endpoint-reciprocity-and-activity-crossings.md) · [固定活度的共同去平方宿主](fixed-activity-simultaneous-square-neighborhood-voids.md)

## 每个大尺度都必须出现正相关

存在 \(c_z>0\)，使对每个充分大的 \(X\) 有
\[
\begin{split}
 \sum_{\substack{X<t\le25X\\t\ {\rm 非平方}}}
 [\Pr(F_t\mid E_t)-p_t]_+
 &\ \ge c_z L_X/\sqrt X,\\
 \sum_{\substack{X<t\le25X\\t\ {\rm 非平方}}}
 [\Pr(E_t\cap F_t)-p_t^2]_+
 &\ \ge c_z L_X^2/X^{3/2}.
\end{split} \tag{1}
\]
因条件概率优势最多为 1，第一式特别给出至少 \(c_zL_X/\sqrt X\) 个严格正相关长度。第二式的下界趋于无穷。这里用到 \(L_X\ge D(X)\log(1+z)\gg_z X^{0.758076425}\)，其指数严格大于 \(3/4\)。第一式只需要压强具有大于 \(1/2\) 的固定下界指数。[真实容量的全尺度放大](nested-interval-amplification.md)

**证明。** 在 \([X,25X]\) 内取第一个平方 \(a\) 与最后一个平方 \(b\)。令 \(M=L_b-L_a\)。因 \(L_{25X}\ge10 L_X\)、逐步增量至多 \(\log(1+z)\)，删去两侧共 \(O(\sqrt X)\) 个位置以后仍有 \(M\gg_z L_X\)。把 \([a,b)\) 按相邻平方分成 \([j^2,(j+1)^2)\)，共有 \(O(\sqrt X)\) 段，每段至多 \(O(\sqrt X)\) 个整数。令 \(m_j\) 为该段 \(u_t\) 的最大值，\(v_j=u_{(j+1)^2-1}\)，则
\[
 M=\sum_{a\le t<b}\log(1+u_t)\ll\sqrt X\sum_j m_j,\qquad 0<v_j\le m_j\le z .
\]
从取得峰值的位置走到右边平方处，终值为 \(v_j/(1+v_j)\le m_j/(1+m_j)\)。因此这一段所付的 \(\log u\) 总下降至少为 \(\log(1+m_j)\gg_z m_j\)，而 \(u\) 的总下降至少为 \(m_j^2/(1+m_j)\gg_z m_j^2\)。各段所用的增量不重叠。由 Cauchy 不等式，\(\sum_j m_j^2\gg M^2/X^{3/2}\)。

正、负变差之差由两端的函数值决定。真递推还给出 \(z/(1+zt)\le u_t\le z\)，所以两个端点对 \(\log u\) 的影响为 \(O_z(\log X)\)，对 \(u\) 的影响为 \(O_z(1)\)。这两项都被相应的增长下界吸收。平方处只有下降。在非平方处，
\[
 \log u_t-\log u_{t-1}=\log(1+z\Pr(F_t\mid E_t))-\log(1+zp_t),
 \qquad
 u_t-u_{t-1}=\frac{z^2\big(\Pr(E_t\cap F_t)-p_t^2\big)}{1+u_{t-1}} .
\]
取正部并使用 \(0\le p_t,c_t\le1\) 即得 (1)。这个证明不能给出非平方负相关长度的类似渐近下界，因为强制下降本身发生在平方处。

## 同时适合双端的长度不能挤在少数短区间

仍取 \(\delta=L_X/(100X)\)，令
\[
   G_X=\{X<t\le25X:\ K_t>\delta(u_{t-1}+\delta)\}.
\]
每个 \(t\in G_X\) 都是非平方，同时有 \(\Pr(E_t\cap F_t)>\delta^2/z^2\)、\(\Pr(F_t\mid E_t)>\delta/z\)。更强的是，\(G_X\) 上存在一个概率测度 \(\nu_X\)，使每个长 \(1\le H\le X\) 的整数区间 \(J\) 同时满足
\[
           \nu_X(J)\ll_z \frac{L_H}{L_X}
                   \ll_z (H/X)^{\log_{25}10}.                        \tag{2}
\]
因此覆盖全部好长度至少需要 \(\gg_z L_X/L_H\) 个长度 \(H\) 的区间。它们中也有 \(\gg_z L_X/L_H\) 个两两间距至少为 \(H\) 的整数：取极大分离集，其长 \(2H\) 邻域覆盖 \(G_X\)，再用 \(L_{2H}\le2L_H\)（当 \(2H>X\) 时下界只是常数）。

在好长度取质量 \(w_t=\log(1+zc_t)\)。之前的精确望远镜等式给出
\[
 \sum_{X<t\le25X}\log\left(1+\frac{K_t+\delta u_{t-1}}{u_{t-1}+\delta}\right)
 = L_{25X}-L_X+\log\frac{u_{25X}+\delta}{u_X+\delta}.
\]
右端至少为 \(9L_X-O_z(\log X)\)。坏点每项至多 \(2\delta\)，共贡献至多 \(48X\delta\)。好点上 \(zc_t=K_t/u_{t-1}>\delta\)，相应项至多 \(\log(1+zc_t+\delta)\le2w_t\)。于是这批好点上的总质量 \(\gg_z L_X\)。

令 \(\widehat Z_n\) 为 \([1,n]\) 去掉正平方位置后的真实配分函数，则 \(w_t=\log(\widehat Z_t/\widehat Z_{t-1})\)，其中此等式也可用于全部长度上的同一表达式。对任意长 \(H\) 区间取和，不计左前缀与该段的跨边，给出 \(\widehat Z_{s+H}\le\widehat Z_s Z_H\)，故任一该段的总质量至多 \(L_H\)。把好点上的质量归一化即得第一界。第二界由模 25 的十份独立复制迭代而得。同一概率测度适用于所有 \(H,J\)。这个估计和 (1) 计量的长度集合可以不同。[端点望远镜与十份复制](fixed-activity-simultaneous-square-neighborhood-voids.md)

## 即使平方邻域不相交，相关符号仍可相反

取 \(t=3,7,15\)。三者均为 \(3\bmod4\)，故不能表示为两平方之和，两端的平方邻域不相交。令 \(B_t=Z_{t+1}Z_{t-1}-Z_t^2\)，则对非平方 \(t\)，\(B_t=z^2Z_{t-1}^2(\Pr(E_t\cap F_t)-p_t^2)\)。完整区间的整数多项式给出
\[
 B_3=-z^4,\quad B_7=z^4(2z-1)(z+1)^2,\quad
 B_{15}=z^5(16+179z+790z^2+1783z^3+2322z^4+1838z^5+882z^6+238z^7+28z^8).
\]
所以在每个固定活度上，3 与 15 的符号都相反。长度 7 单独在 \(z=1/2\) 改变符号。以下直接按真实整数平方边穷举。

~~~python
from math import isqrt
from itertools import combinations

def partition(n):
    counts = [0] * (n + 1)
    for size in range(n + 1):
        for word in combinations(range(n), size):
            if all(isqrt(y-x)**2 != y-x for x,y in combinations(word, 2)):
                counts[size] += 1
    return counts

def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            out[i+j] += v*w
    return out

for t, first, coeff in [(3, 4, [-1]), (7, 4, [-1,0,3,2]),
                        (15, 5, [16,179,790,1783,2322,1838,882,238,28])]:
    a = mul(partition(t-1), partition(t+1))
    b = mul(partition(t), partition(t))
    polynomial = [x-y for x,y in zip(a,b)]
    assert polynomial == [0]*first + coeff + [0]*(len(polynomial)-first-len(coeff))
~~~

## 只保留固定活度的数值递推仍可振荡

下面构造正实数数组，供检验只用端点递推与压力增长的推论。对任一固定 \(z>0\)，它能复制任意长的真实有限前缀。其后仍满足所有平方处的精确回落、所有非平方处 \(K_t>0\)、\(0\le K_t\le zu_{t-1}\)、\(0<u_t\le z\)，以及充分大尺度上的 \(L_{25n}\ge10L_n\) 与压力次可加性。两端的联合负对数概率也满足上文所引的平均量级 \(O_z(L_X/\sqrt X)\)。可是 \(\liminf\log L_n/\log n=0.79\)，\(\limsup\log L_n/\log n=0.81\)，且对每个充分大的 \(X\)，前面的 \(G_X\) 全部集中在 \(t\equiv3\bmod4\)。

取 \(F(x)=x^{0.8+0.01\cos(\log\log x)}\)。写 \(s=\log\log x,\ E(s)=0.8+0.01(\cos s-\sin s)\)，则
\[
 F'(x)=E(s)F(x)/x,\qquad
 F''(x)=F(x)x^{-2}\big[E(s)^2-E(s)+E'(s)/\log x\big].
\]
因此 \(0.78<E<0.82\)，\(F'\) 最终正且趋零，\(F''<0,\ F''/(F')^2\to0\)。先保留真实数据至一个充分大的 \(n_0\)，可令 \(u_{n_0}\le z/2\)：否则 \(L_n\) 最终至少线性增长，与 \(D(n)=o(n)\) 和 \(\sum_{i\le D(n)}\binom ni z^i=\exp(o(n))\) 矛盾。此后指定 \(\widehat L_t=\log\widehat Z_t\) 的增量
\[
 \widehat L_t-\widehat L_{t-1}=
 \begin{cases}
    F(t)-F(t-4),&t\equiv3\pmod4,\\
    \exp(-t^{1/5}),&t\text{ 非平方且 }t\not\equiv3\pmod4,\\
    0,&t\text{ 为平方}.
 \end{cases}
\]
主项按步长 4 望远镜；次项可和且 \(F'\to0\)，故 \(\widehat L_n=F(n)+C+o(1)\)。始终置 \(Z_0=1,\ Z_{n+1}=Z_n+z\widehat Z_n\)，与初始真实数据相容。令 \(a_t=\widehat Z_t/\widehat Z_{t-1}-1\)，\(u_n=z\widehat Z_n/Z_n,\ K_t=a_tu_{t-1}\)。直接相除就得到所需递推。取 \(n_0\) 足够大使以后 \(0\le a_t\le z/2\)，则归纳保持 \(u_t\le z/2\)。于是尾部的 \(p_t=u_{t-1}/z\le1/2\)，每个非平方处取联合概率 \(K_t/z^2\)，在平方处取 \(p_t^2\)，逐个长度都是边际概率为 \(p_t,p_t\) 的合法二事件数表。平方处该联合概率不影响 \(K_t=0\) 的定义。

由于 \((e^F/F')'=e^F(1-F''/(F')^2)\sim e^F\)，积分比较给 \(\int^n e^{F(x)}dx\sim e^{F(n)}/F'(n)\)。\(F'\to0\) 还使积分和整数和渐近相等。因此
\[
 Z_n\sim z\, e^{C+F(n)}/F'(n),\qquad u_n\sim F'(n),\qquad L_n=F(n)+O_z(\log n).
\]
由 \(E>0.78\) 得 \(F(25n)\ge25^{0.78}F(n)>10F(n)\)。对 \(n\ge m\to\infty\) 用单调的 \(F'\) 得
\[
 L_{n+m}-L_n\le(1+o_{m\to\infty}(1))\,mF'(m)
   \le(0.82+o(1))F(m)<L_m.
\]
有界的 \(m\ge1\) 也因 \(u_n\to0\) 而对充分大 \(n\) 成立。去平方前缀的局部比较同样保留：由 \(\widehat L_n=F(n)+C+o(1)\)、\(F\) 最终凹、以及 \(L_H-F(H)\to+\infty\)，有 \(\widehat L_{s+H}-\widehat L_s\le L_H\) 对充分大的 \(s,H\) 成立。具体地，若 \(s,H\) 都大，把短者乘较长者处的 \(F'\) 控制 \(F(s+H)-F(\max(s,H))\)，至多为短者的 \(0.82 F(\min(s,H))\)。若任一参数固定，则由 \(F'\to0\) 或 \(L_H-F(H)\to\infty\) 处理。

对非平方 \(t\not\equiv3\bmod4\)，有 \(a_t\asymp e^{-t^{1/5}}\)，而 \(u_{t-1}\asymp F(t)/t\)，所以联合负对数至多 \(O_z(t^{1/5}+\log t)\)。在余类 3 中 \(a_t\asymp F'(t)\)，给出 \(O_z(\log t)\)；在平方处用上面规定的 \(p_t^2\) 同样如此。以上均为 \(O_z(L_X/\sqrt X)\) 对 \(X\le t\le 2X\) 的量级。另一方面，好长度要求 \(a_t>\delta\)，故全部非 3 余类的尾部长度都无法达到阈值。具有上述压力增长和递推的数组自动满足 (1)、(2) 中相应的数值结论。

这组二事件数表只在一个活度上构造，未赋予全部长度共同的真实平方差图配置、全部活度上的独立多项式系数或任意多指定位置的联合分布。它排除的是从所列固定活度数值条件单独推导增长指数存在或余类均分。要获得这些更强的算术结论，仍须使用真实图上的进一步兼容条件。
