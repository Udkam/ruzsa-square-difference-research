# 全部平方窗约束下的指定光滑容量

记 \(I_N=[0,N)\cap\mathbb Z\)，\(D(N)\) 为真实无正平方差容量。设 \(\gamma\) 是任一已证的一致放大指数。因此存在绝对常数 \(c_\gamma>0\)，使
\[
 D(N)\ge c_\gamma (N/L)^\gamma D(L)\qquad(1\le L\le N).
\tag{1}
\]
若已知放大式只针对整数倍，取 \(\lfloor N/L\rfloor\) 并用单调性即可。[一致放大证书](monotone-time-changes-for-joint-prime-alphabets.md)

## 在每个尺度实现给定容量轮廓

取 \(0<\alpha\le\beta<\gamma\)，以及满足 \(f(1)=1\) 的正函数 \(f\)，要求
\[
 (y/x)^\alpha\le f(y)/f(x)\le (y/x)^\beta
 \qquad(1\le x\le y).
\tag{2}
\]
给定任意有限数据终点 \(M_0\) 和任意整数 \(K\)，存在一个只含真实无平方差集的闭族 \(\mathcal F\)，其实际极值函数 \(F\) 满足下列结论。

- 对全部 \(N\ge1\)，\(c f(N)\le F(N)\le C f(N)\)。常数可依赖 \(f,\alpha,\beta,\gamma,M_0,K\)。
- 在 \(N\le M_0\) 时 \(F(N)=D(N)\)。任意至多 \(K\) 点的真实合法配置也属于 \(\mathcal F\)，允许任意相距。
- 本族按取子集、平移、反射、非零整数平方伸缩及其原像封闭。每个成员满足以本族**实际** \(F(L)\) 为上限的全部平方步长窗规则。用 \(F(L)\) 替代生成时的外加上限仍得到同一个族。
- 在所有 \(X,N\ge1\) 上 \(F(XN)\gg X^\alpha F(N)\)。这是一致的容量比较，不主张由某一给定的放大算子保持每个成员的占位。

为证，取整数 \(T\ge\max(D(M_0),K,2)\)，以后再提高。从真实无平方差集里只保留那些在任何平方步长的连续 \(L\) 项窗中均有至多 \(T+\lceil f(L)\rceil\) 个点的配置。约束均由有限点违反，故族闭且遗传。平方步长窗反射、平移后仍是同种窗。若把窗拉回 \(x\mapsto t+q^2x\)，它只要非空，便成为较短或等长的平方步长窗。确实，原步长为 \(d^2\)，可用下标构成模 \((q/\gcd(d,q))^2\) 的一个类，拉回步长为 \((d/\gcd(d,q))^2\)。反向封闭用窗在此仿射变换下的像。因为 \(f\) 单调，所有约束均得到保留。任一真实 \(K\) 点配置及 \(I_{M_0}\) 中所有真正的合法配置无条件通过该占位约束。真固定点结论来自平方原像封闭与定义所给 \(F(L)\le T+\lceil f(L)\rceil\) 的两向比较。

上界立即成立。下界从任一 \(I_N\) 真精确极值 \(A_N\) 出发，以概率
\[
                 \rho=c_0\,f(N)/D(N)
\]
独立保留每一点。由 (1)、(2) 可取同一常数 \(c_0>0\) 使 \(\rho\le1\)。任一完全在 \(I_N\) 内的长 \(L\) 平方窗中，保留点数的均值至多
\[
 \rho D(L)\le (c_0/c_\gamma) f(L)(L/N)^{\gamma-\beta}.
\tag{3}
\]
实际 \(D(L)\) 进入此式，因为平方除法保持真合法性。任一越过边界的窗可先截到 \(I_N\)。其截取是一个更短的同类窗，所需上限只减不增。至少有两项的内部窗，其根至多 \(\sqrt N\)，起点和长度各至多 \(N\) 种。因此只须同时核对至多 \(N^{5/2}\) 个窗。单项窗不用计。

写 \(\delta=\gamma-\beta>0\)，把 \(c_0\) 取得足够小。对 \(Y\) 为某窗的抽样点数、\(\mu=\mathbb EY\)、\(k=T+\lceil f(L)\rceil+1\)，以含 \(k\) 个点的子事件作并集，得到
\[
 \Pr(Y\ge k)\le ({\rm e}\mu/k)^k .
\]
当 \(L\le\sqrt N\)，(3) 给 \({\rm e}\mu/k\le N^{-\delta/2}\)。提高 \(T\) 使 \(\delta(T+1)/2>4\)，所有这类窗的失效概率之和为 \(o(1)\)。当 \(L>\sqrt N\)，有 \(k\ge N^{\alpha/2}\) 且 \({\rm e}\mu/k\le1/2\)，这类窗同样以总概率 \(o(1)\) 失效。全体样本的期望点数是 \(c_0 f(N)\)，方差不超过期望，故以趋一概率保留其至少一半。于是一个实际真子集同时达到点数与全部平方窗约束。再缩小常数吸收有限多小尺度。

最后，由两边容量比较及 (2) 得 \(F(XN)\gg f(XN)\ge X^\alpha f(N)\gg X^\alpha F(N)\)。非降、次可加、零或一的单位增量也由真实可行性、普通窗的限制和遗传性直接得到。若 \(F(l+1)>F(l)\)，长 \(l+1\) 的任一真极值见证必须同时包含两端，否则它可移入长度 \(l\) 的窗。两端差 \(l\) 因而为非平方，特别地每个平方后的单位增量仍为零。这里的 \(F\) 是同一个实际配置族的有限极值，且所有尺度同时受同一光滑轮廓控制。

## 收缩对数宽度上的平方量级亏损

在 \((\alpha,\beta)\) 内取 \(a_0\) 及足够小的 \(a_1>0\)，使 \(a_0\pm\sqrt2 a_1\) 仍在该区间内。对 \(x\ge e\) 取
\[
 f(x)=\exp\big((\log x) g_0(\log\log x)\big),\qquad
                    g_0(t)=a_0+a_1\sin t .
\]
以 \(x^{a_0}\) 延拓到 \(1\le x\le e\)。其对数斜率为 \(g_0+g'_0\)，故有 (2)。刚构造的同一个真实配置族满足
\[
 \log F(\lfloor e^z\rfloor)=z g_0(\log z)+O(1).
\tag{4}
\]
因此下、上增长指数分别为 \(a_0-a_1,a_0+a_1\)。

固定 \(0<\kappa<1/2\)，令 \(z=\log n\)，并允许整数 \(k\) 在任意固定正倍数的 \([z^{1-\kappa},2z^{1-\kappa}]\) 内自适应选择。记 \(h=k\log 2/z\)。则对**每个**这类 \(k\)，
\[
\begin{aligned}
\log\frac{F(n)^2}{F(\lfloor n/2^k\rfloor)F(2^k n)}
 &=-zh^2\bigl(g'_0(\log z)+g''_0(\log z)\bigr)
      +O(zh^4+1).
\end{aligned}
\tag{5}
\]
将 (4) 代入，再对 \(x\mapsto xg_0(\log z+\log x)\) 以 \(x=1\) 展开即可。对整数向下取整的误差可用 (2) 直接吸收。由于 \(zh^2\to\infty\)，式 (5) 的误差是一致的 \(o(zh^2)\)。

对任意固定上指数带，在每个足够晚的最大值相位 \(\pi/2+2\pi j\) 附近都有一段固定宽度的中心区间落入该带。调小这段宽度便有 \(-g'_0-g''_0\ge c a_1>0\)。在这些中心，无论怎样选 \(k\)，式 (5) 的正亏损均为 \(\gg (\log n)^{1-2\kappa}\)。在全部足够晚的中心则为 \(O((\log n)^{1-2\kappa})\)。

在 \(t=\log\log n\) 坐标，归一化亏损恰为 \(r(t)^2\) 量级，其中 \(r(t)=e^{-\kappa t}\)。将收缩判据的权重换成 \(r(t)^{-2+\eta}\) 后，对任意 \(\eta>0\) 的全尾端上确界和均收敛，而本族的真实极值指数仍振荡。因此恒定中点比值或比平方严格弱的误差刻度，都不能从全部真实平方窗容量、封闭性、任意有限真配置和一致放大这样的输入推出。若用略强于旧数值的最新放大指数作 \(\gamma\)，可取整个斜率区间在旧数值之上。这是附加高阶占位约束后的实际极值。无额外约束的真 \(D\) 仍需使用其完整最大性。[收缩宽度判据](shrinking-width-midpoint-crossing-budget.md) · [只有稀疏强制低谷的早期构造](oscillation-under-square-window-capacities.md)

## 有限复算

整数程序核对了 228,690 个平方窗原像，其中 96,163 个非空。取测试上限 \(2+\lceil L^{1/4}\rceil\) 后，补图团搜索计算了 \(1\) 至 \(40\) 的真实容量及约束容量。两者在 \(40\) 处分别为 \(12\) 与 \(5\)。对 \(1,081\) 个实际合法配置，把外加上限换成本族极值的判定与直接使用外加上限完全一致。另外用高精度实数核对了 780 个归一化中点比值。渐近容量与亏损仍由上面的证明给出。下列代码可从项目根目录通过 Python 标准库运行。[补图团搜索](../../work/check_first_square_capacity_increment.py)

```python
import sys
from decimal import Decimal as Q, localcontext
from math import gcd, isqrt
sys.path.insert(0, 'work')
from check_first_square_capacity_increment import clique_search

pullbacks = nonempty = 0
for q in range(1, 11):
    for d in range(1, 12):
        for t in range(-4, 5):
            for r in range(-5, 6):
                for length in range(1, 22):
                    ys = [(r + j*d*d - t)//(q*q) for j in range(length)
                          if (r + j*d*d - t) % (q*q) == 0]
                    pullbacks += 1
                    if ys:
                        nonempty += 1
                        assert len(ys) <= length
                        assert all(b-a == (d//gcd(d, q))**2 for a,b in zip(ys, ys[1:]))

def cap(length):
    r = isqrt(isqrt(length))
    return 2 + r + (r**4 < length)

def progressions(n):
    for d in range(1, isqrt(n-1)+1):
        for start in range(n):
            mask = (1 << start)
            for i, last in enumerate(range(start + d*d, n, d*d), 2):
                mask |= 1 << last
                yield mask, i

def legal(mask, adj):
    rest = mask
    while rest:
        b = rest & -rest
        rest ^= b
        if rest & ~adj[b.bit_length()-1]:
            return False
    return True

adj, cliques, exists = clique_search(40)
f = [0]
d = [0]
for n in range(1, 41):
    full = (1 << n)-1
    d.append(d[-1] + int(exists(full, d[-1] + 1)))
    windows = tuple(progressions(n))
    f.append(next(k for k in range(min(d[n], cap(n)), 0, -1)
                  if any(all((x & w).bit_count() <= cap(l) for w,l in windows)
                         for x in cliques(full, k))))
assert d[40] > f[40]
tested_configurations = 0
for n in range(1, 15):
    windows = tuple(progressions(n))
    for x in range(1 << n):
        if legal(x, adj):
            tested_configurations += 1
            cap_ok = x.bit_count() <= cap(n) and all((x & w).bit_count() <= cap(l) for w,l in windows)
            own_ok = x.bit_count() <= f[n] and all((x & w).bit_count() <= f[l] for w,l in windows)
            assert cap_ok == own_ok

with localcontext() as ctx:
    ctx.prec = 115
    pi = Q("3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067982148086513282306647")
    def sin(x):
        x = (x+pi) % (2*pi)-pi
        r = term = x
        for n in range(1, 68):
            term *= -x*x/((2*n)*(2*n+1))
            r += term
        return r
    def g(t):
        return Q("0.73") + Q("0.005")*sin(t)
    checked_ratios = 0
    for shell in range(3, 16):
        for offset in ("-0.05", "-0.01", "0", "0.01", "0.05"):
            t = pi/2 + 2*pi*shell + Q(offset)
            for kappa in ("0.12", "0.2", "0.333333333333", "0.45"):
                for quantile in ("1", "1.5", "2"):
                    h = Q(quantile)*(-Q(kappa)*t).exp()
                    ratio = (2*g(t)-(1-h)*g(t+(1-h).ln())-(1+h)*g(t+(1+h).ln()))/h**2
                    reference = Q("0.005")*(sin(t)-sin(pi/2+t))
                    assert abs(ratio-reference) <= Q("0.1")*h*h
                    assert ratio >= Q("0.004")
                    checked_ratios += 1
print(f"{pullbacks:,} pullbacks, of which {nonempty:,} nonempty")
print(f"{tested_configurations:,} exact-capacity fixed-point checks")
print(f"D(40)={d[40]}, F(40)={f[40]}; {checked_ratios:,} high-precision midpoint ratios")
```
