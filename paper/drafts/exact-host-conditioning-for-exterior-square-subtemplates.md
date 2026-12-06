# 精确旧集的条件合并与外窗子模板

写 \(I_L=[0,L)\cap\mathbb Z\)，\(J=[L,L+H)\cap\mathbb Z\)，\(M=D(L)\)，\(\Delta=D(L+H)-M\)。真平方差图中的边对应正平方绝对差。旧集始终在完整的 \(I_L\) 上取，精确旧集即大小为 \(M\) 的独立集。令 \(\mathcal A(B)\) 为与外点表 \(B\subseteq J\) 无跨平方边的全部精确旧集，记 \(p(B)=|\mathcal A(B)|/|\mathcal A(\varnothing)|\)。外点表合并后的真实增加量在以下陈述中均要求外表本身无平方差。

## 条件概率的精确因子

给两份外表 \(B_1,B_2\)，令 \(B=B_1\cup B_2\)。旧位置中与 \(B_1\) 相邻的集合记为 \(X\)，与 \(B_2\) 相邻的记为 \(Y\)。给任何两份旧集，只在它们的对称差上保留真平方边。一条 \(X\) 到 \(Y\) 的路径称为桥。若某个顶点同时在 \(X,Y\) 中，允许它自己成为长度零的桥。

- 若 \(p(B_1),p(B_2)>0\)，从 \(\mathcal A(B_1),\mathcal A(B_2)\) 各独立均匀抽一份，记无桥的概率为 \(q_-\)。所有可能的桥长度都是奇数，因为 \(X\) 的旧邻点全在第二色，\(Y\) 的旧邻点全在第一色。
- 若 \(p(B)>0\)，从 \(\mathcal A(B),\mathcal A(\varnothing)\) 各独立均匀抽一份，记无桥的概率为 \(q_+\)。此时桥的两个端点全在第二色，故桥为偶长，包含可能的零长度。

有
\[
            p(B_1)p(B_2)q_- = p(B)q_+,                               \tag{1}
\]
空的条件类在对应侧计为零。于是 \(p(B)\ge p(B_1)p(B_2)q_-\)。例如在一棵二叉合并树上，如每个内部结点的两批条件旧集有无桥概率至少 \(1-\epsilon_v>0\)，整批外表的相容概率至少为各叶相容概率之积乘 \(\prod_v(1-\epsilon_v)\)。结点的条件律为其两个完整子表各自的条件旧集均匀律。

证明。两个精确旧集的公共点在它们的并中全部孤立。对称差的各连通分量都由两色交替组成，且两色点数相等，否则在点较少一侧翻转这一分量即可超过 \(M\)。因此可同时翻转任意若干分量并保持两份旧集精确。在无桥的条件下，翻转所有遇到 \(Y\) 的分量。第一色原已避开 \(X\)，翻转的分量又都避开 \(X\)，结果它同时避开 \(X,Y\)。对称差、桥的有无和所有遇到 \(Y\) 的分量保持，重复同样的操作便还原。这是 (1) 两边有序旧集对之间的双射。若精确旧集按每个占据位置的给定正权之积抽样，同一双射保持两份权重之积，(1) 仍成立。[完整区间上的容量和换色先例](four-interval-alternating-square-bridges.md)

## 指定旧位置上的少量删除

给定可删除的旧位置表 \(W\subseteq I_L\) 和 \(0\le r\le M\)。取与 \(q_-\) 相同的条件独立样本，记 \(q_{-,r}(W)\) 为如下事件的概率。能从 \(W\) 中删除至多 \(r\) 个旧坐标，使对称差中所有 \(X\) 到 \(Y\) 的桥消失，端点也可以删除。令 \(T_r(B)\) 为全部点数至少 \(M-r\)、与外表 \(B\) 无跨边的旧独立集个数，定义 \(E_r(W)=\sum_{j=0}^r2^j\binom{|W|}{j}\)。则
\[
 T_r(B)T_r(\varnothing)\ \ge\
 \frac{|\mathcal A(B_1)|\,|\mathcal A(B_2)|\,q_{-,r}(W)}{E_r(W)}.       \tag{2}
\]
因此，只要这个事件有正概率，就可利用两份给定条件律的支持，在原区间找到一份大小至少 \(M-r\) 的旧集和整份外表同时保留。对无平方差 \(B\) 得到实际增量至少 \(|B|-r\)。允许把 \(W\) 固定为任意预先指定的局部旧区间。翻转本身可以更换 \(W\) 外的旧位置。

证明。对每份满足条件的原始样本对，确定性选取一份桥分隔集 \(R\subseteq W\)，只删对称差中的点。删后交换所有遇到 \(Y\) 的残余连通分量。两份旧集仍独立，总点数至少 \(2M-r\)，单份至多 \(M\)，所以单份至少 \(M-r\)。第一份旧集与全外表相容。从这两份输出、删点表和各删点的原始颜色恢复原输入，先在残余对称差上翻转同一批分量，再加回被删坐标。附加信息至多有 \(E_r(W)\) 种，按配对计数得 (2)。

若要求所有旧状态变动都限定在 \(W\)，可在 (2) 两侧同时指定共同的窗外状态 \(A_i\setminus W=C\)，并对两个精确旧样本做相应条件化。此时翻转和删点都发生在 \(W\)，输出的第一份旧集仍保留 \(C\)。只要存在一个共同状态 \(C\) 使小割事件有正概率，就有一笔只在 \(W\) 内更换旧点的外窗扩张。

将删除范围放宽到全部旧位置。若 \(B\) 无平方差且 \(k=|B|-\Delta>0\)，每个条件样本对的桥分隔数一定至少为 \(k\)，否则上述交换超过 \(D(L+H)\)。由顶点版 Menger 定理，任一对这样的旧集均含至少 \(k\) 条顶点不交的真实奇长桥。若 \(B_1,B_2\) 的物理距离至少为 \(d>0\)，把每条桥的两个旧端点分别接到对应外表的一个真实平方邻点。因两张外表均在旧区间右侧，具有较大最小值的那张表的全部位置都至少为 \(L+d\)。所以这 \(k\) 条桥每条都有一条长度至少 \(d+1\) 的实际端边，且这些端边的旧端点互异。同一个外点可以供不同路径使用。[下穿时的真容量预算](exterior-square-coverage-at-downcrossings.md)

两份旧状态的交集本身可与全部 \(B\) 合并，所以每个样本对都有 \(|A_1\setminus A_2|=|A_2\setminus A_1|\ge k\)。在任一长度为 \(w\) 的普通窗口内，每份旧集至多有 \(D(w)\) 点。因此两个条件支持投影到该窗口以外后，任意两份投影的对称差至少有 \(2\max\{0,k-D(w)\}\) 个坐标。若 \(D(w)<k\)，两个条件律在窗外的支持不交。特别地，在 \(H=\lfloor L^\theta\rfloor\)、\(k\asymp MH/L\) 的情形，用已证一致放大 \(D(w)\ll (w/L)^\gamma M\)。对所有 \(1\le w\le L^{1-(1-\theta)/\gamma-\varepsilon}\) 可得至少 \((2-o(1))k\) 的窗外对称差，只要上限指数为正。这里要求两份子表各自有精确旧集，且它们合并后的毛点数超出真实增长预算。[全尺度容量放大](nested-interval-amplification.md)

## 候选子表的临界阶数及完整区间反例

称合法外表 \(B\) 为极小不相容表，如果 \(p(B)=0\) 且每个真子表都与至少一份精确旧集相容。设 \(|B|=m\)，按顺序记为 \(y_1,\ldots,y_m\)。对每个 \(i\)，任选一份能接受 \(B\setminus\{y_i\}\) 的精确旧集 \(A_i\)。有三条必要条件。

1. \(m\le\Delta+1\)，因为 \(A_i\cup(B\setminus\{y_i\})\) 是一份真实合法集，基数为 \(M+m-1\)。所以一个合法外表若每个大小至多 \(\Delta+1\) 的子表皆可与某精确旧集相容，整个外表即可。对最后达标而随后下穿的尺度，\(\Delta<\beta H L^{\beta-1}\)。
2. \(\sum_i p(B\setminus\{y_i\})\le1\)，因为任何一份旧集若属于两个不同的省一条件类就接受了全部外表。每个样本的接受情况因此不能只用各约束逐项统计。
3. 对每对不同 \(i,j\)，不管各自怎样选择 \(A_i,A_j\)，它们的对称差必须有一条实际奇长路径，将 \(A_i\) 中阻挡 \(y_i\) 的点接到 \(A_j\) 中阻挡 \(y_j\) 的点。否则取 \(B_1=B\setminus\{y_i\}\)、\(B_2=B\setminus\{y_j\}\)，按 (1) 的实际翻转便能接受全部。若 \(m\ge3\)，不存在一份固定二分旧支持同时容纳全部省一证书。因为在任何能容纳一份旧极值集的二分支持中，选定一份最大匹配后，一份精确解须选每条匹配边的一端和全部未匹配点。禁选坐标由二元蕴涵及强制状态表示，不能同时满足时已有一或两个外点足以使其失败。包含所有省一证书的支持上，每个这样的外点子表都已有可行解。[固定二分支持的两点相容判据](linear-programming-and-the-geometry-of-exact-square-exchanges.md#度零恰有两点-helly-性度一可以精确求解)

以下例子均使用完整连续的旧区间。末栏按表内顺序给出分别省去该外点后可以接受剩余外表的精确旧集数。没有任何精确旧集可以接受整张外表。

| \(L\) | \(H\) | \(D(L)\) | 精确旧集数 | 合法外表 | 省一相容数 |
|---:|---:|---:|---:|---|---|
| 32 | 13 | 10 | 117 | \(34,41,44\) | \(2,7,5\) |
| 62 | 22 | 16 | 961 | \(68,74,76,79\) | \(8,7,2,2\) |
| 66 | 13 | 17 | 1060 | \(68,70,76,78\) | \(2,3,10,3\) |
| 101 | 31 | 24 | 890 | \(111,117,119,125,131\) | \(7,1,3,3,3\) |

宽 66 的例子有 \(D(79)=20\)，恰达到 \(m=\Delta+1=4\)。每个省一类都有一份旧极值解仅用一个旧点阻挡缺失外点，因此容许少一旧点时整张外表可以加入，且总基数恰为原大区间的真容量 20。这同时给出精确旧集条件下的阶数障碍和损失一个旧点后的实际达到性。

宽 101 的例子中，与五个外点相容的旧集最多有 23 点，恰有三份这样的旧集。将它们与 890 份精确旧集逐对比较，最早改动的坐标最大为 67。于是即使可以自由重选原精确旧集和最终 23 点旧集，也必须改动 \([70,101)\) 之外至少一个坐标。另一方面，省去 111 与省去 131 的两类精确旧集中，有一对可以用单点 \(71\) 截断全部桥。式 (2) 的分隔点可限制在末端 31 格内，而之后的换色仍有越出这段的必要。这说明条件采样若只控制分隔点的位置，仍需额外控制旧支持的其它改动。

数值可使用下列代码从项目根目录复算。`clique_search` 在补图中以逐点选入和不选入分支验证所有团，贪心着色仅用于上界剪枝。[已有完整区间枚举器](../../work/check_first_square_capacity_increment.py)

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / "work"))
from check_first_square_capacity_increment import clique_search

cases = [
    (32, 13, 10, 117, (34, 41, 44), (2, 7, 5), (1, 1, 1)),
    (62, 22, 16, 961, (68, 74, 76, 79), (8, 7, 2, 2), (1, 1, 1, 1)),
    (66, 13, 17, 1060, (68, 70, 76, 78), (2, 3, 10, 3), (1, 1, 1, 1)),
    (101, 31, 24, 890, (111, 117, 119, 125, 131), (7, 1, 3, 3, 3), (2, 2, 2, 2, 1)),
]
for width, tail, size, count, points, expected, minimum in cases:
    adjacency, cliques, exists = clique_search(width + tail)
    old = (1 << width) - 1
    hosts = list(cliques(old, size))
    assert len(hosts) == count and not exists(old, size + 1)
    assert all(adjacency[x] & (1 << y) for x in points for y in points if x < y)
    vetoes = tuple(old & ~adjacency[y] for y in points)
    degrees = [tuple((a & v).bit_count() for v in vetoes) for a in hosts]
    assert all(any(row) for row in degrees)
    omission_hosts = []
    for i, required in enumerate(expected):
        indices = [j for j, row in enumerate(degrees) if not any(row[:i] + row[i+1:])]
        assert len(indices) == required and min(degrees[j][i] for j in indices) == minimum[i]
        omission_hosts.append([hosts[j] for j in indices])
    if width == 66:
        full = (1 << (width + tail)) - 1
        assert exists(full, 20) and not exists(full, 21)
    if width == 101:
        allowed = old
        for veto in vetoes:
            allowed &= ~veto
        near = list(cliques(allowed, size - 1))
        assert len(near) == 3
        differences = (a ^ b for a in hosts for b in near)
        assert max((v & -v).bit_length() - 1 for v in differences) == 67

        def bridge(state, source, target):
            seen = wave = state & source
            while wave:
                if wave & target:
                    return True
                bit = wave & -wave
                wave ^= bit
                fresh = state & ~adjacency[bit.bit_length() - 1] & ~seen
                seen |= fresh
                wave |= fresh
            return False

        assert any(bridge(a ^ b, vetoes[0], vetoes[4])
                   and not bridge((a ^ b) & ~(1 << 71), vetoes[0], vetoes[4])
                   for a in omission_hosts[0] for b in omission_hosts[4])
```

结论把条件选旧集的合并问题落实为在两份不同条件律下的实际桥分隔数。现有精确计数和反例支持对高阶联合条件的检验。在任意大的真实下穿尺度上，仍缺少能产生足够多外点、同时给出小分隔集的条件样本对。
