# 同一批失败宽度可以搬到真实容量平台上

写 \(D(n)\) 为 \([0,n)\cap\mathbb Z\) 的无正平方差容量，\(b=\limsup \log D(n)/\log n<1\)。使用两个已知输入，即 \(b<1\)，以及存在 \(\gamma>0,c>0\) 使 \(D(ta)\ge c t^\gamma D(a)\) 对所有正整数 \(t,a\) 成立。[严格幂次上界，定理 1.1](https://hexagonmath.org/pdf/2611.00293v1) · [一致放大](nested-interval-amplification.md)

固定 \(0<\lambda<1\) 和 \(0<\epsilon<\lambda(1-b)\)。设 \(L=2^j\)、\(H=\lfloor L^\lambda\rfloor\)、\(W=\lfloor L^\epsilon\rfloor\)。令 \(\mathcal K_j\) 为任意一族非负整数宽度，最大宽度 \(k_*=o(j)\)。设 \(P=2^{k_*}\)。考虑满足
\[
                 L\le n<L+H,\qquad P\mid n
\]
的整数 \(n\)，因此 \(2^{\pm k}n\) 对每个 \(k\in\mathcal K_j\) 都是整数。对其中比例 \(1-o(1)\) 的 \(n\)，所有以下等式同时成立：
\[
 D(s-W)=D(s+W),\qquad s\in\{n\}\cup\{2^{-k}n,2^k n:k\in\mathcal K_j\}.       \tag{1}
\]

事实上，一个长度 \(B\) 的整数范围内的跳点数至多 \(D(B)\)。容量每次至多跳一，由次可加性给该界。对任一固定映射 \(n\mapsto s\)，沿上述等差候选族它是严格递增的整数映射，像的直径至多 \(PH\)。如果式 (1) 对某候选失败，必有一个跳点落在 \((s-W,s+W]\)。每个跳点至多排除 \(2W+1\) 个候选。所有映射合起来排除至多
\[
 O\big((1+|\mathcal K_j|)(W+1)D(PH+2W+3)\big)
                    \ \le\ L^{\epsilon+\lambda b+o(1)}
\]
个候选。候选总数为 \(L^{\lambda-o(1)}\)，所以排除比例趋零。这里同时保留所有宽度的精确整数中心，比只找一对相邻平台要求更多。原有局部平台估计可见[容量平台上的精确平移](plateau-translates-and-old-prefix-nonidentifiability.md)。

**原容量比的精度。** 对每个这样的候选和所有 \(k\in\mathcal K_j\)，设 \(s_0=2^{\pm k}L\) 或 \(L\)。由区间分割，
\[
            0\le D(s)-D(s_0)\le D(s-s_0)
                       \ll D(s_0)(H/L)^\gamma .
\]
最后一步对 \(s>s_0\) 取 \(t=\lfloor s_0/(s-s_0)\rfloor\) 应用一致放大，对 \(s=s_0\) 直接成立。于是
\[
 \frac{D(n)^2}{D(2^{-k}n)D(2^k n)}
 =
 \frac{D(L)^2}{D(2^{-k}L)D(2^k L)}
 \big(1+O(L^{-\gamma(1-\lambda)})\big)                    \tag{2}
\]
对全宽度表一致成立。如果在原中心每档比值都大于 \(2C\)，那么上述附近平台中心每档仍大于 \(C\)。[高点至低谷的全宽度失败中心](sparse-root-occupancy-along-dyadic-crossings.md)

**可同时使用完美有向匹配。** 取任一平台长度 \(s\) 及任一份真极值集 \(A\subset I_s\)。由于 \(D(s+h)=D(s)\) 对所有 \(1\le h\le W\) 成立，\(A\) 和 \(A+h\) 的两层平方冲突图对每个 \(h\) 都有完美匹配。任意亚幂模数的全部正平移代表最终都在 \([1,W]\) 内。因此，应用[实际有向路径覆盖约束](directed-class-path-covers-at-exact-square-shifts.md)时，可以在同一全宽失败中心的每个端点测试全部亚幂模相位，且不需要支付容量增量 \(\Delta_h\)。要排除该中心，还需由这些完美匹配或路径覆盖得到与式 (2) 矛盾的容量比较。
