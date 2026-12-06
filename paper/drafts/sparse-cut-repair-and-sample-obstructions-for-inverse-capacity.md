# 逆容量多切口的稀疏修复与冲突见证

令 \(D(n)\) 为 \(I_n=[0,n)\cap\mathbb Z\) 的无正平方差容量，令 \(W_m=\min\{n:D(n)\ge m\}-1\) 为 \(m\) 点的最小跨度。将一份极值集按秩切开时，相邻切口名义间隙至少为对应的 \(W_m\)，各连续段的实际跨度不能是平方。此前将每种相邻平方之间的选择写成整数前缀差分约束，负圈给出该分支不可行的精确证书。下面估计这类证书在所有分支合起来时能给出的跨度增量，并比较稀疏内部样本与整块同时可行性。[逆容量的已有切口约束](inverse-capacity-span-and-square-endpoint-tests.md)

## 任意名义间隙可以一起修复

给定整数 \(K\ge1\)，以及名义位置 \(0=c_0<c_1<\cdots<c_K\)，相邻间隙均至少为 \(w\ge16K\)。令 \(T=2K\)。存在 \(a_0=0,a_1,\ldots,a_K\in I_T\)，使真实位置
\[
                         x_j=c_j+jT+a_j
\]
完全无正平方差。每个实际间隙比原间隙多 \(1\) 至 \(4K-1\)，总跨度比 \(c_K\) 多至多 \(2K^2+2K-1\)。

按 \(j\) 贪心选择 \(a_j\)。对每个已定 \(i<j\)，当 \(a_j\) 变化时，跨度 \(x_j-x_i\) 遍历一个长 \(T\) 的区间，其中每项至少为 \((j-i)w\)。在这个范围内，相邻平方的间距至少 \(2\sqrt{(j-i)w}\)，故最多排除 \(1+T/(2\sqrt{(j-i)w})\) 个候选。对全部 \(i<j\) 求和至多排除
\[
 j+\frac{T}{2\sqrt w}\sum_{h=1}^j h^{-1/2}
 \le j+T\sqrt{j/w}\le K+T/4<T
\]
个。任取一个未被排除的候选继续即可。相邻额外间距为 \(T+a_j-a_{j-1}\)，给出逐项和总和结论。

这保留了原名义布局中的**全部跨尺度跨度下界**。若给定任何重叠区间族的下界 \(c_j-c_i\ge w_{ij}\)，则 \(x_j-x_i\ge w_{ij}\)，因为附加偏移严格递增。对任意非负权重 \(\lambda_i\)，全平方排除约束下的最小加权额外间距至多 \((4K-1)\sum_i\lambda_i\)。因此将所有平方分支、任意跨度下界及正线性目标一起考虑时，仍存在低成本可行分支。特别地，令 \(c_j-c_{j-1}=W_{m+1}\) 且 \(K=o(W_{m+1})\)，切口本身可以在相对 \(o(1)\) 的跨度损失内全部实现。相同名义间隙下，切口约束不能迫使所需的乘积量级 \(W_{m+1}W_{K+1}\)。

## 每块任意指定的少量真实内点也可以共存

给定 \(K,b\ge1\)，各块宽 \(w_i\ge w\ge64K b^4\)，并给出任意真实无平方差的标记 \(B_i\subset I_{w_i}\)，每块至多 \(b\) 点。令 \(T=8K b^2+64 b^4\)。存在保持块顺序的整数平移，使这些标记的并真实无平方差，且各块完整位于跨度不超过
\[
                            \sum_i w_i+2KT
\]
的区间中。

依序放置块。第 \(j\) 块起点取前面所有名义宽度之和、再加 \(2T(j-1)\) 和一个在 \(I_T\) 中的偏移。给定一对来自旧块 \(i\) 和新块 \(j>i\) 的标记，它们的候选正差至少为 \((j-i-1)w+T\)。计数同上，相邻块的这一点对至多排除 \(1+\sqrt T/2\) 个新偏移，其他块的每对至多排除 \(1+T/(2\sqrt{(j-i-1)w})\) 个。每对块至多有 \(b^2\) 对标记，故总排除数至多
\[
              b^2\bigl(K+\sqrt T/2+T\sqrt{K/w}\bigr)
              \le T/8+T/16+T/8<T.
\]
选一个剩下的偏移。块内差不变，最后得到全部标记的真实相容布局。

**真实峰值上的差异。** 取 \(D(w)=w^{\beta+o(1)}\) 的上指数峰值序列，其中 \(\beta=\limsup\log D(w)/\log w<1\)。固定 \(\eta,\delta>0\) 且 \(\eta+4\delta<1\)，取 \(K=\lfloor w^\eta\rfloor\)、\(b=\lfloor w^\delta\rfloor\)，并预先固定 \(K\) 份任意真实宽 \(w\) 的极值模板。每份任挑至多 \(b\) 个内点，都能在 \(N=(1+o(1))Kw\) 内共同实现上述平方禁差。完整模板的名义占位为 \(K D(w)\)，相对地
\[
                 \frac{D(N)}{K D(w)}\le K^{\beta-1+o(1)}\to0.
\]
因此这里有实际整数布局和一个固定幂次的确切缺口。每次新指定标记都允许另选整组平移。这个量词可以通过所有独立运行的稀疏位置测试，仍不能推出一个共同的整块解。[严格幂上界原文](https://hexagonmath.org/pdf/2611.00293v1)

## 一张固定的样本表可以同时见证所有平移失败

反过来，可用真实容量缺额上界一张见证需要多少内点。固定 \(K\) 份宽 \(w\) 的真实模板，每份含 \(M\) 点，允许在 \(I_N\) 内平移全部模板。令 \(\Delta=KM-D(N)>0\)。对每种平移，按全部 \(KM\) 个标号点构图，边为真实平方差或重合。独立集由互异整数构成，故基数至多 \(D(N)\)。极大匹配的端点是点覆盖，每个平移的实际图因此有至少 \(\Delta/2\) 条端点不交的冲突。任选其中一个匹配。

对每个标号点独立以概率 \(p\) 标记。同一匹配中的边保留事件独立，某一平移没有保留冲突边的概率至多 \(e^{-p^2\Delta/2}\)。全部平移选择至多 \((2N+1)^K\) 种。只要 \(0<p\le1\) 且
\[
                             p^2\Delta\ge6K\log(2N+1),
\]
并合失败概率至多 \((2N+1)^{-2K}\)。每份模板的标记数为 \(\operatorname{Bin}(M,p)\)。对 \(2^X\) 应用 Markov 估计，以概率至少 \(1-(2K)^{-3}\) 有 \(X\le2pM+3\log_2(2K)\)。再对各块用并合界，存在**一张固定的样本表**，每块用 \(O(pM+\log(2K))\) 个点，并对所有实际平移均留下一条冲突边。

例如上一节的真实峰值有 \(\Delta\asymp KM\)，故每块 \(O(\sqrt{M\log N})\) 个标记足以证明整组平移无解。这个结论假定容量缺额并给出小见证。其逆否形式给出一个构造目标。设 \(6\log_2(2K)\le B\le M\)，并且对固定模板每块任取至多 \(B\) 个标记，都能放置成无冲突布局。这里仍要求每份原模板的整体位移落入 \(I_N\)，只在标记点上检查冲突。取 \(p=B/(4M)\)，上一段的大小上界为 \(B\)，因而可推出 \(KM-D(N)\ll KM^2\log(2N+1)/B^2\)。当前贪心只达到 \(B\ll(w/K)^{1/4}\)，而 \(\sqrt M\) 已大于 \(w^{0.379}\) 的常数倍。要从这个方向求得有用的跨尺度容量不等式，还需依靠真实稠密内点的互相位置。

## 有限整数复核

以下 Python 标准库代码独立生成名义切口及带内部标记的多块布局，并逐对检查平方差。对数尺度比较来自上面的证明。

```python
from itertools import combinations
from math import isqrt

def safe(a, b):
    d = abs(a - b)
    return d > 0 and isqrt(d) ** 2 != d

counts = []
for k in (2, 9, 40):
    gaps = [16 * k + j * j + j for j in range(k)]
    positions, nominal = [0], [0]
    t = 2 * k
    for j, gap in enumerate(gaps, 1):
        nominal.append(nominal[-1] + gap)
        x = next(nominal[j] + j * t + a for a in range(t)
                 if all(safe(nominal[j] + j * t + a, y) for y in positions))
        positions.append(x)
        assert 1 <= positions[-1] - positions[-2] - gap <= 4 * k - 1
    assert all(safe(x, y) for x, y in combinations(positions, 2))
    assert positions[-1] - nominal[-1] <= 2 * k * k + 2 * k - 1
    counts.append(len(positions))

for k, b in ((3, 2), (7, 3), (12, 3)):
    w = 64 * k * b ** 4
    t = 8 * k * b ** 2 + 64 * b ** 4
    points, nominal = [], 0
    for j in range(k):
        width = next(n for n in range(w + j, w + j + 100)
                     if safe(0, n - 1) and safe(2, n - 1))
        sample = (0, width - 1) if b == 2 else (0, 2, width - 1)
        start = next(nominal + 2 * j * t + a for a in range(t)
                     if all(safe(nominal + 2 * j * t + a + x, y)
                            for x in sample for y in points))
        points.extend(start + x for x in sample)
        nominal += width
    assert len(points) == k * b
    assert max(points) < nominal + 2 * k * t
    assert all(safe(x, y) for x, y in combinations(points, 2))
    counts.append(len(points))
print(counts)
```
