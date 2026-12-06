# 同时适用于增长中高位宽度的有理范数清分母

给定 \(1<\lambda\le2\)。对每个 \(K\ge2\) 有一个正整数 \(L\) 满足
\[
 \log L \ll_\lambda \sqrt K\log(2K).
\]
对每个非平方整数 \(2\le h\le K\)、每个实数 \(N\ge1\) 及每个非零整数 \(|d|\le N\)，若 \(d\) 是 \(\mathbb Q(\sqrt h)\) 的有理范数，则存在 \(r,q\in\mathbb Z\) 满足
\[
               r^2-hq^2=L^2d,\qquad L\sqrt N\le q\le\lambda L\sqrt N.       \tag{1}
\]
\(L\) 与 \(N,d\) 及它们的符号无关。取 \(1<\lambda\le\sqrt2\) 即能使用自然根窗。若 \(K\le(\log N)^{2-\epsilon}\)，对固定 \(\epsilon>0\) 有 \(L=N^{o(1)}\)。这只控制对 \(\log N\) 归一化的损失；传播以 \(K\) 为高位峰值所需的 \(K^{o(1)}\) 损失要强得多。

## 先清除基准范数代表中的分母

记 \(F=\mathbb Q(\sqrt h)\)、\(\mathcal O=\mathcal O_F\)，取 \(z\in F^\times\) 的范数为 \(d\)。有 \((z)=I J/\bar J\)，其中 \(I\) 为整理想，\(J\) 可为分式理想。在分裂有理素数 \(p\) 处，\((z)\) 的赋值为 \((a,b)\)，和为 \(v_p(|d|)\ge0\)；把 \((a+b,0)\) 放入 \(I\)，剩下的 \((-b,b)\) 是一对相反的赋值。在惰性和分歧处，\((z)\) 的赋值均已非负，可直接置入 \(I\)。

由实二次域的 Minkowski 理想类界可取与 \(J\) 同类的整代表 \(H\)，使其范数 \(n_H\le\sqrt{|\Delta_F|}/2\le\sqrt h\)。写 \(J=(v)H\)，置 \(z_0=z\bar v/v\)，其范数仍为 \(d\)，主理想为 \(IH/\bar H\)。因 \(H\bar H=(n_H)\)，有 \(n_H z_0\in\mathcal O\)。写 \(h=g^2m\) 且 \(m\) 平方自由，则 \(2g\mathcal O\subset\mathbb Z[\sqrt h]\)，故用两个不超过 \(2\sqrt K\) 的整数作乘数即可清入所用二次整环。无损取 \(z_0\) 的正实嵌入为正，必要时整体取负。

## 有界分母的范数一调节因子

以下调节因子均取正实嵌入。固定 \(0<\eta<1\)。对每个 \(2\le h\le K\) 及任意 \(t\in\mathbb R\)，可以取范数一的 \(\alpha\) 满足
\[
                   t\le\log\alpha\le t+\eta,
 \qquad T^{\,O_\eta(\log(2K))}\alpha\in\mathbb Z[\sqrt h],
 \qquad T=\operatorname{lcm}(1,\ldots,\lceil C_\eta\sqrt K\rceil).
\]
指数可取只依赖 \(K,\eta\) 的同一个整数。

设 \(a_n/b_n\) 是 \(\sqrt h\) 的简单连分数收敛分数。由 \(|a_n/b_n-\sqrt h|<1/b_n^2\)，整数 \(m_n=a_n^2-hb_n^2\) 满足 \(1\le|m_n|\le2\sqrt h+1\)。取
\[
                    C_n=(a_n+b_n\sqrt h)^2/|m_n|.
\]
每个 \(C_n\) 和 \(C_n^{-1}\) 都是范数一的正实数，分母均整除 \(|m_n|\)。\(\log C_n\to\infty\)，且 \(\log C_0\ll\log(2h)\)。因 \(\sqrt h\) 的部分商皆不超过 \(2\lfloor\sqrt h\rfloor\)，收敛分数递推给
\[
 \frac{a_{n+1}+b_{n+1}\sqrt h}{a_n+b_n\sqrt h}\le2\sqrt h+1 .
\]
因此向上的每步 \(\log C_{n+1}-\log C_n\le3\log(2\sqrt h+1)\)。不需要假设整个序列单调。对正目标取序列首次越过它之前的一项，必要时取 1；对负目标用首次越过其绝对值的一项的倒数。这样从 \(1,C_n^{\pm1}\) 中可取 \(C\) 使 \(0\le t-\log C\ll \log(2h)\)。

最后填满所余间隔。取充分大的固定正整数 \(A_\eta\)，\(w=\lceil\sqrt h\rceil+A_\eta\)，定义
\[
       f(w)=\frac{w+\sqrt h}{w-\sqrt h},\qquad \beta=f(w)/f(w+1).
\]
二者的对数差是 \(\int_w^{w+1}2\sqrt h/(x^2-h)\,dx\)，故 \(0<c_\eta\le\log\beta\le\eta\)，上界还可由 \(\log(1+1/A_\eta)\) 给出。构成 \(\beta\) 的两个因子的分母分别整除 \(w^2-h,(w+1)^2-h\)，均为 \(O_\eta(\sqrt h)\) 正整数。于是 \(T^2\beta\in\mathbb Z[\sqrt h]\)。取 \(\alpha=C\beta^k\)，其中 \(k=\lceil(t-\log C)/\log\beta\rceil\ll_\eta\log(2h)\)，即得所称界。

## 安排真实根的位置

写 \(u=d/N\)。若 \(z=z_0\alpha\) 的正实嵌入为 \(X\sqrt N\)，其共轭为 \(u\sqrt N/X\)，故 \(z=a+b\sqrt h\) 中的 \(b/\sqrt N=(X-u/X)/(2\sqrt h)\)。取
\[
 X\in[F_u(1),F_u(\lambda)],\qquad F_u(v)=v\sqrt h+\sqrt{hv^2+u}.
\]
在此实分支上 \(1\le b/\sqrt N\le\lambda\)。对数区间宽度为 \(\int_1^\lambda(v^2+u/h)^{-1/2}dv\)，至少是 \((\lambda-1)/\sqrt{\lambda^2+1/2}>0\)，与 \(h,d,N\) 无关。取略小的 \(\eta\) 即可用上述调节因子使 \(X\) 落入这个区间。将基准代表的两个清分母因子也包括在 \(T\) 内，用 \(L=T^{O_\lambda(\log(2K))}\) 得 \(Lz=r+q\sqrt h\in\mathbb Z[\sqrt h]\)，以及 (1)。由 Chebyshev 估计 \(\log\operatorname{lcm}(1,\ldots,n)=O(n)\)，即得开头宣称的界。

## 对所有充分大尺度适用时，公分母必须有多大

设 \(H\subset[2,K]\) 是某组正非平方整数。假设某个 \(L\ge1\) 仅须做到以下较弱要求：对每个 \(h\in H\)，在所有充分大的整数 \(N\) 上，方程 \(r^2-hq^2=L^2\) 有一个正根 \(q\in[L\sqrt N,\lambda L\sqrt N]\)。这只用了有理范数 \(d=1\)。对每个 \(\delta>0\) 都有
\[
               |H|\ \ll_{\lambda,\delta}\ (L+\sqrt K)L^\delta .           \tag{2}
\]
若 \(H\) 含宽 \(K\) 的合法高集 \(B\) 的全部正差，\(d_B=|B|\ge K^{1/2+\epsilon}\)，则
\[
                            L\ \ge\ d_B^{\,1-o(1)}.
\]
沿精确高位极值集已知的全尺度下界保证这一前提。若要求覆盖 \(K\) 以内的全部非平方高差，更得到 \(L\ge K^{1-o(1)}\)。这个下界约束对每一高差统一实现低差 1 的乘数。原问题可只处理实际出现的低差，或只要求存在良好的根；(2) 对那些量没有给出同一下界。

**把单边的大尺度假设拉回有限计数。** 若假设本来就包括 \(N=1\)，立刻有 \(L\le q\le\lambda L,\ |r|\ll_\lambda L\sqrt K\)。仅知所有充分大 \(N\) 时仍可得到常数倍的同样窗口。对每个 \(h\) 取实嵌入大于一、范数一的 Pell 单位 \(\varepsilon_h\in\mathbb Z[\sqrt h]\)（共轭即其整逆元）。固定充分小的绝对数 \(\sigma>0\)，取任意大的正整数 \(k_h\)，并令 \(N\) 为最接近 \(\varepsilon_h^{2k_h}\) 的整数，则 \(\sqrt N/\varepsilon_h^{k_h}\in[e^{-2\sigma},e^{2\sigma}]\)。这里的 \(N\) 可以按 \(h\) 分别选取。甚至只要求每个 \(h\) 的好 \(N\) 有下对数密度一也足够：\(\log\sqrt N\) 距 \((\log\varepsilon_h)\mathbb Z\) 小于 \(\sigma\) 的窗口占正对数密度，因而与好尺度有任意大的交点。选一个假设保证的 \(q_h\) 并把 \(r_h\) 取正。令
\[
        z_h=(r_h+q_h\sqrt h)\varepsilon_h^{-k_h}=r'_h+q'_h\sqrt h.
\]
当前范数是 \(L^2\)，坐标 \(r'_h,q'_h\) 都是整数。由 \(r_h=\sqrt{hq_h^2+L^2}\) 及根窗，得到
\[
   2e^{-2\sigma}L\sqrt h\le z_h\le 3\lambda e^{2\sigma}L\sqrt h .
\]
于是 \(q'_h=(z_h-L^2/z_h)/(2\sqrt h)\asymp_\lambda L\)，\(r'_h=(z_h+L^2/z_h)/2\ll_\lambda L\sqrt K\)。下界用到 \(h\ge2\) 及 \(\sigma\) 足够小。这样所有 \(h\) 都在同一对有限整数窗口中得到表示；各 \(h\) 的 Pell 单位和时间指数可不同。

**计数。** 固定 \(q'\asymp_\lambda L\)。模 \((q')^2\) 的同余 \(r'^2\equiv L^2\) 至多有 \(2^{\omega(q')+1}\gcd(q',L)\) 个根类。事实上对 \(p^e\Vert q'\) 写 \(j=v_p(L)\)。若 \(j\ge e\)，模 \(p^{2e}\) 的解有 \(p^e\) 个；若 \(j<e\)，除以 \(p^{2j}\) 后是单位平方同余，每个单位解再给 \(p^j\) 个提升，单位解数对奇素数至多二、对 2 至多四。各素数合并即得所称界。每类在 \(r'\) 窗内至多有 \(O_\lambda(1+\sqrt K/L)\) 次出现，每对 \((q',r')\) 至多指定一个 \(h\)。用
\[
 \sum_{q'\asymp_\lambda L}\gcd(q',L)\ \ll_\lambda L\tau(L),\qquad
 2^{\omega(q')},\tau(L)\ll_\delta L^{\delta/2}
\]
得 (2)。取任一固定高标签的单侧差，特别取最小高标签给 \(|H|\ge d_B-1\)。当 \(d_B\ge K^{1/2+\epsilon}\) 而 \(L\le K\) 时，选 \(\delta<\epsilon\) 即可吸收平方根项，再让 \(\delta\) 足够小，给出上述下界。\(L>K\) 时直接成立。

整数方程与有理范数之间的代数桥及两个实例已有 Lean 形式验证。理想类、实嵌入调节和公分母必要大小的估计为纸面证明。[Lean 模块](../../MathlibResearch/RationalNormRows.lean) · [收敛分数调节的精确复核](../../work/check_norm_one_denominators.py)
