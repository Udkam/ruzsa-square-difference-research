# 无平方差有限集内的同色平方倍副本

**定理。** 设非空有限集 $H\subset\mathbb Z$ 的任意两个不同元素之差的绝对值都不是平方。对每个整数 $r\ge1$，存在同样无平方差的有限集 $F\subset\mathbb Z$，使得对每个着色 $\chi:F\to\{1,\ldots,r\}$，都有整数 $t$ 和正整数 $v$，使

$$t+v^2H\subseteq F,\qquad \chi\ \text{在}\ t+v^2H\ \text{上为常数}.$$

$F$ 在着色之前选定，$t,v$ 则可依赖着色。单点种子可以直接取单点宿主。以下设 $|H|\ge2$。先减去 $\min H$，记平移后的种子为 $H=\{h_0,h_1,\ldots,h_q\}$，其中 $h_0=0$，$D=\max H$。证明结束后，把减去的常数乘以 $v^2$ 吸收到平移量 $t$ 即可。

## 构造整个无平方差的宿主

取 Bergelson–Leibman 多项式 Hales–Jewett 定理给出的 $N=N(r,2,q)$。选取 $N$ 个互异的奇素数 $\ell_1,\ldots,\ell_N>D$，并令

$$
M=\left(D!\prod_{i=1}^N\ell_i\right)^2,\qquad
u_i=2^{i-1},\qquad z_i=\ell_iM^{u_i}.
$$

只用指标 $1\le i\le j\le N$。这些无序对的指数 $u_i+u_j$ 两两不同，因为二进制中，对角和只有一位置一，非对角和有两位置一，且各自确定原来的无序对。定义

$$
w_{ii}=z_i^2,\qquad w_{ij}=2z_i z_j\quad(i<j),\qquad
F=\left\{\sum_{i\le j}w_{ij}x_{ij}:x_{ij}\in H\right\}.
$$

考虑两个不同的上三角数组，取字母首个不同的最低指数 $e=u_i+u_j$，相应的有符号字母差记为 $d$，所以 $0<|d|\le D$。两编码之差等于 $M^e(c_{ij}d+Mk)$，其中 $k\in\mathbb Z$，$c_{ii}=\ell_i^2$，$c_{ij}=2\ell_i\ell_j$ 当 $i<j$。有一个素数 $p$ 使括号中的整数具有奇数 $p$ 进赋值。

- 若 $i=j$，$|d|$ 是非平方正整数，可取 $p$ 使 $a=v_p(d)$ 为奇数。因 $p\le D<\ell_i$，有 $v_p(c_{ii}d)=a$。又因 $p^a\mid D!$ 且 $a\ge1$，有 $p^{a+1}\mid M$，加上 $Mk$ 保持该赋值。
- 若 $i<j$，取 $p=\ell_i$。它是奇数，与 $\ell_j d$ 互素，故 $v_p(c_{ij}d)=1$，而 $p^2\mid M$。

乘回平方 $M^e$ 保持奇赋值。因此编码之差非零，其绝对值也不是平方。这同时证明数组编码是单射，且全部 $F$ 都无平方差。使用不同的 $\ell_i$ 处理了非对角元中的系数 $2$，所以对两倍种子 $2H=\{2h:h\in H\}$ 无需附加假设。

## 使平方倍副本同色

Bergelson–Leibman 在第 0.10 节的 **Theorem PHJ** 中给出如下集合着色结论。写 $[k]=\{1,\ldots,k\}$，令 $V=[N]^2\times[q]$。对幂集 $\mathcal P(V)$ 的任一 $r$ 色着色，存在非空 $\Gamma\subseteq[N]$ 与 $a\subset V$，其中 $a\cap(\Gamma^2\times[q])=\varnothing$，使得 $a$ 和 $a\cup(\Gamma^2\times\{\nu\})$（$\nu=1,\ldots,q$）都同色。原文证明了任意固定维数，这里仅取二维。[Bergelson–Leibman，作者本第 0.10 节](https://people.math.osu.edu/leibman.1/papers/phj.pdf#page=4) [Annals of Mathematics，1999](https://annals.math.princeton.edu/1999/150-1/p02)

给定 $\chi$，取映射 $f:\mathcal P([q])\to H$，令 $f(\varnothing)=0$、$f(\{\nu\})=h_\nu$，其余标签子集均映为零。对 $U\subseteq V$ 赋予颜色 $\chi(\Phi(U))$，其中

$$
\Phi(U)=\sum_{i\le j} w_{ij}\,
 f\bigl(\{\nu\in[q]:(i,j,\nu)\in U\}\bigr).
$$

这一定义容许背景 $U$ 在一个格子包含多个标签。下三角格子对编码没有贡献。取 PHJ 输出的 $a,\Gamma$。活跃格上背景为空，添加第 $\nu$ 层后，其上三角格的字母就同时从零变为 $h_\nu$，其余格子保持原值。又有

$$
\sum_{\substack{i\le j\\ i,j\in\Gamma}} w_{ij}
=\sum_{i\in\Gamma}z_i^2+
  2\sum_{\substack{i<j\\ i,j\in\Gamma}}z_i z_j
=\left(\sum_{i\in\Gamma}z_i\right)^2 .
$$

因此上述同色集合的像依次为 $\Phi(a)+v^2 h_j$，$0\le j\le q$，其中 $v=\sum_{i\in\Gamma}z_i>0$。这给出所求副本。论证使用有限染色形式的 PHJ，所得结论没有对宿主中任意固定正比例的子集提出要求。本文给出纸笔证明。
