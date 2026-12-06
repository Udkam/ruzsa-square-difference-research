# 逐点私模的张量能量与跨窗证书失败

令 \(D(n)\) 为 \([0,n)\cap\mathbb Z\) 的真实无平方差容量。取 \(\gamma=0.758076425\)，采用已有的统一放大 \(D(XM)\gg X^\gamma D(M)\) 对全部正整数 \(X,M\) 成立。下面把局部 Fourier 核的张量乘性转换成一个保留真实整数窗的划分的稳定性定理。[真实放大和复算](nested-interval-amplification.md) · [逐点私模的零失败界](fourier-bounds-for-private-square-periods.md)

## 问题与结论

在 \(K\) 个不交的长 \(n\) 整数窗 \(g_i+[0,n)\) 中，第 \(i\) 窗取一份无平方差集 \(g_i+A_i\)。令 \(M=D(n)\)，总占位 \(S_0=\sum_i|A_i|\)。每个实际点 \(z=g_i+x\) 可独立选择任意奇模 \(m_z\le B\)，允许模数随窗、随低标签 \(x\) 改变。跨窗的两点 \(z,z'\) 若低标签不同，且至少一个有号差在 \(\gcd(m_z,m_{z'})\) 下为平方，称为两向证书失败。零剩余类是平方。记不同低标签的失败物理点对总数为 \(U_\pm\)。

固定 \(0<s\le 1/2\)，置 \(\beta=1-s/2\le\gamma\)，假设每个点的模数都满足
\[
 \sum_{p\mid m_z,\ p\equiv3\bmod4}
 \arctan\frac{\sqrt p(p^s-1)}{p-p^s}\le\frac{\pi}{2}.              \tag{1}
\]
各点所用不对称素数的并集没有限制。特别地，若每个模数含至多两个这样的素数，可取 \(s=1/2\)、\(\beta=3/4\)。

**定理。** 可留下总计 \(S\gg S_0/(1+\log B)\) 个点，使其权重
\[
 w(m)=m^{-1}\prod_{p^e\parallel m}p^{s\lceil e/2\rceil}
       =m^{-\beta}\operatorname{sf}(m)^{s/2}
\]
均在同一个区间 \([w,2w]\)，其中 \(w\ge B^{-\beta}/2\)。写 \(F_B=\max_{m\le B}2^{\omega(m)}\tau(m)\)，则在整个原布局中
\[
             U_\pm\ \ge\ \tfrac14 w S^2-O_\gamma\bigl(S(1+K+wM F_B)\bigr).       \tag{2}
\]
若 \(B\le n^{1+o(1)}\)、\(K\ge n^\lambda\)（固定 \(\lambda>0\)）、\(S_0\ge K M n^{-o(1)}\)，且 \(\beta<\gamma\)，则
\[
 U_\pm\ge K^2 M\,n^{\gamma-\beta-o(1)}.                         \tag{3}
\]
沿 \(M=n^{b+o(1)}\) 的真峰值，式 (3) 的 \(\gamma\) 可换成 \(b\)。特别地，在 \(s=1/2\) 的情形，\(K^2 M n^{o(1)}\) 的预算容不下全部两向证书失败，即使直接按点、按行自由选模和相位。

## 从局部张量得到跨行能量

取所有出现模数的最小公倍数 \(L\)。在 \(\mathbb Z/p^E\mathbb Z\)（\(p^E\parallel L\)）令 \(R=p^s,\ a=2(R-1)/(p-1)\)。取一个循环核 \(C_E(0)=1\)。对 \(p\)-进赋值为 \(2j<E\) 且除去 \(p^{2j}\) 后模 \(p\) 为非零平方的差 \(h\)，赋值
\[
            C_E(h)=a R^{\lceil E/2\rceil-j-1}/p^{E-2j-1}.       \tag{4}
\]
别的差取零。它的行和恰为 \(R^{\lceil E/2\rceil}\)。证明由最下位模 \(p\) 分块。每个模 \(p\) 类的内部是 \(p\) 个互不耦合的 \(C_{E-2}\) 块，异类的块在允许的方向上为常矩阵。\(E=0,1\) 分别用 \(1\) 点和 \(p\) 点核作初始状态。模 \(p\) 类上非常数的子空间给出继承的特征值，模 \(p\) 类的常子空间给出 \(p\) 点核以 \(R^{\lceil(E-2)/2\rceil}\) 缩放后的特征值。后一核在零频率上为 \(R\)。在非零频率上，若 \(p\equiv1\bmod4\)，其值为 \(1-a/2\pm a\sqrt p/2\)，均非负。若 \(p\equiv3\bmod4\)，特征值为 \(1-a/2\pm ia\sqrt p/2\)，辐角绝对值恰为式 (1) 对应的一项。这用到二次 Gauss 和。再除以行和，使每个局部核成为概率卷积，张量得到 \(T\)。[共同扇形与 Gauss 计算](sector-bounds-for-mixed-square-difference-moduli.md)

在模 \(L\) 上用均匀内积，令 \(f_z=m_z1_{\{a\equiv z\bmod m_z\}}\)。它的非平凡 Fourier 轴至多来自 \(m_z\)。因此任意出现在这些指标的张成空间中的字符，都只使用某个 \(m_z\) 的轴。由 (1)，\(H=(T+T^*)/2\) 在这一空间上半正定，且 \(H\) 在常数空间上为一。所有配对能量 \(H_{zz'}=\langle f_z,H f_{z'}\rangle\) 非负。取同一倍区间内的点，应用于 \(F=\sum_z w(m_z) f_z\)，得到
\[
     \langle F,H F\rangle\ge \left(\sum_z w(m_z)\right)^2\ge w^2S^2.       \tag{5}
\]
这个谱下界使用实际的物理点标签。和只计算独立数的论证相比，下面还需要实际窗内的能量上界。

## 利用真平方伸缩扣除每行能量

设 \(d=\gcd(m_z,m_{z'})\)、\(h=z'-z\)。若局部张量的随机增量为 \(\Delta\)，由 CRT 计算两个圆柱的交，得到
\[
   \langle f_z,T f_{z'}\rangle=d\Pr(\Delta\equiv h\bmod d).
\]
在一个 \(p^e\parallel d\) 分量，若 \(p^e\mid h\)，因子恰为 \(p^e/R^{\lceil e/2\rceil}\)。这是剩下的深壳总质量除以原行和再乘 \(p^e\)。若 \(v_p(h)=2j<e\) 且单位为平方，则因子恰为
\[
                      \frac{ap}{R}\,(p^2/R)^j .
\]
这时全部 \(p^{E-e}\) 个提升的核值相同，代 (4) 即得。若单位不为平方或赋值为奇，因子为零。特别地 \(H_{zz}=1/w(m_z)\)。Cauchy–Schwarz 给 \(w(m_z)w(m_{z'})H_{zz'}\le 2w\)。而且若 \(H_{zz'}>0\)，则某一方向为模 \(d\) 平方。

对 \(h\ne0\) 和一个有正贡献的方向，取 \(l\) 的各素数指数为 \(e\)（若 \(p^e\mid h\)），或 \(2j\)（若 \(v_p(h)=2j<e\)）。由 \(ap/R\le2\)，得到
\[
 \langle f_z,T f_{z'}\rangle\le
        2^{\omega(m_z)}l^\beta\operatorname{sf}(l)^{-s/2},
            \qquad l\mid m_z,\quad l\mid h.                    \tag{6}
\]
反方向只改变单位平方条件，\(l\) 仍相同，因而 \(H_{zz'}\) 也服从该上界。

固定 \(z\) 和 \(l\mid m_z\)，写 \(q=l\operatorname{sf}(l)\)，为平方。考察与 \(z\) 同行、与 \(z\) 不同且 \(l\mid h\) 的点。若 \(q\le n\)，分入至多 \(\operatorname{sf}(l)\) 个模 \(q\) 类。每类缩回一步后的实际无平方差容量至多 \(D(\lceil n/q\rceil)\ll_\gamma M q^{-\gamma}\)。这用统一放大及 \(D(2n)\le2D(n)\)，并且对 \(q\) 及 \(n\) 一致。乘 (6) 中的 \(l^\beta\operatorname{sf}(l)^{-s/2}\) 后至多 \(O_\gamma(Mq^{\beta-\gamma})\)。若 \(q>n\) 且 \(l<n\)，实际位置数至多 \(2n/l\)。乘同一因子后至多 \(2n q^{-(1-\beta)}\le2n^\beta\ll_\gamma M\)。若 \(l\ge n\) 没有这样的不同点。这一步处理了公因数的奇数赋值，不必扩大任何实际私模。

对所有 \(l\mid m_z\) 求和，再用每个权重至多 \(2w\)，得同一行的非对角加权能量上界 \(O_\gamma(w^2 S_i M F_B)\)，其中 \(S_i\) 是该行留下的点数。所有行的对角合计至多 \(2wS\)。相同低标签的跨行有序点对至多 \((K-1)S\)，其加权能量合计至多 \(2w(K-1)S\)。余下每个无序两向失败物理点对的两个方向合计至多 \(4w\)。将这些上界与 (5) 比较即得 (2)。最后 \(F_B=B^{o(1)}\)，在定理的渐近条件下 \(K+1=o(wS)\) 且 \(M F_B=o(S)\)，给出 (3)。

## 可用于排除的路线

若模数的所有素因子都模四余一，负号保持平方性，因此 (2) 同时约束物理时间顺序中的正差漏认证。对 (1) 中一般的模数，式 (2) 只约束两向失败。它不估计多少漏认证实际变成整数平方边。也没有排除模数含许多深的不对称素数幂、无法保证 (1) 与 \(\beta<\gamma\) 同时成立的路线。因此这是对固定复杂度证书方案的限制，离证明 \(D(n)\) 的指数收敛还差跨任意尺度的真整数传递定理。

方法来源上，OpenAI 欧氏张量论文把独立坐标上的谱量作张量相乘。这里借用这个组织方式，单独证明局部核在循环整数上的投影公式、共享频率的角度条件及真实行内的扣除。抽象的张量乘性没有承担这些整数算术步骤。[欧氏张量原文定理 1.1](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)

有限复算以五种奇素数、1,045 个 Fourier 频率和 1,275 个投影概率抽查核的谱和支撑。另从 \(D(16)=7\) 的精确集构造 18 个相位不同的窗口，枚举得到 4,709 对异标签跨窗漏认证。Lean 核验了将行内能量、同标签能量和跨边预算合并为漏认证次数下界的有限引理。循环核、真容量伸缩和渐近部分仍由上面的纸笔证明承担。[复算](../../work/check_private_period_window_energy.py) · [Lean 有限预算引理](../../MathlibResearch/PrivatePeriodEnergy.lean)
