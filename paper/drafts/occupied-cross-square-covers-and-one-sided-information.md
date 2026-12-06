# 真实占据样本的跨窗最小覆盖与单侧信息

给定不交窗口 \(I_i\)，各自在完整平方差图的硬模型下独立抽取 \(A_i\)，公共活动度 \(z>0\)。记 \(A=\bigcup_i A_i\)、\(p_x=\Pr(x\in A)\)，令 \(G_\times[A]\) 只保留不同窗口中同时占据的点之间的实际平方边。记 \(\tau(A)\) 为其最小顶点覆盖数，正好是修复全部跨窗冲突需要删掉的最少占据点。以下各样本均可在原整窗中直接抽取。

## 用不同的已占邻点收费

将全部可能跨边定向。于每个 \(x\in I_i\)，置 \(S_{xj}\subseteq I_j\) 为其在窗口 \(j\ne i\) 中的出邻点。删去那些已占且有至少一个已占出邻点的 \(x\)，所得是实际点覆盖，且其期望大小**恰好**为
\[
 \sum_i\sum_{x\in I_i}p_x
  \left[1-\prod_{j\ne i}
           \frac{Z_{I_j\setminus S_{xj}}(z)}{Z_{I_j}(z)}\right].       \tag{1}
\]
因各块独立，方括号恰为至少一块命中出邻点的概率。这允许一个已占端点支付任意多条边。任一方向均给 \(\mathbb E\tau\) 上界，可取最小。以并集界展开方括号会退回仅按期望边数 \(B=\sum_{xy}p_xp_y\) 计费的上界。

**两个窗口时的单侧最优上界。** 将两侧记为 \(I,J\)，先看到左侧样本 \(A\subset I\)。全部算术邻接保持原样，以 \(\Gamma(S)\subseteq J\) 表示 \(S\) 的右邻域。记 \(p_y=\Pr(y\in A_J)\)。则
\[
 \mathbb E[\tau\mid A]\le
 U(A):=\min_{T\subseteq A}
        \left(|T|+\sum_{y\in\Gamma(A\setminus T)}p_y\right).           \tag{2}
\]
每个 \(T\) 先删除 \(T\) 中这些已知占据点，再删掉剩余邻域中实际被占用的右点。因此 \(T\) 可以在看到整个左侧样本后才选。若再看到右侧样本 \(B\)，则
\[
       \tau(A,B)=\min_{T\subseteq A}
                 (|T|+|B\cap\Gamma(A\setminus T)|).
\]
这是因为任意覆盖的左半 \(T\) 决定了右侧必须删除的所有点。因而 (2) 对真实右侧硬核测度不需要任何点间独立性。

(2) 是只给出右侧**单点边际**时能推出的最佳上界。固定左样本，在源点至每个左点接容量一的边，从右点 \(y\) 至汇点接容量 \(p_y\) 的边，将实际跨边从左向右接大于 \(|A|\) 的容量。按最小割，最大流值正是 \(U(A)\)。其左到右流量构成一个分数匹配，右点 \(y\) 的流量 \(f_y\le p_y\)。二分图匹配多面体的整性将它分解为真匹配的随机混合，各边被选中的概率等于其流量。这也可把分数匹配矩阵补成双随机方阵并用置换矩阵分解得到。在所抽匹配的右端以外，以概率 \((p_y-f_y)/(1-f_y)\) 加入右点 \(y\)；当 \(f_y=1\) 时它原本一定已被匹配。最后每个右点的边际均为 \(p_y\)，而匹配数期望至少是所抽匹配的平均大小 \(U(A)\)。由 (2) 也至多是该数。这个达到等号的右侧分布可以依赖 \(A\)，亦可能允许块内平方冲突。若想在真实右测度下进一步改进 (2)，就要使用其同侧联合信息等额外性质。

## 用最少删点的分布下界绝对无冲突概率

在每份样本中按固定规则选一份最小覆盖 \(R\)，设 \(r_x=\Pr(x\in R)\)、\(t=\sum_x r_x=\mathbb E\tau\)，\(K=\sum_i|I_i|\)。写 \(h(a)=-a\log a-(1-a)\log(1-a)\)。由 \(C=A\setminus R\) 完全合法，以及 \((C,R)\) 唯一恢复 \(A\)，有
\[
 -\log\Pr(\tau=0)\le
 \sum_x \bigl[h(r_x)+r_x\log z\bigr]
 \le t\log(ezK/t).                                                     \tag{3}
\]
零乘对数按连续延拓解释。证明时对原样本用 \(V=\sum_i\log Z_{I_i}=\mathsf H(A)+(\log z)\mathbb E|A|\)。修复样本满足 \(\mathsf H(C)+(\log z)\mathbb E|C|\le L=\log Z_{\bigcup I_i}\)。故 \(V-L\le\mathsf H(R\mid C)+(\log z)t\)，再用边际熵及凹性即得。当使用 (1) 的显式覆盖而非最小覆盖时，同一证明允许把对应的显式逐点删除概率直接代入第一项。此结论将覆盖的真实期望和绝对低冲突概率联系起来；此前单纯用原始冲突数 \(B\) 的估计可能由一个端点重复付款。[原有软边估计与注入](local-soft-square-edge-cover-certificates.md)

## 随机平移的小窗如何控制原整窗的零冲突概率

将 (1)–(3) 用在真正的缓冲后整窗概率上，还有下面的统一估计。先取 \(k\) 个等宽 \(n\) 的不交预定窗口，\(K=kn\)，\(0<H<n\)。在每个窗口独立均匀选右移量 \(0,\ldots,H-1\)，并平移一份长 \(n-H+1\) 的真实硬样本，余位补零。记所得乘积律为 \(\nu\)，原长 \(n\) 的乘积 Gibbs 律为 \(\mu\)。在 \(\nu\) 下每点的占据率都不超过 \(d=D(H)/H\)，因为对每个具体的源样本，可能移到该点的源位置位于一个长 \(H\) 的区间。固定所有移位后，配分之和从 \(V=kL_n\) 变成 \(V'=kL_{n-H+1}\)。对任一事件 \(E\) 均有
\[
       \mu(E)\ge e^{V'-V}\nu(E).
\]
这是逐配置比较，因每个固定移位下的乘积律等于 \(\mu\) 条件于相应边界全部为空；每个这样的边界事件概率都恰为 \(e^{V'-V}\)，然后对移位求平均即可。

对任意候选顶点集 \(S\)，删去其中的已占点，余下每条占据跨边任删一端，故
\[
  \mathbb E_\nu\tau\le U_d:=
    \min_{S\subseteq\cup I_i}\{\,d|S|+d^2e_\times((\cup I_i)\setminus S)\,\},
  \qquad \mu(\tau\le2U_d)\ge\tfrac12 e^{V'-V}.                        \tag{5}
\]
若 \(U_d=0\)，最后一项可去掉 \(1/2\)。这个界允许在一小批点上聚集任意多边，剩余部分也只数实际边。由熵凹性，混合后的 \(\mathsf H_\nu(A)+(\log z)\mathbb E_\nu|A|\ge V'\)。再用 (3) 的修复证明，若 \(t=\mathbb E_\nu\tau\)，则对原整窗 \(\mu\) 有
\[
     -\log\mu(\tau=0)\le V-V' + t\log(ezK/t).
\]
这些推导没有把 \(\mathbb E_\nu\tau\) 当成 \(\mathbb E_\mu\tau\)。原整窗期望可以另以
\(\mathbb E_\mu\tau\le \mathbb E_\nu\tau+
 kD(n)(1-e^{L_{n-H+1}-L_n})\) 比较：对每个独立窗口先给定移位，以最大耦合将原样本与相应条件样本配对，失配概率由该条件事件的补集给出。只改变一个窗口的样本会把最少覆盖数改变至多 \(D(n)\)，因为删掉此窗所有已占点就能接到其余窗口的任意覆盖。

尤其在 \(D(h)\ll h^{1-\eta}\) 的已知固定幂上界下，对**任意** \(c<\eta\)、全部物理跨边可定向使每个位置出度至多 \(n^c\)、\(k\le n^{O(1)}\) 的预定窗口，有 \(-\log\mu(\tau=0)\le O_z(n^{-\epsilon})V\) 对某个 \(\epsilon>0\) 成立。取 \(H=\lfloor n^\theta\rfloor\)、\(c/\eta<\theta<1\)。边数期望以每条边起点的真实边际、终点的上界 \(d\) 计数，给 \(t\le d n^c\sum_i\mathbb E_\nu|A_i|\ll d n^c V\)，用到 \(\mathbb E|A_i|\le L_{n-H+1}/\log2\)。又 \(V-V'\le kL_H\ll(H/n)^\gamma V\)，\(\gamma=\log_{25}10\)。删除集的熵用 \(t\log(ezK/t)\le t\log(e(1+z)K)+1/e\) 即可，且 \(V\gg_z n^\gamma\)。所以可取任意 \(\epsilon<\min(\gamma(1-\theta),\eta\theta-c)\)。这提高了此前在原长窗附近选单个低占据 Gibbs 长度给出的零冲突**概率**阈值 \(\eta^2/(1+\eta)\)。该加强使用平移混合的熵和对回原整窗律的精确比较；固定极值模板的确定性逐窗保留已有更早的短移位结果。[单一好长度的证明](translated-hard-core-prefixes-and-sparse-square-interfaces.md) · [固定模板的短移位](weighted-degeneracy-for-joint-square-window-capacity.md)

## 任意多条跨边共用同一已占端点的真实整数布局

给定整数 \(n\ge2,k\ge1\)，存在 \(k+1\) 个长 \(n\) 的实际整数区间，其全部跨窗平方边恰为星形的 \(k\) 条边。所有窗口可置于长 \(O(k^6(n+k)^4)\) 的整数区间中。取中央窗 \(I_n\)，并把第 \(j\) 个叶窗放到 \((Q+j)^2+n-1+I_n\)，\(1\le j\le k\)。当 \(Q\ge n\) 时，中央与该叶之间的差在 \([(Q+j)^2,(Q+j)^2+2n-2]\) 中，惟一平方是左端；它只连中央的最右点和该叶的最左点。

为使不同叶窗之间也无跨边，令 \(Q\) 在整数 \([Q_0,2Q_0]\) 中均匀选取。对 \(i<j,\ d=j-i\)，两起点差为 \(2dQ+j^2-i^2\)。只须排除它距某一平方小于 \(n\) 的情形。取 \(Q_0\ge n+k\)，涉及的根至多 \(O(\sqrt{dQ_0})\) 个；对每个根至多有 \(O(1+n/d)\) 个坏 \(Q\)。对 \(d=1,\ldots,k-1\) 及两端求和，坏概率至多为
\[
   O\!\left((nk^{3/2}+k^{5/2})/\sqrt{Q_0}\right).
\]
取 \(Q_0\) 为 \(k^3(n+k)^2\) 的充分大常数倍即可。此时不同叶窗的距离也大于 \(n\)，上面的所有区间确实不交。

设 \(p\) 为长 \(n\) 真实硬样本的左端占用率，由反射它也是右端占用率。此布局精确满足
\[
 \mathbb E\tau=p[1-(1-p)^k]\le1,\qquad
 \Pr(\tau=0)=1-p[1-(1-p)^k],\qquad
 \mathbb E\,e_\times=kp^2.                                             \tag{4}
\]
所以即使候选跨图的最大度随 \(k\) 任意增长，对整窗 Gibbs 抽样也始终至多需要删一个点，原窗位置和样本分布都不改。由于端点补零计数有 \(p=1-Z_{n-1}/Z_n\)，且双端配置计数非负给出 \(p\ge z/(1+nz)\)，也可取多项式 \(k\) 使期望边数本身很大而覆盖仍至多一。后一个下界可直接由按最左点分解 \(Z_n=1+\sum_{i=0}^{n-1}(Z_{i+1}-Z_i)\)、增量逐项非减及 \(Z_n\ge1+nz\) 证明；等价地取 \(u=Z_n/Z_{n-1}-1\)，由端点递推得 \(1/u\le1/z+n-1\)。[真实端点递推](fixed-activity-simultaneous-square-neighborhood-voids.md)

这个例子的增益源自平方边落在同一物理端点。先前按窗口连接图的退化度处理星形，可以在有限损失内保留各窗的指定模板；这里对布置在原位的独立 Gibbs 样本给出精确覆盖分布和实际物理跨度。它不意味着高密度相邻窗口的平方邻点也主要集中在少数中心。[窗口层带权退化度](weighted-degeneracy-for-joint-square-window-capacity.md)

## 有限检验

取 \(n=8,k=6,Q=170,z=1\)，直接用整数平方根枚举全部跨窗点对，恰得上述六条星边。\(Z_8=37,\ p=12/37\)，于是 \(\mathbb E\tau=27859029408/94931877133\)，\(\mathbb E e_\times=864/1369\)。另取两个相邻长 8 的窗口并改用 \(z=10\)。完全枚举 \(37^2\) 个带权样本对，得到下列四项，共同分母为 \(474411961\)：

|量|分子|
|---|---:|
|真实最少删点的期望|565475200|
|观察左样本后的上界 (2) 再求平均|585075020|
|把全部边定向到同一侧，由 (1) 计费|606399200|
|实际跨边数的期望|758573200|

(2) 与逐边期望之间的节省已出现在真正相邻的区间。将这种节省扩大到所有足够大的相邻窗口，尚须估计实际单侧条件最小割的分布。

```python
from fractions import Fraction
from math import isqrt

n = 8
def square(d):
    return d > 0 and isqrt(d)**2 == d

starts = [0] + [(170+j)**2+n-1 for j in range(1,7)]
edges = {(i,a,j,b) for i,s in enumerate(starts) for j,t in enumerate(starts)
         if i<j for a in range(n) for b in range(n) if square(t+b-s-a)}
assert edges == {(0,n-1,j,0) for j in range(1,7)}
words = [frozenset(i for i in range(n) if mask >> i & 1)
         for mask in range(1 << n)
         if all(not (square(j-i) and (mask>>i)&(mask>>j)&1)
                for i in range(n) for j in range(i+1,n))]
p0 = Fraction(sum(0 in b for b in words),len(words))
assert p0 == Fraction(12,37)
assert p0*(1-(1-p0)**6) == Fraction(27859029408,94931877133)
assert 6*p0*p0 == Fraction(864,1369)

weight = {b: 10**len(b) for b in words}
Z = sum(weight.values())
p = [Fraction(sum(weight[b] for b in words if i in b),Z) for i in range(n)]
nb = [{j for j in range(n) if square(n+j-i)} for i in range(n)]
cover = one = saturated = pairs = 0
for a in words:
    options = [(len(t),set().union(*(nb[i] for i in a-t)))
               for t in words if t <= a]
    one += weight[a]*min(k+sum(p[y] for y in v) for k,v in options)
    for b in words:
        cover += weight[a]*weight[b]*min(k+len(b & v) for k,v in options)
for i in range(n):
    hit = Fraction(sum(weight[b] for b in words if nb[i]&b),Z)
    saturated += p[i]*hit
    pairs += p[i]*sum(p[j] for j in nb[i])
values = [Fraction(cover,Z**2),one/Z,saturated,pairs]
assert values == [Fraction(v,474411961) for v in
                  (565475200,585075020,606399200,758573200)]
```
