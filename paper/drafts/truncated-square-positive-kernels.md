# 截断平方差的共同频率与正定核

设 \(t>1\) 是平方自由数，所有素因子均为 \(1\bmod4\)，记 \(k=\omega(t)\)。取整数 \(1\le H<t\) 和 \(Q=\lceil2t/H\rceil\)。设 \(B\subset\mathbb Z/t\mathbb Z\) 没有有向差 \(r^2\bmod t,\ 1\le r\le H\)。这是周期集 \(B+t\mathbb Z\) 避开前 \(H\) 个正平方的准确条件，因为 \(t\) 平方自由且 \(H<t\)。下文证明有绝对常数 \(C\) 使
\[
 |B|\le \sqrt t+
 t\,Q^{3/2}\left(C\sqrt{\frac{\log(2Q)}{k}}\right)^k.                     \tag{1}
\]
例如 \(t\) 是前 \(k\) 个 \(1\bmod4\) 素数之积且 \(\log(2t/H)=k^{o(1)}\) 时，\(|B|\le t^{1/2+o(1)}\)。这里 \(t/H\) 可以大于 \((\log t)^A\) 的每个固定次幂，例如取 \(t/H\sim\exp((\log k)^2)\)。下文还给出 \(t/H\) 更大时的指数及其与整数极值的比较。

## 空弧强迫一个共同分母

以下频率引理对任意奇平方自由 \(t\) 成立。固定模 \(t\) 的非零平方 \(d\)，以全部根的均匀分布构成圆周上的概率测度 \(\mu_d\)，根 \(r\bmod t\) 对应 \(r/t\bmod1\)。对 \(p\mid t\)，写 \(e_p=t/p\)，选一个局部根 \(r_p\)，令 \(c_p\in\{0,\ldots,(p-1)/2\}\) 为 \(2r_p e_p^{-1}\bmod p\) 的最小绝对值。局部根可独立翻转符号；中国剩余定理表明每次翻转在圆上增加或减少 \(c_p/p\)。当 \(p\mid d\) 时 \(c_p=0\)，两个符号给同一点，不影响均匀性。因此
\[
       |\widehat\mu_d(m)|=\prod_{p\mid t}|\cos(\pi m c_p/p)| .
\]
并且 \(d\bmod p\) 遍历所有模平方（含零）时，\(c_p\) 恰遍历 \(0,\ldots,(p-1)/2\) 各一次。

称 \(d\) 未检测，若没有正根 \(r\le H\)。此时开弧 \((0,H/t)\) 无质量，其中任一长 \(H/(2t)\) 的闭子弧也无质量。Erdős–Turán 差异不等式将区间质量与长度的最大偏差控制在
\[
 C_0\left(\frac1{M+1}+
            \sum_{m=1}^M\frac{|\widehat\mu_d(m)|}{m}\right).
\]
取 \(M=\lceil 8 C_0t/H\rceil\)（可先使 \(C_0\ge1\)），得到某个 \(1\le m\le M\ll Q\) 有 \(|\widehat\mu_d(m)|\gg 1/[Q\log(2Q)]\)。由 \(|\cos(\pi u)|\le\exp(-2\|u\|^2)\)，每个未检测的 \(d\) 因而都满足
\[
          \sum_{p\mid t}\left\|\frac{m c_p}{p}\right\|^2
                          \le C_1\log(2Q) .                                 \tag{2}
\]
这里的 \(m\) 可依赖 \(d\)，一经选出便同时控制所有局部坐标。若考察其他同长无根弧，同一推导也成立。[Erdős–Turán 原文 I](https://users.renyi.hu/~p_erdos/1948-02.pdf) · [原文 II](https://users.renyi.hu/~p_erdos/1948-03.pdf)

## 用局部平方核给未检测的差加权

对 \(p\equiv1\bmod4\)，置 \(K_p(0)=1\)，在非零平方上置 \(K_p=2/(1+\sqrt p)\)，其他位置置零。以 \(K_p(x-y)\) 为矩阵元的卷积矩阵正半定，常特征值为 \(\sqrt p\)。事实上，在非平凡加性特征处，非零平方的指数和为 \((-1+\chi(a)G_p)/2\)，其中 \(\chi\) 为二次特征。\(G_p\) 实且 \(|G_p|=\sqrt p\)，前者因 \(\chi(-1)=1\)，后者由高斯和的模平方或 Parseval 得到。因此该特征值至少 \(1+(-1-\sqrt p)/(1+\sqrt p)=0\)。常特征值来自 \(1+(p-1)/(1+\sqrt p)=\sqrt p\)。

由中国剩余定理取张量 \(K(d)=\prod_{p\mid t}K_p(d\bmod p)\)，其常特征值为 \(\sqrt t\)。记 \(W\) 为所有未检测的非零模平方的 \(K(d)\) 之和。对 \(1_B\) 应用正半定性，只保留常特征项，另由每个有向差至多有 \(|B|\) 个有序表示，得到
\[
      \frac{|B|^2}{\sqrt t}
      \le\sum_{x,y\in B}K(x-y)
      \le |B|(1+W).                                                        \tag{3}
\]
等号差 \(d=0\) 在右侧单独计一次；部分局部坐标为零的非零差仍由 \(W\) 完整计入。[单素数核与张量的模平方应用](typical-square-radices.md)

任取 \(a>0\)。对每个 (2) 中的候选频率 \(m\)，用 \(\exp(C_1a\log(2Q))\exp(-a\sum_p\|m c_p/p\|^2)\) 主化满足 (2) 的指示函数，再对 \(m\) 取并。求上界时可将每个局部坐标独立遍历，甚至额外计入全零向量。若 \(p\nmid m\)，乘以 \(m\) 置换模 \(p\) 除以符号后的非零类，相应的局部和为
\[
 1+\frac2{1+\sqrt p}\sum_{c=1}^{(p-1)/2}e^{-a(c/p)^2}
 \le 1+C_2\sqrt{p/a}.
\]
这里非零和至多为 \(p\int_0^\infty e^{-au^2}\,du\)，没有额外的格点误差。若 \(p\mid m\)，局部和恰为 \(\sqrt p\)，所有这类素数的乘积至多 \(m\)。总计
\[
 W\le C_3 Q^{3/2}\exp(C_1 a\log(2Q))
             \prod_{p\mid t}(1+C_2\sqrt{p/a}).                             \tag{4}
\]
因 \(\sum_{m\le M}\sqrt m\ll Q^{3/2}\)，(4) 已包含所有候选共同频率。

取 \(a=k/\log(2Q)\)，并可增大 \(C_2\) 至至少一。将 \(C_2\sqrt{p/a}\) 从各因子提出。因第 \(i\) 个素因子至少为 \(i\) 且 \(a\le k\)，剩余乘积的对数至多 \(\sum_{i=1}^k\sqrt{k/i}\le2k\)。代入 (3) 得 (1)。因此 (1) 无须对最大素因子单独设限。与此互补，所有奇平方自由 \(t\) 都有按不同有理中心度量的未检测余类数界，可处理不同素数类型的组合。[有理逼近与混合模数](short-period-rational-arcs.md)

## 可用周期的大小及与峰值的关系

设 \(k\to\infty\)，并有
\[
 \frac{k\log k}{\log t}\longrightarrow\lambda\in[0,1],\qquad
 \limsup\frac{\log\log(2Q)}{\log k}\le\eta<1 .
\]
此时 \(\log Q\le k^{\eta+o(1)}=o(\log t)\)。对 (1) 取对数可得
\[
             |B|\le t^{\,1-\lambda(1-\eta)/2+o(1)}.                       \tag{5}
\]
由于 \(1-\lambda(1-\eta)/2\ge1/2\)，(1) 中单列的 \(\sqrt t\) 也在该界内。特别地，当 \(\log t\sim k\log k\) 时，若 \(\log(2Q)=k^{o(1)}\)，指数上界为 \(1/2+o(1)\)；若 \(\log(2Q)\le k^{\eta+o(1)}\)，则为 \((1+\eta)/2+o(1)\)。

满足第一种素因子条件的周期可以逼近每个充分大的预给实数 \(Y\)。令 \(p_k\) 为第 \(k\) 个 \(1\bmod4\) 的素数；固定模数的素数定理给 \(p_k\sim2k\log k\)，\(P_k=\prod_{i\le k}p_i\) 满足 \(\log P_k\sim k\log k\)。取最大的 \(k\) 使 \(P_k\le Y/(\log Y)^2\)，则 \((\log Y)^2\le Y/P_k<(\log Y)^2p_{k+1}\ll(\log Y)^3\)。再取不小于 \(Y/P_k\) 的最小 \(1\bmod4\) 素数 \(r\)。同一素数定理给 \(r\sim Y/P_k\)，且 \(r>p_k\)。于是 \(t=P_k r\ge Y,\ t/Y\to1\) 且 \(\log t\sim\omega(t)\log\omega(t)\)。初始素数族的最大素因子量级是 \(k\log k\)；最后加入的素数允许更大，(1) 仍适用。[固定模数算术级数中的素数定理](https://terrytao.wordpress.com/2009/09/24/the-prime-number-theorem-in-arithmetic-progressions-and-dueling-conspiracies/)

最后令 \(b\) 为沿所研究尺度 \(\log D(H^2)/(2\log H)\) 的极限。若某周期集在前 \(H\) 个平方的截断问题中达到区间密度的次幂比例，即
\[
          |B|/t \ \ge\ (D(H^2)/H^2)H^{-o(1)},
\]
在 (5) 的范围内便有 \(|B|\ge t^{2b-1-o(1)}\)，因为 \(\log t\sim\log H\)。因此 \(\lambda(1-\eta)>4(1-b)\) 即排除此类周期。用 Naslund 的全尺度下界 \(b\ge\alpha_0=0.7580758318008816\)，当 \(\lambda=1\) 时对每个固定 \(0\le\eta<4\alpha_0-3=0.0323033272035264\)，即使 \(t/H\) 可达 \(\exp(k^{\eta+o(1)})\)，仍有固定幂次的密度差。这只排除特定的重复周期；一般区间极值集没有周期性，模 \(t\) 的短根也未必提供其两个原位置之间的整数平方差。[Naslund，定理 1.1](https://hexagonmath.org/pdf/2610.00151v1#page=2) · [截断密度与区间极值的常数因子比较](truncated-square-periods.md)
