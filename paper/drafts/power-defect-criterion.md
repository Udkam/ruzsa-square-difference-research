# 平方尺度的可积亏损与一条立方轨道

记 \(D(n)\) 为 \(\{0,\ldots,n-1\}\) 中无正平方差集的最大点数，\([z]_+=\max(z,0)\)。以下是关于真实 \(D\) 的充分判据。两项算术假设是否成立仍待证明。证明只用到 \(1\le D(n)\le n\)、单调性，以及按连续区间分段得到的 \(D(n+m)\le D(n)+D(m)\)。所有对数均为自然对数，\(\log_2 x=\log x/\log 2\)。[Ruzsa 的原问题](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf)

**定理。** 设
\[
 S=\sum_{n\ge2}\frac{[2\log D(n)-\log D(n^2)]_+}{n(\log n)^2}<\infty.   \tag{1}
\]
令 \(u(t)=\log D(\lfloor e^t\rfloor)/t\)，\(t>0\)。存在连续的一周期函数 \(H:\mathbb R\to[0,1]\)，使得
\[
 \sup_{1\le x\le2}|u(2^k x)-H(\log_2 x)|\ \longrightarrow\ 0.
                                                                         \tag{2}
\]
特别地，对全部整数 \(n\to\infty\)，有 \(\log_n D(n)=H(\log_2\log n)+o(1)\)。再取 \(N_j=2^{3^j}\)。若
\[
 c_j:=\frac{[3\log D(N_j)-\log D(N_j^3)]_+}{\log N_j}\longrightarrow0,  \tag{3}
\]
则 \(H\) 为常数，Ruzsa 所问的极限存在。在 (1) 下，甚至只需 \(\liminf_{J\to\infty}J^{-1}\sum_{j=0}^{J-1}c_j=0\)。

## 整数平方与连续对数尺度

写 \(B(t)=\log D(\lfloor e^t\rfloor)\)。对 \(t\in[\log n,\log(n+1))\)、\(n\ge2\)，有
\[
 B(t)=\log D(n),\qquad 0\le B(2t)-\log D(n^2)\le\log2.
\]
因为 \(n^2\le\lfloor e^{2t}\rfloor\le n^2+2n\le2n^2\)，上界由分段得到。且 \(\int_{\log n}^{\log(n+1)}dt/t^2\) 与 \(1/(n(\log n)^2)\) 相差至多固定倍数。函数 \(z\mapsto[z]_+\) 是一倍 Lipschitz，\(\int_{\log2}^\infty dt/t^2<\infty\)，所以 (1) 等价于
\[
 \int_1^\infty [u(t)-u(2t)]_+\,\frac{dt}{t}
  =\frac12\int_1^\infty [2B(t)-B(2t)]_+\,\frac{dt}{t^2}<\infty.          \tag{4}
\]
对 \(0<s\le t\)，分成长度 \(\lfloor e^s\rfloor\) 的小段给出
\(0\le B(t)-B(s)\le\log\lceil\lfloor e^t\rfloor/\lfloor e^s\rfloor\rceil
\le t-s+\log4\)。因 \(0\le u(s)\le1\)，可写成
\[
 |u(t)-u(s)|\le\frac{t-s+\log4}{t}.                                    \tag{5}
\]

## 各相位的极限与一致收敛

在 \(1\le x\le2\) 置 \(v_k(x)=u(2^kx)\)，以 \(dx/x\) 积分。(4) 按 \(t=2^kx\) 分层恰给出 \(\sum_{k\ge0}\int[v_k-v_{k+1}]_+\,dx/x<\infty\)。正向增量与反向增量之差在 \(k\) 上望远镜相消，且 \(0\le v_k\le1\)。因此
\[
 \sum_{k\ge0}\int_1^2 |v_{k+1}-v_k|\,dx/x<\infty .
\]
这也说明 (1) 中若把正部分换成绝对值，可积条件等价。对几乎每个 \(x\)，数列 \(v_k(x)\) 的总变差有限，故收敛。

这些收敛点在 \([1,2]\) 稠密。由 (5)，对 \(1\le x\le y\le2\)，有 \(|v_k(y)-v_k(x)|\le(y-x)/y+2^{-k}\log4\)。在收敛点中取任意精度的有限网，先使各网点的数列同时为 Cauchy，再用上式控制网点之间的振幅。因此 \(v_k\) 在闭区间上一致收敛到连续函数 \(V\)。其中 \(V(2)=V(1)\)，因为 \(v_k(2)=v_{k+1}(1)\)。令 \(H(\theta)=V(2^\theta)\) 于 \(0\le\theta\le1\)，再作周期延拓，得到 (2)。

## 立方轨道消除周期振荡

令 \(\alpha=\log_2 3\)、\(\theta_j=\log_2(\log2)+j\alpha\bmod1\)。注意 \(N_j^3=N_{j+1}\)。由 (2) 对全部相位的一致性，
\[
 c_j=3[H(\theta_j)-H(\theta_j+\alpha)]_+ + o(1).
\]
\(\alpha\) 无理，否则有两个正整数次幂 \(2^a=3^b\)。其圆周旋转的每条正向轨道都稠密。因此 (3) 蕴含 \(H(\theta)\le H(\theta+\alpha)\) 对每个 \(\theta\) 成立。两边的周期积分相同，连续性遂给出处处相等；再用轨道稠密性知 \(H\) 为常数。

平均值版本也成立。若上述正部函数在某点非零，它在一个开弧上有正下界。该弧的所有非负反向平移覆盖圆周，紧致性给出一个有限子覆盖，故轨道访问该弧的间隔有统一上界。于是 \(c_j\) 的 Cesàro 平均有严格正的下极限，与假定矛盾。

## 满足区间增长基本约束的两个反例

以下构造的是标量函数，不主张它们由某个禁差族实现。两例都取
\[
 F(n)=\left\lceil f(n)/4\right\rceil,\qquad
 f(x)=\exp(L(\log x))\quad(x\ge1),\qquad L(0)=0 .
\]
下面的 \(L\) 都满足 \(0.77<L'(t)<1\) 对 \(t>0\) 成立。因此 \(F\) 是非降正整数函数，\(F(n)\le n\)，且 \(f(x)/x\) 非增。由
\(f(x+y)/(x+y)\le\min(f(x)/x,f(y)/y)\) 得 \(f(x+y)\le f(x)+f(y)\)，向上取整仍给 \(F(n+m)\le F(n)+F(m)\)。积分导数下界又给 \(f(nm)\ge n^{0.77}f(m)\)；由 \(f(m)\ge1\)，有 \(F(nm)\ge n^{0.77}F(m)/5\)。两例的 \(\log F(n)\) 与 \(L(\log n)\) 均相差 \(O(1)\)。

**例一。** 令 \(\theta_0=\log_2(\log2)\)，取
\[
 L(t)=t\left(\frac56-\frac1{200}\cos(2\pi(\log_2t-\theta_0))\right)
 \qquad(t>0).
\]
导数与 \(5/6\) 相差至多 \((1+2\pi/\log2)/200<5/6-0.77\)。恰有 \(L(2t)=2L(t)\)，故 \(f(n^2)=f(n)^2\)。对任意实数 \(x\ge1\) 有 \(\lceil x^2/4\rceil\ge\lceil x/4\rceil^2\)。事实上若 \(r=\lceil x/4\rceil\ge2\)，则 \(x^2/4>4(r-1)^2\ge r^2\)；\(r=1\) 直接成立。于是 \(F(n^2)\ge F(n)^2\) 对每个 \(n\) 成立，(1) 的和恰为零。其指数却有非恒定的周期轮廓。甚至若把立方测试放到 \(n=2^{2^j}\) 上，所有这些点的相位都为 \(\theta_0\)，即轮廓的最小值；立方后的相位值严格较大，故这条轨道上负亏损最终恒为零。定理中的 \(2^{3^j}\) 扫过全部相位这一性质在此可见。

**例二。** 取
\[
 L(t)=t\left(\frac56+\frac1{200}\sin(\log\log(e+t))\right).
\]
因为 \(t/((e+t)\log(e+t))\le1\)，导数与 \(5/6\) 相差至多 \(2/200\)。对每个固定整数 \(k\ge2\)，有 \(\log\log(e+kt)-\log\log(e+t)=O_k(1/\log t)\)。所以沿全部整数 \(n\to\infty\)，
\[
 \frac{|k\log F(n)-\log F(n^k)|}{\log n}\longrightarrow0.
\]
但相位 \(\log\log(e+t)\) 连续趋于无穷，依次选取正弦值为 \(1\) 和 \(-1\) 的两列 \(t\)，再将 \(e^t\) 取最近整数，可知 \(\log_n F(n)\) 的上下极限分别为 \(5/6\pm1/200\)。这个例子满足 (3)，甚至满足每个固定幂次的双向归一亏损趋零。由定理反推，其平方负亏损在 (1) 的权重下必然发散。
