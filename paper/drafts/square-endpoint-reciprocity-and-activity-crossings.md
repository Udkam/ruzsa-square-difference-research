# 平方端点的倒数递推与跨尺度概率的符号翻转

研究笔记，2026-11-26。设 \(I_t=[0,t)\cap\mathbb Z\)。在差的绝对值是正平方的两点之间连边，写 \(D(t)\) 为独立数。对活度 \(z>0\) 令
\[
 Z_t(z)=\sum_{A\subseteq I_t\ \mathrm{independent}} z^{|A|},\qquad
 R_t=Z_{t+1}/Z_t,\qquad u_t=R_t-1 .
\]
\(Z_0=1\)，所有 \(u_t>0\)。在给定的有限区间中，以 \(z^{|A|}/Z\) 为概率抽一份独立集，称为硬核测度。本笔记检验能否在固定的四区间上保持两类跨翼路径出现概率的次序，或通过连续增大活度推到极值配置。真实平方图可以有三次排序翻转。对每一个充分大的容量跳点，还可指定距它 \(O(\sqrt N)\) 的窗口，使稀薄活度和大活度的排序相反。[四区间路径与计数恒等式](four-interval-alternating-square-bridges.md)

## 每一个平方尺度的准确递推

在 \(I_{t+1}\) 两端分别标出 \(0,t\)，\(t\ge1\)。令 \(J=\{1,\ldots,t-1\}\)。写 \(Q_0,Q_t\) 为这两个端点在 \(J\) 内的平方邻点集。在 \(J\) 的硬核测度下设
\[
 K_t=\mathbf 1_{t\ \text{非平方}}\, z^2\Pr\{A\cap(Q_0\cup Q_t)=\varnothing\}.
\]
对是否同时占据两个端点作容斥，得到多项式恒等式
\[
 Z_{t+1}-2Z_t+Z_{t-1}
      =\mathbf 1_{t\ \text{非平方}}\, z^2 Z_{J\setminus(Q_0\cup Q_t)}. \tag{1}
\]
右侧记号是指定诱导子图的独立多项式。直接把两个端点加入一个避开其邻点的中段独立集，就得到右侧计数。除以 \(Z_t\) 给出
\[
 u_t=\frac{u_{t-1}+K_t}{1+u_{t-1}},\qquad
 R_t-R_{t-1}=\frac{K_t-u_{t-1}^2}{1+u_{t-1}}.                         \tag{2}
\]
因此每个正整数 \(q\) 均满足
\[
 \frac{1}{R_{q^2}-1}=\frac{1}{R_{q^2-1}-1}+1.                        \tag{3}
\]
每个非平方 \(t\) 处，(1) 右侧的 \(z^2\) 系数恰为一，故 (3) 的等式在该处严格变成小于。所有 \(z>0\) 可同时取。若 \(D(t+1)>D(t)\)，长 \(t+1\) 窗口的每份极值集都必须含两端点，否则可缩进长 \(t\) 的窗口。因此 \(t=q^2\) 一定有 \(D(t+1)=D(t)\)。

## 一个跳点同时与所有较小平方尺度比较

设 \(0\le n<N,\ k=\lfloor\sqrt N\rfloor,\ j=k-\lfloor\sqrt n\rfloor\ge1\)，令 \(p=z/(1+z)\)。有如下显式不等式
\[
 R_n(z)-R_N(z)
 \ \ge\ zp\bigl(j-\tfrac52 k^2z\bigr)
 \ \ge\ \tfrac12 jzp
 \qquad \left(0<z\le \frac{j}{5k^2}\right).                           \tag{4}
\]
第一步的估计对所有 \(z>0\) 有效。

**证明。** 把右端点 \(t\) 加到 \(I_t\) 时，它在原区间恰有 \(\lfloor\sqrt t\rfloor\) 个平方邻点。记 \(P_t\) 为原硬核测度中至少选到其中一个的概率，则 \(R_t=1+z(1-P_t)\)。任意有限图中，单点的占用概率为 \(p\) 乘以全部邻点为空的概率，因此至多 \(p\)。依次条件于若干邻点为空，仅从图上删除这些邻点，其余仍服从诱导图的硬核测度。故度数不超过 \(2k\) 的点的占用概率至少为 \(p(1-p)^{2k}=p(1+z)^{-2k}\)。两指定点若相邻则同占概率为零，否则先条件于第一个被选，删去其闭邻域后第二个占用概率仍至多 \(p\)。于是 \(P_n\le(k-j)p\)，而一次截断容斥给出
\[
 P_N\ge kp(1+z)^{-2k}-\tbinom{k}{2}p^2
      \ge kp(1-\tfrac52 kz).
\]
最后一步用了 \((1+z)^{-2k}\ge1-2kz\) 与 \(p\le z\)。将两估计相减即得 (4)。

**每个跳点的符号翻转。** 若 \(D(N+1)=D(N)+1\)，\(k=\lfloor\sqrt N\rfloor\ge2\)，对每个 \(1\le j<k\) 取 \(n_j=(k-j)^2\)。对所有这些窗口 (4) 同时成立。另一方面 \(Z_t\) 的次数恰为 \(D(t)\)，首项系数为正，且所有 \(n_j\) 均为容量平台。因此
\[
 \lim_{z\to\infty}R_N(z)/R_{n_j}(z)=+\infty .
\]
所以每对 \(N,n_j\) 的次序在正活度域中至少翻转一次。\(j=1\) 时 \(N-(k-1)^2\le4k-1\)，两窗口长度之比趋于一。此类实际 \(N\) 有无穷多，例如平方差图在 \(I_t\) 上最大度至多 \(2\sqrt t\)，贪心即得 \(D(t)\to\infty\)。

这也是精确的跨翼路径概率排序反转。取长度 \(1,n_j,N-n_j\) 的左翼、中段、右翼，两套配分函数乘积之比恰为 \(R_N/R_{n_j}\)。无跨翼路径的加权总数在两类中相同且严格为正，因此跨翼路径出现概率之差与该比值减一同号。不同 \(j\) 都使用同一 \(Z_{N+1}/Z_N\)。

## 同一对等长窗口中恰有三次反转

取左、右翼各长 \(3\)，中段长 \(40\)，窗口为 \(I_{43},3+I_{43}\)。置
\[
 B(z)=Z_{46}(z)Z_{40}(z)-Z_{43}(z)^2.
\]
真实容量为 \(D(40)=12,\ D(43)=13,\ D(46)=13\)，故零温的加性容量差为 \(-1\)。在四个正有理活度处，\(B\) 的符号依次为

| \(z\) | \(1/8\) | \(1/2\) | \(16\) | \(32\) |
|---|---:|---:|---:|---:|
| \(\operatorname{sgn}B(z)\) | \(+\) | \(-\) | \(+\) | \(-\) |

其非零系数的符号按次数分组为 \(+\)（3 至 10）、\(-\)（11 至 22）、\(+\)（23 至 25）、\(-\)（26）。由笛卡尔符号法则，正根计重数至多三个。四个活度的符号给出三个不交开区间，每个都含正根，因此这三个根全部单重。作为平台的对照例，改取两翼各长 \(4\)、中段长 \(15\)，则 \(D(23)+D(15)-2D(19)=0\)，配分函数差在 \(1/8,1/2,1,4\) 的符号却依次为负、正、负、正，同样恰有三个单正根。两例均由下面的整数和分数运算直接核验。

\(\log Z_t(z)\) 在固定 \(z>0\) 时仍含增长指数的信息。事实上 \(\log Z_t(z)\) 在 \(D(t)\log(1+z)\) 与 \(D(t)\log(1+t\max(1,z))\) 之间，故 \(\log\log Z_t(z)\) 与 \(\log D(t)\) 之差为 \(O_z(\log\log(2+t))\)（对充分大 \(t\)）。这个误差可以进入固定比例中点的带符号积分。上述反例排除了让每个有限窗口的路径概率排序随活度单调的做法。仍缺能够控制**整段尺度累积**的平方邻点联合空缺概率估计，例如 (2) 中 \(K_t-u_{t-1}^2\) 的有效抵消。[熵维数与容量的比较](entropy-dimension-and-square-interfaces.md) · [带符号中点判据](a-fixed-proportional-midpoint-integral-criterion.md)

还可定量说明 (3) 单独进入求和时的分量有多大。固定 \(z>0\)，令 \(\gamma=\log_{25}10>1/2\)。模 \(25\) 中个位模 \(5\) 取 \(0,2\) 的十个数字可任意逐位拼接。两数的最低不同数字之差，或模 \(5\) 为 \(\pm2\)，或被 \(5\) 恰整除一次；再乘 \(25\) 的整数次幂仍不可能成为平方。因此 \(D(N)\gg N^\gamma\)。写 \(L_N=\log Z_N=\sum_{t<N}\log R_t\)。即使去除距某个正平方不超过 \(t^\theta\) 的全部指标，其中 \(0\le\theta<\gamma-1/2\)，保留下来的和 \(L_N^*\) 仍满足
\[
 0\le L_N-L_N^*\ll_z N^{1/2+\theta},\qquad
 \log L_N-\log L_N^*\ll_z N^{1/2+\theta-\gamma}
\]
（第二式对充分大的 \(N\) 成立）。这些指标总共只有 \(O(N^{1/2+\theta})\) 个，每一项至多为 \(\log(1+z)\)，而 \(L_N\ge D(N)\log(1+z)\)。因此只累加平方附近的局部排序，其总质量在前缀上可忽略。要利用 (3) 约束指数，还须证明它能影响其余绝大多数端点的联合空缺项。

### 独立复核代码

递归始终从小到大加入下一个点，删去与新点差正平方的候选点，故每个真实独立集恰被遍历一次。按最大点累加即可在一次遍历中同时得到所有前缀的独立多项式。代码使用 Python 标准库。

```python
from fractions import Fraction
from math import isqrt

width = 46
later_neighbors = [
    sum(1 << (i + q*q) for q in range(1, isqrt(width-1-i) + 1))
    for i in range(width)
]
prefix = [[0]*(width + 1) for _ in range(width + 1)]
prefix[0][0] = 1

def visit(remaining, size):
    while remaining:
        bit = remaining & -remaining
        remaining ^= bit
        i = bit.bit_length()-1
        prefix[i+1][size+1] += 1
        visit(remaining & ~later_neighbors[i], size+1)

visit((1 << width)-1, 0)
for i in range(1, width+1):
    prefix[i] = [a+b for a,b in zip(prefix[i-1], prefix[i])]

def product(a, b):
    coeff = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            coeff[i+j] += x*y
    return coeff

def check(n, h, activities):
    outer = product(prefix[n+2*h], prefix[n])
    inner = product(prefix[n+h], prefix[n+h])
    coeff = [a-b for a,b in zip(outer,inner)]
    sign = lambda x: (x>0)-(x<0)
    runs = []
    for i, x in enumerate(coeff):
        if x:
            if runs and runs[-1][0] == sign(x):
                runs[-1][2] = i
            else:
                runs.append([sign(x),i,i])
    evaluations = [
        sign(sum(x*z**i for i,x in enumerate(coeff))) for z in activities
    ]
    capacities = [max(i for i,x in enumerate(prefix[t]) if x)
                  for t in (n,n+h,n+2*h)]
    print(capacities,runs,evaluations)
    return runs,evaluations

runs, evaluations = check(40,3,list(map(Fraction,["1/8","1/2","16","32"])))
assert runs == [[1,3,10],[-1,11,22],[1,23,25],[-1,26,26]]
assert evaluations == [1,-1,1,-1]
runs, evaluations = check(15,4,list(map(Fraction,["1/8","1/2","1","4"])))
assert len(runs)==4 and evaluations == [-1,1,-1,1]
```
