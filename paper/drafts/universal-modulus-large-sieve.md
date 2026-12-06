# 用大筛构造判别整个整数区间内平方的模数

**定理。** 对每个充分大的整数 \(H\)，存在一个正完全平方数 \(P\)，满足
\[
 \log P\ll \log H\,(\log\log H)^2,\qquad
 \forall d\in[-H,H]\cap\mathbb Z,\quad
 \bigl(\exists r\in\mathbb Z,\ r^2\equiv d\pmod P\bigr)
 \ \Longleftrightarrow\ 
 \bigl(\exists n\in\mathbb Z,\ n^2=d\bigr).
\tag{1}
\]
估计无条件，所有对数均为自然对数。模 \(P\) 的平方容许非单位和零。构造先按大小分轮挑选素数，再用素数幂处理最后剩余的平方类。

## 用素数检验带符号的平方自由部分

设 \(Q=4H,\ L=\log Q\)。对每个非零输入，唯一地写成 \(d=s v^2\)，其中 \(v\ge1\)，\(s\) 为带符号的平方自由整数，允许 \(s=\pm1\)。只需排除 \(s\ne1\) 的输入。置 \(\Delta_s=s\) 若 \(s\equiv1\bmod4\)，其余情形置 \(\Delta_s=4s\)。于是 \(\chi_s=(\Delta_s/\cdot)\) 是导子 \(q_s=|\Delta_s|\le Q\) 的原始非主二次特征，不同 \(s\) 给出不同特征。对奇素数 \(p\)，若 \(\chi_s(p)=-1\) 且 \(p\nmid v\)，则 \(d\) 在模 \(p\) 下为非平方。[Montgomery–Vaughan，第 2 节关于基本判别式的对应](https://personal.science.psu.edu/rcv4/personal/Publications/LFNAT1H.pdf#page=3)

固定 \(4\log L\le u\le 2L\)，令 \(x=e^u\)，取素数集
\(\mathcal P_u=\{p:x/2<p\le x\}\)，写 \(B=|\mathcal P_u|\asymp x/u\)。后一估计由素数定理给出，在所取的范围内一致。称 \(\chi_s\) 在该尺度上为例外，若它在少于 \(B/4\) 个这样的素数上取值 \(-1\)。零值素数都整除 \(q_s\)，故至多有 \(L/\log(x/2)=o(B)\) 个。因此每个例外特征都有
\[
       \left|\sum_{p\in\mathcal P_u}\chi_s(p)\right|\ge B/3 .
\tag{2}
\]

取 \(r=\lceil 2L/u\rceil\)，写 \((\sum_{p\in\mathcal P_u}\chi(p))^r=\sum_{n\le x^r}a_n\chi(n)\)。系数 \(a_n\) 计有序的 \(r\) 元素数列，其积为 \(n\)。唯一分解给 \(a_n\le r!\)，且 \(\sum_n a_n=B^r\)，故 \(\sum_n a_n^2\le r! B^r\)。记例外特征数为 \(E(u)\)。对所有导子至多 \(Q\) 的原始特征应用经典乘法大筛，由 (2) 得
\[
 E(u)(B/3)^{2r}
       \le (Q^2+x^r)r!B^r,\qquad
 E(u)\le 2(9rx/B)^r\le 2(CL)^r.
\tag{3}
\]
这里 \(x^r\ge Q^2\)，且 \(ru\le2L+u\le4L\)。大筛中的权 \(q/\varphi(q)\ge1\)，所以限制到本文的原始二次特征后仍成立。特别地，
\[
 \log(2+E(u))\ll (1+L/u)\log L,\qquad E(2L)\ll L .
\tag{4}
\]
最后一式直接在 (3) 中取 \(r=1\)。[Montgomery–Vaughan，《Extreme values of Dirichlet \(L\)-functions at 1》，第 3 节引理 1](https://personal.science.psu.edu/rcv4/personal/Publications/LFNAT1H.pdf#page=3)

## 各尺度的抽样与模数成本

令 \(u_0=4\log L,\ u_{j+1}=\min(2u_j,2L)\)，首次达到 \(2L\) 即结束。起初的待处理特征至多 \(2H\) 个。设一轮开始时还剩一个含 \(R\) 个特征的集合，当前参数为 \(u_j=u,\ x=e^u\)。若 \(R=0\) 就停止。否则从 \(\mathcal P_u\) 独立均匀抽取
\[
 k=\left\lceil C_0\left(\log(2+R)+\frac{L}{\log(x/2)}\right)\right\rceil
\tag{5}
\]
次，常数 \(C_0\) 取充分大。存在一次选择，其 \(k\) 个素数互不相同，且对每个在当前尺度非例外的待处理特征，取值 \(-1\) 的次数都超过 \(k/8\)。

事实上，对单个这样的特征，负值次数 \(Y\) 满足 \(\mathbb E\,2^{-Y}\le(7/8)^k\)，所以
\(\Pr(Y\le k/8)\le(2^{1/8}7/8)^k\)。底数小于 \(1\)。由 (5) 及并集界，任一待检非例外特征失败的概率至多 \(1/4\)。同轮有重复素数的概率至多 \(\binom{k}{2}/B=o(1)\)，因为 \(k=O(L)\) 且 \(B\gg L^4/\log L\)。这同时证明负值数目与去重两项要求。不同轮即使选到同一素数，也可在最终模数中合并。

对任一在本轮处理完毕的 \(s\)，取值 \(-1\) 的不同素数之积超过 \((x/2)^{k/8}>H\)。对每个满足 \(|s|v^2\le H\) 的 \(v\)，它们不能全部整除 \(v\)，因此这轮同时排除了 \(s\) 的全部相关平方倍数。将所选素数的平方 \(p^2\) 放入最后要取公倍数的列表。

初轮 \(k=O(L)\)，其模数对数成本至多 \(2u_0k=O(L\log L)\)。每轮只把当前的例外特征留到下一轮，第 \(j\ge1\) 轮起始时的 \(R\) 因此至多为 \(E(u_{j-1})\)。由 (4)、(5) 以及 \(u_j\le2u_{j-1}\le4L\)，本轮成本满足
\[
   2u_j k\ll u_j\bigl(1+L/u_{j-1}\bigr)\log L+L
        \ll L\log L .
\]
总轮数为 \(O(\log L)\)，至此累计成本 \(O(L(\log L)^2)\)。末轮 \(u=2L\) 后，待处理的平方自由部分只剩 \(O(L)\) 个。

## 用深素数幂处理余下的平方类

令 \(W=8\prod_{2<p\le L}p\)。在模 \(W\) 的单位剩余类中独立均匀选代表 \(1\le a\le W\)，再独立均匀选 \(1\le b\le H^2\)，置 \(m=a+Wb\)。这里每次重新选择 \(a\)，以处理导子全部由小素数构成的特征。由 \(\sum_{p\le L}\log p\ll L\)，总有 \(m\le\exp(CL)\)。

对任一剩余的 \(\chi_s\)，写 \(q_s=q_0q_1\)，其中 \(q_0=\gcd(q_s,W)\)。基本判别式的奇素数部分无重因子，且其 \(2\) 部分至多为 \(8\)，所以 \((q_1,W)=1\)。模 \(q_0\) 的分量在单位群中精确均匀。固定 \(a\) 后，\(b\) 的每个完整 \(q_1\) 周期使 \(m\bmod q_1\) 遍历全部余类一次，距均匀分布的全变差至多 \(q_1/H^2\le4/H\)。在这两个独立的理想分量中，第二个分量取单位的概率为 \(\varphi(q_1)/q_1\)，在这一事件下模 \(q_s\) 的整体单位类均匀。非主二次特征在恰好半数单位上为负，故
\[
 \Pr(\chi_s(m)=-1)=\frac{\varphi(q_1)}{2q_1}+O(H^{-1})
                 \ge \tfrac12-o(1)
\tag{6}
\]
一致成立。最后一步用 \(\sum_{p\mid q_1}p^{-1}\le 1/\log L\)，因为这些素数都大于 \(L\)，总数不超过 \(L/\log L\)。当 \(q_1=1\) 时空乘积为 \(1\)。

独立取 \(J=\lceil C_1\log L\rceil\) 个这样的 \(m\)。由 (6)，选择充分大的常数 \(C_1\)，可使仍有某个剩余特征从未取负值的概率小于 \(1/4\)。同时，记 \(\omega(m)\) 为不同素因子数，则 \(\mathbb E\omega(m)\ll\log L\)。确实，\(p\mid W\) 不会整除 \(m\)。当 \(p\le H,\ p\nmid W\) 时，对固定 \(a\) 有 \(\Pr(p\mid m)\le1/p+1/H^2\)。对这些素数求和并用 \(\sum_{p\le H}1/p=O(\log\log H)\) 即可，\(m\le\exp(CL)\) 保证大于 \(H\) 的素因子只有 \(O(1)\) 个。由 Markov 不等式，存在一次抽样既覆盖全部余下特征，又满足 \(\sum_{j\le J}\omega(m_j)\ll(\log L)^2\)。

对每个抽到的 \(m_j\) 的每个素因子 \(p\)，把 \(p^e\) 放入列表，其中 \(e\) 为满足 \(p^e>4H\) 的最小正偶数。所有这些 \(p\) 均为奇素数。若 \(\chi_s(m_j)=-1\)，乘法性给出一个 \(p\mid m_j\) 使 \(\chi_s(p)=-1\)，特别有 \(p\nmid s\)。给定 \(d=sv^2\) 及 \(w=v_p(v)\)，由 \(p^e>4H\) 有 \(e>2w\)。若 \(r^2\equiv sv^2\bmod p^e\)，则 \(v_p(r)=w\)，除掉 \(p^{2w}\) 后模 \(p\) 得 \(s\) 是单位平方，与 \(\chi_s(p)=-1\) 矛盾。这一步允许 \(p\mid v\)。由于 \(e\log p\le \log(4H)+2\log p\)，深素数幂的对数成本至多
\[
 L\sum_{j\le J}\omega(m_j)+2\sum_{j\le J}\log m_j
          \ll L(\log L)^2 .
\]
最后取列表中所有素数幂的最小公倍数 \(P\)。所有指数均为偶数，故 \(P\) 是完全平方数。每个相关非平方至少被其中一项排除，所有整数平方（含零）都自动在模 \(P\) 下有根。将两部分成本相加即得 (1)。

经典的伪平方问题规定用某个截断点以下的所有素数，对与所选素数互素的正整数作 Legendre 符号检验。这里的素数可随 \(H\) 选择，且 (1) 同时处理符号和非单位。Pomerance 与 Shparlinski 在引言里给出了用两个素数的特征向量碰撞构造伪平方的论证，并将该观察归于 Soundararajan。[Pomerance–Shparlinski，第 1.1 节](https://math.dartmouth.edu/~carlp/PDF/PseudoPowers-2.pdf#page=3)
