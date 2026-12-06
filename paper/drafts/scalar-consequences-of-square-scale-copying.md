# 平方尺度完整复制对上下指数的精确约束

写 \(a=\liminf_{n\to\infty}\log_n D(n)\)，\(b=\limsup_{n\to\infty}\log_n D(n)\)。以宽度 \(O(Y^2J)\) 安排 \(J\) 份宽度 \(Y\) 的同一种子所给的标量下界，是 \(D(O(Y^2J))\ge J D(Y)\)。现有有秩块同时保证 \(D(kY)\ge c k^\gamma D(Y)\)，其中 \(\gamma=0.7580758318008816\) 可以固定。这一节只使用这些整数容量估计，保留副本的几何位置则提供额外的信息。[素数周期的完整复制](packing-scale-prime-period-boxes.md) · [任意起始尺度的有秩放大](square-difference-exponent.md#L302)

代入 \(k=YJ\)，得到
\[
 \frac{D(Y^2J)}{J D(Y)}\ge c\,Y^\gamma J^{\gamma-1}.
\]
若 \(J=Y^{o(1)}\)，右侧为 \(Y^{\gamma-o(1)}\)。实际上，在 \(J\le Y^{\gamma/(1-\gamma)}\) 的整个范围内，原有放大已经给出 \(D(Y^2J)\ge cJ D(Y)\)。这一比较是在同一个输出尺度上作出的，也适用于把两种估计按任意次序迭代。

**若能把副本数推至固定幂。** 设 \(0\le\theta<\infty\)，对于每个充分大的整数 \(Y\) 和全部整数 \(1\le J\le Y^\theta\)，假设有常数 \(C\ge1,\ c_0>0\) 使
\[
 D(\lceil C Y^2J\rceil)\ \ge\ c_0 J D(Y).                              \tag{1}
\]
连同 \(D\) 的单调性、次可加性、\(1\le D(n)\le n\) 与上述所有 \(k,Y\) 的 \(\gamma\) 放大，(1) 对两端指数施加的条件恰为
\[
 \max\{\gamma,\theta/(1+\theta)\}\ \le a\le b\le1.                    \tag{2}
\]
这里“恰为”指仅以上述数值条件作为前提时的逻辑推论。若采用一个外加的上指数界 \(\beta_0<1\)，可在 (2) 中同时限制 \(b\le\beta_0\)。

第一方向，取任一充分大的整数 \(N\)，\(Y=\lfloor (N/(2C))^{1/(2+\theta)}\rfloor\)，\(J=\lfloor Y^\theta\rfloor\)。则 \(\lceil CY^2J\rceil\le N\)，\(\log N=(2+\theta)\log Y+O(1)\)，且 \(\log J=\theta\log Y+O(1)\)。给定 \(\epsilon>0\)，所有充分大的 \(Y\) 都有 \(D(Y)\ge Y^{a-\epsilon}\)。对每个 \(N\) 用 (1)，再取下极限及 \(\epsilon\downarrow0\)，得 \((2+\theta)a\ge a+\theta\)。已有放大取 \(Y=1\) 则给 \(a\ge\gamma\)。从单次迭代也可看出副本数成本：在 \(Y'=Y^2J\) 时恒有 \(J\le (Y'/Y)^{\theta/(1+\theta)}\)。这些因子相乘，长度比逐项消去。

反过来，给定满足 (2) 的任何 \(a,b\)，令 \(T_j=2^{2^j}\)（\(j\ge0\)），在 \([0,T_0)\) 令 \(s(t)=a\)，其后相邻的各区间 \([T_j,T_{j+1})\) 上交替取 \(s(t)=a,b\)。置
\[
 H(t)=\int_0^t s(u)\,du,\qquad f(x)=\exp(H(\log x)),\qquad
 F(0)=0,\quad F(n)=\lceil f(n)\rceil\quad(n\ge1).
\]
因 \(0\le a\le s(t)\le b\le1\)，\(f(x)\) 单调不减，\(f(x)/x\) 单调不增。后者给 \(f(n+m)\le f(n)+f(m)\)，向上取整后仍然次可加。因此 \(1\le F(n)\le n\)，且 \(F(n+1)-F(n)\in\{0,1\}\)。由于 \(T_j/T_{j+1}\to0\)，每个区间终点处 \(H(T_{j+1})/T_{j+1}=s(T_j)+o(1)\)。取最接近 \(e^{T_{j+1}}\) 的整数不会改变极限，所以 \(F\) 的两端增长指数恰为 \(a,b\)。

对所有正整数 \(k,Y\) 都有 \(f(kY)\ge k^a f(Y)\)，故 \(F(kY)\ge \tfrac12 k^a F(Y)\)。这包含 \(\gamma\) 放大。因 \(a\ge\theta/(1+\theta)\)，在 \(J\le Y^\theta\) 时 \((YJ)^a\ge J\)，故同一 \(F\) 满足 (1)，甚至可以取 \(C=1,\ c_0=1/2\)。构造覆盖端点 \(a=\gamma\) 及 \(a=b\)；若 \(a<b=1\)，每个取斜率 \(a\) 的长区间使 \(H(t)-t\) 下降并且此后不回升，故仍有 \(F(n)=o(n)\)。已有振荡模型检验的是固定幂次的传递误差；这里的例子把两端预先指定，并给出对所有 \(Y,J,k\) 的同一个乘法常数。[固定幂次误差的已有模型](two-power-scale-criterion.md)

若仅靠完整复制来延续一列 \(D(Y)=Y^{b+o(1)}\) 的峰，在 \(\log J=O(\log Y)\)、\(b<1\) 时，所保证的计数 \(J D(Y)\) 达到 \((Y^2J)^{b-o(1)}\) 需要 \(J\ge Y^{b/(1-b)-o(1)}\)。若对每一个充分大 \(Y\) 都能实现所有固定 \(\theta<b/(1-b)\) 的 (1)，让 \(\theta\) 趋近该阈值，(2) 即推出 \(a=b\)。现有缓慢增长的 \(J\) 仍远在阈值以下。
