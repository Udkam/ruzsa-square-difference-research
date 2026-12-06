# CRT 盒中与进位无关的平方冲突是稀疏的

记 \(D(n)\) 为 \([0,n)\cap\mathbb Z\) 的无正平方差容量。设三条轴的模数为 \(m_i=p_i^2\)，根 \(p_i\ge2\) 两两互素，\(M=m_1m_2m_3\)。写 \(N=MU\)。允许每个 CRT 格采用任意商层集合，允许空格。以下把同时适用于两种可能进位的真平方差投影到格坐标，并估计只排除这类冲突能保留多少三路联合矩。[物理 CRT 切口与原跨层禁对](physical-crt-cuts-at-square-capacity-jumps.md)

## 所有两种进位都产生平方差的格对

取两枚不同的格标签 \(\mathbf a,\mathbf b\)，设 \(S\) 为它们相异的轴，\(K_S=\prod_{i\in S}m_i\)。固定其余轴的共同背景。用 \(R_S(\mathbf a)/K_S=\{\sum_{i\in S}a_i/m_i\}\) 定义化约后的标签，类似定义 \(R_S(\mathbf b)\)。重排端点使 \(d=R_S(\mathbf b)-R_S(\mathbf a)>0\)。两点的商层差为 \(h\) 时，实际有符号差除去平方因子 \(M/K_S\) 后，只能为
\[
                     K_Sh+d \quad\text{或}\quad K_S(h-1)+d.
\tag{1}
\]
事实上，共同背景给两个分数加上同一个旋转量，两个取整值的差只能为零或一。式 (1) 中的两个值均非零，且它们相差 \(K_S\)。

因此，两种进位的差都为正平方的绝对值，当且仅当是以下两类表示之一。

- 两项同号时 \(K_S=x^2-y^2\)，\(x>y>0\)。则 \(d\bmod K_S\) 落在 \(\{\pm x^2\}\bmod K_S\)。
- 两项异号时 \(K_S=x^2+y^2\)，\(x,y>0\)。则 \(d\bmod K_S\) 落在 \(\{x^2,y^2\}\bmod K_S\)。

反过来，这些表示各给一个整数 \(h\)，使式 (1) 的两个值都是平方的绝对值。给定商层范围时，只有可用 \(h\) 落在该范围的表示才产生实际冲突。以下为统一处理任意高度，保留全部这些格对。这样得到一个无向图 \(G\)，顶点为 CRT 格，在图中相邻的两个格被视为不许同时使用。该图多删了部分冲突高度不在范围之内的格对，也多删了同一格对在其他无冲突高度上的配置。

**度数界。** 若三条轴的根为互异素数，则 \(G\) 的最大度数至多 \(52\)，与 \(U\) 无关。更一般地，对两两互素的任意整数根，
\[
               \deg_{\max}(G)\le 3\sum_{\varnothing\ne S\subset\{1,2,3\}}\tau(K_S)^2
                                  =M^{o(1)}.                    \tag{2}
\]

先固定初始格和非空的 \(S\)。CRT 表明 \(R_S(\mathbf b)\bmod K_S\) 决定变化的全部格标签。因此只需数可能的差余类。若 \(p_i\) 为素数且该轴变化，那么 \(p_i^2\nmid d\)。两类表示中若 \(p_i\mid x\)，方程即迫使 \(p_i\mid y\)，从而 \(p_i^2\mid d\)，矛盾。特别是若 \(S\) 含素数 2，则方程模 4 强制两根均奇数；模 8 时，两奇数平方之差为零，两奇数平方之和为二，均不等于 \(K_S\equiv4\bmod8\)。所以没有这样的格边。

对全为奇素数的 \(S\)，若 \(K_S=x^2-y^2=(x-y)(x+y)\)，两个因子互素，否则会有一个 \(p_i\) 同时整除两根。将每个 \(p_i^2\) 整块分给两因子之一，保留较小因子在先，至多有 \(2^{|S|-1}\) 种分法。计入两个方向，至多有 \(2^{|S|}\) 个差余类。

若 \(K_S=x^2+y^2\)，则 \(xy^{-1}\bmod K_S\) 是 \(-1\) 的平方根。这个映射在正整数有序表示上单射。若两表示的比值相同，\(K_S\) 整除 \(xy'-x'y\)，而两向量模长均为 \(\sqrt{K_S}\) 且处于同一开象限，故 \(|xy'-x'y|<K_S\)。行列式必为零，等长和同向又给出相同表示。每个奇素数平方模至多有两个 \(-1\) 的平方根，因此正有序表示至多 \(2^{|S|}\) 个。交换 \(x,y\) 已将 \(\pm x^2\bmod K_S\) 同时计入。在某个 \(p_i\equiv3\bmod4\) 时这类表示为空。合计至多 \(2^{|S|+1}\) 个差类。对 \(S\) 求和即为 \(2(3^3-1)=52\)。

对一般两两互素整数根，差分解直接给至多 \(2\tau(K_S)\) 个余类。和的表示先除去公因子 \(g=\gcd(x,y)\)。有 \(g^2\mid K_S\)，余下模数 \(K_S/g^2\) 仍为平方，且互素的两根都在该模数下可逆。沿用比值单射，每一 \(g\) 至多有 \(2^{\omega(K_S)}\) 个有序表示，因为奇素数幂上至多两根，非平凡的偶平方模没有根。至多有 \(\tau(K_S)2^{\omega(K_S)}\le\tau(K_S)^2\) 个余类。最后，对每个 \(\epsilon>0\)，在大素数 \(p>2^{1/\epsilon}\) 上有 \(a+1\le2^a\le p^{a\epsilon}\)，有限批小素数支付常数，故 \(\tau(K_S)\ll_\epsilon K_S^\epsilon\)。

## 删去全部这种冲突仍可保住三路联合矩

写 \(m=D(U)\)，\(C_i=D(m_iU)\)。令 \(E\subset I_N\) 非空，且每个完整 CRT 格点数至多 \(m\)，每条仅变动第 \(i\) 轴的纤维点数至多 \(C_i\)。真实合法集满足这两个假设。以下计算也适用于满足这两组容量上限的候选表。

用 \(T(E)\) 计数四元组 \((x,y_1,y_2,y_3)\)，其中 \(y_i\) 与 \(x\) 同属第 \(i\) 种纤维。允许重复点。令 \(\Phi(E)=T(E)/(|E|C_1C_2C_3)\)，\(\Delta\) 为式 (2) 中格图的实际最大度数上限。存在 \(F\subset E\)，其全部被占 CRT 格在 \(G\) 中独立，并且若括号右侧为正，则
\[
\begin{aligned}
\Phi(F)&\ge [4(\Delta+1)]^{-4}
     \left(\Phi(E)-\frac{6\Delta m}{\min_i C_i}\right),\\
|F|&\ge [4(\Delta+1)]^{-4}|E|
     \left(\Phi(E)-\frac{6\Delta m}{\min_i C_i}\right).
\end{aligned}                                                     \tag{3}
\]

称一个四元组坏，若其四枚格之间存在 \(G\) 的一条边。对任一对角色，先选中心和另两个端点，只留下一个端点待选。若这对角色含中心，就把该对中的臂端点留下；若都是臂端点，则任选其一留下。这个端点必须落入已固定的另一格的至多 \(\Delta\) 个邻格之一，故至多 \(\Delta m\) 种。对六种角色对取并集，至多损失 \(6\Delta m/\min_i C_i\) 的归一化四元组质量。

给所有格分派独立连续优先值，仅保留优先值小于其全部邻格的格。对任一好四元组，它所用的 \(k\le4\) 个不同格彼此不相邻。若这 \(k\) 个格在其全部闭邻域的并中排在最前，则整个四元组保留。该并集大小至多 \(4(\Delta+1)\)，故事件概率至少 \([4(\Delta+1)]^{-4}\)。取一次达到期望下界的选择，并依次用 \(T(F)\le |F|C_1C_2C_3\) 与 \(|F|\le |E|\)，得式 (3) 的两条结论。所得 \(F\) 与原点共享物理位置。若原输入合法，新的 \(F\) 也合法。若原输入只满足格和纤维的容量上限，\(F\) 只保证免去这里所定义的两种进位均冲突的格对。

当三根大小均为 \(P=N^{\Omega(1)}\) 时，\(\min C_i/m\gg P\) 有直接证明。在模四的余类 \(0,2\) 内各放一份按四倍伸缩的合法集，给出 \(D(4V)\ge2D(V)\)。迭代和单调性给出 \(D(p_i^2U)\ge(p_i/2)D(U)\)。因此若 \(\Phi(E)\ge N^{-o(1)}\)，式 (3) 的减法误差为真幂次小量，即使按更一般的式 (2) 也能保住亚幂级联合矩和亚幂比例总点数。故在允许任意空格的高矩盒中，只统计两种进位都产生平方差的格对，不会强制固定幂次损失。若要反向约束孤立的高矩见证，必须使用只在一部分具体相位导致平方差的边、同一格的共同高度条件，或其他结构。

## 复算

以下整数程序以两种独立方式生成可能差余类。一个枚举正根寻找两平方和或差，另一个枚举实际允许的商层差，逐一代入式 (1)。它还枚举三轴候选格的真实冲突投影，并核对坏四元组的计数上界。最后一项的格表允许不合法，因这里验证的是式 (3) 之前只依赖占位的计数。已复算 1,151 个差余类、32 个三轴布局、963 条投影边及累计权重 2,178,519 的坏四元组。

~~~python
from collections import Counter, defaultdict
from itertools import combinations, product
from math import isqrt, prod
from random import Random


def square(x):
    return x != 0 and isqrt(abs(x))**2 == abs(x)


def residue_candidates(k):
    out = set()
    for x in range(1, (k + 1)//2 + 1):
        if x*x > k and square(x*x - k):
            out.update((x*x % k, -x*x % k))
        if x*x < k and square(k - x*x):
            out.update((x*x % k, -x*x % k))
    return out - {0}


def encode(a, mods):
    k = prod(mods)
    return sum((k//m)*v for v, m in zip(a, mods)) % k


def edges(labels, mods, residues):
    out = set()
    for a, b in combinations(labels, 2):
        active = tuple(i for i in range(3) if a[i] != b[i])
        m = tuple(mods[i] for i in active)
        d = (encode(tuple(b[i] for i in active), m)
             - encode(tuple(a[i] for i in active), m)) % prod(m)
        if d in residues[prod(m)]:
            out.add(frozenset((a, b)))
    return out


def check_stars(labels, conflict, counts):
    fibres = [defaultdict(list) for _ in range(3)]
    fixed = [tuple(j for j in range(3) if j != i) for i in range(3)]
    for a in labels:
        for i, js in enumerate(fixed):
            fibres[i][tuple(a[j] for j in js)].append(a)
    degree = Counter(x for pair in conflict for x in pair)
    bound = max(degree.values(), default=0)
    caps = [max(sum(counts[a] for a in row) for row in rows.values())
            for rows in fibres]
    bad, total = 0, 0
    for a in labels:
        options = [rows[tuple(a[j] for j in js)] for rows, js in zip(fibres, fixed)]
        for ends in product(*options):
            star = (a, *ends)
            weight = prod(counts[x] for x in star)
            total += weight
            if any(frozenset(pair) in conflict for pair in combinations(star, 2)):
                bad += weight
    assert bad*min(caps) <= 6*bound*max(counts.values())*sum(counts.values())*prod(caps)
    return bad, total


rng = Random(19)
tested_d, tested_edges, tested_layouts, bad_stars = 0, 0, 0, 0
for primes in ((2, 3, 5), (3, 5, 7), (5, 13, 17), (3, 5, 11)):
    sizes = tuple(p*p for p in primes)
    residues = {}
    for size in range(1, 4):
        for subset in combinations(primes, size):
            k = prod(p*p for p in subset)
            residues[k] = residue_candidates(k)
            primitive = {d for d in residues[k] if all(d % (p*p) for p in subset)}
            assert len(primitive) <= (0 if 2 in subset else 2**(size + 1))
            for d in range(1, min(k, 64)):
                if k <= 11025:
                    # The larger root in a difference-of-squares representation
                    # is at most (k+1)//2, so this range contains every carry.
                    bound = (k + 1)//4 + 2
                    direct = any(square(k*h + d) and square(k*(h - 1) + d)
                                 for h in range(-bound, bound + 1))
                    assert direct == (d in residues[k])
                    tested_d += 1
    for trial in range(8):
        labels = list(product(*(rng.sample(range(m), 3 + trial % 2) for m in sizes)))
        graph = edges(labels, sizes, residues)
        degree = Counter(x for e in graph for x in e)
        assert max(degree.values(), default=0) <= 52
        counts = {a: 1 + rng.randrange(5) for a in labels}
        bad, _ = check_stars(labels, graph, counts)
        tested_layouts += 1
        tested_edges += len(graph)
        bad_stars += bad
print(tested_d, "carry differences;", tested_layouts, "CRT layouts;",
      tested_edges, "projected edges;", bad_stars, "weighted bad stars")
~~~
