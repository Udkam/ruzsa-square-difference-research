# 中间数字压缩中限制整数根后的保留上界

令 \(D(N)\) 为 \(I_N=[0,N)\) 的无正平方差容量，\(b=\limsup\log D(N)/\log N\)。[中间数字压缩](middle-digit-compression-and-local-information.md)把真合法集合写成 \(n=x+My+MBz\)，其中 \(M,B\) 为平方、\(0\le x<M\)、\(0\le y<B\)。固定 \(y\) 后删掉中间数字，得 \(x+Mz\) 落入宽度 \(L=M\lceil N/(MB)\rceil\) 的区间。令 \(R=\lfloor\sqrt{L-1}\rfloor\)。若只允许保留某个低位标签集，考虑循环图 \(G(M,R)\)，其不同标签间连边当且仅当某一方向差模 \(M\) 等于 \(r^2\)，其中 \(1\le r\le R\)。记其独立数为 \(\alpha(M,R)\)，并记第 \(y\) 片中在该图下可保留的最大点数比例为 \(p_y\)。

## 根稀疏之后仍存在的容量损失

固定素数 \(p\)，取 \(M=p^k\)。令 \(\gamma>3/4\) 为[统一放大](nested-interval-amplification.md)的一个固定指数，并置
\[
 \zeta_p=\begin{cases}
 1/2 & p\equiv3\pmod4,\\
 3/4 & p\equiv1\pmod4,\\
 \log_{16}6 & p=2,
 \end{cases}
 \qquad \kappa=\gamma-\zeta_p>0.
\]
只要 \(\lfloor\sqrt{M-1}\rfloor\le R\le M\)，就有
\[
 \boxed{\displaystyle
 \alpha(M,R)\ll_{p,\gamma} D(M)\min\left(1,
 \left(\frac{M^{3/2-\gamma}\log(2M)}{R}\right)^{\kappa/(1+\kappa)}\right).}   \tag{1}
\]
在这里，\(R\ge\lfloor\sqrt{M-1}\rfloor\) 保证每个独立标签集本身在 \(I_M\) 中是真合法集。若 \(R/M\to0\)，完整模图中只剩下 \(O_p(R/M)\) 比例的边。原因是根限制图的度至多 \(2R\)，而完整模图有 \(\gg_p M\) 个非零单位平方标签。式 (1) 表明，在 \(R\ge M^{3/2-\gamma+\epsilon}\) 的同时，两图边数即使相差固定幂，独立数仍低于真实 \(D(M)\) 一个固定幂。

### 一个浅差壳的可用根

取浅平方模数 \(K=p^{2e}\)，并考虑一个真合法标签集 \(C\subset I_M\)。固定两个不同模 \(K\) 的标签，其差某一方向为模 \(K\) 平方。奇素数时这个差自动在 \(\mathbb Q_p\) 中为平方。二进时另要求两个标签异模 \(K/4\)，故单位部分模八的判据也由浅模给出。令 \(X,Y\) 为 \(C\) 在这两个标签上的点，按给出平方差的方向选择其顺序。其有号差有固定的赋值 \(2t\)，除去 \(p^{2t}\) 后在 \(d_0=p\) 或 \(d_0=8\) 下为固定非零平方单位 \(\delta\)。

两侧先减去相同低位、再同时除以平方 \(p^{2t}\)，落入宽度 \(q=M/p^{2t}\) 的真合法区间。若 \(R/p^t\ge 2d_0\)，模 \(q\) 的计数只需考虑 \(1\le r'\le T=\lfloor R/p^t\rfloor\) 且 \(r'^2\equiv\delta\pmod {d_0}\)。[根窗的浅差壳 Fourier 展开](root-free-far-conflicts-in-deep-prime-power-rows.md#限定同一浅差壳时的根覆盖比例)给出低频主项 \(\gg_p |X||Y| T/q\)。所有约化分母 \(h>d_0\) 的完整周期为零，余段二次和为 \(O_p(\sqrt h\log(2h))\)。用实际模 \(h\) 占位界 \(\ll_p D(q)h^{-\gamma}\) 与 Parseval 求和，误差为
\[
            O_p\big(D(q) q^{1/2-\gamma}\log(2q)\sqrt{|X||Y|}\big).
\]
这一估计允许两个箱在物理位置交错，因为循环图检查有号的余类差，不要求所选方向也是整数增序。若 \(C\) 独立，则根计数为零，因此
\[
         \sqrt{|X||Y|}\ll_p D(M)\frac{M^{3/2-\gamma}\log(2M)}R p^{-2t}.     \tag{2}
\]
推导中用统一放大的 \(D(q)\ll D(M)p^{-2t\gamma}\)，并用 \(T\gg R/p^t\)。浅差壳越深，式 (2) 的误差预算越小。

### 从浅类删到独立标签

写 \(\mu=M^{3/2-\gamma}\log(2M)/R\)。从 \(C\) 中去掉所有点数 \(\le C_pD(M)\mu\) 的模 \(K\) 类，总损失至多 \(O_p(KD(M)\mu)\)。选足够大的 \(C_p\) 后，(2) 排除任何两个重类之间的稳定浅平方差。二进时每个模 \(K/4\) 大类从重类中任选一个模 \(K\) 标签作为代表，奇素数时直接使用重标签。这样得到模 \(K\) 的两向平方差独立标签集，基数至多 \(O_p(K^{\zeta_p})\)。模四余三时，两个不同的首偶位数字总有一个方向为非零平方，故在偶位只能保一个字母、奇位至多 \(p\) 个。模四余一时首偶位的安全字母数至多 \(\sqrt p\)，奇位至多 \(p\) 个。[纯二进两向标签界](universal-mask-capacity.md)给出 \(\zeta_2\)。每个保留组的点数由平方步长界控制在 \(O_p(D(M)K^{-\gamma})\) 内，得到
\[
      |C|\ll_p D(M)(K^{-\kappa}+K\mu).                            \tag{3}
\]
当 \(\mu\) 够小时可取平方素数幂 \(K\asymp_p\mu^{-1/(1+\kappa)}\)。因 \(R\le M\)，此处 \(K\ll_p M^{(\gamma-1/2)/(1+\kappa)}\)，故 \(K\le M\) 且所有相关 \(t\) 满足 \(R/p^t\ge 2d_0\)，对有限小宽度调节常数即可。当 \(\mu\) 大时用 \(\alpha(M,R)\le D(M)\)。两种范围合并即得 (1)。

## 真实左纪录上低位图费用的下界

令 \(A\) 为 \(I_N\) 的真极值，\(N\) 为指数 \(\sigma\) 的左纪录，且 \(MB\le N\)。记 \(J=\lceil N/(MB)\rceil\)。固定 \((y,x)\) 后的高位点数至多 \(D(J)\)，因为原步长 \(MB\) 为平方。于是每个切片按图可保留的点数至多 \(\alpha(M,R)D(J)\)。对真实切片大小取对数平均，由均匀分布下的 \(H(X,Z\mid Y)=\log D(N)-H(Y)\)，得到
\[
 \begin{split}
 \mathbb E\log(1/p_Y)
 &\ge \log D(N)-H(Y)-\log\big(\alpha(M,R)D(J)\big)\\
 &\ge \sigma\log M-(1-\sigma)\log B-\log\alpha(M,R)-O(1).         \tag{4}
 \end{split}
最后一步用 \(J\le2N/(MB)\) 与左纪录界。对大小 \(S\) 的任意真实合法集，(4) 的右侧再减去 \(\log(D(N)/S)\)。

取[严格左纪录的低谷序列](hidden-state-budgets-for-square-peak-compactness.md#真左纪录使单个低谷块在任意位置都产生缺口)，其中 \(\log N/\log B\to\infty\)、\(\sigma\to b\)。令 \(M\asymp_p L^\theta\) 为固定素数的平方幂，其中
\[
                   \frac12<\theta<\frac1{3-2\gamma}
\]
并与端点保持固定间隔。此时 \(R\asymp\sqrt L\)，于是 \(R/M\to0\) 且由 (1)
\[
      \log\alpha(M,R)\le\log D(M)-(eta-o(1))\log M,\qquad
      \eta=\frac{\kappa}{1+\kappa}\left(\frac1{2\theta}-\frac32+\gamma\right)>0.
\]
又 \(\log D(M)\le(b+o(1))\log M\)，\(\log B=o(\log M)\)，从 (4) 得 \(\mathbb E\log(1/p_Y)\ge(\eta-o(1))\log M\)。因此在这个真实左纪录窗口内，仅通过限制整数根选低位标签，平均费用仍远过 \(\log B\)，即使低位图丢掉了完整模图中的绝大部分边。该界覆盖逐切片适应最优图独立集的版本。

当 \(M>L^{1/(3-2\gamma)+o(1)}\)，上述高频误差不再比根窗主项小。低位标签图会把同一标签的全部高位一起保留或删去，(4) 只针对这类证书。

## 直接检查压缩点时可严格改进完整模费用

令 \(F_y\) 为第 \(y\) 片的压缩后实际点集，令 \(p_y^{\rm pts}\) 为其按真实平方差可保留的最大比例。取 \(I_L\) 的一份真极值 \(E\)。对 \(-(L-1)\le h\le L-1\) 的所有平移，\(F_y\) 的每个点恰落入 \(D(L)\) 个 \(h+E\)，故
\[
            p_y^{\rm pts}\ge\frac{D(L)}{2L-1}.                     \tag{5}
\]
式 (5) 允许一个低位标签的不同高位有不同保留结果。沿严格左纪录的低谷序列，\(N/B\le L\le2N/B\)，以长度 \(L\) 的区间覆盖 \(I_N\) 得 \(D(L)\ge D(N)/(B+1)\)。因 \(\log B=o(\log N)\)，有 \(\log D(L)=(b+o(1))\log L\)。故实际点的费用至多 \((1-b+o(1))\log L\)。

在同一输入上，完整模图的任意逐切片最优标签选择都有 \(\alpha(M,M)\ll_p M^{\zeta_p}\)。以此代入 (4)，得其平均费用至少为 \((b-\zeta_p-o(1))\log M\)。特别地，当 \(p\equiv3\pmod4\)、\(M\asymp_p L^\theta\) 和
\[
                       \frac{1-b}{b-1/2}<\theta<1,
\]
实际点方案对同一个真实左纪录输入的平均费用严格少一个固定倍数的 \(\log L\)。全尺度下界 \(b>3/4\) 使这个范围非空，可取 \(\theta=0.95\)。这里仍只得到对数尺度上的相对改进，(5) 未能给出 \(o(\log B)\) 的费用。

[有限复算](../../work/check_root_limited_middle_digit_retention.py)在 164 组真实精确极值与参数组合中检查了 881 个实际切片。限制根的标签图严格改善了 1 个切片，直接保留实际点严格改善了 448 个切片。例如 \(N=63,M=9,B=4,y=2\) 的一个精确极值切片压缩为 \(\{0,2,5,7,10,12,15,17\}\)。八点都可保留，完整模图与限制根图却都最多保留三点。另在短窗口中直接核查了 18,723 条真实平方边与低位图或同标签纤维的对应关系。
