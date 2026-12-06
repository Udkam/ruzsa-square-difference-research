# 重叠平方纤维的自适应素数例外集

设 \(D(n)\) 为 \([0,n)\cap\mathbb Z\) 的无正平方差容量，\(b=\limsup_n\log D(n)/\log n\)，\(1/2<b<1\)。固定整数 \(k\ge2\) 及 \(1\le r<d<2k\)。取 \(P,N\to\infty\) 满足 \(P^{4k}\asymp N\)，令
\[
L=\left\lceil N/P^{2r}\right\rceil,\qquad U=\left\lceil N/P^{2d}\right\rceil.
\]
只假设中间尺度沿上指数，亦即 \(D(L)=L^{b+o(1)}\)。此条件可实现，例如从任意上指数序列 \(L\) 先选 \(P\asymp L^{1/(4k-2r)}\) 再取 \(N=LP^{2r}\)。不要求外尺度 \(N\) 预先达到上指数。

取同一份 \(E\subset [0,N)\cap\mathbb Z\)，非空且无正平方差。给任意 \(d\) 个不同的素数 \(p_1,\ldots,p_d\in[P,2P)\)，对每个 \(r\) 元指标组 \(J\) 定义
\[
q_J=\prod_{j\in J}p_j,\qquad C_J=D\left(\left\lceil N/q_J^2\right\rceil\right),\qquad
m_J(x)=|\{y\in E:y\equiv x\pmod{q_J^2}\}|.
\]
联合矩为 \(\Phi_{\mathbf p}(E)=|E|^{-1}\sum_{x\in E}\prod_{|J|=r}m_J(x)/C_J\)。三个重叠根 \(p_1p_2,p_2p_3,p_3p_1\) 对应 \(d=3,r=2\)。[重叠纤维的 Finner 容量不等式及三路提取](overlapping-root-finner-capacity.md)

**定理。** 若 \(u=P^{-o(1)}\) 且 \(0<u\le1\)，所有满足 \(\Phi_{\mathbf p}(E)\ge u\) 的素数组，其全部素数轴的并集至多有
\[
                        P^{2(1-b)+o(1)}                              \tag{1}
\]
个元素。可在看完 \(E\) 后从完整素数带中挑选任意多组见证，界对其并集成立。更定量地，记
\[
\tau=\frac{d-1}{d-r},\quad \alpha=\frac{r}{d-r},\quad B=\tau+2+\frac{\alpha}{k}.
\]
若 \(u\ge P^{-s}\)，其中 \(s\) 为满足 \(s(\tau+1)<2(1-b)\) 的固定非负数，则并集大小至多 \(P^{2(1-b)+o(1)}u^{-B}\)。指数误差一致于 \(E\) 和素数选择。对于三路循环及 \(k=2\)，该界为 \(P^{2(1-b)+o(1)}u^{-5}\)，即 \(N^{(1-b)/4+o(1)}u^{-5}\)。

定理量词允许 \(E\) 随尺度任意变化，其中包括所有真精确极值。每一份 \(E\) 各自有一张小例外表。试图为某个尺度构造一份见证时，仍可能需要这张表中的一个特殊素数组。

## 从大联合矩约束每一个单素数轴

写 \(S=|E|\)、\(C=D(L)\)、\(m=D(U)\)，以及 \(J_0=\binom dr\)。区间分块给每个 \(C_J\asymp_r C\)。整个 \(d\) 坐标的每格点数至多 \(m\)，因为其公差是平方，除去公差后仍为真合法集。Finner 不等式取权重 \(1/\binom{d-1}{r-1}\) 给
\[
\Phi_{\mathbf p}(E)\ll_{d,r}m S^{d/r-1}/C^{d/r}.                     \tag{2}
\]
因此一旦有一组达到 \(u\)，即有 \(S\gg_{d,r}u^\alpha C^{d/(d-r)}m^{-\alpha}\)。在上指数中间尺度下，这给 \(S\ge u^\alpha N^{b-o(1)}\)，由 \(L^d/U^r\asymp N^{d-r}\) 可见；上界始终为 \(S\le D(N)\le N^{b+o(1)}\)。

若此组 \(\Phi_{\mathbf p}(E)\ge u\)，设 \(z=(u/2J_0)\min_J C_J\)。迭代删去当前点数在 \((0,z)\) 内的 \(r\) 坐标纤维，直至没有这样的纤维。固定一个被删过的纤维，其原点数为 \(f\)。本次删去不到 \(z\) 个原点，每点原始的联合乘积至多 \(f/C_J\)，所以本次原始总乘积损失不超过 \(zf/C_J\)。每个方向中各被删纤维的原始点数之和至多 \(S\)。累加所有方向得到总损失至多 \(uS/2\)。留下的实际点集 \(E'\) 至少有 \(uS/2\) 点，每个非空 \(r\) 纤维均至少有 \(z\) 点。

固定其中一个素数 \(p_i\) 及一个非空的 \(p_i^2\) 余类。该类含 \(S_a\) 个 \(E'\) 点。对均匀选出的其中一点，记其余 \(d-1\) 个余类坐标为 \(Y\)。由于每个完整格至多 \(m\) 点，\(H(Y)\ge\log(S_a/m)\)。若 \(r>1\)，每个 \(r-1\) 元子集 \(K\) 的投影熵 \(H(Y_K)\le\log(S_a/z)\)，因为每个非空对应的 \(r\) 纤维内至少有 \(z\) 个等概率点。对全部此类 \(K\) 使用 Shearer 不等式，得
\[
\log(S_a/m)\le \frac{d-1}{r-1}\log(S_a/z),\qquad
S_a\ge z^\tau m^{1-\tau}.                                            \tag{3}
\]
Shearer 不等式可直接逐坐标用熵链法则和条件减少熵证明，因为每一坐标在等数的 \(K\) 中出现。若 \(r=1\)，式 (3) 就是单坐标纤维本身至少有 \(z\) 点。[Chung–Graham–Frankl–Shearer 原文](https://mathweb.ucsd.edu/~ronspubs/86_03_intersection.pdf)

所以该轴存在一组余类 \(X_{p_i}\) 含至少 \(uS/2\) 个原 \(E\) 点，且
\[
             |X_{p_i}|\ll_{d,r}
                  \frac{S m^{\tau-1}}{u^\tau C^\tau}.                \tag{4}
\]
这里的余类来自该轴所选见证保留的 \(E'\)。对并集中的不同素数可各选自己的一组见证。无需同一组保留点、同一候选模板，或在素数选择前预定余类。

## 在真整数区间上控制整张例外表

设有 \(T\) 个素数满足上述必要条件，各固定任意符合 (4) 的一份余类表。令 \(\delta=C_{d,r}S m^{\tau-1}/(u^\tau C^\tau P^2)\) 取足够大的常数倍，使 \(\delta_p=|X_p|/p^2\le\delta\)。当 \(\delta\le u/4\)，用
\[
v_p(x)=1_{x\bmod p^2\in X_p}-\delta_p,\qquad F(x)=\sum_pv_p(x).
\]
在均匀 \(E\) 上有 \(\mathbb E_E F\ge Tu/4\)。在所有 \(p^2\) 的共同形式周期上，\(v_p\) 独立且均值为零。展开 \(F^{2k}\) 后，只保留出现次数至少二的素数。某一素数出现 \(\ell\ge2\) 次时，\(|\mathbb E v_p^\ell|\le2\delta\)。按不同素数个数从一到 \(k\) 分类，得到
\[
\mathbb M F^{2k}\ll_k T\delta+(T\delta)^k .
\]
展开 \(F^k\) 的 Fourier 频率，合并相同频率后，每个既约分母至多 \((2P)^{2k}\)，所以相邻频率的循环距离至少 \((2P)^{-4k}\)。将对偶大筛用于 \(F^k\) 在长度 \(N\) 的真实区间上的采样，再用共同周期的 Parseval 恒等式和在 \(E\) 上的 Jensen 不等式，得到
\[
S(Tu/4)^{2k}\ll_k \bigl(N+(2P)^{4k}\bigr)
                  \bigl(T\delta+(T\delta)^k\bigr).                  \tag{5}
\]
共同形式周期用来计算系数平方和，采样区间里未将不同素数当作独立。所有余类表都来自同一个实际 \(E\)，但表的选择可随素数任意变化。[Montgomery–Vaughan 对偶大筛](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

令 \(G=N+(2P)^{4k}\)。若 \(T>0\)，由 (5) 在 \(T\delta\ge1\) 及 \(T\delta<1\) 两种情形分别解得
\[
T\ll_k\max\left\{(G/S)^{1/k}\delta u^{-2},\
             \bigl((G/S)\delta u^{-2k}\bigr)^{1/(2k-1)}\right\}.       \tag{6}
\]
式 (4)–(6) 是有限估计，保留了真实的 \(D(U)\)。在本定理尺度上，\(G/S\le P^{4k(1-b)+o(1)}u^{-\alpha}\)，且
\(\delta\le P^{-2(1-b)+o(1)}u^{-\tau}\)。若 \(s(\tau+1)<2(1-b)\)，便有 \(\delta\le u/4\)。代入 (6)，两项的 \(P\) 主幂都恰是 \(2(1-b)\)，而第二项的 \(u\) 亏损不超过第一项。得所述界。

尤其在 \(u=P^{-o(1)}\) 时，素数带按大小排序，去掉这张例外表会留下长度至少为 \(P^{2b-1-o(1)}\) 的连续素数下标段，其中每个素数都无法成为任何达到 \(u\) 的见证轴。对 \(k=2,d=3,r=2\)，此前可用全二坐标 Fourier 预算判定典型根对稀薄。这里额外控制的是所有极端三路组在坐标轴上的投影，从而控制不随机、看完同一输入才决定的选轴。结论尚未排除该输入有一个特殊三角，也没有给出在真峰值上存在亚幂损失见证的下界。[典型 CRT 熵和两素数的 Fourier 预算](high-order-crt-entropy-of-actual-square-peaks.md)

## 有限复算

以下标准库代码使用真实无平方差 CRT 布局核查迭代删薄和式 (3)。各完整格使用从 \(I_V\) 穷举所得的真极值种子，故完整格的统一上限是真实 \(D(V)\)。中间余类上限使用实际最大占位加一个可选单位，测试有限不等式本身。另在真实公共周期上枚举素数余类指示，精确复核居中矩的乘积展开。代码通过 137 组布局与方向阶数组合、1,448 项单轴余类下界、6 次实际删纤维及 96 项居中矩恒等式。

```python
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt, prod
from random import Random

rng = Random(23)


def legal(data):
    return all(isqrt(y - x)**2 != y - x for x, y in combinations(sorted(data), 2))


def fixture(primes, width, coordinates, use):
    mods = [p**2 for p in primes]
    period = prod(mods)
    coeffs = [(period // m) * pow(period // m, -1, m) for m in mods]
    seed = max((a for k in range(width + 1) for a in combinations(range(width), k)
                if legal(a)), key=len)
    rows = []
    for coords in coordinates:
        residue = sum(p * x * c for p, x, c in zip(primes, coords, coeffs)) % period
        rows.extend((residue + period * z, coords) for z in seed if use(coords, z, seed))
    assert legal(x for x, _ in rows)
    return rows, len(seed)


def check_peeling(rows, axes, r, cap, slack):
    directions = list(combinations(range(axes), r))
    def label(coords, direction):
        return tuple(coords[i] for i in direction)
    counts = [Counter(label(c, j) for _, c in rows) for j in directions]
    limits = [max(fibre.values()) + slack() for fibre in counts]
    weight = {x: prod(Fraction(fibre[label(c, j)], limit)
                      for j, fibre, limit in zip(directions, counts, limits))
              for x, c in rows}
    u = sum(weight.values()) / len(rows)
    threshold = u * min(limits) / (2 * len(directions))
    keep = list(rows)
    deleted = 0
    while True:
        before = len(keep)
        for direction in directions:
            masses = Counter(label(c, direction) for _, c in keep)
            small = {row for row, size in masses.items() if size < threshold}
            deleted += len(small)
            keep = [(x, c) for x, c in keep if label(c, direction) not in small]
        if len(keep) == before:
            break
    assert sum(weight[x] for x, _ in keep) >= u * len(rows) / 2
    checked = 0
    for i in range(axes):
        masses = Counter(c[i] for _, c in keep)
        assert all(s ** (axes - r) * cap ** (r - 1) >= threshold ** (axes - 1)
                   for s in masses.values())
        checked += len(masses)
    return checked, deleted


cases = checked = deleted = moment_cases = 0
for axes in range(3, 6):
    for index in range(15):
        rows, cap = fixture(
            (3, 5, 7, 11, 13)[:axes], 2 + index % 7,
            product(*(range(2 + (index + i) % 2) for i in range(axes))),
            lambda c, z, a: rng.randrange(10) < (3 if 2 in c else 9),
        )
        for r in range(1, axes):
            test, steps = check_peeling(rows, axes, r, cap, lambda: rng.randrange(2))
            cases, checked, deleted = cases + 1, checked + test, deleted + steps

rows, cap = fixture((7, 11, 13), 6,
                    list(product(range(5), repeat=3)) + [(5, 0, 0), (0, 5, 0), (0, 0, 5)],
                    lambda c, z, a: max(c) < 5 or z == a[0])
for r in (1, 2):
    test, steps = check_peeling(rows, 3, r, cap, lambda: 0)
    cases, checked, deleted = cases + 1, checked + test, deleted + steps
assert deleted > 0

mods = (9, 25, 49)
period = prod(mods)
for _ in range(24):
    sets = [set(rng.sample(range(m), rng.randrange(1, 7))) for m in mods]
    deltas = [Fraction(len(a), m) for a, m in zip(sets, mods)]
    law = Counter(tuple(x % m in a for m, a in zip(mods, sets)) for x in range(period))
    for degree in (4, 6, 8, 10):
        direct = sum(count * sum(i - d for i, d in zip(bits, deltas))**degree
                     for bits, count in law.items()) / period
        moments = [Fraction(1)] + [Fraction(0)] * degree
        for d in deltas:
            local = [d*(1-d)**j + (1-d)*(-d)**j for j in range(degree + 1)]
            moments = [sum(comb(j, h)*moments[j-h]*local[h] for h in range(j + 1))
                       for j in range(degree + 1)]
        assert direct == moments[degree]
        moment_cases += 1
print(cases, checked, deleted, moment_cases)
```
