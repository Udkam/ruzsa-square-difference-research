# 多项式素数组的稀疏平方根混合

令 \(A\subset I_N=\{0,\ldots,N-1\}\) 为无正平方差集，
\(M=|A|\ge N^\beta\)，其中 \(\beta>3/4\) 固定。取固定正整数 \(J\)。
给定一批奇素数 \(\mathcal P\)，时间顺序上允许先知道 \(A\) 再
选择这批素数。记 \(\Lambda=\sum_{p\in\mathcal P}p^{-1/2}\)。
下面给出一份真正支持在整数平方上的非负核，使一整批可能远大于
共同周期所能覆盖的分母的 Gauss 系数同时具有非负实部。

## 同时控制一批局部相位

取绝对常数 \(C=64\)，置 \(T=4C(J+1)\)，要求
\(\Lambda T\le1/16\)。先抽取均值为 \(C\) 的指数随机变量 \(t\)。
在 \(t\le T\) 时，以概率 \(t/\sqrt p\) 独立选择各 \(p\in\mathcal P\)。
保留 \(t\le T\) 且总选入数不超过 \(J\) 的结果。令 \(q\) 为
选入素数的乘积，把所保留的分布归一化为 \(\pi\)。
概率确实在 \([0,1]\) 内，因为 \(T/\sqrt p\le T\Lambda\)。
每个 \(q\) 至多含 \(J\) 个素因子，且
\(q\le(\max\mathcal P)^J\)。空素数组的分布取 \(q=1\)。

设 \(d=s b^2\) 是奇数，\(s\) 平方自由，
\(\gcd(s,b)=1\)。要求 \(s\) 的全部素因子都属于
\(\mathcal P\)，而 \(d\) 在 \(\mathcal P\) 中的不同素因子
总数至多 \(J\)。对任意 \((a,d)=1\) 定义
\[
 H_\pi(a;d)=\sum_q\pi(q)\frac{G(aq^2;d)}{d},\qquad
 G(u;d)=\sum_{x\bmod d}e(ux^2/d),\quad e(v)=e^{2\pi i v}.
\]
则
\[
       |\arg H_\pi(a;d)|\le\arctan(1/7)<\pi/4.                \tag{1}
\]
全体奇平方分母也具有正实系数，即使其在
\(\mathcal P\) 中的素因子数超过 \(J\)。

证明用 CRT 计算每条轴。若 \(p\mid s\)，在 \(p\nmid q\)
时归一 Gauss 因子为 \(p^{-1/2}\zeta_p\)，其中
\(|\zeta_p|=1\)，乘单位平方 \(q^2\) 不改变其方向。在
\(p\mid q\) 时因子为一。因而条件于 \(t\) 的期望正是
\[
 p^{-1/2}\left(t+(1-t/\sqrt p)\zeta_p\right).
\]
该公式对每个本原分子都成立。对 \(p^{2j}\parallel b^2\)，
归一 Gauss 因子在 \(p\nmid q\) 时为 \(p^{-j}\)，若
\(p\in\mathcal P\) 且 \(p\mid q\)，则变为 \(p^{1-j}\)。
这些公式来自奇模单位 Gauss 和与
\(G(u;p^k)=pG(u;p^{k-2})\) 的两步递推。前者给出
\(|G(u;p)|=\sqrt p\)，后者在偶次深度给正实数。
[二次 Gauss 系数与 CRT 分解](periodic-root-weights-and-negative-square-arcs.md#超出保护深度的准确代价)

把公因子 \(1/(b\sqrt s)\) 提出。令 \(m=\omega(s)\)，
\[
 P_b(t)=\prod_{\substack{p\mid b\\p\in\mathcal P}}
                      (1+(p-1)t/\sqrt p).
\]
暂时只限制 \(t\le T\)，还不限制素数选择数。此时的期望为
\(\mathbb E[\mathbf1_{t\le T}P_b(t)
\prod_{p\mid s}(t+(1-t/\sqrt p)\zeta_p)]\)。
它的首项为正数
\[
       V=\mathbb E[\mathbf1_{t\le T}t^m P_b(t)].
\]
对 \(0\le k\le J\)，设 \(m_k=\mathbb E[\mathbf1_{t\le T}t^k]\)。
无截断的 \(k\) 阶矩为 \(C^k k!\)，并且
\(\mathbb E[\mathbf1_{t>T}t^k]\le \mathbb E[t^{k+1}]/T\)。
所以 \(m_k\ge(3/4)C^k k!\)。将非负系数多项式 \(P_b(t)\)
逐项展开。对其 \(t^j\) 项，选择 \(\ell\) 个非首因子所贡献的
相对绝对值至多
\[
 \binom m\ell\,\frac{m_{m+j-\ell}}{m_{m+j}}
 \le \frac{4}{3\,C^\ell\ell!}.
\]
这里用到 \(m+j\le J\)，以及 \(|1-t/\sqrt p|\le1\)。
全部非首项绝对值之和至多
\(\frac43(e^{1/C}-1)V<V/32\)。

再加入至多选 \(J\) 个素数的限制。在 \(d\) 的相关坐标上已固定
选取情况时，任何被删去的结果至少还选入一个外部素数。
条件于 \(t\)，外部选择独立，所以其概率至多 \(t\Lambda\le1/16\)。
对相关坐标的绝对乘积求期望，所用包络恰为
\(P_b(t)(t+1)^m\)。以上矩估计同样证明它的截断均值小于
\((1+1/32)V\)。因此删去的质量在系数上造成的误差至多
\((1+1/32)V/16\)，总相对误差小于 \(1/8\)。
最后归一化只除以正实数，故扇形由 (1) 给出。
若 \(s=1\)，每个采样系数本身就是正实数，无须对
\(P_b\) 的次数作限制。

## 放入真实平方核的主弧恒等式

取
\[
         \Theta_{\pi,N}(\theta)
          =\sum_q\pi(q)\Theta_{N/q^2}(q^2\theta),
 \qquad \Theta_V(\theta)=V^{-1/2}
                \sum_{k\in\mathbb Z}e^{-\pi k^2/V}e(k^2\theta).
\]
其频率支撑只含零和正整数平方。由于 \(A\) 的平方边全为空，
\[
 N\int_{\mathbb R/\mathbb Z}|\widehat\mu(\theta)|^2
                  \operatorname{Re}\Theta_{\pi,N}(\theta)\,d\theta
                 =\frac{\sqrt N}{M}\mathbb E_\pi q,           \tag{2}
\]
其中 \(\mu\) 是 \(A\) 上均匀概率。设所有 \(q\le N^\varepsilon\)，
\(\varepsilon<(2/3)(\beta-3/4)\)，并取
\(2-2\beta+2\varepsilon<h<1/2-\varepsilon\)。
在主弧 \(\theta=a/d+u/N,\ d(1+|u|)\le H=N^h\) 上，
平方 Gauss 主项为
\[
            H_\pi(a;d)(1-2iu)^{-1/2}.
\]
每个 \(q\) 的 Poisson 公式中 \(a q^2/d\) 的约分分母至多 \(d\)，
物理参数为 \(N/q^2\)，而 \(u\) 保持原值。非主项一致
\(O(\exp[-cN/(N^{2\varepsilon}H^2)])\)。

在主弧外，对 \(q^2\theta\) 按参数 \(N/q^2\) 作 Dirichlet 逼近。
若其弧参数为 \(d',u\)，则拉回 \(\theta\) 的约分分母至多
\(d' q^2\)，且实偏移仍是 \(u/N\)。故
\(d'(1+|u|)>H/q^2\)，以高斯界得
\(|\Theta_{N/q^2}(q^2\theta)|\ll q/\sqrt H\)。
乘 \(\int|\widehat\mu|^2=1/M\) 后，主弧外的归一贡献
\(O(N^{1-\beta+\varepsilon-h/2})=o(1)\)。式 (2) 右端亦为 \(o(1)\)。
[高斯 Poisson 公式及 Dirichlet 界](record-square-spectrum.md#实际整数平方的核与单一分母的界)

式 (1) 与 \(|\arg(1-2iu)^{-1/2}|<\pi/4\) 保证全部受控
分母的主项实部为非负。这尤其适用于零频附近的 \(d=1\)。
在 \(|u|\le1/16\)，其主项和 \(|\widehat\mu(u/N)|\) 均有
绝对的正下界，故受控分母的总归一贡献有正的常数下界。
结合 (2)，其余分母必须承担一份绝对常数大小的归一负能量。
这个结论对每一份满足所述点数的真实无平方差集成立。
若某个分母 \(d\) 与整批素数的乘积互素，则
\(G(aq^2;d)=G(a;d)\) 对混合中的每个 \(q\) 成立，因为
模 \(d\) 乘 \(q\) 是置换。这类分母的主系数保持原值。
部分相交但不满足 (1) 条件的分母仍须单独估计。

例如固定 \(0<\delta<\varepsilon/J\)，在区间
\([N^\delta,C_0N^\delta]\) 内任选约 \(N^{\delta/3}\) 个不同
奇素数。取足够大的绝对常数 \(C_0\)，初等 Chebyshev 界保证
所需素数存在。此时 \(\Lambda\ll N^{-\delta/6}\)，而每个
采到的 \(q\le N^\varepsilon\) 最终成立。于是所有至多 \(J\)
个该批素数组成的平方自由分母均可同时受控。逐素数独立的
周期方案通常支付整批素数的最小公倍数，并给每一轴计相位。
这里通过共享的 \(t\) 增大高阶共同选取矩，每个实际平方根
倍数只支付至多 \(J\) 个素因子。未受控的分母仍可能承担
完整抵消，故这一步尚未比较增长指数的上下极限。
[素数存在所需的初等区间估计](rank-of-locally-square-record-differences.md#模数超过原区间局部平方仍有近满匹配)

有限数值核验选择了 \(10^{12}\) 附近六枚奇素数，包含两种
\(\bmod4\) 类型。对 \(J=1,2,3,4\) 逐个枚举保留下来的选择，
用截断指数矩直接算混合权。比较了 2,776 种奇偶指数支持与
本原 Gauss 相位，最大相对偏移为 \(0.01629893\)。
截断后的角度界由上面的统一误差证明。
