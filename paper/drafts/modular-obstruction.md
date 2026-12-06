# 近极值无平方差集合在单个模数下的平方差圈

研究笔记，2026 年 11 月 24 日。文献截点为 2026 年 11 月 23 日。下文给出纸笔推导，记 $\log$ 为自然对数。

令 $D(N)$ 为 $[N]=\{1,\ldots,N\}$ 中无正平方差集合的最大大小。给定模数 $m\ge2$ 和整数集 $A$，在 $A\bmod m$ 的不同剩余类之间定义有向边 $x\to y$，条件是 $y-x$ 在 $\mathbb Z/m\mathbb Z$ 中是平方。Krachun 的有秩块要求存在一个秩函数，沿每条这样的边严格递减。本笔记研究能否直接把每个足够接近极值的整数集合投影成一个这样的块。[Ruzsa 原问题，§4](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf) [Krachun，引理 4](https://arxiv.org/html/2608.01325v1#S2)

## 命题

对每个充分大的整数 $N$，记

$$
g=\sqrt{\log\log N},\qquad T=\left\lfloor\exp((\log N)/g)\right\rfloor,\qquad
M_N=N^{g/8},\qquad
L=\left\lfloor\frac{\sqrt N}{100T^2(T+1)^2\log N}\right\rfloor .
$$

存在 **同一个** 无正平方差集合 $A_N\subset[N]$，满足 $|A_N|\ge(1-1/(25\log N))D(N)$，且有以下性质。任取整数 $2\le m\le M_N$，再任取 $F\subset A_N$ 且 $|F|<L$。

1. 无需解析数论假设，$A_N\setminus F$ 中有两个整数，它们的正差是模 $m$ 的单位平方。
2. 使用狄利克雷 $L$ 函数的广义黎曼猜想（Dirichlet GRH），$(A_N\setminus F)\bmod m$ 的有向平方差图含一个圈，圈上的每个差都是单位平方。因此该剩余类集上不存在沿每条边严格递减的秩函数。

这里 $M_N$ 最终超过每个固定次幂 $N^C$，而 $\log L/\log N\to 1/2$。删点数按原整数集计算。不同整数段投影后可以重合。上述圈的结论只要求有一个完整整数段幸存。

## 1. 为每个模数找到一个平方差

对范围内的任一 $m$，记 $U=(\mathbb Z/m\mathbb Z)^\times$，$h=[U:U^2]$，$r=\omega(m)$ 为不同素因子的个数。有限交换群的平方映射给出 $h=|\{x\in U:x^2=1\}|$。在奇素数幂 $p^a$ 下，因 $p$ 不能同时整除 $x-1,x+1$，只有 $\pm1$ 两个解。对 $a\ge3$ 考察模 $2^a$ 的方程，此时，$x-1,x+1$ 之一的 $2$ 进赋值为 $1$，故另一项须被 $2^{a-1}$ 整除，所以至多四个解。$a\le2$ 时直接计数。中国剩余定理给出 $h\le 2^{r+1}$。

由 $m\ge(r+1)!$ 知，对充分大的 $N$，所有 $m\le M_N$ 均满足 $r<\log N/(2g)$。否则 $\log(r/2)\ge(3/4)\log\log N$，因而

$$
\log m\ \ge\ (r/2)\log(r/2)\ \ge\ (3/16)g\log N\ >\ \log M_N .
$$

特别地，$r+2^{r+1}<T$。由素数个数的切比雪夫上下界，充分大时 $(T,T^2]$ 中至少有 $T$ 个素数。一次选定其中 $T$ 个，组成 $\mathcal P$。至多 $r$ 个整除 $m$，其余素数分布在 $h$ 个单位平方类中。故有不同的 $p,q\in\mathcal P$ 与 $m$ 互素且属于同一类，于是

$$
d=pq=(p/q)q^2\pmod m\ \in U^2 .
$$

上式的 $p/q$ 在 $U$ 中计算。整数 $pq$ 本身为非平方。这一素数对碰撞使用了伪平方文献中的抽屉原理。Pomerance 和 Shparlinski 在针对所有小素数的版本中明确将这一观察归功于 Soundararajan。[Pomerance–Shparlinski，§1.1，第 2–3 页](https://math.dartmouth.edu/~carlp/PDF/PseudoPowers-2.pdf#page=3)

## 2. 把所有候选差同时放进一个近极值集合

设 $B\subset[N]$ 是任意一个大小为 $D(N)$ 的无正平方差集合，$H=\lfloor N/2\rfloor$。对每个无序素数对 $\{p,q\}\subset\mathcal P$ 和 $d=pq$，在 $[H]$ 中放入 $L$ 段公差为 $d$ 的等差数列，每段形如

$$
P(t,d)=\{t,t+d,\ldots,t+Td\}.
$$

段内每个正差为 $jd$，其中 $1\le j\le T<p,q$，故其素因子 $p$ 的赋值恰为 $1$。所有点在整数意义下都能安排为彼此不重合，且所有段的并 $S$ 无正平方差。为看清这一点，按任意顺序逐段选择起点。段跨度 $Td\le T^5=o(N)$，故 $[H]$ 中有 $H-Td\ge N/3$ 个候选起点。所有段加起来的点数至多

$$
S_{\max}=(T+1)\binom T2L\ \le\ \frac{\sqrt N}{200(T+1)\log N}.
$$

对一个旧点 $s$ 和一个新位置 $t+jd$，相等或者相差正平方至多排除 $2\lfloor\sqrt N\rfloor+1$ 个起点，因为相关差的绝对值至多为 $N$。全部旧点和新位置合计排除至多 $(2\sqrt N+1)(T+1)S_{\max}<N/10$ 个起点。逐段选取即可。

从 $0,\ldots,N-H$ 中均匀选平移量 $u$。对于固定 $b\in B,s\in S$，使 $|b-(u+s)|$ 为正平方的 $u$ 至多有 $2\lfloor\sqrt N\rfloor$ 个。令 $R_u$ 为与 $u+S$ 中至少一点相差正平方的 $B$ 中各点。按点对求和，有

$$
\mathbb E|R_u|\le\frac{4D(N)|S|}{\sqrt N}\le\frac{D(N)}{25\log N}.
$$

选一个满足该上界的 $u$，令 $A_N=(B\setminus R_u)\cup(u+S)$。两部分各自无平方差，定义 $R_u$ 排尽了跨部分的正平方差。平移后仍在 $[N]$ 内，重合的点在并集中只计一次，且 $|A_N|\ge |B\setminus R_u|$。这个选取过程与 $m$ 无关，同时也无需调用 $D(N)$ 的已知数值下界。

现在给定 $m$，取第 1 节得到的 $d$。它对应的 $L$ 段在整数中彼此不交，故删除少于 $L$ 个整数后，至少一段完整保留。这段前两点的正差 $d$ 是模 $m$ 的单位平方，命题第一部分得证。

## 3. 用狄利克雷 GRH 补上返回的有向边

只需对每个 $m\le M_N$ 找到一个整数 $1\le k\le\min(T,m-1)$ 使 $-k\in U^2$。当 $-1\in U^2$ 时取 $k=1$，其中包括 $h=1$ 的情况。对于 $m<20000$ 也可取 $k=m-1$，因为在本命题的渐近范围内 $T>20000$。以下设 $m\ge20000$，$h>1$。

Lamzouri、Li 和 Soundararajan 的定理 1.4 在 GRH 下估计指定单位子群陪集中的最小素数。其定理适用于模数 $m\ge20000$、指数 $h>1$，给出该最小素数 $\ell$ 的上界

$$
\ell\ \le\ \max\left\{10^9,\
\left((h-1)\log m+3(h+1)+\tfrac52(\log\log m)^2\right)^2\right\}.
$$

这里指定陪集 $-U^2$，故 $\ell$ 与 $m$ 互素。原文第 4 节对模 $m$ 的狄利克雷特征使用正交关系和显式公式，所用零点输入由狄利克雷 $L$ 函数的 GRH 提供。2026 年 11 月 23 日的独立核验记录明确给出了所有模数、所有狄利克雷特征的相应零点定理。[Lamzouri–Li–Soundararajan，定理 1.4 及第 4 节](https://arxiv.org/html/1309.3595#S1.SS2) [Sutherland，五个已核验命题及其范围](https://math.mit.edu/~drew/grh/)

当 $m\ge20000$ 时括号中的量为 $O(h\log m)$，其中常数绝对。由第 1 节 $r$ 的界，$2\log h\le (\log 2)(\log N)/g+O(1)$。又 $\log\log m=O(\log\log N)$，故对所有这些 $m$，除去固定上界 $10^9$ 的情形，均有

$$
\log\ell\le2\log h+2\log\log m+O(1)
\le(\log 2+o(1))(\log N)/g < \log T .
$$

固定上界的情形也有 $\ell\le T$。取 $\ell$ 模 $m$ 的最小正代表 $k$ 即可。

继续使用第 2 节为此 $m$ 保留的那一段，设其平移后的起点为 $v$。模 $m$ 下，$v,v+d,\ldots,v+kd$ 两两不同，因为 $d$ 是单位且 $k<m$。从 $v$ 顺次走到 $v+kd$ 的每条边的差均为 $d\in U^2$，从 $v+kd$ 返回 $v$ 的差是 $(-k)d\in U^2$。这样得到长度为 $k+1$ 的有向圈，包括 $k=1$ 时互为反向的两条边。沿圈严格递减的秩将要求起点的秩严格小于自身。命题第二部分得证。

## 对增长指数问题的意义

任何只删少于上述 $L$ 个点、再选多项式大小的单个模数投影为独立集或有秩块的方案，都会在这族近极值集合上失败。这里的反例允许研究者看到集合后再选模数。证明依赖保留足够多的预先植入的等差数列。允许更多删点、按指数损失提取子集、选择别的近极值集或重新编码时，仍有寻找跨尺度构造的空间。原问题 $\lim\log D(N)/\log N$ 的存在性仍待证明。[陶哲轩维护的问题条目](https://teorth.github.io/optimizationproblems/constants/4b.html)

Ruzsa、Krachun 和 Naslund 分别提供了已有的数字构造、有秩块与区间矩构造。Ford–Gabdullin 给出几乎所有模数上模独立集大小的上界。这里讨论的是同一近极值整数集合在整个模数范围内的直接投影。定向检索尚未定位到相同的植入命题，优先权有待进一步考证。本文的渐近计数和 GRH 推导均为纸笔论证。[Naslund 的区间矩构造](https://hexagonmath.org/2610.00151v1) [Ford–Gabdullin 的模独立集上界](https://arxiv.org/abs/2007.05774)
