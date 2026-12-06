# 除亚幂个例外素数外的近周期平方差提升

设 \(I_X=\{0,\ldots,X-1\}\)，\(D(X)\) 为无正平方差集的最大大小。记 \(C_m(K)\) 为满足 \(B\subset I_m\) 且 \(B+m\mathbb Z\) 避开所有 \(1\le r^2\le Km\) 的最大 \(|B|\)。这里 \(K\ge1\) 为整数，可依赖于 \(X\)。在
\[
             \log(2K)\log\log X=o(\log X)                               \tag{1}
\]
下，\([X,2X)\) 中除至多 \(X^{o(1)}\) 个素数 \(m\) 外，每个事先给定的无平方差集 \(E\subset I_X\) 都有子集 \(B_m\subset E\)，使 \(B_m+m\mathbb Z\) 满足上述截断条件，且 \(|B_m|\ge |E|X^{-o(1)}\)。例外集与 \(E\) 无关。甚至可以先固定至多 \(\lceil2\log(2X)/\log(2K)\rceil\) 个候选模数，让每个 \(E\) 在每个模数只选一次最重余类，再从这些子集中给每个非例外 \(m\) 选一个。与要求所有好周期使用同一个子集的结论相比，此处控制的是例外素数的绝对个数。[共同子集与二进尺度上的增长指数](prime-period-hosts.md)

## 从较小素数检测所有跨期距离

取 \(a=a(X)\to\infty\) 足够慢，使 \(a\log\log X\log(2K)=o(\log X)\)，令 \(Y=(\log X)^a\)。则 \(Y=X^{o(1)}\)，\(Y/\log X\to\infty\)。取
\[
 {\cal L}=\{\ell\in[Y/2,Y]:\ell\equiv1\bmod4,\ \ell\text{ 为素数}\},
       \qquad T=|{\cal L}|\asymp Y/\log Y .
\]
该估计只用到固定模 4 的等差数列素数定理。对 \(1\le k\le K\) 和宿主素数 \(X\le m<2X\)，写
\[
 S_k(m)=\sum_{\ell\in{\cal L}}\left(\frac{km}{\ell}\right)
       =\sum_{\ell\in{\cal L}}a_\ell
                            \left(\frac{\ell}{m}\right),\qquad
 a_\ell=\left(\frac{k}{\ell}\right).
\]
二次互反律在所选的 \(\ell\equiv1\bmod4\) 上没有负号。由于 \(m>Y\)，零项仅来自 \(\ell\mid k\)，共至多 \(\log(2K)/\log(Y/2)=o(T)\)。若某个 \(k\) 的非剩余项少于 \(T/4\)，则 \(S_k(m)>T/4\)，因为这个和等于 \(T\) 减去零项数再减去非剩余项数的两倍。

## 二次大筛与重复素因子的处理

令 \(r=\lfloor\log X/\log Y\rfloor\)，所以 \(r\to\infty\)，\(Y^r\le X\)。展开 \(S_k(m)^r\)。对于一个有序 \(r\) 元组 \((\ell_1,\ldots,\ell_r)\)，写 \(\prod_i\ell_i=nv^2\)，其中 \(n\) 无平方因子。因为所有 \(\ell_i<m\) 且 \(m\) 为素数，\((v^2/m)=1\)。按 \(n\) 合并，得到对上述宿主的精确等式
\[
 S_k(m)^r=\sum_{n\le X}^{*} b_n\left(\frac nm\right),\qquad
                 \sum_n^{*}|b_n|^2\le (2r-1)!!\,T^r.                  \tag{2}
\]
星号表示只取奇的正无平方因子数，允许 \(n=1\)。系数界的证明如下。每个原元组权重的绝对值至多 1；两个元组产生相同 \(n\) 时，在其合并的 \(2r\) 个位置上每个素数的重数都是偶数。每种这样的序列都能把相同素数两两配对。对全部 \((2r-1)!!\) 个位置配对计数，每对有 \(T\) 种素数选择，得到上界。这一步包括所有重复坐标。

Heath-Brown 的二次大筛定理允许对奇无平方因子 \(m,n\) 求和，常数只依赖于 \(\epsilon>0\)。先在宿主素数上用 (2)，再把合并后的绝对平方之和扩大到全部奇无平方因子 \(m\le2X\)。后一步只用非负性，无须把先前的根式消去推到含某个 \(\ell_i\) 因子的复合模数上。结论为
\[
 \#\{X\le m<2X:m\ {\rm prime},\ |S_k(m)|>T/4\}
       \ll_\epsilon X^{1+2\epsilon}\left(\frac{32r}{T}\right)^r .     \tag{3}
\]
这里用了 \((2r-1)!!\le(2r)^r\)。[Heath-Brown，《A mean value estimate for real character sums》，定理 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf)

由 \(r=(1+o(1))\log X/\log Y\) 及 \(T\asymp Y/\log Y\)，
\[
 \log(T/(32r))=\log Y-\log\log X+O(1),\qquad
 r\log(T/(32r))=(1-1/a-o(1))\log X .
\]
故对每个固定 \(\epsilon>0\)，(3) 至多为 \(O_\epsilon(X^{2\epsilon+o(1)})\)，对 \(k\) 一致。对 \(k\le K=X^{o(1)}\) 求并后仍有同样指数。对任意给定的 \(\delta>0\)，先固定 \(\epsilon<\delta/4\)，再令 \(X\) 充分大，便得例外宿主数 \(\ll_\delta X^\delta\)，即 \(X^{o(1)}\)。余下的每个宿主对每个 \(1\le k\le K\) 都有至少 \(T/4\) 个素数 \(\ell\in{\cal L}\) 使 \((km/\ell)=-1\)。

## 一个短模数列表适配全部非例外宿主

一次独立均匀地从 \(\mathcal L\) 有放回抽取 \(s=\lceil8\log(2K)\rceil\) 个素数，令 \(Q\) 是其中互异素数的积。对固定非例外 \(m\) 及固定 \(k\)，没有抽到非剩余见证的概率至多为 \((3/4)^s\)。对 \(k\) 求并，一次抽样失效的概率至多 \(K(3/4)^s\le1/(2K)\)。且总有 \(\log Q\le s\log Y=o(\log X)\)。取
\[
            J=\left\lceil\frac{2\log(2X)}{\log(2K)}\right\rceil
\]
次独立抽样，则固定 \(m\) 的全部抽样失效的概率至多 \((2X)^{-2}\)。区间内宿主个数至多 \(2X\)，故必有一个确定的列表 \(Q_1,\ldots,Q_J\)，能给每个非例外 \(m\) 至少提供一个模数：在它的每个 \(k\le K\) 上均有某一素因子见证 \(km\) 为非剩余。此列表只依赖 \(X,K\)。

现在从任一预给 \(E\) 中，对各 \(Q_i\) 选一个最重余类，得到 \(|B_i|\ge |E|/Q_i\)。给非例外 \(m\) 选可用的 \(i\)。若两个周期副本的正距离等于 \(r_0^2\le Km\)，就有 \(r_0^2=x-y+km\)，其中 \(x,y\in B_i,\ 0\le k\le K\)。当 \(k=0\) 时由 \(E\) 的无平方差条件排除。对 \(k\ge1\)，取上述见证 \(\ell\mid Q_i\)，由于 \(x-y\equiv0\pmod\ell\)，得到平方 \(r_0^2\equiv km\pmod\ell\) 是非剩余，矛盾。同一点在不同副本的情形也在这里。于是对每个非例外素数同时有
\[
           D(X)X^{-o(1)}\le C_m(K)\le D(m)\le2D(X).                   \tag{4}
\]

条件 (1) 与 \(\log(2K)\log\log(3K)=o(\log X)\) 等价。非平凡方向可按 \(\log(2K)\le\sqrt{\log X}\) 与其余情形分开；后者有 \(\log\log(3K)\gg\log\log X\)。因此在每个二进块对所需截断取最大值，可原样得到两个指数的二进推论，并把全部例外素数在 \([1,x]\) 内的计数控制为 \(x^{o(1)}\)。逐块使用 \(\ll_\delta X^\delta\) 后对几何级数求和即得。这个估计没能排除一个预先选定的宿主恰好属于例外集；若希望同一个 \(B\) 而非这个短列表覆盖所有非例外素数，也需另作论证。
