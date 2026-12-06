# 循环平方纤维见证的角区间局部化

设 \(\mathcal M=\prod_{i=1}^3 m_i\)、\(m_i=p_i^2\)，其中 \(p_i\ge2\) 两两互素，令 \(q_i^2=\mathcal M/m_i\)。给 \(x\in I_N=[0,N)\cap\mathbb Z\)，取重标号 \(a_i(x)\in[0,m_i)\cap\mathbb Z\) 满足 \(a_i(x)q_i^2\equiv x\pmod{m_i}\)。因此 \(x/\mathcal M\) 的小数部分为 \(\{\sum_i a_i(x)/m_i\}\)。固定另外两个坐标的方向 \(i\) 行，恰是一条模 \(q_i^2\) 纤维。记 \(M_i=D(\lceil N/q_i^2\rceil)\)。对非空真无平方差集 \(E\subseteq I_N\)，令 \(S=|E|\)，\(f_i(x)=|E\cap(x+q_i^2\mathbb Z)|\) 及
\[
u=\Phi(E)=S^{-1}\sum_{x\in E}\prod_i f_i(x)/M_i.
\]
这里 \(M_i\) 也可换为对输入已知的行占位上界。重标号保持完整格与各方向行的成员。[循环纤维容量](overlapping-root-finner-capacity.md) · [物理 CRT 进位](physical-crt-cuts-at-square-capacity-jumps.md)

## 同时把三个坐标限制在窄角区间

给任意正整数 \(K_1,K_2,K_3\)，记 \(K=K_1K_2K_3\)。把第 \(i\) 轴分成 \(K_i\) 个等长半开角区间，即 \(a_i/m_i\in[j/K_i,(j+1)/K_i)\)。则存在一份 \(E_0\subseteq E\) 和一个角盒，\(E_0\) 全落在该盒，且
\[
|E_0|\ge\frac{uS}{4K},\qquad
\text{每条非空方向 \(i\) 行有至少 }\frac{uM_i}{36K_i}\text{ 点}.
\tag{1}
\]
特别地 \(\Phi(E_0)\ge u^3/(36^3K)\)。这里各归一化分母是同一组 \(M_i\)，实际点集仍位于原区间。

先在整个 \(E\) 上迭代删去任何当前点数低于 \(d_i=uM_i/6\) 的非空方向 \(i\) 行。固定一次删除，若所删行在原输入有 \(f\) 个点，则每个被删点的原归一化乘积至多 \(f/M_i\)。此次删除损失的原总乘积至多 \(d_if/M_i\)。每条原行至多被选一次，同方向原行的原点数之和为 \(S\)。三方向加起来，损失至多 \(uS/2\)。剩余集 \(E'\) 有 \(S'\ge uS/2\) 个点，因为每个原乘积至多一，且每条非空 \(i\) 行至少有 \(d_i\) 点。

按角盒把 \(E'\) 分片。方向 \(i\) 的一条非空原行固定另外两坐标，所以至多分成 \(K_i\) 个局部行。现在在各盒内独立迭代删除任何当前点数低于 \(d_i/(6K_i)\) 的非空局部 \(i\) 行。方向 \(i\) 的原行至多 \(S'/d_i\) 条，每个局部行至多被选择一次，所以这一方向删除的总点数至多 \(S'/6\)。全部盒合计留下至少 \(S'/2\) 个点，选择最大的盒得到 (1)。任一保留点现在真实地拥有三条大行，所以联合矩的下界立即成立。

式 (1) 是同一真输入上的局部化。任意固定方向的背景相位
\[
t_i=\left\{\sum_{j\neq i}a_j/m_j\right\}
\]
全落在长度至多 \(\min\{1,\sum_{j\neq i}1/K_j\}\) 的一个圆周弧内。这适用于实际点、非空行以及任意用这些行上的实际点形成的星形计数。即使一组三轴在真输入上产生亚幂阈值的高矩，整个见证类也不可能有相位近均匀的必要性质。

## 平移到指定角盒并消去进位

再假设
\[
 \frac{uM_i}{36K_i}\ \ge\ 2\left\lceil\frac{m_i}{K_i}\right\rceil
 \qquad(i=1,2,3).
\tag{2}
\]
给任意实数 \(\beta_i\ge0\)，使 \(\beta_i+1/K_i+1/m_i\le1\)。则存在另一份真无平方差集 \(E_1\subseteq I_N\)，每一轴落在
\[
[\beta_i,\ \beta_i+1/K_i+1/m_i),
\]
且
\[
|E_1|\ge\frac{uS}{8K}, \qquad
\text{每条非空方向 \(i\) 行有至少 }\frac{uM_i}{72K_i}\text{ 点},
\qquad \Phi(E_1)\ge\frac{u^3}{72^3K}.
\tag{3}
\]
为证明，令 \(J_i=[r_i/K_i,(r_i+1)/K_i)\) 为 (1) 选中的三个桶。取整数位移 \(\sigma_i=\lceil m_i(\beta_i-r_i/K_i)\rceil\bmod m_i\)，使 \(J_i+\sigma_i/m_i\) 模一后落进所求区间。由 CRT，存在一个 \(\tau\in[0,\mathcal M)\cap\mathbb Z\)，使所有 \(a_i(x+\tau)\equiv a_i(x)+\sigma_i\pmod{m_i}\)。把 \(E_0\) 统一平移 \(\tau\)，再删去超出 \(I_N\) 的点。平移保持真平方差条件。被删点原先位于长度 \(\tau<\mathcal M\) 的右端区间，每个完整 CRT 格至多删一点。每条方向 \(i\) 行在所选盒内只含至多 \(\lceil m_i/K_i\rceil\) 个格。因此由 (2)，每条原非空行在裁边后至少还剩半数，有 (3)。

当 \(\sum_i(\beta_i+1/K_i+1/m_i)<1\) 时，所有保留点都可写成确实无进位的普通整数等式
\[
x=\ell\mathcal M+\sum_i q_i^2a_i(x).
\tag{4}
\]
尤其取 \(\beta_i=1/8\) 且 \(K_i,m_i\) 充分大，背景相位都在靠近 \(1/4\) 的小弧内。同一方向行中的任意有符号点差，在除去该方向的平方步长后，恒等于 \(m_ih+(b-a)\)，背景对这一进位值没有选择权。平移产生的商层变化可随完整格而异，证明不要求任意两格使用同一个商集。

## 与峰值尺度的关系

在 \(p_i\asymp P\)、\(N\asymp P^8\)、\(D(L)=L^{b+o(1)}\)、\(L\asymp P^4\) 的中间峰值尺度上，\(M_i=P^{4b+o(1)}\)。假如已有见证 \(u=P^{-o(1)}\)，可取任意趋于无穷而且本身亚幂的 \(K_i\)。因 \(b>1/2\)，式 (2) 成立。由循环 Finner 上界与 \(D(U)\le U^{b+o(1)}\)、\(U\asymp P^2\)，原见证有 \(S\ge N^{b-o(1)}\)，故裁边后的无进位见证仍有 \(N^{b-o(1)}\) 个点，归一化矩仍为 \(P^{-o(1)}\)。

如果三个坐标中只想限制一枚，可以让另外两轴 \(K_i=1\)。式 (1) 仍给出局部行下界。若用多项式量级的桶去收缩相位，下界按 \(K\) 支付相应的多项式代价。

亚幂精度下的见证存在问题可归约到单个无进位角盒，并仍允许格内任意商集。该归约在已有见证时保留点数指数。怎样在精确极值集或 \(1-o(1)\) 容量比例下取得相同的局部化，仍有待研究。当前需要定量控制这个线性物理布局上的真正跨层平方差。若试图以背景相位分布作为所有见证的必要条件，无条件的全圆混合在这一精度下已经被 (1)–(4) 排除。

## 有限核验

下列标准库检查采用实际整数点，行占位分母使用可直接核验的原输入行最大值，因此核验的是允许已知上界的有限形式。32 个小样本逐对检查真平方差。57,346 点的大样本逐点检验从安全余类和四进制 \(\{0,2\}\) 商集所得的表示。不同格以某个素数的奇赋值隔离，同格用商坐标首个相异四进制数位的奇二赋值隔离。大样本在全局删除、局部删除及右端裁边三个阶段各删除了一个点。对保留结果还直接核对无进位物理等式。

```python
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod
from random import Random


def ceil(value):
    return -((-value.numerator) // value.denominator)


def crt_data(primes):
    mods = tuple(p*p for p in primes)
    total = prod(mods)
    steps = tuple(total // m for m in mods)
    inverses = tuple(pow(step, -1, m) for step, m in zip(steps, mods))
    return mods, total, steps, inverses


def delete_small(points, keys, thresholds):
    rows = defaultdict(set)
    for x in points:
        for key in keys[x]:
            rows[key].add(x)
    queue = deque(key for key, row in rows.items()
                  if len(row) < thresholds[key[0]])
    live = set(points)
    while queue:
        key = queue.popleft()
        if not 0 < len(rows[key]) < thresholds[key[0]]:
            continue
        for x in tuple(rows[key]):
            live.remove(x)
            for affected in keys[x]:
                rows[affected].remove(x)
                if 0 < len(rows[affected]) < thresholds[affected[0]]:
                    queue.append(affected)
    return live


def case(primes, splits, beta, data, clip):
    mods, total, steps, inverses = crt_data(primes)
    points = {layer*total + sum(a*s for a, s in zip(coords, steps)) % total
              for layer, coords in data}
    assert len(points) == len(data)
    for i, p in enumerate(primes):
        assert len({coords[i] % p for _, coords in data}) == 1
    for layer in {layer for layer, _ in data}:
        while layer:
            assert layer % 4 in (0, 2)
            layer //= 4
    if len(points) < 100:
        assert all(isqrt(y-x)**2 != y-x for x, y in combinations(sorted(points), 2))
    n = max(points)+1

    def coordinates(x):
        return tuple((x*inv) % m for inv, m in zip(inverses, mods))

    def row_key(coords, i):
        return i, coords[:i]+coords[i+1:]

    coords = {x: coordinates(x) for x in points}
    keys = {x: tuple(row_key(a, i) for i in range(3)) for x, a in coords.items()}
    counts = Counter(k for ks in keys.values() for k in ks)
    caps = tuple(max(value for key, value in counts.items() if key[0] == i)
                 for i in range(3))

    def moment(xs):
        lookup = {x: tuple(row_key(coordinates(x), i) for i in range(3)) for x in xs}
        row_counts = Counter(k for ks in lookup.values() for k in ks)
        value = sum(prod(row_counts[key] for key in ks) for ks in lookup.values())
        return Fraction(value, len(xs)*prod(caps)), row_counts

    u, _ = moment(points)
    global_cuts = tuple(u*cap/6 for cap in caps)
    core = delete_small(points, keys, global_cuts)
    assert len(core) >= u*len(points)/2
    buckets = {x: tuple(a*k//m for a, k, m in zip(coords[x], splits, mods)) for x in core}
    local_keys = {x: tuple((i, buckets[x], keys[x][i][1]) for i in range(3)) for x in core}
    local_cuts = tuple(cut/(6*k) for cut, k in zip(global_cuts, splits))
    local = delete_small(core, local_keys, local_cuts)
    assert len(local) >= len(core)/2
    boxes = defaultdict(set)
    for x in local:
        boxes[buckets[x]].add(x)
    selected = max(boxes, key=lambda box: (len(boxes[box]), box))
    witness = boxes[selected]
    assert len(witness) >= u*len(points)/(4*prod(splits))
    val, row_counts = moment(witness)
    assert val >= u**3/(36**3*prod(splits))
    assert all(count >= local_cuts[key[0]] for key, count in row_counts.items())
    removed = 0
    if clip:
        assert all(cut >= 2*((m+k-1)//k) for cut, m, k in zip(local_cuts, mods, splits))
        shifts = tuple(ceil(m*(b-Fraction(a,k))) % m
                       for m,b,a,k in zip(mods,beta,selected,splits))
        tau = sum(step*s for step,s in zip(steps,shifts)) % total
        translated = {x+tau for x in witness if x+tau < n}
        removed = len(witness)-len(translated)
        assert len(translated) >= len(witness)/2
        for x in translated:
            a = coordinates(x)
            assert all(b <= Fraction(t,m) < b+Fraction(1,k)+Fraction(1,m)
                       for b,t,m,k in zip(beta,a,mods,splits))
            assert x == total*(x//total) + sum(t*s for t,s in zip(a,steps))
        val2, rows2 = moment(translated)
        assert val2 >= u**3/(72**3*prod(splits))
        assert all(count >= local_cuts[key[0]]/2 for key,count in rows2.items())
    return len(points)-len(core), len(core)-len(local), removed


rng = Random(137)
for j in range(32):
    ps = (2, 3, 5)
    alphabets = [tuple(p*i + (j+i0) % p for i in range(p)) for i0,p in enumerate(ps)]
    raw = [(v,a) for v,a in product((0,2,8),product(*alphabets)) if rng.randrange(4)]
    result = case(ps,(2+j%3,2+(2*j)%5,3+j%5),
                  (Fraction(0),)*3,raw,False)
    assert result[2] == 0

ps = (5,7,11)
starts = tuple((p*p+5)//6 for p in ps)
seed = [2*sum((v >> i & 1)*4**i for i in range(13)) for v in range(2**13)]
main = list(product(*(tuple(s+p*i for i in range(2)) for p,s in zip(ps,starts))))
large = [(v,a) for a in main for v in (seed if a != main[0] else seed[:1])]
large.append((0,(starts[0]+2*ps[0],starts[1],starts[2])))
global_removed, local_removed, clipped = case(
    ps,(8,12,16),(Fraction(1,16),)*3,large,True)
assert min(global_removed,local_removed,clipped) >= 1
print("32 small actual layouts and one large carry-free recentering",
      global_removed, local_removed, clipped)
```
