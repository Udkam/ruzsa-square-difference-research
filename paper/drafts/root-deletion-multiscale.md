# 随机删根的多尺度上界

令 \(I_N=\{0,\ldots,N-1\}\)，\(D(N)\) 为 \(I_N\) 中无正平方差集的最大基数。设 \(N\ge2\)，\(R=\lfloor\sqrt{N-1}\rfloor\)。对 \(E\subseteq[1,R]\)，令 \(D_E(N)\) 只禁止 \(r^2\)（\(r\in[1,R]\setminus E\)）。因此，达到 \(D_E(N)\) 的集合可以有平方差，但这些差的正根均在 \(E\) 内。

## 同时比较所有窗口尺度

各根以概率 \(p<1\) 独立加入 \(E\)。任取固定 \(c>0\)，有概率至少 \(1-N^{-c}\)，下式同时对所有整数 \(1\le m\le N\) 成立：
\[
 \frac{D_E(N)}N
 \ll \frac{D(m)}m
       \left(1+\frac{\Lambda\log(2N)}{(1-p)\lfloor\sqrt{N/m}\rfloor}\right),
 \qquad
 \Lambda=C_c\left(\sqrt{p(1-p)R\log(2N)}+\log(2N)\right).
 \tag{1}
\]
这里用到三项有限工具：傅里叶对角化后的 Bernstein 不等式、Turán 不等式、对平方步长窗口的边重计数。也可将 \(\Lambda\) 直接取为下面定义的确定性谱误差，此时 (1) 对指定的 \(E\) 成立。

**统一的平方边数上界。** 在循环群 \(\mathbb Z/(2N)\) 上，以计数测度定义内积。记 \(U_t f(x)=f(x+t)\)，\(T_r=U_{r^2}+U_{-r^2}\)，以及
\[
 B=\sum_{r=1}^R (1_E(r)-p)T_r.
\]
标准正交归一 Fourier 基 \((2N)^{-1/2}\exp(2\pi i jx/(2N))\) 给出 \(2N\) 个实特征值
\[
 2\sum_{r=1}^R(1_E(r)-p)\cos(2\pi j r^2/(2N)).
\]
逐频各和项绝对值至多 \(2\)，方差和至多 \(4p(1-p)R\)。由 Bernstein 不等式及对 \(2N\) 个频率取并界，可选 \(C_c\) 使 \(\|B\|_{2\to2}\le\Lambda\) 的概率至少为 \(1-N^{-c}\)。若 \(A\subseteq I_N\) 只在 \(E\) 中有平方差根，记其真平方边数为 \(e(A)\)，每对只计一次。由于 \(r^2\le N-1\)，而 \(I_N\) 内两点的整数差在 \([-(N-1),N-1]\)，模 \(2N\) 的判定不会引入跨边界的边。令 \(f=1_A\)，延拓在其余点为零，得到
\[
 2(1-p)e(A)=\langle f,Bf\rangle
              \le\Lambda\|f\|_2^2=\Lambda |A|.
 \tag{2}
\]
谱事件对所有 \(A\) 一致，因此候选集可在 \(E\) 产生后选择。

**平方步长窗口给边数下界。** 固定 \(m\) 及 \(1\le d\le Q=\lfloor\sqrt{N/m}\rfloor\)。取窗口 \(P_a=a+d^2 I_m\)，其中 \(-d^2(m-1)\le a\le N-1\)，允许窗口伸出 \(I_N\)，只计与 \(A\) 的交。窗口至多 \(2N\) 个，每个点恰被 \(m\) 个窗口计到。令 \(k_a=|A\cap P_a|\)。窗口内真平方边经过 \(a+d^2i\mapsto i\) 后恰对应指标间的平方差边，故独立数至多 \(D(m)\)。由 Turán 与 Cauchy–Schwarz，
\[
 \sum_a e(A\cap P_a)\ge
 \frac12\sum_a\left(\frac{k_a^2}{D(m)}-k_a\right)
 \ge \frac{m|A|}{2}\left(\frac{m|A|}{2ND(m)}-1\right).
 \tag{3}
\]
一条实际根为 \(r\) 的边被某个步长 \(d^2\) 的窗口计入时，必有 \(d\mid r\)；对该 \(d\) 至多计 \(m\) 次。若 \(Q\ge4\)，对 \(Q/2\le d\le Q\) 的素数求和。素数定理给出 \(\gg Q/\log Q\) 个步长；每个 \(r\le R\) 被至多 \(\log R/\log(Q/2)\) 个这样的素数整除。若括号为负，使用 \(e(A)\ge0\)。于是
\[
 e(A)\gg
 \frac{Q|A|}{\log(2N)}
 \left(\frac{m|A|}{2ND(m)}-1\right)_+ .
\]
当 \(Q<4\) 时，只用 \(d=1\) 的窗口同样得到此结论。与 (2) 合并得到 (1)。在这一步可对所有 \(m\) 任选，无需为不同窗口重新对概率事件取并界。 [平方步长的换尺度背景](https://arxiv.org/html/2411.17448v2#S6)

## 聚合不同尺度的窗口

可以预先指定多个窗口，令第 \(i\) 个有步长 \(d_i^2\)、长度 \(m_i\) 和权重 \(c_i\ge0\)，满足 \(d_i^2m_i\le N\)。定义
\[
 S_i=\{d_i r:1\le r\le\lfloor\sqrt{m_i-1}\rfloor\},
 \qquad w_r=\sum_i c_i1_{S_i}(r).
\]
由 (3) 和单一 \(d_i\) 上的 \(m_i\) 次重计数上限，根落在 \(S_i\) 的真边数至少为
\(\frac{|A|}{2}(m_i\alpha/(2D(m_i))-1)_+\)，其中 \(\alpha=|A|/N\)。将这些下界乘以 \(c_i\) 求和，并对 \(\sum_r w_r(1_E(r)-p)T_r\) 重用 (2)，得
\[
 \sum_i c_i\left(\frac{m_i\alpha}{2D(m_i)}-1\right)_+
 \ll_c
 \frac{\sqrt{p(1-p)(\sum_r w_r^2)\log(2N)}
             +\|w\|_\infty\log(2N)}
      {1-p}.
 \tag{4}
\]
概率仍至少为 \(1-N^{-c}\)，对该预定窗口族和所有候选 \(A\) 同时成立。若 \(d_i>\sqrt R\) 都是互异素数，\(S_i\) 两两不交，此时方差因子的 \(\sum_r w_r^2\) 等于 \(\sum_i c_i^2\lfloor\sqrt{m_i-1}\rfloor\)。这样可以合并多个窗口产生的边数下界。窗口族依赖 \(E\) 时，需要新的统一误差界，或对预先限定的有限候选族追加并界。

## 同数量随机删根与集中删根

记 \(b=\limsup_{N\to\infty}\log D(N)/\log N\)。对固定 \(0<\eta<1/2\) 取 \(p=N^{-\eta}\)，可在 (1) 选
\[
 m=\left\lfloor N^{1/2+\eta}/(\log(2N))^3\right\rfloor .
\]
此时 \(\Lambda\log(2N)/\lfloor\sqrt{N/m}\rfloor=O_c(1)\)，得到
\[
 D_E(N)\le N^{1-(1-b)(1/2+\eta)+o(1)}
 \tag{5}
\]
作为上述概率事件上的上界。若已知 \(D(N)\ll N^{1-\kappa}\)，则可将 (5) 中的 \(1-b\) 换成 \(\kappa>0\)。[固定幂节省上界的形式化范围](https://github.com/openai/math/blob/main/lean/docs/182.md)

取固定 \(0<\delta<1\)，令随机删根概率 \(p=R^{-\delta}\)，于是典型删根数为 \((1+o(1))R^{1-\delta}\)，而 (5) 给上指数 \(1-\kappa(1+\delta)/2\)。另取 \(q=205^k\asymp R^\delta\)，令 \(E_{\rm div}\) 为 \([1,R]\) 内所有 \(q\) 的倍数，删根数也为 \(\Theta(R^{1-\delta})\)。已知模 \(205^2\) 的 \(2460\) 个可重复字母，两两有向非零差均避开模平方。迭代给出模 \(q^2\) 的 \(2460^k\) 个这样的余类。取这些余类在 \(I_N\) 中的全部原像。跨余类无平方差，同余类的平方差根必被 \(q\) 整除，故整个集合对 \(E_{\rm div}\) 合法。写 \(\beta=\log(2460)/\log(205^2)\)，完整周期的计数给
\[
 D_{E_{\rm div}}(N)\ge 2460^k\lfloor N/q^2\rfloor
              \gg N^{1-\delta(1-\beta)}.
\]
取例如 \(0<\delta<\min\{1/2,\kappa/(4(1-\beta))\}\)，这个下指数严格超过随机删根的上指数。故删根数有相同幂次的两种模型，可以有固定幂的容量差距。 [模 205 字母与重复证书](../../MathlibResearch/Transfer205.lean) · [项目的确定性删根构造](sparse-root-spectral-stability.md)

式 (1) 和 (4) 是有限换尺度上界，(5) 在固定 \(\eta<1/2\) 时仍留有 \((1-b)(1/2-\eta)\) 的指数差。将它们用于 Ruzsa 的原问题，需要对从真近峰值种子放大时出现的平方冲突给出谱控制，或找到其他能保留峰值点数的结构。目前的随机假设并未由这些种子得到，上下指数是否相等仍开放。 [Ruzsa 的原问题](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4)
