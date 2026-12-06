# 固定活度下有序的接触尺度与局部双端空缺

研究笔记，2026-11-26。固定 \(z>0\)。对 \(I_n=[0,n)\cap\mathbb Z\) 的平方差图，记 \(Z_n\) 为活度 \(z\) 的独立配分函数，\(L_n=\log Z_n\)，\(u_n=Z_{n+1}/Z_n-1\)。在 \(\{1,\ldots,t-1\}\) 中按权重 \(z^{|A|}\) 抽取一份独立集。\(E_t,F_t\) 分别表示避开 \(0,t\) 的平方邻点的事件。写
\[
 K_t=z^2\mathbf1_{t\ \mathrm{非平方}}\Pr(E_t\cap F_t),\qquad
 u_t=\frac{u_{t-1}+K_t}{1+u_{t-1}},\qquad 0\le K_t\le zu_{t-1},\quad 0<u_t\le z .
\]
因为 \(u_{t-1}=z\Pr(E_t)\)，所以非平方 \(t\) 处的 \(K_t/(zu_{t-1})\) 恰为 \(\Pr(F_t\mid E_t)\)。另设 \(D(n)\) 为独立数。记 \(b=\limsup\log D(n)/\log n\)，有 \(\limsup\log L_n/\log n=b<1\)。模 \(25\) 的十余类平方伸缩给 \(L_{25n}\ge10L_n\)，从而 \(L_n\gg_z n^\gamma,\ \gamma=\log_{25}10>1/2\)，以及 \(L_h\ll (h/n)^\gamma L_n\) 对 \(1\le h\le n\) 成立。[端点概率及放大不等式](fixed-activity-simultaneous-square-neighborhood-voids.md) · [固定幂上界的原始声明](https://github.com/openai/math/blob/main/lean/docs/182.md)

## 同一中心左、右所有窗口的约束

取 \(0<\delta\le1/4\)，令 \(\lambda_\delta=\log(1+4\delta)\) 并定义
\[
 P_\delta(n)=L_n+\log(u_n+\delta),\qquad
 w_\delta(t)=\bigl[P_\delta(t)-P_\delta(t-1)-\log(1+2\delta)\bigr]_+ .
\]
这是非负的实际概率函数，因为
\[
 P_\delta(t)-P_\delta(t-1)
 =\log\left(1+\frac{K_t+\delta u_{t-1}}{u_{t-1}+\delta}\right).
                                                                         \tag{1}
\]
该增量在 \(0\) 与 \(\log(1+z+\delta)\) 之间。若 \(w_\delta(t)>0\)，则 \(K_t>\delta u_{t-1}+2\delta^2\)，故 \(t\) 非平方，且同时有
\[
 \Pr(E_t\cap F_t)>2\delta^2/z^2,\qquad \Pr(F_t\mid E_t)>\delta/z .       \tag{2}
\]

**定理。** 在所有非负整数中取任一最大化 \(P_\delta(n)-\lambda_\delta n\) 的 \(N\)。当 \(\delta\downarrow0\) 时，所有这些 \(N\) 均趋于无穷，且
\[
 \delta\asymp_z L_N/N.
\]
同一份权重对每一个整数窗口长度都满足
\[
 \sum_{N-h<t\le N} w_\delta(t)\ge
 h\log\frac{1+4\delta}{1+2\delta}\ge \delta h\quad(1\le h\le N),
 \qquad
 \sum_{N<t\le N+h} w_\delta(t)\le h\log(1+4\delta)\quad(h\ge1).           \tag{3}
\]
所以每个以 \(N\) 结束的长 \(h\) 窗口包含至少 \(c_z h L_N/N\) 个满足 (2) 的长度。\(\delta h\) 很小时，左侧仍为正，且 \(N\) 自己就达标。右侧上界控制实际权重的总和，不能直接当作达标长度个数的上界。相邻两步还有
\[
 K_N\ge3\delta u_{N-1}+4\delta^2,\qquad
 K_{N+1}\le3\delta u_N+4\delta^2 .                                      \tag{4}
\]

**证明。** 因 \(b<1\) 有 \(L_n=o(n)\)，而固定 \(\delta\) 时 \(\log(u_n+\delta)\) 有界，所以最大值达到。代入 \(n=\lfloor1/\delta\rfloor\) 给出最大值 \(\gg_z\delta^{-\gamma}\)，从而 \(N\to\infty,\ L_N\gg_z\delta^{-\gamma}\)。与 \(n=0\) 比较得到 \(\lambda_\delta N\le L_N\)，因为 \(u_N\le u_0=z\)。与 \(25N\) 比较得到
\[
 24\lambda_\delta N\ge 9L_N-\log(1+z/\delta).
\]
最后一项为 \(o(L_N)\)，所以 \(\delta\asymp_z L_N/N\)。在最大点与 \(N-h,N+h\) 分别比较，左侧用 \([x-a]_+\ge x-a\)，右侧用 (1) 的非负性，便得 (3)。其中 \(\log(1+4\delta)-\log(1+2\delta)\ge 2\delta/(1+4\delta)\ge\delta\)。对 \(h=1\) 直接比较未截断的 \(P_\delta\) 增量便是 (4)。

## 不同阈值选出的尺度不能颠倒

若 \(0<\delta_1<\delta_2\le1/4\)，在两个参数处任意选择最大点 \(N_1,N_2\)，总有 \(N_1\ge N_2\)。事实上对 \(n>m\)，由 \(K_t\ge0\) 得 \(1/u_n-1/u_m\le n-m\)。函数 \(s\mapsto s/(1+\delta s)\) 单调且为 1-Lipschitz，故
\[
 (u_n+\delta)^{-1}-(u_m+\delta)^{-1}\le n-m .
\]
所以
\[
 \frac{d}{d\delta}
 \bigl[(P_\delta(n)-\lambda_\delta n)-(P_\delta(m)-\lambda_\delta m)\bigr]
 \le (n-m)\left(1-\frac{4}{1+4\delta}\right)<0.                          \tag{5}
\]
将两个最大值不等式相加即可排除 \(N_1<N_2\)。在任一正紧参数区间中，只须比较有限多个 \(n\)，因为 \(L_n=o(n)\)。若最大点在某个参数切换处从 \(m\) 越到 \(n>m\)，左右两侧的最大点在该参数同为最大点，因此
\[
 \sum_{m<t\le n}\log\left(1+
       \frac{K_t+\delta u_{t-1}}{u_{t-1}+\delta}\right)
  =(n-m)\log(1+4\delta).
\]
这个有序性使用与平方邻域相联的同一递推及固定的活度。对于改变活度 \(z\) 的路径概率，先前已发现同一窗口可以出现三个排序交点。[实际三交点](square-endpoint-reciprocity-and-activity-crossings.md)

还可以要求所选 \(N\) 同时达到上增长指数。任取 \(m_j\to\infty\) 使 \(\log L_{m_j}/\log m_j\to b\)，取 \(\delta_j=L_{m_j}/(8m_j)\)。在 \(m_j\) 处的最大化目标至少为 \(L_{m_j}/2+\log\delta_j\)，因为 \(\lambda_{\delta_j}m_j\le4\delta_jm_j=L_{m_j}/2\)。故任一对应最大点 \(N_j\) 都有 \(L_{N_j}\gg_z L_{m_j}\)，并由 \(\delta_j\asymp_z L_{N_j}/N_j\) 得 \(N_j\gg_z m_j\)。同时 \(\delta_j\ll_z N_j^{b-1+o(1)}\) 且 \(\delta_j=m_j^{b-1+o(1)}\)。因为 \(b<1\)，两者合起来给出 \(\log N_j/\log m_j\to1\)，进而 \(\log L_{N_j}/\log N_j\to b\)。由 \(D(N)\log(1+z)\le L_N\le D(N)\log(1+N\max(1,z))\)，同列的 \(\log D(N_j)/\log N_j\) 也趋于 \(b\)。

## 每段尺度中的短区间覆盖与共同可占据的长度

对任意充分大的 \(X\) 另取 \(\delta=L_X/(100X)\)，限制 \(t\) 在 \(X<t\le25X\)。现在无需选择最大点。由 (1)、\(L_{25X}\ge10L_X\) 和截断的定义，\(\sum w_\delta(t)\gg_z L_X\)。对其中任意连续 \(h\) 个整数 \(J\)，有
\[
 \sum_{t\in J}w_\delta(t)\le L_h+\log(1+z/\delta)
 \ll_z (h/X)^\gamma L_X+\log(2X) \quad(1\le h\le X).                  \tag{6}
\]
确实，若 \(J=(d,d+h]\)，则 \(L_{d+h}-L_d\le L_h\)，由区间分块并忽略跨块边可证。同时 \(\log((u_{d+h}+\delta)/(u_d+\delta))\le\log(1+z/\delta)\)。因此若用长 \(h\) 的窗口覆盖全部达标长度，所需个数至少为
\[
 c_z\min\bigl((X/h)^\gamma,\ L_X/\log(2X)\bigr).
\]
此下界也适用于相互重叠、且在知道全部达标长度之后才选取的窗口。

大区间上端也可以缩短。取 \(Y=\lceil25X/9\rceil\)；将 \(I_{25X}\) 切成九段、每段至多长 \(Y\)，得 \(10L_X\le L_{25X}\le9L_Y\)。因而 \(L_Y-L_X\ge L_X/9\)。将此带的阈值换成 \(\delta=L_X/(100X)\)，在 \(X<t\le Y\) 再用 (1) 估算总质量，截断项最多 \(2\delta(Y-X)<L_X/20\)（对充分大的 \(X\)），端点项 \(O_z(\log(2X))\)。故该带的达标总质量也为 \(\gg_z L_X\)，并有同样的短区间覆盖结论。特别对每个充分大的 \(X\)，整个带都可放在 \((X,3X]\) 内。

还可以在**同一份**无平方差集合中实现许多达标长度。固定任意一份 \(I_X\) 的精确极值集 \(B\)，并枚举 \(s\in\{0,\ldots,25X\}\)。每个带内 \(t\) 恰好在 \(D(X)\) 个 \(s+B\) 中。因此某个 \(s\) 给出
\[
 T=(s+B)\cap\{X<t\le25X:w_\delta(t)>0\},\qquad
 \sum_{t\in T}w_\delta(t)\gg_z L_XD(X)/X .                              \tag{7}
\]
由 (1) 的上界，\(|T|\gg_z L_XD(X)/X\)。\(T\cup\{0\}\) 无平方差，因为 \(T\) 是平移极值集的子集且其元素全非平方。对任意 \(q\ge1\)、任意 \(y\in\mathbb Z\)，还有 \(|T\cap(y+q^2 I_h)|\le D(h)\)。所以用任意长 \(h\) 的平方步长窗口覆盖这份共同样本至少需要 \(|T|/D(h)\) 个。使用已知 \(D(X)\gg X^s,\ s>3/4\) 及 \(L_X\gg_z D(X)\)，得到 \(|T|\gg_z X^{2s-1}\)，超过平方根阶。[超过四分之三的模数构造与全尺度放大](nested-interval-amplification.md)

若固定 \(\varepsilon>0\)，从这份 \(T\) 任取至多 \(X^{1/2-\varepsilon}\) 个长度 \(S\)，再加上 \(0\)。在 \(I_{25X+1}\) 中强制占据 \(S\cup\{0\}\) 后，对数配分仍至少为 \((1-o(1))L_{25X+1}\)，误差对这些选择一致。由前稿固定位置删邻域估计，取平移宽 \(\asymp\sqrt X\)，避开这些点全部平方邻域的对数损失仅为 \(O_z((X^{-\gamma/2}+X^{-\varepsilon})L_{25X+1})\)。再清空指定点本身的损失至多 \((|S|+1)\log(1+z)\)，强制加入它们会补回 \((|S|+1)\log z\)。因 \(\gamma>1/2\)，这两项相对于 \(L_{25X+1}\) 也趋于零。这里的共同占据在一个大窗口中实现，(2) 中的双端概率则各自在长度 \(t\) 的原中段上计算。[固定位置的配分损失估计](fixed-activity-simultaneous-square-neighborhood-voids.md)

式 (3) 允许小尺度的真实达标长度在已选峰附近紧密排列，(6) 排除了将整段的全部实际质量压进少数过短窗口。要从这些事实推出上、下增长指数相等，仍须控制有序接触尺度在下降阈值时能跨过多长一段，以及接触尺度之间的实际压力。当前的估计还允许最大点越过一段原始长度。

## 有限核验

取 \(z=1\)，将最大化的候选暂限于 \(0\le n\le50\)。在此有限域，阈值 \(\delta=1/10,1/12,1/14\) 的唯一最大点依次为 \(13,23,34\)。各最大点左、右所有仍在候选域内的窗口均可用有理数乘积检验 (3)，对于 \(h=1\) 的两个不等式也可直接比较整数配分函数。作为样例，代码接在前稿复核代码之后运行，复用其中已算出的 \(Z_0,\ldots,Z_{51}\) 与 Python 的 Fraction。[生成完整前缀计数的代码](fixed-activity-simultaneous-square-neighborhood-voids.md)

```python
for d, expected in [(Fraction(1,10),13),(Fraction(1,12),23),(Fraction(1,14),34)]:
    exp_pressure = [Z[n+1]-Z[n]+d*Z[n] for n in range(51)]
    scores = [f/(1+4*d)**n for n,f in enumerate(exp_pressure)]
    centers = [n for n in range(len(scores)) if scores[n]==max(scores)]
    assert centers == [expected]
    w = [max(Fraction(1), exp_pressure[t]/exp_pressure[t-1]/(1+2*d))
         for t in range(1,51)]
    left = right = Fraction(1)
    for h in range(1,expected+1):
        left *= w[expected-h]
        assert left >= ((1+4*d)/(1+2*d))**h
    for h in range(1,51-expected):
        right *= w[expected+h-1]
        assert right <= (1+4*d)**h
    print(d, expected)
```
