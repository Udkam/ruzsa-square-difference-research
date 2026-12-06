# 九进制稀疏词在有向三进平方条件下的区间极值

取九进制数位 \(B=\{0,2,5,8\}\)。在全部 \(n\) 位 \(B\) 字中选一个子集，要求每个正差在 \(\mathbb Q_3\) 中都不是平方，记最大点数为 \(M_n\)。以下证明

\[
c R^n\le M_n\le C R^n,\qquad R=3.00305118969161\ldots .
\tag{1}
\]

这里允许任意选取完整词。证明还对每段连续索引给出匹配的上下界。由于整数平方在 \(\mathbb Q_3\) 中也是平方，(1) 的下界适用于真实整数无平方差极值。若要严格超过这里的底数，就需要保留某些在 \(\mathbb Q_3\) 中为平方、在整数中为非平方的正差。

## 词索引与精确区间递推

定义 \(b_0=0,\ b_1=2,\ b_2=5,\ b_3=8\)。把非负整数 \(j=\sum_i r_i4^i\) 映为 \(\phi(j)=\sum_i b_{r_i}9^i\)。两种展开中最高的不同数位都决定大小，故 \(\phi\) 严格递增。区间 \([0,4^n)\) 经此映射恰好给出所有 \(n\) 位词，允许前导零。给定整数 \(0\le a\le b\)，记 \(F(a,b)\) 为 \(\{\phi(j):a\le j<b\}\) 中满足有向三进平方条件的最大点数。这里的区间长度 \(L=b-a\) 计算候选词数。特别地，\(M_n=F(0,4^n)\)。

正整数 \(v=3^eu,\ 3\nmid u\) 在 \(\mathbb Q_3\) 中为平方，当且仅当 \(e\) 为偶数且 \(u\equiv1\pmod3\)。必要性来自赋值和模 \(3\) 平方剩余。充分性中，从 \(1\bmod3\) 开始逐层提升平方根。若 \(y^2\equiv u\pmod{3^k}\)，则 \((y+t3^k)^2\equiv y^2+2yt3^k\pmod{3^{k+1}}\)，且 \(2y\) 为模 \(3\) 单位，因此存在适当的 \(t\) 消去下一位误差。所得相容平方根在 \(\mathbb Z_3\) 中给出 \(u\) 的平方根。

按最低索引数码 \(r=j\bmod4\) 分支，有 \(\phi(4j'+r)=9\phi(j')+b_r\)。跨分支时有两条规则。

1. \(r=0\) 支中任一点必须小于其余三支中的每个选中点。如果它更大，则正差模 \(3\) 为 \(1\)，违反平方条件。如果它更小，则正差模 \(3\) 为 \(2\)，这一对必定安全。
2. 在两个不同非零支中，正差模 \(9\) 为 \(3\) 或 \(6\)，赋值恰为 \(1\)，不限制两点的整数次序。

同一支内的每个差都是剥去最低数位后对应差的 \(9\) 倍，平方条件完全保持。给定 \([c,e)\)，其第 \(r\) 支剥去最低索引数位后占据的索引区间为

\[
I_r(c,e)=
\left[\left\lceil\frac{c-r}{4}\right\rceil,
      \left\lceil\frac{e-r}{4}\right\rceil\right).
\]

以下用 \(F(I)\) 表示该半开区间的极值。对于 \(b-a\ge2\)，两条规则给出精确递推

\[
F(a,b)=\max_{a\le k\le b}
\left(F(I_0(a,k))+\sum_{r=1}^3 F(I_r(k,b))\right).
\tag{2}
\]

实际点集的零支和非零组被某个整数切点 \(k\) 分开，空组允许切在端点，故得到上界。反过来，在四个子区间各取最优集并还原最低数位。零支全部位于非零组之前，而不同非零支之间没有限制，故四个选择可以同时实现。长度为 \(0\) 或 \(1\) 时，\(F(a,b)=b-a\)。

## 临界指数及两个与位置无关的常数

定义 \(d\in(\log_4 3,1)\) 为下式的解。

\[
4^d=\max_{0\le t\le1}\{t^d+3(1-t)^d\}
   =\left(1+3^{1/(1-d)}\right)^{1-d}.
\tag{3}
\]

对 \(0<d<1\)，求导给出唯一最大点 \(\theta=(1+3^{1/(1-d)})^{-1}\)。当 \(d=\log_4 3\) 时，右侧严格大于 \(3\)。当 \(d\uparrow1\) 时，右侧趋于 \(3\)，而左侧趋于 \(4\)。右侧随 \(d\) 单调不增，左侧严格递增，因而解唯一。数值上 \(d\approx0.79321453356555\)，\(\theta\approx0.00490388340640\)，\(R=4^d\)。式 (3) 还意味着对任意 \(u,v\ge0\) 有 \(u^d+3v^d\le4^d(u+v)^d\)。

**定理。** 存在常数 \(c,C>0\)，使任意非空连续索引区间 \(I\) 都满足

\[
c|I|^d\le F(I)\le C|I|^d .
\tag{4}
\]

**上界。** 对任意满足平方条件的非空索引集 \(S\) 按直径 \(D=\max S-\min S\) 归纳。令 \(s=1/7\)，证明 \(|S|\le C(D+s)^d\)。当零支和非零组同时非空时，以 \(u\) 表示剥去最低数位后的零支直径，以 \(v\) 表示剥去最低数位后最大的非零支直径。原零支的直径为 \(4u\)，取得 \(v\) 的原非零支直径为 \(4v\)。两组严格隔开至少一个索引单位，所以 \(4u+4v+1\le D\)。应用归纳假设及 (3) 得

\[
 |S|\le C\!\left((u+s)^d+3(v+s)^d\right)
 \le C\,4^d(u+v+2s)^d
 \le C(D+s)^d ,
\]

最后一步使用 \(8s-1=s\)。当只有零支时，子支直径至多 \(D/4\)。当只有非零组时，总数至多 \(3C(D/4+s)^d\)；因 \(3<4^d\)，对全部充分大的 \(D\) 有 \(3(D/4+s)^d\le(D+s)^d\)。所有小直径可由 \(|S|\le D+1\) 统一选取归纳常数 \(C\)。由于 \(D\le|I|-1\)，得到 (4) 的上界。

**下界。** 对长度 \(L\ge1\) 归纳，同时证明所有位置的区间都满足 \(F(I)\ge c(L+3)^d\)。把区间前 \(\lfloor\theta L\rfloor\) 个索引分给零支，其余索引分给三个非零支。每段长度 \(\ell\) 中，指定模 \(4\) 余类至少出现 \(\lfloor\ell/4\rfloor\) 次。故零支子区间长度至少为 \(\theta L/4-2\)，每个非零支子区间长度至少为 \((1-\theta)L/4-2\)。对每支分别令 \(t=\theta\) 或 \(t=1-\theta\)，相应长度 \(L'\) 均满足 \(L'+3\ge t(L+3)/4\)。

对所有充分大的 \(L\)，这些子区间都非空且严格短于原区间，由 (2)、归纳和 (3) 得

\[
 F(I)\ge c\left(\frac{L+3}{4}\right)^d
              \bigl(\theta^d+3(1-\theta)^d\bigr)
       =c(L+3)^d.
\]

在剩余的有限种长度上，任何位置的区间至少可选一点，取足够小的统一 \(c>0\) 即可开始归纳。这证明 (4)，代入 \(L=4^n\) 即得 (1)。各区间允许分别选取其最优集。用包含完整 \(n\) 位词的整数区间长度 \(9^n\) 来衡量，指数为 \(\log R/\log9\approx0.50046265019181\)。

## 有限复算

按 (2) 计算，深度 \(n=0,1,2,3,4,5\) 的 \(M_n\) 依次为 \(1,4,13,40,121,364\)。对长度 \(16\)、起点分别为 \(0,3,6,37,101\) 的区间，极值依次为 \(13,10,9,9,9\)。以下程序还对每个长度 \(16\) 的例子检查全部 \(65\,536\) 个子集。这项穷举直接在原始数值差上测试三进平方，不使用分支判据。可在仓库根目录用 Python 3.9 或更高版本运行下面的命令，直接执行本文唯一的 Python 代码块。

~~~powershell
python -c "from pathlib import Path; t=Path('paper/drafts/signed-nine-rank-intervals.md').read_text(encoding='utf-8'); f=chr(96)*3; exec(t.split(f+'python'+chr(10),1)[1].split(chr(10)+f,1)[0])"
~~~

```python
from functools import cache


@cache
def optimum(a, b):
    if b - a <= 1:
        return b - a
    best = 0
    for cut in range(a, b + 1):
        count = optimum((a + 3) // 4, (cut + 3) // 4)
        for r in (1, 2, 3):
            count += optimum((cut + 3 - r) // 4, (b + 3 - r) // 4)
        best = max(best, count)
    return best


def value(j):
    out, power = 0, 1
    while j:
        j, digit = divmod(j, 4)
        out += (0, 2, 5, 8)[digit] * power
        power *= 9
    return out


def square_in_q3(v):
    assert v > 0
    exponent = 0
    while v % 3 == 0:
        v //= 3
        exponent += 1
    return exponent % 2 == 0 and v % 3 == 1


def exhaustive(a, b):
    points = [value(j) for j in range(a, b)]
    earlier_neighbours = [
        sum(1 << j for j, y in enumerate(points[:i]) if square_in_q3(x - y))
        for i, x in enumerate(points)
    ]
    good = bytearray(1 << len(points))
    good[0] = 1
    best = 0
    for subset in range(1, len(good)):
        i = subset.bit_length() - 1
        rest = subset ^ (1 << i)
        if good[rest] and not (earlier_neighbours[i] & rest):
            good[subset] = 1
            best = max(best, bin(subset).count("1"))
    return best


depth_values = [optimum(0, 4**n) for n in range(6)]
assert depth_values == [1, 4, 13, 40, 121, 364]
starts = [0, 3, 6, 37, 101]
shifted = [exhaustive(a, a + 16) for a in starts]
assert shifted == [optimum(a, a + 16) for a in starts] == [13, 10, 9, 9, 9]
print(depth_values, shifted)
```

式 (3) 的根与固定字母表有序高位标签构造所得的增长底数一致。该构造显式给出下界，本稿的区间分割同时处理任意整词子集。Krachun 在平方基数下用最低不同数位的有向平方关系建立秩序，并分别考察单一素数和多个素数的构造。[有序高位标签稿](ordered-word-tags.md) · [Krachun，第 2 节](https://arxiv.org/html/2608.01325v1#S2)
