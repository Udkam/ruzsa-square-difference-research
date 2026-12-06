# 不预设重平方纤维的逐相位匹配下界

写 \(I_N=[0,N)\cap\mathbb Z\)，\(D(N)\) 为该区间的无正平方差容量。取奇素数 \(p\)、\(N=p^2L\) 和真极值集 \(A\subset I_N\)，记 \(S=D(N)\)。令 \(m=\lfloor S/4\rfloor\)，从 \(A\) 中取最左和最右各 \(m\) 点，记作 \(B,C\)，两翼间距记为 \(g=\min C-\max B\)。设整数 \(H\) 满足 \(g\ge4H\)。对 \(s\bmod p^2\)，令
\[
 {\mathcal H}_s=\{H\le h<2H:h\equiv s\pmod{p^2}\},\qquad
 U=\lceil H/p^2\rceil.
\]
在每个 \(h\) 考察 \(G_h\)，这是以 \(C,B\) 为两岸、以 \(a-b-h>0\) 为正平方为边的图，最大匹配数记为 \(\nu_h\)。不对两个点的原始余类作限制。

## 每个相位余类都有足量可用边

记 \(b_x,c_x\) 为 \(B,C\) 的模 \(p\) 占位，定义
\[
 Q_s=\sum_{x,y\bmod p}c_xb_y\,\mathbf1_{\chi(x-y-s)=1},
\]
其中 \(\chi\) 为模 \(p\) 的二次特征，\(\chi(0)=0\)。对每个 \(s\)，有统一的误差界
\[
 \left|2Q_s-m^2\right|
 \ \le\ (\sqrt p+1)\|b\|_2\|c\|_2
 \ \le\ (\sqrt p+1)m\,pD(L).                         \tag{1}
\]
为证第一步，特征卷积矩阵的不同列的内积为 \(-1\)，同一列的平方范数为 \(p-1\)。不同列情形用 \((t-x)/(t-y)\) 的取值从 \(\mathbb F_p\setminus\{y\}\) 双射到 \(\mathbb F_p\setminus\{1\}\) 即得。因此设 \(T_{xy}=\chi(x-y-s)\)，有 \(T^{\mathsf T}T=pI-J\)，其中 \(J\) 是全一矩阵，算子范数至多 \(\sqrt p\)。使用 \(\mathbf1_{\chi=1}=(1+\chi-\mathbf1_{\chi=0})/2\)，零项受普通 Cauchy–Schwarz 控制。第二步用了真实平方步长窗口上界。任一模 \(p\) 类拆成 \(p\) 条模 \(p^2\) 纤维，每条至多 \(D(L)\) 个点，因此 \(\|b\|_2^2,\|c\|_2^2\le m pD(L)\)。

使用一致放大 \(D(p^2L)\gg p^{2\gamma}D(L)\) 的已知 \(\gamma>3/4\)。在 \(p\to\infty\) 时，(1) 给出
\[
               Q_s=(1/2+O(p^{3/2-2\gamma}))m^2
                 \qquad\text{对每个 }s\bmod p^2.
\]
这一步无须找到任何重纤维，也不需要一族素数的平均。[一致放大](nested-interval-amplification.md)

若 \(H\ge16p^2\sqrt N\)，每个被 \(Q_s\) 计入的真点对 \((a,b)\) 所允的根在模 \(p^2\) 下恰有两类。它们是 \(a-b-s\) 模 \(p\) 的两个非零根的唯一提升。平方落在 \([a-b-2H+1,a-b-H]\) 的根区间的长度至少为 \((H-1)/(2\sqrt N)\)。单取根的一类就有 \(\gg H/(p^2\sqrt N)\) 个整数根，各自产生一个真实相位 \(h\in\mathcal H_s\)。记 \(E_s=\sum_{h\in\mathcal H_s}|E(G_h)|\)，则在充分大的 \(p\) 上
\[
                   E_s\gg \frac{m^2H}{p^2\sqrt N}
                \qquad\text{对每个 }s\bmod p^2 .             \tag{2}
\]

## 真小尺度容量仍能控制共同邻点

令
\[
 \tau_R(d)=\#\{r:r\mid d,\ 2\lfloor\sqrt{g-2H}\rfloor\le r
                              \le2\lfloor\sqrt{N-1}\rfloor\},
 \qquad
 \Xi=\sum_{\{a,a'\}\subset C}\tau_R(|a-a'|)
       +\sum_{\{b,b'\}\subset B}\tau_R(|b-b'|).
\]
同一相位下 \(a>a'\) 共用目标 \(b\) 时，平方根 \(r>t>0\) 满足 \((r-t)(r+t)=a-a'\)。给定因子 \(r+t\) 就固定 \(b+h=a-r^2\)。当 \(h\) 遍历 \(\mathcal H_s\)，实际目标 \(b\) 在一个长 \(H\) 的窗口中走一条步长为 \(p^2\) 的等差数列，因此至多 \(D(U)\) 个可用点。对共同源点同理。令
\[
 K_s=\sum_{h\in\mathcal H_s}\sum_{v\in B\cup C}\binom{\deg_{G_h}(v)}2 .
\]
同一因数计数同时给出逐余类和全余类的上界
\[
              K_s\le D(U)\Xi,\qquad
              \sum_{s\bmod p^2}K_s\le D(H)\Xi .              \tag{3}
\]
第二式把所有相位放回一个长 \(H\) 的普通整数窗口，避免为所有余类逐个重复收费。每边按其两个端点中最先到达的连续随机优先数保留时，以 \(1/(\deg a+\deg b-1)\) 的概率进入匹配。对全部平移的边用 Cauchy–Schwarz，可得
\[
 \sum_{h\in\mathcal H_s}\nu_h\ge \frac{E_s^2}{E_s+2K_s}\quad(E_s>0).
                                                               \tag{4}
\]
此处调用[联合边负载的 Lean 核对](../../MathlibResearch/FibrePhaseMatching.lean)。与[重平方纤维里的同根类估计](aggregate-matchings-in-a-heavy-square-fibre.md)相比，这里用平方步长的相位代替预先选取的重纤维点集，\(\tau_R\) 的自变量是原始点距。

## 归一化与剩余损失

令 \(\xi=\Xi/m^2\)。由 (2)–(4)，对每个 \(s\) 有
\[
 \mathbb E_{h\in\mathcal H_s}\nu_h
 \gg \frac{m^2H/(p^2N)}{H/(p^2\sqrt N)+D(U)\xi}.             \tag{5}
\]
若 \(\Xi>0\)，至少一半的 \(s\) 有 \(K_s\le2D(H)\Xi/p^2\)。对这些 \(s\)，可把 (5) 的分母中 \(D(U)\) 换为 \(\min(D(U),2D(H)/p^2)\)。若 \(\Xi=0\)，所有 \(K_s\) 皆为零。

当 \(p\to\infty\) 且 \(p=N^{o(1)}\) 时，外窗真极值的两翼间距为 \(g\gg N\)。这是因为 \(g+1\) 内包含中部一半的点，一致放大给 \(D(g+1)\ll S((g+1)/N)^\gamma\)。故可以取 \(H\asymp L\) 使 \(g\ge4H\) 及 \(H\ge16p^2\sqrt N\)，并令 \(U\asymp L/p^2\)。式 (5) 此时推出
\[
 \frac{\mathbb E_{h\in\mathcal H_s}\nu_h}{D(N)}
 \gg
 \underbrace{\left(\frac{D(N)}{p^2D(L)}\right)^2}_{\text{剩余密度因子}}
 \cdot \frac{D(L)^2}{D(N)D(U)}
 \cdot \frac1{\max(1,\xi)} .                               \tag{6}
\]
这里使用 \(H/(p^2\sqrt N)=o(D(U))\)。式 (6) 去除了重纤维存在性的前提，仍留下标出的密度因子，以及指定约数带的 \(\xi\)。要闭合真实中点比较，需要进一步用所选匹配的结构收回这些损失。可用边的模相位稀疏性本身无法提供这种收回，因为 (1) 在每个相位余类都给出了同样多的可用点对。

## 验算

整数脚本在真实极值集上对 40,421 项相位余类预算检查了特征和平方界、逐余类与全余类的共同邻点预算，以及真实最大匹配数的 Cauchy–Schwarz 界。其中 364 项实际出现共同邻点。另在真正合法的远距离双翼上核验了 332 项逐相位余类的原始边数下界。远距离双翼的验算使用各翼总点数作为窗口上界。[整数验算](../../work/check_paley_phase_matchings.py)
