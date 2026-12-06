# 逐模容量与二阶正性允许大的截断约数能量

记 \(D(L)\) 为 \(I_L=[0,L)\cap\mathbb Z\) 内的真无平方差容量。沿用[一致放大下界](nested-interval-amplification.md)，固定 \(3/4<\gamma<0.758076425\)，使 \(D(XM)\gg X^\gamma D(M)\) 对正整数 \(X,M\) 成立。记 \(\operatorname{sf}(d)\) 为 \(d\) 的平方自由部分，\(j=\log L\)、\(\sigma=2\gamma-1\) 和
\[
 W(d)=d^{-\gamma}\operatorname{sf}(d)^{1-\gamma}.
\]
一份大小至少 \(vD(L)\) 的真合法集，在 \(d\operatorname{sf}(d)\le L\) 时，均匀独立点对满足
\(\Pr[d\mid X-Y]\ll_v W(d)\)。因为每条模 \(d\) 类拆成 \(\operatorname{sf}(d)\) 条平方步长纤维，且 \(D(\lceil L/q\rceil)\ll q^{-\gamma}D(L)\) 对 \(q\le L\) 成立。下面构造一份混合点对分布，它满足同样的全部逐模上界和二阶 Fourier 正性，约数能量仍远超收缩宽度接触的比较余量。

## 用不同的真实集合构造同一个混合分布

固定 \(0<\kappa<1/2\) 以及 \(1-2\kappa<\lambda<1-\kappa\)。取增长指数 \(A>2/(1-\sigma)\)，令 \(y=j^A\)。使 \(\mathcal Q\) 为 \([y,2y]\) 内奇素数，\(M=|\mathcal Q|\asymp y/\log y\)。从中均匀抽取一个 \(t=\lfloor j^\lambda/(A\log j)\rfloor\) 元子集 \(V\)，记 \(P=\prod_{\ell\in V}\ell\) 和 \(L_P=\lfloor L/P^2\rfloor\)。此处 \(\log P=(1+o(1))j^\lambda\)。用任一真实极值集 \(A_P\subset I_{L_P}\) 构造
\[
 Z_P=\{P u+P^2a:0\le u<P,\ a\in A_P\}.
\]
设两点之差为正平方 \(r^2\)。由 \(P\mid r^2\) 及 \(P\) 平方自由，得 \(P\mid r\)，再模 \(P^2\) 得两点的 \(u\) 相同。约去 \(P^2\) 后即与 \(A_P\) 的合法性矛盾。因此 \(Z_P\subset I_L\) 是真实合法集，\(m_P=|Z_P|=PD(L_P)\)。所有构造的基数满足
\[
 m_P\gg L^{\gamma-o(1)},\qquad m_P\gg D(L)/P.
\]
第二式用长度 \(L_P\) 分块所得 \(D(L)\le\lceil L/L_P\rceil D(L_P)\)。从同一份 \(Z_P\) 中独立均匀抽取 \(X,Y\)，将 \(X-Y\) 的分布再对 \(P\) 平均，记作 \(\mu\)。这是一个在 \((-L,L)\) 上的对称分布，非零支持没有平方或负平方。且
\[
 \widehat\mu(\theta)
   =\mathbb E_{P}\left|m_P^{-1}\sum_{x\in Z_P} e^{2\pi i x\theta}\right|^2\ge0
\]
对所有实数 \(\theta\) 成立。零点质量为 \(\mathbb E_P(1/m_P)\)。

## 所有小分母的占位上界仍成立

固定 \(d\le L^{2/5}\)。给定 \(P\)，记
\[
 d_1=\frac d{(d,P)},\qquad d_2=\frac d{(d,P^2)},\qquad b=(P,d_1).
\]
对 \(x=P u+P^2a\) 任意固定一个模 \(d\) 类。若该类可达，约去 \(P\) 的同余限制可写成 \(u+Pa\equiv c\bmod d_1\)。先模 \(b\) 控制 \(u\)，最多有 \(P/b\) 个选择。固定 \(u\) 后，\(a\) 在一个模 \(d_1/(P,d_1)=d_2\) 类。这里 \(d_2\operatorname{sf}(d_2)\le L^{4/5}<L_P\)，故
\[
 \max_c\Pr[X=c\bmod d\mid P]\ll_\gamma b^{-1}W(d_2)
       =W(d)\prod_{\substack{\ell\mid d\\\ell\mid P}}\ell^\sigma. \tag{1}
\]
乘积等式逐素数核对。若 \(\ell\mid P\) 且 \(v_\ell(d)=1\)，移去的因子是 \(W(\ell)=\ell^{-\sigma}\)。若 \(v_\ell(d)\ge2\)，移去同一奇偶性的两次幂，使 \(W\) 乘以 \(\ell^{2\gamma}\)，再由 \(b\) 除以 \(\ell\)。其他素数的估计不变。

任意 \(B\subset\mathcal Q\)，均匀不放回抽样给出
\[
 \Pr[B\subset V]=\frac{(t)_{|B|}}{(M)_{|B|}}\le(t/M)^{|B|}.
\]
把 (1) 的乘积展开为 \(\prod_{\ell\mid d,\ \ell\in\mathcal Q}
[1+(\ell^\sigma-1)1_{\ell\in V}]\)，并对每一项使用这个界。由于
\(\#\{\ell\mid d:\ell\in\mathcal Q\}\le j/\log y\)，平均乘子至多
\[
 \prod_{\substack{\ell\mid d\\\ell\in\mathcal Q}}
       [1+(t/M)(\ell^\sigma-1)]
 \le \exp\!\left(O_\gamma\!\left(\frac{j^2}{\log j}\,y^{-(1-\sigma)}\right)\right)
 =1+o(1).
\]
因此混合点对满足同一逐模容量约束
\[
 \mu(d\mathbb Z)\ll_\gamma W(d)\qquad(1\le d\le L^{2/5}).       \tag{2}
\]
实际上第一个坐标的混合边际也满足对每个余类的相同上界。

## 少量素数筛后，约数能量仍然很大

取 \(R=L^{1/2+o(1)}\)。任意给定一个平方自由 \(J\)，其素因子数 \(s=o(t)\)，记 \(\mu_J=\varphi(J)/J\)。对 \(n\ne0\) 定义
\[
 T_J(n)=\#\{e:R\le e\le 2R,\ (e,J)=1,\ e\mid n\},
 \qquad T_J(0)=0.
\]
给定 \(P\)，按模 \(e\) 作 Parseval 并按既约分母归组。每个 \(d\mid P\) 的全部既约频率归一化质量取满值，因为 \(Z_P\subset P\mathbb Z\)。其中 \(d\) 与 \(J\) 互素时，在带内有 \(\gg \mu_J R/d\) 个与 \(J\) 互素的 \(d\) 倍数。确实，约去 \(d\) 后由容斥计数，误差至多 \(2^s\)，远小于 \(R\mu_J/d=L^{1/2-o(1)}\)。每个倍数的权重至少 \(1/(2R)\)。保留这些非负项并扣去对角贡献，得到
\[
 \begin{split}
 \mathbb E[T_J(X-Y)\mid P]+O(R/m_P)
   &\gg \mu_J\sum_{\substack{d\mid P\\(d,J)=1}}\frac{\varphi(d)}d\\
   &= \mu_J\prod_{\substack{\ell\mid P\\\ell\nmid J}}(2-1/\ell).
 \end{split}
\]
因 \(s=o(t)\)、\(\mu_J\ge 2^{-s}\) 和 \(R/m_P=o(1)\)，右边对所有 \(P\) 都有 \(\exp((\log 2-o(1))t)\) 量级的下界。对 \(P\) 平均后同样成立。各项用到的 \(d\) 不超过 \(\exp((1+o(1))j^\lambda)\)，且素因子都来自 \([j^A,2j^A]\)，正处于[经过逐模估计后剩余的中等素数分母区间](sparse-denominator-sectors-and-matched-square-substrates.md)。

在收缩宽度的接触点上，希望将约数能量的对数压到 \(o(j^{1-2\kappa}/(\log j)^{1+\delta})\)。这个混合给出 \(\log \mathbb E_\mu T_J\gg j^\lambda/\log j\)，即使已知全部逐模占位上界、无平方差支持和所有 Fourier 频率的二阶正性，且允许排除 \(o(j^{1-2\kappa})\) 个素数，仍超过目标。这里的随机性先选一整份集合，再选一对点。每个分量按自己的基数归一化，具有 \(D(L)\exp(-O(j^\lambda))\) 级的下界。**目前没有把该分布实现为一份固定正比例乃至精确极值集的点对分布。** 因此反例排除的是把这些约束直接用于混合点对的证明路线。对固定足量宿主，还可研究同一点的条件剩余容量、精确最大性给出的交换约束，或保留真实相位和目标窗的联合分布。

素数区间计数只用[素数定理](https://dlmf.nist.gov/27.12)，无平方差的自由数字提升由 [Lean](../../MathlibResearch/MixedModularOccupancy.lean) 验证。有限复算保留实际整数差，逐项核对同余类容量、抽样乘积界及真实截断约数权重。[复算程序](../../work/check_mixed_modular_occupancy.py)
