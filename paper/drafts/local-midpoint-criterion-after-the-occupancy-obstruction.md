# 远跳占位下界被排除后，较短的跳步仍足以决定增长指数

设 \(f(z)=\log D(\lfloor e^z\rfloor)\)。记
\[
 B(z)=\frac{z}{(\log z)^{1+\delta}},\qquad \delta>0,
\]
只在足够大的 \(z\) 上使用。上一轮以几何中点三尺度的全部长跳步作检验。傅里叶计数现已证明，在某些真正的长跳步上，任何独立集的点条件平均占位都必须损失一个固定幂。下面将原问题的充分条件缩到任意固定小的相对对数跳步，并证明这仍然足够。[所有根的傅里叶反证](all-root-fourier-upper-bound-at-capacity-supports.md) · [交窗上界](concentration-across-square-step-windows.md#大根的交窗用小尺度-du-计量)

## 局部近凸性已经足够

设 \(0<\eta<1\) 固定。若存在常数 \(C\) 使所有充分大的 \(u\) 以及所有 \(u\le z\) 且 \(z-u\le\eta z\) 满足
\[
                       2f(z)-f(u)-f(2z-u)\ \le\ C B(z),              \tag{1}
\]
则 \(\log D(n)/\log n\) 收敛。证明只需要 \(f\) 非降、\(0\le f(z)\le z\)，以及 (1)。

先取任意足够接近 \(1\) 的 \(\lambda>1\)，使 \((\lambda^2-1)/(\lambda^2+1)\le\eta\)，并设 \(x_j=x_0\lambda^j\)。区间 \([x_{j-1},x_{j+1}]\) 内的任意一对端点都满足 (1) 的相对距离条件，因为
\[
\frac{v-u}{v+u}\le
\frac{x_{j+1}-x_{j-1}}{x_{j+1}+x_{j-1}}\le\eta
      \quad(x_{j-1}\le u\le v\le x_{j+1}).
\]
在这个区间上，\(f\) 超过其两端连线的最大值至多 \(O(B(x_{j+1}))\)。具体地，减去端点连线后得到端点为零的函数 \(g\)。每个中间点都是一个端点与另一点的中点，而这些中点的超差一致至多 \(C B(x_{j+1})/2\)。对 \(g\) 取上确界就得到所述上界。整个推导允许 \(f\) 是阶梯函数。

写
\[
 a_j=\frac{f(x_{j+1})-f(x_j)}{x_{j+1}-x_j}.
\]
把上述弦比较应用于 \(x_j\)，乘开两段的正长度，得到
\[
 a_j\ \ge\ a_{j-1}
  - O_\lambda\!\left(\frac{B(x_{j+1})}{x_j}\right)
 =a_{j-1}-O_\lambda\!\bigl((1+j)^{-1-\delta}\bigr).                \tag{2}
\]
每个 \(a_j\) 非负且有统一上界 \(\lambda/(\lambda-1)\)。给 \(a_j\) 加上右边误差项的累计和，所得数列有界且非降。误差项可求和，因而 \(a_j\) 有极限。用各区间的长度作权累加 \(a_j\)，即得同一个极限 \(c_\lambda=\lim_j f(x_j)/x_j\)。

最后，当 \(x_j\le x\le x_{j+1}\) 时，单调性给出 \(f(x_j)/x_{j+1}\le f(x)/x\le f(x_{j+1})/x_j\)。所以原上下极限相差至多 \(c_\lambda(\lambda-\lambda^{-1})\)，其中 \(c_\lambda\le1\)。\(\lambda\) 可任意趋近 \(1\)，故上下极限相等。

## 修改后的窗口占位条件

**后续反证。** 式 (3) 覆盖所有足够短的相对跳步时也不成立。高阶矩在一批真实上指数尺度附近，对所有非空独立集同时给出固定幂的占位损失。以下保留式 (3) 到 (1) 的逻辑归约，供比较占位条件强弱。[短跳反证](high-moment-obstruction-to-short-jump-square-occupancy.md) · [固定比例的积分判据](a-fixed-proportional-midpoint-integral-criterion.md)

取实数 \(u,z\)、\(v=2z-u\)，及整数 \(U,L,N\) 分别为 \(e^u,e^z,e^v\) 下取整。令 \(Q=\lfloor\sqrt{N/L}/4\rfloor\)，根 \(q\) 在 \(Q,\ldots,2Q-1\) 均匀选取。若 \(E\subset I_N\) 是任一非空的无平方差集，点 \(x\) 从 \(E\) 均匀取。设 \(T_E(x,q)\) 为所有包含该点且在 \(I_N\) 内的长 \(L\)、步长 \(q^2\) 窗的最高占位除以 \(D(L)\)。

以下是一条足以推出收敛的占位下界。取某些固定 \(A,\delta>0\) 及某个固定的 \(0<\eta<1\)，只须在全部足够大的三尺度上，当
\[
                      (4A+4)B(z)\le z-u\le\eta z
\]
时，能找到**任意一份**非空无平方差集 \(E\subset I_N\) 使
\[
                      \mathbb E_{x,q}T_E(x,q)\ge e^{-A B(z)}.      \tag{3}
\]
这里容许 \(E\) 比全区间极值小。用 \(|E|\le D(N)\) 即可；证明无需识别 \(I_N\) 的任何一份精确极值集。

事实上，交窗上界给
\[
 \mathbb E T_E \ll Q^{-1/2}
                + \left(\frac{|E|D(U)}{D(L)^2}\right)^{1/4}.
\]
在所述跳步范围，第一项 \(O(e^{-(z-u)/4})=o(e^{-A B(z)})\)，可被 (3) 吸收，故
\[
                       \frac{D(N)D(U)}{D(L)^2}\gg e^{-4A B(z)} .
\]
这便是 (1)。在 \(z-u<(4A+4)B(z)\) 时，从 \(D(L)\le\lceil L/U\rceil D(U)\) 及 \(D(N)\ge D(L)\) 直接得到 (1)，因此无需验证占位。

**反证所需尺度也可限制在同一区域。** 若上下指数不同，任给固定 \(\eta,\delta>0\)（\(\eta<1\)），必有趋于无穷的三尺度对，满足 \(z-u\le\eta z\) 且
\[
     G=2f(z)-f(u)-f(2z-u)=\omega(B(z)).
\]
这里 \(\omega\) 表示 \(G/B(z)\to+\infty\)。这是第一节的逆否命题。由单调与分块，\(G\le z-u+O(1)\)，所以相应 \(Q^{-1/2}\) 仍随 \(G\) 指数下降。交窗上界于是使所有真实独立集的平均占位统一低于 \(\exp[-\omega(B(z))]\)。这把未解问题所需的反证尺度从所有广义三尺度缩到**任意固定小的对数跳步区域**。

## 当前能用的两端

远跳的经典大筛上界，在上指数峰值和 \(\sqrt{N/L}\gg L^{1-b+\varepsilon}\) 的一批实际三尺度上，迫使每份真实独立集的平均占位都按固定幂衰减。后续高阶矩又覆盖任意小的固定相对跳步，并将反证推广到一个固定宽度的上指数带。[短跳反证](high-moment-obstruction-to-short-jump-square-occupancy.md)

在 (3) 的范围内，均匀分配纤维占位，连同一致放大 \(D(N)\gg (N/L)^\gamma D(L)\)，只给精确极值集上的下界 \(e^{-(1-\gamma)(z-u)}\) 乘常数。可以直接估计真实的中点亏损，也可用两个指定的互素根检验真实联合占位。对所有均匀根构造无条件的近满下界已经超出可行范围。[一致放大](nested-interval-amplification.md) · [两根联合占位](two-selected-roots-and-weighted-fibre-collision.md)
