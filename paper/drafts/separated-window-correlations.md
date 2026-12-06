# 相离窗口的平方根间距与共同频谱

记 \([n]=\{0,\ldots,n-1\}\)，\(D(n)\) 为其中无正平方差集的最大点数。在两个固定窗口 \([n]\)、\(h+[n]\) 中分别放置 \(A\) 和 \(h+B\)。下面的结果不要求二者的低位图案相同。较远时可原样保住任意左窗，右窗几乎装满；较近时，若两窗能共存，它们在同一组窄频率区间上的傅里叶系数必须同时有足够的质量。

## 每个足够远的位置都能装满右窗至渐近全比例

令 \(s=0.7580758318008816\)，只需使用全尺度放大 \(D(u)\ll(u/n)^sD(n)\)（\(1\le u\le n\)）。取任意非空无平方差集 \(A,C\subset[n]\)，记 \(a=|A|\)、\(m=D(n)\)。对每个指定的整数 \(h\ge2n\) 和 \(1\le M<n\)，存在 \(C'\subset C\)、\(0\le t\le M\) 使 \(t+C'\subset[n]\)，且
\[
 A\cup(h+t+C')\ \text{无平方差},\qquad
 |C|-|C'|\ll D(M)+|C|a(M^{-1}+h^{-1/2}).                               \tag{1}
\]
取 \(C\) 为任一个精确极值集，适当选择 \(M\) 即得
\[
       1-\frac{|C'|}{m}\ll
           (a/n)^{s/(1+s)}+a/\sqrt h .                                     \tag{2}
\]
因此 \(h/m^2\to\infty\) 时，在每个预给右窗里均能保住原图案的一份 \((1-o(1))m\) 点平移，左窗的全部输入都保留。两窗口的最大总点数遂为 \((2-o(1))D(n)\)。[全尺度放大](square-difference-exponent.md)

为证 (1)，先将 \(C\) 限制到 \([n-M]\)，末尾至多损失 \(D(M)\) 个点。再均匀选择 \(t\in\{0,\ldots,M\}\)。固定一对低位 \(x\in A,y\in C\cap[n-M]\)。整数 \(h+t+y-x\) 落在长度 \(M+1\)、与零点距离至少 \(h/2\) 的正区间内。相邻平方的间隔为 \(\gg\sqrt h\)，故命中平方的概率至多 \(O(M^{-1}+h^{-1/2})\)。将所有有跨窗冲突的右窗点删去，某个 \(t\) 所需删点数至多该期望。令 \(M\) 取 \(n(a/n)^{1/(1+s)}\) 附近的整数即得 (2)，当 \(a/n\) 有正下界时用平凡损失界即可。真实问题中 \(m=o(n)\)。

若 \(h\) 本身为完全平方且 \(h/m^2\to\infty\)，(2) 照常给两侧渐近全满。与此同时，在同一固定位移 \(h\) 上，任何非空图案与其完全相同的平移都会产生平方差 \(h\)。由此可见，将两个不同的近满窗口替换为同一图案的两份完整拷贝，在预先指定的距离上可能损失全部点。

**在中间距离保证每窗至少半满。** 当 \(h/n^{4/3}\to\infty\) 时，每个这样的 \(h\) 均允许从两个预给的 \(D(n)\) 点图案分别取子集并在各自窗口内平移，使二者之并无平方差，每一窗至少留 \((1/2-o(1))D(n)\) 个点。

令 \(r_0\) 为最接近 \(\sqrt h\) 的整数，\(Q=2r_0,\ d_0=r_0^2-h\)。若 \(h+y-x=(r_0+j)^2\) 且 \(x,y\in[n]\)，取非负平方根，从两平方之差分解得 \(|j|\ll1+n/\sqrt h\)。因此 \(y-x\bmod Q\) 必落在 \(d_0+[0,W]\)，其中 \(W=\lceil C(1+n/\sqrt h)^2\rceil\)。在所给范围 \(W/Q=o(1)\)。取 \(L=\lfloor(Q-W)/2\rfloor\)，左窗允许 \([0,L)\bmod Q\)，右窗低位允许 \(d_0+[L+W,Q)\bmod Q\)。两者都占 \(1/2-O((W+1)/Q)\) 比例，所有跨差皆受保护。若 \(Q<n\)，把两个输入分别裁到 \([n-Q]\)，再独立选 \(0,\ldots,Q-1\) 的整数平移。平均计数给每个图案一个好相位，端部各至多损失 \(D(Q)\ll(Q/n)^sD(n)\) 点。于是每窗可保留的比例至少为
\[
 \tfrac12-O\!\left(n^2/h^{3/2}+1/\sqrt h+(\sqrt h/n)^s\right).
\]
在 \(\sqrt h\le\sqrt{nm}\) 时，端部项是 \(o(1)\)；其余情形有 \(\sqrt h/m\ge\sqrt{n/m}\to\infty\)，直接用 (2) 即可。

## 近窗共存强迫的高频交叠

对非空有限集 \(A\)，记 \(\widehat\mu_A(\theta)=|A|^{-1}\sum_{x\in A}e(x\theta)\)，\(e(v)=\exp(2\pi i v)\)。令 \(a=|A|,\ b=|B|\)，
\[
                R=\frac n{\sqrt h},\qquad \Delta=\frac{\sqrt{ab}}n .
\]
设 \(h\ge2n\)、\(R\to\infty\)，而 \(A\cup(h+B)\) 无正平方差。以下常数绝对。若只假设 \(h\ge n\)，但 \(a\ge\eta D(n)\) 对某固定 \(\eta>0\) 成立，结论仍成立，此时常数允许依赖 \(\eta\)。

存在一个频率集 \(\mathcal H\subset\mathbb R/\mathbb Z\)，其上 \(\|\theta\|\ge c/\sqrt h\)，且
\[
 \int_{\mathcal H}|\widehat\mu_A|^2|\widehat\mu_B|^2\,d\theta
       \gg R/n^2=\frac1{n\sqrt h},\qquad
 \sup_{\mathcal H}|\widehat\mu_A\widehat\mu_B|\gg\sqrt R/n.                \tag{3}
\]
其中每个 \(\theta\in\mathcal H\) 同时满足两项近似。存在约分的 \(j/d\)（在圆周上选取最接近的相应代表），使
\[
     1\le d\ll\Delta^{-2},\qquad
     |d\theta-j|\ll\frac{\Delta^{-2}}{R^2},\qquad
     \big\|2\sqrt h\,(d\theta-j)\big\|\ll\frac{\Delta^{-2}}R .             \tag{4}
\]
此处两个近似使用同一个 \(d,j\)。尤其当 \(h^{3/2}=o(ab)\) 时，(4) 进一步给出
\[
                     d\ge2,\qquad |d\theta-j|\ll \Delta^{-2}/n.             \tag{5}
\]

**低频对跨窗平方计数的贡献为正。** 写 \(\kappa=n/h\)，\(f_\kappa(z)=2z+\kappa z^2\)。取一个固定非负光滑函数 \(w\)，支撑在 \((-1,1)\)，在 \([-3/4,3/4]\) 上为正。若 \(h\ge2n\)，则 \(f'_\kappa\ge1\) 于此支撑，且 \(f_\kappa([-3/4,3/4])\) 以固定余量包含 \([-1,1]\)。置
\[
 K(\theta)=R^{-1}\sum_{r\in\mathbb Z} w((r-\sqrt h)/R)e((r^2-h)\theta),
 \qquad F_\kappa(u)=\int_{\mathbb R}w(z)e(u f_\kappa(z))\,dz .
\]
由 \(r^2=h+y-x>0\) 对 \(x\in A,y\in B\) 无解，正交性给
\(\int\widehat\mu_A\overline{\widehat\mu_B}K=0\)。同时 \(\int|K|^2\ll1/R\)，因为 \(r^2=r'^2\) 只允许 \(r'=\pm r\)。

\(F_\kappa\) 是密度 \(w(z)/f'_\kappa(z)\) 作变量变换 \(v=f_\kappa(z)\) 后的 Fourier 变换，且 \(|F_\kappa(u)|\ll_j(1+|u|)^{-j}\) 对任一固定 \(j\) 一致成立。其密度在 \([-1,1]\) 有绝对正下界。故由 Fourier 反演，
\[
 \Re\int_{\mathbb R}\widehat\mu_A(u/n)\overline{\widehat\mu_B(u/n)}
                 F_\kappa(u)\,du\gg1 ,
\]
因为 \((y-x)/n\in[-1,1]\)。当 \(|u|\le cR\) 时，Poisson 求和给 \(K(u/n)=F_\kappa(u)+O_j(R^{-j})\)。事实上，取格点 \(z=(r-\sqrt h)/R\) 后非零 Fourier 模式的相位导数为 \(u f'_\kappa(z)-lR\)，\(l\ne0\)；取 \(c\) 足够小，它的绝对值至少为 \(|l|R/2\)，反复分部积分后可对 \(l\) 求和。因此 \(\|\theta\|\le cR/n=c/\sqrt h\) 对精确零积分贡献的实部为 \(\gg1/n\)。

若仅有 \(h\ge n\)，取固定小的 \(\xi=\xi(\eta)>0\)。由全尺度放大，\(A\) 中至多一半的点位于末尾长 \(\lceil\xi n\rceil\) 的区间。于是至少一半的 \((x,y)\) 满足 \((y-x)/n\ge-1+\xi\)。将 \(w\) 的左端点移至 \(-1+\sqrt\xi/4\) 的右侧，并使其在覆盖 \([-1+\xi,1]\) 的逆像上为正。这样的紧支撑可对 \(0<\kappa\le1\) 一致选取，因为正导数根 \(z=v/(1+\sqrt{1+\kappa v})\) 对这些 \(v,\kappa\) 与驻点保持固定距离。变换后的密度处处非负，故上述正下界对这一半点对已足够。

取 \(\mathcal H\) 为低频区以外、\(\Re(\widehat\mu_A\overline{\widehat\mu_B}K)<0\)、且 \(|K|\ge c'\Delta\) 的频率。最后一项门槛删去的积分绝对值至多 \(c'\Delta/\sqrt{ab}=c'/n\)，因为 \(\int|\widehat\mu_A\widehat\mu_B|\le1/\sqrt{ab}\)。故 \(\mathcal H\) 上的负贡献绝对值仍为 \(\gg1/n\)。由 \(\|K\|_2\ll R^{-1/2}\) 和 \(\|K\|_1\le\|K\|_2\)，分别得到 (3) 两式。

**两个频率条件来自二次项和一次项。** Dirichlet 逼近给 \(\theta=j/d+\gamma\)，其中 \((j,d)=1,\ 1\le d\le R,\ |\gamma|\ll1/(dR)\)。令 \(z=\gamma R^2\)、\(V=R/d\ge1\)。按 \(r\bmod d\) 分组再作 Poisson 求和，有
\[
 |K(\theta)|\le\frac{\sqrt2}{\sqrt d}
       \sum_{l\in\mathbb Z}|I_z(R(2\sqrt h\,\gamma-l/d))|,\qquad
 I_z(t)=\int w(y)e(zy^2+ty)\,dy .
\]
这里用了完备二次 Gauss 和界 \(\sqrt{2d}\)；取绝对值平方并对两个变量之差求和，内层线性和仅在该差乘 \(2j\) 被 \(d\) 整除时非零，即得此界。所取参数 \(t\) 的间距为 \(V\)，且 \(|z|\ll V\)。在 \(|t|\le C(1+|z|)\) 中仅有 \(O(1)\) 项，各由二次相位第二导数估计给 \(O((1+|z|)^{-1/2})\)。也可直接以驻点为中心截去长度 \(O(|z|^{-1/2})\) 的区间，余下两边分别分部积分。在 \(|t|>C(1+|z|)\) 中，相位导数的绝对值为 \(\gg|t|\)，两次分部积分给 \(O((1+|t|)^{-2})\)。加总得到
\[
                     |K(\theta)|\ll[d(1+|z|)]^{-1/2}.
\]
另一方面，最小 \(|t|\) 为 \(L=(R/d)\|2\sqrt h\,d\gamma\|\)。若 \(L>C(1+|z|)\)，则所有项皆由刚才的非驻相界控制，给 \(|K|\ll d^{-1/2}(1+L)^{-1}\)。合并 \(|K|\ge c'\Delta\) 可得
\[
 d(1+|z|)\ll\Delta^{-2},\qquad
 L\ll 1+|z|+1/(\sqrt d\,\Delta).
\]
后一式乘以 \(d/R\)，利用 \(\sqrt d/\Delta\ll\Delta^{-2}\)，得到 (4)。

若 \(h^{3/2}=o(ab)\)，(4) 第一近似给 \(2\sqrt h\,|d\theta-j|\ll h^{3/2}/(ab)=o(1)\)。第二近似的最近整数因此只能取零，继而 \(|d\theta-j|\ll\Delta^{-2}/(R\sqrt h)=\Delta^{-2}/n\)。又 \(\Delta^{-2}/R=n\sqrt h/(ab)\le h^{3/2}/(ab)=o(1)\)，所以若 \(d=1\) 则与高频条件冲突。这证明 (5)。

**对近极值窗口的含义。** 若 \(a,b\gg D(n)\)，(3) 的交叠质量相对于 \(1/(ab)\) 至少多出 \(cD(n)^2/(n\sqrt h)\) 倍。因此，对任何固定 \(\varepsilon>0\)，在
\[
 n\le h\le n^{-\varepsilon}D(n)^4/n^2
\]
内都有固定正幂的超额，且该质量必须同时满足 (4)。利用已知下界 \(D(n)\gg n^{0.7580758318008816}\)，超线性区间可到 \(n^{1.0323033272035264-\varepsilon}\)。较短的区间 \(h\le n^{-\varepsilon}D(n)^{4/3}\) 更满足 (5)，可到 \(n^{1.0107677757345088-\varepsilon}\)。相反，若候选两图案在这些共同频率上的实测交叠量低于 (3)，则跨窗必有实际平方差。这里给出了两窗接近装满的必要条件，还没有证明在固定线性间距上所有候选图案都违反它。
