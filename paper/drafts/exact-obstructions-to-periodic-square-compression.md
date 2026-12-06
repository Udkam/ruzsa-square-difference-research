# 真极值集的周期压缩障碍与平方位移间的不相容

令 \(I_n=[0,n)\cap\mathbb Z\)，\(D(n)\) 为其中无正平方差的最大点数。固定真极值集 \(A\subset I_n\) 和平方位移 \(0<h<n/2\)。记
\[
 V_h(A)=(A\cup(A+h))\cap[h,n),\quad
 \Delta_h=D(n)-D(n-h),\quad
 e_h(A)=\kappa_h(A)-\Delta_h.
\]
这里 \(\kappa_h(A)\) 是原标签有向图的最小跨翼点割。由两位置压缩等式，\(e_h(A)=D(n-h)-\alpha_\square(V_h(A))\ge0\)。因此 \(e_h(A)=0\) 当且仅当重合区支持内含有一份真实短区间极值。[已有有向割等式](directed-wing-cuts-at-square-shifts.md)

考虑更宽松的周期重组。对任意整数相位 \(s\)，令
\[
 W_{h,s}(A)=(A+s+h\mathbb Z)\cap I_{n-h},
 \qquad \gamma_h(A)=\max_{s\bmod h}\alpha_\square(W_{h,s}(A)).
\]
每个点可以使用任意整数倍 \(h\) 平移的副本，还可在看完整份 \(A\) 后选择共同相位。多个步骤反复用任意 \(h\) 的倍数搬移，仍只能在这个支持内选点。平移短目标窗口等价于改变 \(s\)。两位置结果包含在 \(s=0\) 的情形，因为 \(V_h(A)-h\subseteq W_{h,0}(A)\)。

## 一个平方位移上所有真极值集都失败

在 \(n=39,h=16\)，有 \(D(39)=12,D(23)=10\)，而
\[
 \max_{A\text{ 精确}}\gamma_{16}(A)
 =\max_{A\text{ 精确}}\alpha_\square(V_{16}(A))=9.
\tag{1}
\]
因此即使允许任意长度的同相位周期重组，仍无法从任何一份真长区间极值压出真短区间极值。特别是 \(\min_A\kappa_{16}(A)=3\)，比容量一阶差 \(2\) 大一。

有限穷举得出 \(I_{23}\) 的唯一极值 \(B=\{0,2,5,7,10,12,15,17,20,22\}\)。\(I_{39}\) 的十二份极值恰为下表六份及其关于 \(38/2\) 的反射。对 \(R\subseteq\mathbb Z/16\mathbb Z\) 定义 \(c_j(R)=|\{x\in R:x+j\in R\}|\)。平移和反射都保持 \(c_j\)。下表全部 \(A\bmod16\) 与 \(B\bmod16\) 同为十元素集合。对 \(B\bmod16\)，\((c_1,c_4)=(6,5)\)。

| 精确 \(A\) | \((c_1,c_4)\) |
|---|---:|
| \(0,3,5,10,17,22,24,27,29,32,34,37\) | \((5,4)\) |
| \(0,3,5,10,15,17,22,27,29,32,34,37\) | \((6,6)\) |
| \(0,3,5,8,10,15,22,27,29,32,34,37\) | \((4,4)\) |
| \(0,3,5,10,15,17,20,22,27,32,34,37\) | \((8,6)\) |
| \(0,3,5,8,10,15,20,22,27,32,34,37\) | \((6,6)\) |
| \(0,3,5,8,10,13,15,20,27,32,34,37\) | \((5,4)\) |

没有一行的周期投影可在平移后容纳 \(B\bmod16\)，因为容纳要求两个十元素余类表相等，进而要求这两个相关数一致。每一行还直接给出物理不交的三条短路，对应标签弧 \(0\to32,\ 5\to37,\ 10\to27\)。三条弧的移动后端点差依次为 \(16,16,1\)，两翼满足 \(0,5,10<16\) 和 \(32,37,27\ge23\)。反射时将路径顺序反过来，仍有同样三条不交路。最后一行的反射
\[
 A=\{1,4,6,11,18,23,25,28,30,33,35,38\}
\]
支持短区间独立集 \(V_{16}(A)-16\supseteq\{2,4,7,9,12,14,17,19,22\}\)，达到九点。以上给出 (1) 中的两个最大值。

同一复算还给出如下全部真极值上的周期障碍。最右列是通常两位置的最小割，允许随后选择最有利的真极值 \(A\)。

| \(n,h\) | 真极值集数 | \(D(n)\) | \(D(n-h)\) | \(\max_A\gamma_h(A)\) | \(\min_A\kappa_h(A)\) |
|---|---:|---:|---:|---:|---:|
| \(39,16\) | \(12\) | \(12\) | \(10\) | \(9\) | \(3\) |
| \(73,25\) | \(12\) | \(20\) | \(14\) | \(12\) | \(8\) |
| \(86,36\) | \(2\) | \(22\) | \(14\) | \(12\) | \(10\) |

## 分别达标的两个平方位移没有共同真极值集

取 \(n=70\)，\(h_1=16,h_2=25\)。两个平方位移均属于 \([16,32]\)。有
\[
 (D(70),D(54),D(45))=(18,15,13).
\]
在 \(483\) 份真极值上，\((\kappa_{16},\kappa_{25})\) 的完整分布如下。

| \((\kappa_{16},\kappa_{25})\) | 份数 |
|---|---:|
| \((3,6)\) | \(40\) |
| \((3,7)\) | \(70\) |
| \((3,8)\) | \(10\) |
| \((4,5)\) | \(8\) |
| \((4,6)\) | \(152\) |
| \((4,7)\) | \(174\) |
| \((4,8)\) | \(29\) |

两个单独最小值分别是 \(\Delta_{16}=3\) 和 \(\Delta_{25}=5\)，而每一份真极值都有 \(e_{16}(A)+e_{25}(A)\ge1\)。在这个例子里，两类成功方案甚至被一个真实标签区分。每份 \(e_{25}(A)=0\) 的 \(A\) 都含 \(2\)，每份 \(e_{16}(A)=0\) 的 \(A\) 都避开 \(2\)。更一般地，在任意固定非负权 \(w_1,w_2\) 下，真极值上的最小加权额外费用恰为 \(\min(w_1,w_2)\)。对同一份随机真极值也有此期望下界，因为逐样本均成立。

该例只禁止共同两位置达标。对于同一个 \(n=70\) 实例，允许分别使用完整的周期支持并选择相位后，可以在某一份真极值上同时得到 \(\gamma_{16}=15\) 和 \(\gamma_{25}=13\)。而 (1) 表明这种扩大仍未能普遍修复单个平方位移。两类见证分别排除了逐个位移取最佳两位置宿主后直接拼接，以及以完整单相位周期支持作为总能达标的替代步骤。这里的误差是有限绝对差，尚不足以决定随尺度增长的指数。

## 确定性复算

下列复算复用已有整数图枚举器。它直接对重合区做受限最大独立集搜索，点割值用恒等式换算，无需最大流实现。枚举器把合法集合视为非平方差相容图中的团。每次按选定顶点是否出现分支，贪心着色数为团上界，故剪枝不会遗漏可能的真极值集。[相容团枚举器](../../work/check_first_square_capacity_increment.py)

~~~python
from collections import Counter
import sys

sys.path.insert(0, "work")
from check_first_square_capacity_increment import clique_search

_, cliques, feasible = clique_search(86)

def prefix(n):
    return (1 << n) - 1

def points(mask):
    return {x for x in range(mask.bit_length()) if (mask >> x) & 1}

def hosts(n, expected):
    result = list(cliques(prefix(n), expected))
    assert result and not feasible(prefix(n), expected + 1)
    return result

def capacity(mask, upper):
    return next(k for k in range(upper, -1, -1) if feasible(mask, k))

def overlap(a, n, h):
    return (a | (a << h)) & (prefix(n) ^ prefix(h))

def periodic(a, n, h, s):
    residues = {(x + s) % h for x in points(a)}
    return sum(1 << x for x in range(n - h) if x % h in residues)

cases = ((39, 16, 12, 10, 12, 9, 3),
         (73, 25, 20, 14, 12, 12, 8),
         (86, 36, 22, 14, 2, 12, 10))
for n, h, size, short, expected_count, expected_periodic, expected_cut in cases:
    short_hosts = hosts(n - h, short)
    long_hosts = hosts(n, size)
    assert len(long_hosts) == expected_count
    if n == 39:
        assert list(map(points, short_hosts)) == [{0,2,5,7,10,12,15,17,20,22}]
        for a in long_hosts:
            r = {x % 16 for x in points(a)}
            c = tuple(sum((x + j) % 16 in r for x in r) for j in (1, 4))
            assert len(r) == 10 and c in {(5, 4), (6, 6), (4, 4), (8, 6)}
    assert max(capacity(periodic(a, n, h, s), short)
               for a in long_hosts for s in range(h)) == expected_periodic
    assert min(size - capacity(overlap(a, n, h), short)
               for a in long_hosts) == expected_cut

assert hosts(54, 15) and hosts(45, 13)
counts = Counter()
expanded_joint = False
for a in hosts(70, 18):
    cuts = tuple(18 - capacity(overlap(a, 70, h), short)
                 for h, short in ((16, 15), (25, 13)))
    counts[cuts] += 1
    if cuts[0] == 3:
        assert 2 not in points(a)
    if cuts[1] == 5:
        assert 2 in points(a)
    if not expanded_joint:
        expanded_joint = all(any(feasible(periodic(a, 70, h, s), short)
                                 for s in range(h))
                             for h, short in ((16, 15), (25, 13)))
assert counts == {(3, 6):40, (3, 7):70, (3, 8):10, (4, 5):8,
                  (4, 6):152, (4, 7):174, (4, 8):29}
assert sum(counts.values()) == 483 and expanded_joint
print("564 host-phase pairs, 26 exact hosts, 483 common hosts")
~~~
