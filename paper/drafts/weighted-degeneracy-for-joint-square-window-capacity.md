# 平方差窗口的逐窗联合保留界

写 \(I_h=[0,h)\cap\mathbb Z\)，以 \(D(h)\) 表示其中的最大无正平方差点数。设 \(J_i=a_i+I_H\) 为两两不交的窗口，\(E_i\subset I_H\) 是任意预先指定的精确极值模板，\(M=D(H)\)。若给定与各窗不交的无平方差背景 \(A\)，令 \(f_i\) 为 \(J_i\) 中与 \(A\) 至少有一条平方边的点数。无背景时取 \(f_i=0\)。

令 \(b_{ij}\) 为 \(J_i\) 的一个点与 \(J_j\) 中最多能有的平方边数。对等长窗有 \(b_{ij}=b_{ji}\)。把两窗分别用低位 \(u,v\in I_H\) 编号，平方边由 \(|a_j-a_i+v-u|\) 决定。将 \((u,v)\) 替换为 \((H-1-v,H-1-u)\) 保持这一差值，因而最大行度等于最大列度。窗口层的带权退化度及背景负担统一计为
\[
 \Lambda=\max_{\varnothing\ne S\subseteq[k]}\min_{i\in S}
   \left(f_i+M\sum_{j\in S\setminus\{i\}} b_{ij}\right).
\]

**命题。** 对任意整数 \(1\le T\le H\)，可以把每份 \(E_i\) 整体右移少于 \(T\) 个单位，在 \(J_i\) 内留下 \(F_i\)，使 \(A\cup\bigcup_iF_i\) **真实无平方差**，且每一窗同时满足
\[
                         |F_i|\ge M-D(T)-\frac{D(T)}{T}\Lambda.       \tag{1}
\]
若 \(\Lambda=0\)，各窗可全部取满。若 \(1\le\Lambda\le H\)，取 \(T=\Lambda\)。由全尺度放大 \(D(T)/D(H)\ll (T/H)^\gamma\)，可把每一窗的相对损失同时压到 \(O((\Lambda/H)^\gamma)\)，其中 \(\gamma=0.75807627\)。[全尺度放大](nested-interval-amplification.md)

**证明。** 在尚未排序的顶点中取 \(f_i+M\sum_jb_{ij}\) 最小者，置于最后一个尚未占用的顺序位置，然后删去该顶点。反向所得顺序中，每窗的 \(f_i+M\sum_{j<i}b_{ij}\) 均不超过 \(\Lambda\)。反过来，在任一顺序中取达到 \(\Lambda\) 的诱导子图的最后一个顶点，其所有同子图邻点都已在前。因此 \(\Lambda\) 正是任一顺序能达到的最大逐窗负担的最小值。

沿该顺序装填。当前第 \(i\) 窗的负担来自固定背景和已选各窗。在 \(J_i\) 中被它们共同禁用的不同位置至多有 \(f_i+M\sum_{j<i} b_{ij}\)，因为每份已选模板最多有 \(M\) 点。先裁去 \(E_i\) 的最后 \(T-1\) 个低位中的点，至多损失 \(D(T)\)。均匀选一个右移量 \(s\in I_T\)。每个固定禁用位置被新模板命中的概率至多 \(D(T)/T\)，因为可命中它的原低位落在长度为 \(T\) 的整数区间。依次扫描所有 \(T\) 个位移，选一个命中数不超过期望的位移，删去其中命中的点。所有已选窗口和背景均可保留原位。这证明了 (1)。\(\square\)

**适用范围。** 若各窗最近点距离至少 \(cH^2\)，则 \(b_{ij}=O_c(1)\)；长度 \(H\) 的整数差区间只包含常数个这样远的平方。因此无背景时 \(k=o(H/D(H))\) 足够保证每窗保留 \((1-o(1))D(H)\)，统一适用于这些窗的实际位置。若只有少量窗对可能相连，\(k\) 可以更大。例如星形的平方邻接在各非零权重为一时有 \(\Lambda=M\)，与叶窗数无关。在两个长 \(H\) 窗起点相差 \(q^2\) 或 \(q^2+q\)、\(q\ge H\) 的情形，前者只有低位相同的匹配边，后者没有跨窗边。因此两种联合容量的差至多 \(O(D(H)(D(H)/H)^\gamma)=o(D(H))\)。这和 \(H=8\) 时的精确容量七与八一致。[八点窗的真实差异](global-third-moment-capacity.md)

逐行选短移位并计物理邻点的论证已在[远区间的逐行短移位](short-shifts-between-distant-blocks.md)式 (1) 给出。这里保留那一步，新增按带权诱导子图优化顺序、加入固定背景的逐窗禁用负担，并用实际尺度密度 \(D(H)/H\) 优化移位长度。此前[多窗联合容量](multiwindow-square-costs-and-simultaneous-capacity.md)已表明，即使各窗单独近满，连续平铺或较大的平方伸缩布局仍可产生按固定幂下降的联合容量。

连续平铺还直接超出本命题可给出小损失的范围。将 \(I_N\) 平铺成等长窗且 \(N\ge 32H\)。取任一窗中的任一点，朝较远的区间端点至少有 \(\lfloor\sqrt{(N-1)/2}\rfloor\) 个平方邻点。同窗内至多有 \(2\lfloor\sqrt H\rfloor\) 个。因此每窗对全部其余窗的加权度都为 \(\Omega(\sqrt N)\)，有 \(\Lambda\gg M\sqrt N\)。由全尺度放大得 \(M\gg H^\gamma\)，故 \(\Lambda/H\gg H^{\gamma-1/2}\)。原增长指数的极限仍待解决。

## 有限复核

以下 Python 标准库代码可复算四十八组窗口、背景与移位预算搭配。模板用精确递归求解，每条实际边用整数平方根核对，式 (1) 乘以 \(T\) 后用整数比较。

```python
from functools import cache
from itertools import combinations
from math import isqrt

def edge(a, b):
    d = abs(a - b)
    return d > 0 and isqrt(d) ** 2 == d

def optimum(h):
    masks = [sum(1 << j for j in range(h) if edge(i, j)) for i in range(h)]

    @cache
    def choose(mask):
        if mask == 0:
            return ()
        bit = mask & -mask
        i = bit.bit_length() - 1
        rest = mask ^ bit
        return max(choose(rest), (i,) + choose(rest & ~masks[i]), key=len)

    return choose((1 << h) - 1)

checks = 0
for h in (8, 12, 16, 20):
    q = 4 * h
    template = optimum(h)
    m = len(template)
    for starts in ((0, q*q, 4*q*q), (0, q*q, q*q + q, 4*q*q + 2)):
        windows = [range(a, a + h) for a in starts]
        k = len(windows)
        weights = [[max(sum(edge(x, y) for y in windows[j]) for x in windows[i])
                    if i != j else 0 for j in range(k)] for i in range(k)]
        assert all(weights[i][j] == weights[j][i] for i in range(k) for j in range(k))
        for background in ((), (-5, -2)):
            initial = [sum(any(edge(y, x) for x in background) for y in w) for w in windows]
            active = set(range(k))
            reverse_order, load = [], 0
            while active:
                costs = {i: initial[i] + m * sum(weights[i][j] for j in active)
                         for i in active}
                i = min(costs, key=lambda j: (costs[j], j))
                load = max(load, costs[i])
                reverse_order.append(i)
                active.remove(i)
            exact_load = max(min(initial[i] + m * sum(weights[i][j] for j in group)
                                 for i in group)
                             for size in range(1, k + 1)
                             for group in combinations(range(k), size))
            assert load == exact_load
            for t in (1, h // 2, h):
                dt = len(optimum(t))
                placed = list(background)
                for i in reversed(reverse_order):
                    kept = max(([starts[i] + a + s for a in template
                                 if a <= h - t and not any(edge(starts[i] + a + s, x)
                                                            for x in placed)]
                                for s in range(t)), key=len)
                    assert all(y in windows[i] for y in kept)
                    assert t * len(kept) >= t * (m - dt) - dt * load
                    placed.extend(kept)
                assert not any(edge(x, y) for i, x in enumerate(placed) for y in placed[:i])
                checks += 1
assert checks == 48
print(checks)
```
