# 同一个极值集子集适用于一个二进区间内的大多数素数周期

令 \(I_X=\{0,\ldots,X-1\}\)，\(D(X)\) 是其中无正平方差集的最大点数。对整数 \(m,K\ge1\)，定义 \(C_m(K)\) 为最大的 \(|B|\)，其中 \(B\subset I_m\)，且 \(B+m\mathbb Z\) 中不存在满足 \(1\le r^2\le Km\) 的平方距离。总有 \(C_m(K)\le D(m)\)，因为一期中的任意两点距离至多 \(m-1\)。以下给出许多素数周期的共同下界。[截断平方差与周期密度](truncated-square-periods.md)

## 先固定输入，再同时选择周期

设 \(K=K_X\to\infty\) 且
\[
                \log(2K)\log\log(3K)=o(\log X).                         \tag{1}
\]
取 \(s=\lceil\log_2(K\log(2K))\rceil\)。由素数定理，在 \([2s\log(2s),8s\log(2s)]\) 中可选出 \(s\) 个不同的奇素数，令 \(Q\) 为它们的乘积。则
\[
 \log Q=s(\log s+\log\log(2s)+O(1))=o(\log X),\qquad
 \prod_{\ell\mid Q}(1+1/\ell)\le\exp(1/(2\log(2s))).                  \tag{2}
\]
对任意预给的无平方差集 \(E\subset I_X\)，取其点数最多的一个模 \(Q\) 余类中的全部点组成 \(B\)，故 \(|B|\ge |E|/Q\)。这一选择只依赖 \(E,Q\)。

称单位 \(a\bmod Q\) 为坏类，如果某个 \(1\le k\le K\) 使 \(ka\) 为模 \(Q\) 的平方，允许平方剩余为零。写 \(\mathcal B\) 为这些坏类之集。对固定的 \(k\)，在 \(\ell\mid(k,Q)\) 的分量上 \(ka\) 为零，所有单位均可；在其余分量上恰有一半单位满足平方条件。中国剩余定理和并集界给出
\[
 \frac{|\mathcal B|}{\varphi(Q)}
 \le 2^{-s}\sum_{k\le K}2^{\omega((k,Q))}
 =2^{-s}\sum_{d\mid Q}\left\lfloor K/d\right\rfloor
 \le K2^{-s}\prod_{\ell\mid Q}(1+1/\ell).                             \tag{3}
\]
中间的恒等式用到 \(Q\) 无平方因子，\(2^{\omega((k,Q))}\) 就是 \(Q\) 的因数中整除 \(k\) 的个数。

若 \(X\le m<2X\)，且 \(m\bmod Q\) 是非坏单位，则对上面已选定的**同一个** \(B\)，周期集 \(B+m\mathbb Z\) 避开所有 \(1\le r^2\le Km\)。事实上写 \(r^2=x-y+km,\ x,y\in B\)。因 \(|x-y|\le m-1\)，有 \(0\le k\le K\)。当 \(k=0\) 时，正平方差已被 \(E\) 排除。若 \(k\ge1\)，则 \(r^2\equiv km\pmod Q\)，与非坏条件矛盾。这个证明允许 \(x,y\) 的两种次序，也包括同一个点在不同时期出现。

对每个单位坏类应用 Brun–Titchmarsh 不等式，\([X,2X)\) 中落入该类的素数至多 \(O(X/(\varphi(Q)\log(X/Q)))\)。由 (2)，充分大时所有区间素数都与 \(Q\) 互素。除以区间素数总数 \((1+o(1))X/\log X\)，再用 (3)，坏素数比例至多
\[
     O\!\left(\frac{\log X}{\log(X/Q)}
          K2^{-s}\prod_{\ell\mid Q}(1+1/\ell)\right)
                 =O(1/\log(2K))=o(1).                                  \tag{4}
\]
无需对增长模数 \(Q\) 逐类使用素数定理。所有好素数的集合只依赖 \(X,K,Q\)，对不同输入 \(E\) 同时有效；每个 \(E\) 可选自己的 \(B\)，这个 \(B\) 对整个好素数集合通用。特别地，取任一精确极值集 \(E\)，对每个好素数均有
\[
      D(X)/Q\ \le\ |B|\ \le\ C_m(K)\ \le\ D(m)\ \le\ 2D(X).            \tag{5}
\]
最后一项来自把 \(I_m\) 分成两段，各自长至多 \(X\)。[Montgomery 与 Vaughan 的 Brun–Titchmarsh 区间估计](https://doi.org/10.1112/S0025579300004708)

## 沿着相对密度一的素数恢复两个增长指数

写
\[
 a=\liminf_{n\to\infty}\log_n D(n),\qquad b=\limsup_{n\to\infty}\log_nD(n).
\]
给定整数函数 \(L(m)\ge1\)，假设 \(\log(2L(m))\log\log(3L(m))=o(\log m)\)。可找到一个素数集合 \(\mathcal P\)，使 \(\#\{p\le x:p\notin\mathcal P,\ p\text{ 为素数}\}=o(\pi(x))\)，且
\[
 \log_m C_m(L(m))-\log_mD(m)\longrightarrow0\quad(m\in\mathcal P),\qquad
 \liminf_{\substack{m\to\infty\\m\in\mathcal P}}\log_m C_m(L(m))=a,\quad
 \limsup_{\substack{m\to\infty\\m\in\mathcal P}}\log_m C_m(L(m))=b.   \tag{6}
\]
在每个二进块 \(X=2^j\)，取 \(K_j=\max\{\lceil\log\log(3X)\rceil,\,\max_{X\le m<2X}L(m)\}\)。该列趋于无穷并满足 (1)，因为块内各 \(\log m\sim\log X\)。将所有块的好素数取并得到 \(\mathcal P\)。每块坏素数数目为 \(o(2^j/j)\)，对已经走到的块求和，包含最后一个未走完的块时也可用其整块上界，故总坏素数为 \(o(\pi(x))\)。

在每个好素数上 \(L(m)\le K_j\)，所以 \(C_m(L(m))\ge C_m(K_j)\)。式 (5) 把 \(\log D(m)-\log C_m(L(m))\) 夹在 0 与 \(\log(2Q)=o(\log X)\) 之间。每个充分大的块均含好素数，而 \(D(X)\le D(n)\le2D(X)\) 对 \(X\le n<2X\) 一致。由此整个二进块中 \(\log_nD(n)=\log_X D(X)+O(1/\log X)\)。在逼近 \(a,b\) 的二进块中各取好素数，得到 (6)。此外，即使在算上全部素数时，上极限仍为 \(b\)：由好素数得到下界，由 \(C_m(L(m))\le D(m)\) 得到上界。少数坏素数上的下极限不由这一论证控制。

## 判据的边界

对多项式截断还有独立于共同余类法的算术限制。若 \(m\) 是奇素数、\(1\le K<m\)，令 \(T=\lfloor\sqrt{Km}\rfloor<m\)。周期性意味着 \(C_m(K)\) 恰等于模 \(m\) 上禁用 \(1^2,\ldots,T^2\) 差的最大点数。三角权和完整 Gauss 和给出
\[
 C_m(K)\le\frac{m(1+\sqrt m)}{T+1+\sqrt m}
             \le (1+m^{-1/2})\frac m{\sqrt K}.                         \tag{7}
\]
若 \(K\ge m\)，同一余类自己的两个副本已可相距 \(m^2\)，故 \(C_m(K)=0\)。于是若对每个充分大的 \(X\)，甚至仅对一列达到上指数 \(b\) 的 \(X\)，存在一个素数 \(m\in[X,2X)\) 和 \(K\ge X^\theta\) 使 \(C_m(K)\ge D(X)X^{-o(1)}\)，便必有 \(b\le 1-\theta/2\)。已知 \(D(X)\ge X^{\gamma-o(1)}\)，其中 \(\gamma=0.7580758318008816\)。因此 \(\theta>2(1-\gamma)=0.4838483363982368\) 时，即使只要求存在无穷多个这样的尺度和素数也不可能。这个上界适用于一切选择截断种子的方法。[三角权估计的推导](truncated-square-periods.md) · [Naslund 的全尺度下界，第 3 页](https://hexagonmath.org/pdf/2610.00151v1#page=3)

倘若 \(K\ge Q\)，取 \(k=Q\)，则对所有 \(m\) 都有 \(km\equiv0\pmod Q\)，使每个单位类成为本检验中的坏类。因此当 \(K=X^c\) 且 \(c>0\) 固定时，单靠一个 \(Q=X^{o(1)}\) 的共同余类无法沿用 (3) 的排除法。这是模判据对同一点的两个周期副本也必须进行的检查，实际整数 \(Qm\) 仍可能不是平方。对一个事先指定的素数 \(m\)，(4) 也不能确认它一定是好素数。式 (6) 将原序列的上、下指数分别转移到多数素数的截断容量上；要证明两者相等，仍需对这个素数子序列给出新的跨尺度估计。
