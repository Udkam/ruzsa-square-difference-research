# 严格对数支撑点上的收缩中点缺损

记 \(F(j)=\log_2 D(2^j)\)，\(j\ge1\)。由 \(D\) 单调且 \(2^j\le n<2^{j+1}\) 的夹逼，原增长指数的上、下极限分别为 \(b=\limsup F(j)/j\)、\(a=\liminf F(j)/j\)。本节假设 \(a<b\)，从真实容量中提取一批所有短宽度均出现亏损的同一中心。然后对这些中心检验均匀平方窗口策略。[原问题](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4) · [收缩宽度判据](shrinking-width-midpoint-crossing-budget.md)

## 在真低谷之前取严格凹支撑

固定 \(a<\alpha<\beta<b\)。给任意非负、单调、凹的 \(C^2\) 函数 \(\psi\)，满足 \(\psi(x)=o(x)\)。对趋于无穷的整数低谷 \(Y\) 满足 \(F(Y)\le\alpha Y\)，在 \(1\le j\le Y\) 上最大化
\[
                         F(j)-\beta j-\psi(j).
\tag{1}
\]
这些最大值趋于无穷。确实 \(\beta<b\)，沿一列真实峰值 \(X\) 有 \(F(X)-\beta X-\psi(X)\to\infty\)，每个固定峰 \(X\) 终将包含于全部后续低谷的搜索范围。因而接触中心 \(j\to\infty\)。此处 \(F(j)>\beta j\)，且 \(j\le(\alpha/\beta)Y\)，因为 \(F(j)\le F(Y)\) 且 \(\psi(j)\ge0\)。

选固定 \(0<c<\min\{1/2,\beta/\alpha-1\}\)。对每个整数 \(1\le k\le cj\)，两个端点均在搜索范围。由 (1) 处的全范围支撑，得到
\[
\begin{aligned}
2F(j)-F(j-k)-F(j+k)
&\ge 2\psi(j)-\psi(j-k)-\psi(j+k)\\
&=\int_{-k}^{k}(k-|v|)(-\psi''(j+v))\,dv\\
&\ge k^2\inf_{|v|\le k}[-\psi''(j+v)] .
\end{aligned}
\tag{2}
\]
线性项精确消失。两端的实际容量都由同一个函数控制；这里无需从采样平均中还原缺损。特别地，给任何 \(0<\kappa<1/2\)，取 \(\psi(x)=A x^{s}\)，\(2\kappa<s<1\)。则对所有 \(k\asymp j^{1-\kappa}\) 同时有
\[
2F(j)-F(j-k)-F(j+k)\gg_{s} A j^{s-2\kappa},
\tag{3}
\]
常数也允许依赖窗口约定的固定比例。若只取 \(\psi(x)=A x^{2\kappa}\)，仍可使这些宽度共有的常数下界任意大，因 \(A\) 可固定为任意正数再选接触序列。

取 \(\psi(x)=A x/(\log x)^\delta\)（\(\delta>0\)，在有限起始段连续凹延拓并加常数使非负）时，对大 \(x\) 有
\[
 -\psi''(x)=\frac{A\delta}{x(\log x)^{1+\delta}}
                  \left(1-\frac{1+\delta}{\log x}\right).
\]
所以同一批接触点的全部允许收缩宽度有缺损
\(\gg_\delta A j^{1-2\kappa}/(\log j)^{1+\delta}\)。
更一般地，可把 \(-\psi''\) 选成任何正的连续可积函数 \(\omega\)，用
\(\psi'(x)=\int_x^\infty\omega\) 积分得到单调凹的 \(o(x)\) 从属项。
这给出一条较集中的反证目标。若能排除这类全范围凹支撑接触，或在每批接触中界住至少一个短宽度的缺损到严格低于所选曲率预算，就能排除 \(a<b\)。取 \(\beta\) 任意接近 \(b\)，接触全部位于任意给定的上指数带。

### 可用精确整数比较选接触点

令 \(\beta=P/B\) 为有理数，对 (1) 用 \(\Psi(j)=\lfloor\psi(j)\rfloor\) 代替 \(\psi(j)\)。比较两候选 \(i,j\) 时，只须比较
\[
D(2^i)^B\,2^{Pj+B\Psi(j)}
\quad\text{与}\quad
D(2^j)^B\,2^{Pi+B\Psi(i)}.
\]
式 (2) 的下界至多减少 \(2\)，式 (3) 的发散性保持。若 \(\psi(x)=A x^s\) 中 \(A\) 是正整数、\(s\) 是正有理数，\(\lfloor\psi(j)\rfloor\) 本身也可通过整数幂比较得到。这个精确形式给出任意有限候选区间内的可复核证书。

## 同一接触点上的大占位素数很少

固定这样的 \(j\)、\(L=2^j\)、\(M=D(L)\)。给任意 \(\log Q\asymp j^{1-\kappa}\) 的整数 \(Q\)，\(0<\kappa<1\)，设 \(N=16Q^2L\)。假定 \(E\subseteq I_N\) 是任意非空真无平方差集，\(S=|E|\)。对素数 \(q\in[Q,2Q]\)，记
\[
 O_q(E)=\frac{1}{SM}\sum_{x\in E}|E\cap(x+q^2\mathbb Z)|.
\]
它上界了在看到 \(x,q\) 后为 \(x\) 另选的任意长 \(L\) 平方步长窗的归一化占位。此设定比先指定起点更宽。固定
\[
0<\rho<\min\{1-\beta,(2\beta-1)/3\},\qquad u=Q^{-\rho},
\]
其中在真问题中可取 \(\beta>3/4\)。则同一个任意 \(E\) 上 \(O_q(E)\ge u\) 的素数总数满足
\[
           T\le Q^{2(1-\beta)+3\rho+o(1)}.                  \tag{4}
\]
因此平均 \(O_q(E)\le Q^{-\sigma+o(1)}\)，其中可取
\(\sigma=\min(\rho,2\beta-1-3\rho)>0\)。误差一致于 \(E\) 和上述整个 \(Q\) 范围。

**证明。** 由接触的向右上界，对 \(\lceil\log_2 N\rceil\) 使用 (1)，取整只付常数，得到
\[
S\le D(N)\le M\, Q^{\,2\beta+o(1)},\qquad M\ge L^\beta .
\tag{5}
\]
\(\psi\) 在该尺度上的割线斜率趋零。使用取整的 \(\Psi\) 版本亦同。该步避免了把全局 \(D(L)=L^{b+o(1)}\) 的误差塞入 \(\log Q=o(\log L)\) 的窗口。

若 \(T\ge1\)，则 \(S\ge uM\)。对每个达标 \(q\)，记 \(H_q\) 为模 \(q^2\) 下实际占位至少 \(uM/2\) 的余类集。每条纤维的容量至多 \(16M\)，故 \(E\) 中至少 \(u/32\) 比例的点属于 \(H_q\)。同时 \(H_q\) 在整周期中的比例至多
\(\delta=2S/(uMQ^2)\)。由 (5)，\(\delta\le Q^{-2(1-\beta)+\rho+o(1)}=o(u)\)。
令 \(v_q\) 为该余类集合的周期指示减去其周期均值，\(G=\sum_q v_q\) 只遍历达标素数，则 \(E\) 上的平均 \(G\ge cTu\)。

取整数 \(r=\lfloor\log N/(4\log(2Q))\rfloor\to\infty\)。对所有 \(q^2\) 的一个共同周期均匀取样，\(v_q\) 相互独立且中心化。展开 \(G^{2r}\)，每个有贡献的素数出现至少两次。对任意 \(\ell\ge2\)，单项 \(|\mathbb E v_q^\ell|\le 2\delta\)。按不同素数个数求和给
\[
{\mathbb M}G^{2r}\le (C r)^{2r}\big(T\delta+(T\delta)^r\big).
\tag{6}
\]
例如恰有 \(d\) 个不同素数时，先选这些素数，再以 \(d^{2r}\) 计数有序赋值，最后乘上 \((2\delta)^d\)，对 \(1\le d\le r\) 求和。

\(G^r\) 的 Fourier 频率合并后，既约分母不超过 \((2Q)^{2r}\)，间隔至少 \((2Q)^{-4r}\)。用对偶大筛和 \(E\) 上 Jensen 得
\[
S(cTu)^{2r}\ll N(Cr)^{2r}\big(T\delta+(T\delta)^r\big).
\tag{7}
\]
其中 \(r=O(j^\kappa)\)，所以常数 \((Cr)^{2r}\) 的增长显式受控。
若 \(T\delta\ge1\)，解出
\(T\ll (Cr)^2 (N/S)^{1/r}\delta u^{-2}\)，由 \(S\ge uL^\beta\) 和 (5) 得 (4)。
若 \(T\delta<1\)，解出
\(T\ll (Cr)^{O(1)}((N/S)\delta u^{-2r})^{1/(2r-1)}\)。
这时 \((N/S)\delta=32L/(uM)\)，故右侧至多
\(Q^{2(1-\beta)+\rho+o(1)}\)，也给 (4)。
最后以 \(\#\{q\in[Q,2Q]:q\text{ 素}\}=Q^{1-o(1)}\) 及 \(O_q(E)\le16\) 计算平均。整个证明允许先看 \(E\) 再挑出所有例外素数。[对偶大筛](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

这排除了在这些假设非收敛时必出现的真接触点上，靠平均素数根获得亚幂占位的策略。单个适应性选择的例外素数仍可能提供见证。式 (2) 给出的是必须反证的明确容量几何，式 (4) 是同一尺度的算术约束，两者尚未矛盾。

## 有限核验

Lean 验证实数线性倾斜在中点恰好消失，以及整数比较中线性二进幂可精确约去。整数脚本检查了 68 项真实二进容量接触比较、141 项指定整数轮廓比较、18 项精确的素数 CRT 矩以及 64 项物理平方纤维占位。指定轮廓仅用于独立验证整数代数。凹支撑的渐近取点和变阶大筛估计由上文证明。[Lean](../../MathlibResearch/LogCapacityContacts.lean) · [复算](../../work/check_log_capacity_contacts.py)

例如 \(D(2),D(4),D(8),D(16),D(32),D(64)=(1,2,4,7,10,16)\)。在这些六个尺度中取 \(\beta=3/5,\ \Psi=0\)，有理倾斜的接触点是 \(j=4\)。两档整数宽度的容量比分别为 \(49/40\) 与 \(49/32\)，都严格大于一。该例只展示有限选择和代数，不需要假设有限的 \(\beta\) 已接近渐近指数。
