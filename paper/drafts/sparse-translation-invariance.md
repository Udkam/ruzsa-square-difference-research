# 稀疏无平方差集合的平移不变性

用 $D(N)$ 表示 $[0,N)\cap\mathbb Z$ 中无正平方差集合的最大大小。对非空有限整数集 $A$ 与整数步长 $h$，定义相对边界

$$b_A(h)=\frac{|(A+h)\mathbin{\triangle} A|}{|A|}.$$

它属于 $[0,2]$，满足 $b_A(-h)=b_A(h)$ 和 $b_A(h+g)\le b_A(h)+b_A(g)$。无平方差性给出 $b_A(s^2)=2$ 对每个非零整数 $s$ 成立。下面证明，有限多个步长是否能同时使相对边界趋零，完全由这些步长间最短的平方关系决定；对次幂级以下的步长，还可以把集合的大小保持在 $D(N)N^{-o(1)}$。

## 单步的精确最小值

令 $h\ge1$，写 $h=\kappa u^2$，其中 $\kappa$ 是平方自由正整数。因 $\kappa h=(\kappa u)^2$，三角不等式给出 $2\le\kappa b_A(h)$。阶梯 $B=\{0,h,\ldots,(\kappa-1)h\}$ 达到等号。对 $1\le j<\kappa$，有某个素数 $p\mid\kappa$ 不整除 $j$，所以 $v_p(jh)=1+2v_p(u)$ 为奇数。这证明 $B$ 无平方差。$\kappa=1$ 时阶梯只有一个点。

精确边界也可在区间内的大集合上实现。令 $M=\kappa h=(\kappa u)^2$。上述奇赋值小于 $v_p(M)=2+2v_p(u)$，所以对每个 $z\in\mathbb Z$，$\pm jh+Mz$ 仍有同样的奇赋值。给定 $N\ge2M$，令 $U\subseteq[0,\lfloor N/M\rfloor)$ 达到该区间的无平方差极值，置 $A=B+MU$。不同低位的差由奇赋值排除，同低位的差由 $M$ 是平方及 $U$ 无平方差排除。各份阶梯互不相交且都在 $[0,N)$ 内。平移 $h$ 后每份阶梯的对称差只有两点，全体的边界不超过这些边界之和。结合通用下界得

$$
b_A(h)=\frac2\kappa,\qquad
|A|=\kappa D(\lfloor N/M\rfloor)\ge\frac{D(N)}{2h}.
\tag{1}
$$

最后一步把 $[0,N)$ 划为至多 $2M$ 个长度不超过 $\lfloor N/M\rfloor$ 的整数区间。故若 $h=h_N=N^{o(1)}$，则存在 $|A_N|\ge D(N)N^{-o(1)}$ 的真无平方差集，达到 (1) 的精确边界。其边界趋零当且仅当 $\kappa(h_N)\to\infty$。

## 有限多个步长

固定 $k\ge1$ 与正整数步长 $\mathbf h=(h_1,\ldots,h_k)$。记

$$
\lambda(\mathbf h)=\min\left\{\sum_{i=1}^k|a_i|:
a_i\in\mathbb Z,\ \left|\sum_{i=1}^k a_i h_i\right|
\text{ 是正平方}\right\}.
$$

该最小值有限，因为只用 $h_1$ 就能得到 $\kappa(h_1)h_1$。对所有非空有限无平方差集取下确界，有

$$
\frac{2}{\lambda(\mathbf h)}
\ \le\ \inf_A\max_{i\le k} b_A(h_i)
\ \le\ \frac{C_k}{\lambda(\mathbf h)} .
\tag{2}
$$

左端对一条最短关系应用边界的三角不等式。为证右端，记 $\lambda=\lambda(\mathbf h)$，取正整数 $m$ 满足 $8km\le\lambda$，令

$$P_j=\left\{\sum_{i=1}^k a_i h_i : a_i\in\mathbb Z,\ |a_i|\le j\right\}.$$

对 $m\le j<2m$，$P_j-P_j$ 内的元素都有系数绝对值和至多 $2kj<\lambda$ 的表示，因而 $P_j$ 无平方差。每个系数区间 $[-2m,2m]$ 可用三个 $[-m,m]$ 的平移覆盖，所以 $|P_{2m}|\le3^k|P_m|$。取相邻大小比的乘积，得到某个 $m\le j<2m$ 满足 $|P_{j+1}|/|P_j|\le3^{k/m}$。由于 $P_j$ 与 $P_j+h_i$ 的基数相等且都含于 $P_{j+1}$，

$$\max_{i\le k} b_{P_j}(h_i)\le 2(3^{k/m}-1).\tag{3}$$

此论证已经允许一个整数在 $P_j$ 中有多种表示。取 $m=\lfloor\lambda/(8k)\rfloor$ 即得 (2)；$\lambda<8k$ 时用单点集并增大只依赖 $k$ 的常数即可。

## 在区间极值的指数精度下同时实现

设步长依赖 $N$，记 $H_N=\max_i h_{i,N}=N^{o(1)}$，仍固定 $k$。则以下两项等价。

1. $\lambda(\mathbf h_N)\to\infty$。
2. 存在非空无平方差集 $A_N\subseteq[0,N)$，满足 $|A_N|\ge D(N)N^{-o(1)}$ 且 $\max_i b_{A_N}(h_{i,N})\to0$。

必要性由 (2) 的左端给出。对反向，选取整数 $m=m_N\to\infty$ 足够缓慢，使 $8km\le\lambda(\mathbf h_N)$ 且

$$ (8m+1)^k\log(2+kmH_N)=o(\log N). \tag{4}$$

这样的选择存在，因为对每个固定 $m$，两项要求最终都成立，第二项的左侧与 $\log N$ 的比趋零。按 (3) 选 $j$，将 $P_j$ 平移为 $B\subseteq[0,T]\cap\mathbb Z$，其中 $T\le2kjH_N$。$B$ 的正差至多有 $(4j+1)^k$ 个，因为每个差的各坐标系数位于 $[-2j,2j]$。

对每个正差 $d$，取一个素数 $p_d$ 使 $a_d=v_{p_d}(d)$ 是奇数。构造一个平方整数 $M$，使所有 $p_d^{a_d+1}$ 均整除 $M$，且 $M>2T+2H_N$。例如取这些偶次幂的乘积，再乘以一个大于 $2T+2H_N$ 而至多为 $4(2T+2H_N+1)$ 的平方。由于 $p_d^{a_d+1}\le d^2$，式 (4) 给出

$$ \log M\ll (1+(4j+1)^k)\log(2+kjH_N)=o(\log N). $$

令 $U$ 达到 $D(\lfloor N/M\rfloor)$ 并取 $A_N=B+MU$。如果两个低位不同，则差为 $\pm d+Mz$，在 $p_d$ 处仍保有奇赋值。如果低位相同，$M$ 的平方性保证不会产生平方差。各份 $B$ 及其同一 $h_{i,N}$ 平移都在各自的 $M$ 长块内，故在整条整数线上计算有

$$
b_{A_N}(h_{i,N})=b_B(h_{i,N})\quad(1\le i\le k),\qquad
|A_N|=|B|D(\lfloor N/M\rfloor)\ge D(N)/(2M).
$$

从 $M=N^{o(1)}$ 与 (3) 得证。这里的点数保证允许次幂级以下的损失。该构造按给定步长保留原有区间极值的指数，尚未比较 $D$ 在相距固定幂的两个尺度上的指数。
