# 用真实平方冲突的度数压缩共同抽样证书

记 \(D(n)\) 为 \(I_n=[0,n)\cap\mathbb Z\) 的无正平方差容量。固定 \(K\) 份真实无平方差模板，每份 \(M\) 个点。考虑任意一族把每份模板整体平移到 \(I_N\) 内的布局。每种布局中，所有 \(S=KM\) 个点保留自己的模板标号，平方差或物理重合都视为冲突。给定每份模板的一小批标记，要求对每种容许布局，都有一条冲突的两端同时被标记。此前单用真实匹配，在容量缺额与 \(KM\) 同阶时，给出每块 \(O(\sqrt{M\log N})\) 个点的共享证书。[旧匹配抽样](sparse-cut-repair-and-sample-obstructions-for-inverse-capacity.md#一张固定的样本表可以同时见证所有平移失败)

设 \(A=D(N)\)、\(d_0=S/A\)。若 \(d_0\ge8\)，对任意这样的布局族，存在一批共享标记，每份数量至多
\[
 O\bigl(\sqrt{A\log(2N)/K}+\log(2N)\bigr).                       \tag{1}
\]
如果容许布局都没有重合的物理点，且 \(d_0\ge N^\varepsilon\) 对固定 \(\varepsilon>0\) 成立，则可改为
\[
 O_\varepsilon\bigl(\sqrt{A/K}+\log(2N)\bigr).                    \tag{2}
\]
这两个上界都用 \(A=D(N)\) 作为输入。公式 (2) 的对数节省来自整数平方差的公共邻点计数。

## 稠密有界度子图与一次抽样

对每种布局，原冲突图 \(G\) 的独立数至多 \(A\)。选一个按边包含关系极大的最大度至多 \(d\) 的子图 \(H\)。令 \(U\) 为在 \(H\) 中度数小于 \(d\) 的顶点。\(G[U]=H[U]\)，否则可再添加一条边。用 \(d+1\) 色贪心着色得到 \(|U|\le(d+1)A\)。取 \(d=\lfloor d_0/4\rfloor\)，至多一半顶点在 \(U\) 中，至少一半顶点度数为 \(d\)，故 \(H\) 有至少 \(Sd/4\) 条边。即使布局发生物理重合，原图中的重合边也保证独立集不重计实际整数。

对所有标号点独立按概率 \(p\) 标记。任一固定布局中，记 \(e=|E(H)|\)，被完整标记的边数期望为 \(\mu=p^2e\)。两条不同边仅在共用端点时产生依赖，每条边至多与 \(2d\) 条其他边相交。Janson 不等式给出
\[
 \Pr\{\text{没有完整标记的边}\}
 \le\exp\left(-\frac{\mu^2}{2(\mu+2d e p^3)}\right)
 \le\exp\bigl(-c\min(p^2 S d,pS)\bigr).                       \tag{3}
\]
整个布局族至多 \((2N+1)^K\) 项。只要 \(pM\ge C(\sqrt{M\log(2N)/d}+\log(2N))\)，并合失败概率小于四分之一。每份模板的标记数为 \(\operatorname{Bin}(M,p)\)，用二的幂作矩估计，再按模板求并，得存在一份成功抽样，每份至多 \(2pM+3\log_2(2K)\) 个点。若式中要求超过 \(M\)，直接标记全部即可。对任意有容许布局的情形 \(K\) 可以大于 \(N\)；这时分布上界中的 \(\log(2K)\) 可以用下面的确定性修正去掉。[Janson 不等式，第 8 章](https://math.bme.hu/~gabor/oktatas/SztoM/AlonSpencer.ProbMethod3ed.pdf)

若 \(K\le N^2\)，直接有 \(\log(2K)=O(\log(2N))\)。若 \(K>N^2\)，每份任选一个点，任一布局已经在 \(I_N\) 中有重合，因为 \(K>N\)。故 (1) 仍成立。式 (2) 下所有布局物理不交，自动有 \(K\le N\)。

## 实际整数公共邻点带来的对数节省

设布局的所有物理点互异。对两不同整数 \(x<y\)，它们在整个 \(I_N\) 内的共同平方邻点至多 \(6\tau(y-x)\)。位于 \([x,y]\) 外的共同邻点由两平方的差给出，两侧各至多一个除数计数。位于中间的点由两平方和给出，至多 \(4\tau(y-x)\)。所以统一上界
\[
                 B_N=6\max_{1\le t<N}\tau(t)=N^{o(1)} .
\]
在上述 \(H[U]\) 中，每个顶点的邻域含至多 \(dB_N/2\) 条边。Alon–Krivelevich–Sudakov 的稀疏邻域着色定理给出 \(\chi(H[U])\ll d/\log(d/B_N)\)，适用于这里 \(d/B_N\) 趋于无穷的选择。若 \(d_0\ge N^\varepsilon\)，取 \(d=\lfloor c_\varepsilon d_0\log(2N)\rfloor\)。对充分大的 \(N\)，有 \(\log(d/B_N)\ge(\varepsilon/2)\log N\)。将 \(c_\varepsilon\) 取得足够小，便仍有 \(|U|\le A\chi(H[U])\le S/2\)，于是 \(e\ge Sd/4\)。把这一 \(d\) 代入 (3)，得到 (2)。[稀疏邻域着色定理原文](https://people.math.ethz.ch/~sudakovb/sparse.pdf) · [平方公共邻点的因数分解](ranked-block-phase-colors.md)

在 \(D(w)=w^{\beta+o(1)}\) 的真实上指数尺度，取每份模板为任意宽 \(w\) 的真极值集，\(K=\lfloor w^\eta\rfloor\)，\(N\asymp Kw\)，其中 \(\eta>0\) 固定、\(\beta<1\)。此时 \(d_0\ge K^{1-\beta-o(1)}\)，且 \(A\le (Kw)^{\beta+o(1)}\)。公式 (2) 每块使用
\[
                    O\bigl(w^{\beta/2}K^{-(1-\beta)/2+o(1)}+\log(2N)\bigr)
\]
个标记，比旧匹配证书少一个固定幂。这里的结论对每一组预先指定的真极值模板成立。它仍用到真正的上指数与主区间容量，不能据此求出增长指数的极限。

## 真整数两盒布局的两个边界

设两宽 \(w\) 的模板分别放在起点 \(0,h\)，而 \(h\) 取遍 \([2w,3w)\cap\mathbb Z\)。每一对标号点的正向物理差在一个长度 \(w\)、起点至少 \(w\) 的整数区间中变化，所以其至多阻击 \(1+\sqrt w/2\) 个真实相位。要对所有 \(w\) 个相位认证冲突，两个标记集的大小乘积必须是 \(\Omega(\sqrt w)\)，故至少一侧要有 \(\Omega(w^{1/4})\) 个标记。这是对整个连续相位带的真实距离计数。[相位带内的薄集构造](sharp-quarter-power-barrier-for-two-translated-square-free-samples.md)

若只知道每种布局有一条真实冲突，报告所有布局所需的标记可远多于 \(\sqrt M\)。取 \(A_0\) 为 \(I_{\lfloor w/3\rfloor}\) 的一份精确极值集，将与 \(w-1\) 有平方差的点删去，再加入这个锚点。得到的真模板 \(E\) 有 \(M\gg D(w)\) 点。对每个剩余低位点 \(a\)，差 \(\delta=w-1-a\) 的正向表示在 \(E\) 中唯一，因为它超过低位块直径。选择 \(R\ge4w\)，第一份 \(E\) 保持原位，第二份在 \(R^2+\delta\) 处放置。所有可用的 \(\delta\) 中，真实跨盒正平方只能是 \(R^2\)。在相应布局中恰好有一条真边，端点为第一份的锚点和第二份中标签为 \(a\) 的点。故这批布局需要在第二份中把全部 \(M-1\) 个此类标签标记。该族处于宽 \(\asymp w^2\) 的外区间，且只取一批离散位移。其容量亏损条件与公式 (1)–(2) 的大 \(d_0\) 条件不同。

在短跨度多盒问题中，剩下的可检验缺口是固定原始极值模板的统一性。稀疏内点修复可以容纳每块 \(b\ll(w/K)^{1/4}\) 的任意指定标记。上面的共享样本界给出了更低的必要验证规模，但尚未落到这一区域，也尚未控制逆容量的跨尺度亏损累计。

## 有限整数核验

```python
from itertools import combinations
from math import isqrt

def edge(x, y):
    d = abs(x - y)
    return d > 0 and isqrt(d) ** 2 == d

def tau(n):
    return sum(1 if i * i == n else 2 for i in range(1, isqrt(n) + 1) if n % i == 0)

n = 100
for x, y in combinations(range(n), 2):
    common = sum(edge(x, z) and edge(y, z) for z in range(n))
    assert common <= 6 * tau(y - x)

w, root = 30, 120
base = (0, 2, 5, 7, 29)
assert all(not edge(x, y) for x, y in combinations(base, 2))
for a in base[:-1]:
    shift = root * root + base[-1] - a
    conflicts = [(x, y) for x in base for y in base if edge(x, shift + y)]
    assert conflicts == [(base[-1], a)]
print(n * (n - 1) // 2, len(base) - 1)
```
