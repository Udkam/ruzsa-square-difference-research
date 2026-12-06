# 在两倍截断根附近，以固定比例把周期解提升到所有尺度

记 \(D(N)\) 为 \([0,N)\cap\mathbb Z\) 内无正平方差集的最大点数。设 \(H,t\) 是正整数，非空的 \(B\subseteq\mathbb Z/t\mathbb Z\) 满足 \(B+t\mathbb Z\) 避开 \(1^2,\ldots,H^2\) 这些整数距离。选定 \(0<c<1\)。如果
\[
             0<t-2H\le c\sqrt t ,
\]
则 \(B\) 内存在子集 \(S\)，满足
\[
      |S|\ge \frac{1-c^2}{4}|B|,\qquad
      (S-S)\cap \{z^2\bmod t:z\in\mathbb Z\}\subseteq\{0\}.       \tag{1}
\]
所选比例对 \(H,t,B\) 一致。若 \(4\mid t\) 且 \(t\le4H\)，则可以直接取 \(S=B\)。已有的短周期论证在 \(t\le2H+1\) 时覆盖所有根；逐一删除剩余平方边只能在 \(t-2H=H^{o(1)}\) 的范围内直接保证指数损失趋零。[截断平方差的周期密度](truncated-square-periods.md)

## 截断上限与半周期之间的根

若不同元素的某个有向差是非零模平方，取该平方的一个根，换号后可写成 \(z\in[1,\lfloor t/2\rfloor]\)。若 \(z\le H\)，周期性就把该模差变成原集合中的实际整数差 \(z^2\)，与假设矛盾。因此只需处理 \(z>H\)。令 \(\Delta=t-2H\)，以 \(\|u\|_t=\min_{a\in\mathbb Z}|u-at|\) 表示模 \(t\) 的圆周距离。

对奇数 \(t\)，写 \(z=(t-s)/2\)，其中 \(0<s<\Delta\) 为奇数。有
\[
      z^2\equiv (s^2+jt)/4\pmod t,\qquad
      j=\begin{cases}3,&t\equiv1\pmod4,\\1,&t\equiv3\pmod4.\end{cases}
\]
此处右边的分子被 \(4\) 整除。若 \(t\equiv1\bmod4\)，该整数落在 \(3t/4\) 与 \((3+c^2)t/4\) 之间，故其圆周距离至少为 \((1-c^2)t/4\)。若 \(t\equiv3\bmod4\)，它落在 \(t/4\) 与 \((1+c^2)t/4\) 之间，圆周距离至少为 \(t/4\)。后一种情形甚至可放宽为 \(\Delta\le C\sqrt t\)，其中 \(C<\sqrt3\) 固定；此时距离下界为 \(t\min(1,3-C^2)/4\)。

对 \(t\equiv2\bmod4\)，写 \(z=t/2-s\)，其中 \(0\le s<\Delta/2\)。此时 \(z^2\equiv t/2+s^2\bmod t\)。条件 \(\Delta\le C\sqrt t,\ C<\sqrt2\) 给出 \(\|z^2\|_t\ge(2-C^2)t/4\)。若 \(4\mid t\)，则 \(z\) 与 \(z+t/2\) 的平方模 \(t\) 相同。再利用换号，任一非零模平方均有 \(1\le z\le t/4\) 的根，这就证明该情形的完整保留结论。

令 \(\lambda=(1-c^2)/4\)。随机平移一个含 \(\lceil\lambda t\rceil\) 个连续剩余类的圆上区间。取 \(S\) 为它与 \(B\) 的交集，则期望点数至少为 \(\lambda|B|\)。同一区间内两点的差在圆上距零至多 \(\lceil\lambda t\rceil-1<\lambda t\)。上一段排除了所有新出现的有向平方，原来已检测的平方则由 \(B\) 的截断条件排除。由此得到 (1)，并且可以对一个给定的最优周期解原位取子集。

## 可迭代的整数区间下界

写 \(\kappa=\prod_{p^a\parallel t}p^{\lceil a/2\rceil}\) 与 \(Q=\kappa^2\)。因为 \(B\) 非空且周期为 \(t\)，有 \(\kappa>H\)，否则同一类的两点即可相距 \(\kappa^2\)。令 \(A\) 为 \(S\) 在模 \(Q\) 中的全部提升，则 \(|A|=(Q/t)|S|\)。若两个不同提升相差模 \(Q\) 平方，先模 \(t\) 归约，由 (1) 知它们模 \(t\) 相等。平方根必须被 \(\kappa\) 整除，故差模 \(Q\) 为零，与两提升不同矛盾。于是对任意 \(M\ge1,j\ge0\)，
\[
       D(Q^jM)\ \ge\ ((Q/t)|S|)^jD(M)\
       \ge\bigl(\lambda Q\,|B|/t\bigr)^jD(M).                  \tag{2}
\]
最低不同数位在模 \(Q\) 时排除平方；若所有这些低位相同，则用 \(Q\) 为平方，回到输入集合的无平方差性。这个论证适用于任何达到 \(D(M)\) 的输入。[有限平方进位拼接](../../MathlibResearch/SquareBlocks.lean)

设 \(\alpha^+,\alpha^-\) 分别为 \(\log D(N)/\log N\) 的上、下极限。若一列 \(H\to\infty\) 实现 \(\log D(H^2)/(2\log H)\to\alpha^+\)，并且在上述范围内能选到截断周期解，满足
\[
           \frac{|B|}{t}\ \ge\ \frac{D(H^2)}{H^2}\,H^{-o(1)},
\]
则 \(\alpha^-=\alpha^+\)。确实，对每个固定的周期证书，(2) 及 \(D\) 单调性把所有大 \(N\) 的下指数限制在
\[
              \alpha^-\ \ge\ 1+\frac{\log(\lambda |B|/t)}{2\log\kappa}.
\]
利用 \(H<\kappa\le t=O(H)\) 即得结论。这一推论仍以相应周期的有限密度为假设。已知的 \(2H^2\) 周期保留一半最优密度，长度超出了 (1) 的范围。[周期长度与有限密度](truncated-square-periods.md)

最后给出无需构造最优集合的小规模复核。它直接测试所有相关根的圆周距离，以及四整除时的完整根覆盖。证书中的 \(c=1/2\)，第一条距离下界即为 \(3t/16\)。

~~~python
for t in range(4, 501):
    squares = {z*z % t for z in range(t)}
    if t % 4 == 0:
        assert squares == {z*z % t for z in range(t//4 + 1)}
    for H in range(1, (t+1)//2):
        gap = t - 2*H
        if gap <= 0 or 4*gap**2 > t or t % 4 == 0:
            continue
        for z in range(H+1, t//2+1):
            d = z*z % t
            assert 16*min(d, t-d) >= 3*t
~~~
