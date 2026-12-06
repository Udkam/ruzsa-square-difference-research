# 用多个余类避开平方的两个相邻偏移

令 \(I_N=[0,N)\cap\mathbb Z\)，\(D(N)\) 为无正平方差极值，\(B_1(N)\) 同时禁止所有正值 \(r^2+s\)，其中 \(r\ge1\)、\(s\in\{-1,0,1\}\)。对于充分大的 \(N\)，有
$$
              B_1(N)\gg N^{1/4}(\log N)\,D(\lfloor\sqrt N\rfloor).
              \tag{1}
$$
相对于只使用一个素数余类的构造，式 (1) 多出一个无界的对数因子。下文另证，在 \(p\equiv3\bmod4\) 时，即使允许所有余类、高位和中位点集自行变化，几乎填满中位的单元对真正极值也只能贡献一个按幂次衰减的比例。[单余类构造和无进位等式](two-sided-square-bands.md)

## 同时使用至少对数多个素数余类

取素数 \(p\equiv1\bmod4\)，以 \(\chi\) 表示勒让德符号。有一个 \(C\subseteq\mathbb F_p\)，满足
$$
 |C|\ge (1/6-o(1))\log_2 p,\qquad
 \chi(c-c'+s)=-1\quad(c\ne c',\ s=-1,0,1).                 \tag{2}
$$
设已选 \(k\) 个元素，令 \(T=\{c+j:c\text{ 已选},\ j=-1,0,1\}\)，取不同值后其大小 \(m\le3k\)。新元素要使 \(\chi(x-t)=-1\) 对全部 \(t\in T\) 成立。因为 \(\chi(-1)=1\)，这也保证反方向的条件。对 \(x\notin T\)，指示函数为 \(2^{-m}\prod_{t\in T}(1-\chi(x-t))\)。在全体 \(x\) 上展开，非空子集所给的多项式是不同线性因子的乘积，Weil 界至多为 \((m-1)\sqrt p\)。去掉 \(T\) 花费至多 \(m\)，所以可选点至少有 \(p/2^m-m\sqrt p-m\) 个。当 \(3k\le\frac12\log_2p-2\log_2\log_2p\) 时，对充分大的 \(p\) 该数为正。这是 Paley 图指定邻接型的标准特征和论证。[Weil 估计，定理 3.7](https://people.cs.uchicago.edu/~laci/papers/span1.pdf) [Blass、Exoo、Harary 的 Paley 邻接定理](https://doi.org/10.1002/jgt.3190050414)

取 \(n\ge1\)、\(T_n=\lceil\sqrt n\rceil+2\)、\(p>2T_n\)。任取实现 \(D(n)\) 的 \(A\subset I_n\)，用 \(0,\ldots,p-1\) 表示 \(C\)。先取
$$
 V=\{p^2a+pb+c:a\in A,\ 0\le b<p-2T_n,\ c\in C\}.
$$
这些点位于 \(I_{p^2n}\) 且表示唯一。取其中点数最多的一个模 \(3\) 余类 \(V'\)，由 \(r^2\not\equiv-1\bmod3\) 排除 \(r^2+1\)。来自不同 \(c\) 的两点若相差 \(r^2+s\)，即有 \(c-c'-s\equiv r^2\bmod p\)，与 (2) 矛盾。同一 \(c\) 上，余下的 \(r^2-j^2\)（\(j=0,1\)）要求 \(r=pt\pm j\)。有 \(|t|\le T_n\)，且
$$
 p(\Delta a-t^2)=\pm2jt-\Delta b,\qquad |\pm2jt-\Delta b|<p .
$$
因此 \(\Delta a=t^2\)，由 \(A\) 无平方差知 \(t=0\)，原差为零。得到
$$
        B_1(p^2n)\ge |C|(p-2T_n) D(n)/3 .                   \tag{3}
$$
用固定模数的算术级数素数定理，在 \(4N^{1/4}\le p\le 8N^{1/4}\) 中取 \(p\equiv1\bmod4\)，令 \(n=\lfloor N/p^2\rfloor\)。此时 \(T_n\le p/4\) 对充分大的 \(N\) 成立，而 \(I_{\lfloor\sqrt N\rfloor}\) 被常数个长度至多 \(n\) 的区间覆盖，故 \(D(n)\gg D(\lfloor\sqrt N\rfloor)\)。代入 (2)、(3) 即得 (1)。[固定模数的素数定理](https://kskedlaya.org/ant/chap-primes-in-ap.html) [进位引理的 Lean 证明](../../MathlibResearch/SquareOffsetLift.lean)

## 整个模数直接检验不同余类的代价

若不同已用 \(c\) 的普通平方差已经在模 \(p\) 下双向排除，则 \(p\equiv1\bmod4\) 时至多有 \(\sqrt p\) 个这样的 \(c\)。取任一非剩余 \(v\)，映射 \(C^2\to\mathbb F_p,\ (x,y)\mapsto x+vy\) 是单射，因为碰撞会让一个非零差同时为非剩余和 \(v\) 乘以非剩余。\(p\equiv3\bmod4\) 时，每个非零差及其负数中恰有一个平方，故至多有一个 \(c\)。

在 \(I_{p^2n}\) 中，即使各类内部任意选择点，对一个 \(c\) 再固定 \(b\in I_p\)，所有高位 \(a\) 必须无平方差。故双向模条件总共最多容许 \(p^{3/2}D(n)\) 个点。用已知的全尺度下界 \(D(p^2n)\ge c_0p^{2\gamma}D(n)\)，其中 \(\gamma>3/4\)，得这些点占 \(D(p^2n)\) 的比例至多为 \(c_0^{-1}p^{3/2-2\gamma}\)。这个比较对每个尺度都成立。要比较真实的全区间极值，需利用有模平方关系的不同余类仍可同时部分占用这一事实。[全尺度放大估计](square-difference-exponent.md)

## 任意真实集合中几乎填满的中位列

令 \(E\subset I_{p^2n}\) 为任意无平方差集，\(p\) 为奇素数。对每个 \(a\in I_n,c\in I_p\)，写
$$
 F_{a,c}=\{b\in I_p:p^2a+pb+c\in E\},\qquad h_p=\lfloor(p+1)/4\rfloor.
$$
若 \(c\ne c'\)，并且在某一方向上 \(d=c-c'\) 是模 \(p\) 的平方，取 \(1\le r\le(p-1)/2\) 满足 \(r^2\equiv d\bmod p\)。有 \(h=(r^2-d)/p\in[0,h_p]\)。下界来自 \(r^2-d>-p\)，上界来自
\((r^2-d)/p\le (p-1)^2/(4p)+(p-1)/p=p/4+1/2-3/(4p)\) 并取整。在固定 \(a\) 的两列中，\(b'=0,\ldots,p-h-1\) 与 \(b=b'+h\) 给出 \(p-h\) 对端点互不相同的真实平方差。因此
$$
             |F_{a,c}|+|F_{a,c'}|\le p+h\le p+h_p .         \tag{4}
$$
在 \(p\equiv3\bmod4\) 时，每个 \(a\) 最多有一列满足 \(|F_{a,c}|>(p+h_p)/2\)。**任意真正无平方差集**落在这样的列中的总点数至多为 \(np\)。当 \(p\asymp N^{1/4},\ n\asymp N/p^2\) 时，这些列合计只有 \(O(N^{3/4})\) 个点，占 \(D(N)\) 的比例为 \(O(N^{3/4-\gamma})\)。这里没有规定不同余类使用哪些高位、不同列怎样删点、各列是否平移。对 \(p\equiv1\bmod4\)，同一 \(a\) 的这类 \(c\) 双向模无边，故至多 \(\sqrt p\) 列。

式 (4) 中给定一次真实平方差所得的容量界已通过 Lean 内核检查。证明将第二列平移 \(h\) 后与第一列取并，两个集合互不相交，并集包含于长度 \(p+h\) 的区间。[Lean 列容量定理](../../MathlibResearch/SquareOffsetLift.lean#L77)

若关注完整中位区间，临界密度还可降低。固定 \(\beta>1/4\)，把同一 \(a\) 上各列所含的长度至少 \(\beta p\) 的整数区间各选一个。将左端点按长度不超过 \((\beta-1/4)p/2\) 的箱子分组。同组两个区间的交集对充分大的 \(p\) 含至少 \(h_p+1\) 个连续整数，能够同时取到相距 \(h\) 的两个中位。对 \(p\equiv3\bmod4\)，仍由真实平方差知每箱至多一列。于是每个高位最多有 \(O(1/(\beta-1/4))\) 列包含这样的区间。在近极值集上，上述幂次比例界也适用于这种允许漂移的中位区间。

若 \(E\) 还要避开 \(r^2+1\)，则 \(p\equiv1\bmod4\) 时每个单元都有更强的自身限制。取 \(1\le r\le(p-1)/2\) 使 \(r^2\equiv-1\bmod p\)，令 \(h=(r^2+1)/p\)，则 \(1\le h\le p/4\)。同一单元中相距 \(h\) 的两个中位产生被禁的正差 \(r^2+1\)。将 \(I_p\) 按模 \(h\) 排成若干条链，每条长度为 \(v\) 的链至多选 \(\lceil v/2\rceil\) 点。若 \(h\le p/5\)，总计不超过 \((p+h)/2\le3p/5\)。若 \(p/5\le h\le p/4\)，链长为四或五；长度为五的有 \(p-4h\) 条，总计至多 \(2h+(p-4h)=p-2h\le3p/5\)。因此这支素数上，每个中位列都至多填 \(3p/5\)，每个连续被选区间至多长 \(h\)。两支素数合并，任一真正双侧加厚集在大于 \((p+h_p)/2\) 的稠密列上至多有 \(np\) 点。

## 有限实例

取 \(p=1009,n=3,A=\{0,2\}\)，则 \(D(3)=2\)，因为三个连续整数中不能选相邻点。按从小到大的次序贪心检查 (2) 得 \(C=\{0,52,130,182\}\)。式 (3) 的实际模 \(3\) 最大类有 2670 个点，超过这些参数下任何单个模 \(p\) 类的上界 \(pD(3)=2018\)。下列 Python 逐一检验正差 \(r^2+s\)，输出 2670 和 True。

~~~python
from math import isqrt

p = 1009
residues = {r*r % p for r in range(p)}
C = []
for c in range(p):
    if all((c-z+s) % p not in residues for z in C for s in (-1, 0, 1)):
        C.append(c)
assert C == [0, 52, 130, 182]
raw = {p*p*a+p*b+c for a in (0, 2) for b in range(p-8) for c in C}
V = max(({x for x in raw if x % 3 == j} for j in range(3)), key=len)
root_bound = isqrt(max(V)-min(V)+1)
forbidden = {r*r+s for r in range(1, root_bound+1) for s in (-1, 0, 1) if r*r+s > 0}
print(len(V), all(v+d not in V for v in V for d in forbidden))
~~~

式 (1) 改善点数而保持先前的幂指数。式 (4) 约束具体整数边，但没有约束所有中等密度的中位列。它们对全区间 \(B_1(N)\) 和 \(D(N)\) 的差距仍留下空间。
