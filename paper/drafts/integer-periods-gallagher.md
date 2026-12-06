# 整数周期的不可避免例外与 Gallagher 素数定理

令 \(I_X=\{0,\ldots,X-1\}\)，\(X\) 为整数，\({\rm sf}(n)\) 为正整数的平方自由核。设整数 \(K=K(X)\ge1\) 满足 \(\log(2K)\log\log X=o(\log X)\)。记
\[
 V_X=\sqrt{\frac{\log X\,\log\log X}{\log(2K)}},\qquad
 Y=e^{V_X},\qquad s_X=\lceil12\log(2K)\rceil,\qquad L_X=Y^{s_X}.
\]
有 \(V_X/\log\log X\to\infty\)，且 \(\log L_X=o(\log X)\)。存在绝对常数 \(c>0\)，使对 \(X\le m<2X\) 中除以下两类外的每个整数 \(m\)，任意预先指定的无正平方差集 \(E\subseteq I_X\) 都有 \(B_m\subseteq E\)，满足
\[
 |B_m|\ge |E|/L_X,\qquad B_m+m\mathbb Z
              \text{ 避开全部 }1\le r^2\le Km .                         \tag{1}
\]

* 若 \({\rm sf}(m)\le K\)，非空周期集一律不可能。
* 其余整数中，至多 \(O(\sqrt{KX}\exp(-c V_X))\) 个未保证 (1)，例外集与 \(E\) 无关。

因此保持**同一**损失因子 \(L_X=X^{o(1)}\)，对每个固定 \(A>0\)，第二类例外数都为 \(O_A(\sqrt{KX}/(\log X)^A)\)。取 \(E\) 为极值集即给截断周期容量的结论。证明用同一个 \(Y\) 和绝对大筛参数，不按 \(A\) 重选模数或损失因子。

## 小平方自由核的非剩余及异常实零的符号

令 \(\mathcal L=\{Y/2<\ell\le Y:\ell\equiv1\bmod4,\ \ell\text{ 为素数}\}\)，\(T=|\mathcal L|\sim Y/(4\log Y)\)，后者只需模 4 的素数定理。称平方自由正整数 \(d>1\) 为坏核，若 \((d/\ell)=-1\) 的 \(\ell\in\mathcal L\) 少于 \(T/4\)。存在绝对常数 \(0<\delta<1/8\)，对所有充分大的 \(Y\)，区间 \(1<d\le Y^\delta\) 无坏核。

这里使用 Montgomery–Vaughan 对 Gallagher 定理 7 给出的有效形式。原论文引理 4.3、公式 (4.2) 对 \(\exp(\sqrt{\log N})\le P\le N^{c_4}\) 的全部本原字符（导子至多 \(P\)）求和。每项为区间 \(x-h<p\le x\)、\(x,h\le N\) 上修正加权素数和绝对值除以 \(h+N/P\) 后的最大值。总和至多为 \(C_0\exp(-c_3\log N/\log P)\)，其中常数绝对且可有效选取。导子 1 时，从素数和减去区间中的正整数个数。若有异常本原实特征 \(\tilde\chi\)、零点 \(\beta\)，则在其素数和上**加** \(\sum_{x-h<n\le x,\ n>0} n^{\beta-1}\)。其他本原字符未作修正。原文还给异常零存在时对总误差的进一步节省，这里不需要。[Montgomery–Vaughan，原论文第 356–357 页，引理 4.1、4.3](https://matwbn.icm.edu.pl/ksiazki/aa/aa27/aa27126.pdf#page=5) [Gallagher，原定理出处](https://doi.org/10.1007/BF01403187)

固定 \(\theta>0\) 使 \(\theta<c_4,\ C_0 e^{-c_3/\theta}<1/200\)，再取 \(\delta<\min(1/8,\theta/2)\)。代入 \(N=x=Y,\ h=Y/2,\ P=Y^\theta\)；对充分大 \(Y\)，\(P\ge\exp(\sqrt{\log Y})\)，\(h+Y/P\le Y\)。取总和的单一项，可知每个导子至多 \(P\) 的非主本原实字符 \(\chi\) 都满足单侧界
\[
              \sum_{Y/2<\ell\le Y}\chi(\ell)\log\ell\le Y/200.
\]
此处 \(\ell\) 仅遍历素数。异常情形恢复未修正和时减去一组正数，因此仍有这个上界。常数不依赖 \(\chi\) 的导子和异常零的位置。

用平方自由数 \(h=\pm d\) 的基本判别式 \(\Delta(h)=h\)（当 \(h\equiv1\bmod4\)）或 \(4h\)（其余情形）。两个 Kronecker 字符 \(\chi_{\Delta(d)},\chi_{\Delta(-d)}\) 都是非主本原实字符，且导子至多 \(4d\le P\)。前者对应正的非平凡实二次域，后者为奇字符。在所有奇素数上它们分别取 \((d/\ell),\,(-1/\ell)(d/\ell)\)，所以无须把一个可能非本原的字符乘积直接代入引理。取两个和的算术平均，即把和限制为 \(\ell\equiv1\bmod4\)。用 \(|\log\ell-\log Y|\le\log2\) 消去权重，得
\[
    \sum_{\ell\in\mathcal L}(d/\ell)\le Y/(200\log Y)+O(T/\log Y)<T/4 .
\]
在此范围 \(d<Y/2\)，没有零项，故非剩余数超过 \(3T/8\)，特别达到所需的 \(T/4\)。

## 大平方自由核的统一权重界

对 \(d\le2KX\)，零项数至多为 \(\log(2KX)/\log(Y/2)=o(T)\)，于是坏核有 \(S(d)=\sum_{\ell\in\mathcal L}\chi_{\Delta(d)}(\ell)>T/3\)。采用 Heath-Brown 原文推论 2，对导子至多 \(Q\) 的全部本原实特征、长度 \(N\) 的任意系数 \(a_n\)，均方上界为
\[
 \ll_\epsilon (QN)^\epsilon(Q+N)
        \sum_{\substack{n_1,n_2\le N\\ n_1n_2\ \mathrm{为平方}}}
                                      |a_{n_1}a_{n_2}|.
\]
推论 2 允许非平方自由的系数下标，故重复素数无需剔除；它按本原特征取和，也包括偶 \(d\) 的基本判别式。[Heath-Brown，《A Mean Value Estimate For Real Character Sums》，推论 2](https://ora.ox.ac.uk/objects/uuid%3Ab188b365-d8d1-4267-8548-49f01e6cb6a7/files/m6af40476f1b860392271a2d8ecae593b#page=3)

先对 \(Y^\delta<d<\sqrt Y\) 统一取 \(Q=\lceil4\sqrt Y\rceil,\ N=\lceil Y\rceil,\ a_n=\mathbf1_{\mathcal L}(n)\)。平方配对和为 \(T\)，不同 \(d\) 对应不同本原字符。坏核数至多 \(O_\epsilon(Y^{2\epsilon}\log Y)\)。因此取固定 \(\epsilon=\delta/40\)，再用 \(\tau(d)\ll d^{1/10}\)，该段的 \(\sum_{\rm 坏}\tau(d)/\sqrt d\ll Y^{-\delta/4}\)。

对任一 \(D\ge\sqrt Y,\ D\le2KX\) 的二进段 \([D,2D)\)，取 \(r=\lceil\log D/\log Y\rceil,\ N=\lceil Y^r\rceil,\ Q=\lceil8D\rceil\)。有 \(D\le Y^r\le D^2\)。令 \(a_n\) 为从 \(\mathcal L\) 取有序 \(r\) 元组、乘积为 \(n\) 的方式数。则 \(\sum a_n\chi_{\Delta(d)}(n)=S(d)^r\)，即使 \(\ell\mid d\) 也因完全乘法性成立。平方配对和至多 \((2r-1)!!\,T^r\)；被拼接的 \(2r\) 个位置中，每种素数均出现偶数次，总能按相同素数配对。故段内坏核数
\[
    \ll_\epsilon D^{3\epsilon}Y^r(Cr/T)^r
        \le O_\epsilon\bigl(D^{3\epsilon}(C' r\log Y)^r\bigr).
\]
由于 \(r\log Y\le2\log D\ll\log X\)，而 \(\log Y/\log\log X\to\infty\)，对全部这些 \(D\) 有 \(r\log(C'r\log Y)=o(\log D)\)，误差一致。固定 \(\epsilon=1/50\)，各段坏核数 \(O(D^{1/5})\)。再用 \(\tau(d)\ll d^{1/10}\) 并求二进和，得到该范围总权重 \(O(Y^{-1/10})\)。合并得某绝对 \(c>0\) 满足
\[
       \sum_{\substack{1<d\le2KX\\d\ {\rm 坏平方自由核}}}
                              \frac{\tau(d)}{\sqrt d}\ll Y^{-c}.          \tag{2}
\]

## 从坏核回到全部整数周期

写 \(m=u v^2\)，其中 \(u\) 平方自由。能被 \(m\) 整除的最小正平方正好为 \(m u\)：这可逐素数把指数向上取到最小偶数。故 \(u\le K\) 时非空周期集均因同点跨期产生禁差；\(u>K\) 时单点构成合法周期集。这个充要条件刻画容量为零，尚未对所有其他周期证明近最优点数。

设某个 \(1\le k\le K\) 的 \(d={\rm sf}(km)>1\) 为坏核。令 \(a={\rm sf}(k)\le K\)，则 \(u={\rm sf}(ad)=ad/(a,d)^2\)。给定 \(a,d\)，这样的 \(m\) 由 \(v\) 确定，其数目至多 \(\sqrt{2X/u}\)。用 \((a,d)=\sum_{j\mid(a,d)}\varphi(j)\)，有
\[
 \sum_{a\le K}\frac{(a,d)}{\sqrt{ad}}
 \le 2\sqrt{\frac Kd}\sum_{j\mid d}\frac{\varphi(j)}j
 \le 2\sqrt{\frac Kd}\,\tau(d).
\]
对坏核求和并用 (2) 即给第二类例外的上界。强制零容量的精确例外数则为 \((\sqrt2-1)\sqrt X\sum_{u\le K}\mu^2(u)/\sqrt u+O(K)\)，直接对各 \(u\) 数 \(v\) 即得。

若宿主不在这两类中，则每个 \(1\le k\le K\) 的 \(d={\rm sf}(km)>1\)，且至少 \(T/4\) 个探测素数使 \((d/\ell)=-1\)。恢复先前剥去的平方因子时，整除该因子的 \(\ell\) 会将符号变为零，至多损失 \(\log(2KX)/\log(Y/2)=o(T)\) 个，故仍有至少 \(T/5\) 个使 \((km/\ell)=-1\)。从 \(\mathcal L\) 均匀有放回抽 \(s_X\) 次；对一个固定宿主，漏掉某个 \(k\) 全部见证的概率至多 \(K(4/5)^{s_X}<1/(2K)\)。取成功抽样中互异素数之积 \(q\le L_X\)，保留原 \(E\) 中最重的模 \(q\) 类。若 \(r^2=x-y+km\) 且 \(1\le r^2\le Km,\ x,y\in B_m\)，则 \(0\le k\le K\)；\(k=0\) 被输入的无平方差排除，\(k>0\) 在某个见证 \(\ell\mid q\) 处右端为非剩余，矛盾。这证明 (1)。还可通过 \(\lceil 2\log(2X)/\log(2K)\rceil\) 次独立抽样固定一张只依赖 \(X,K\) 的短模数清单，使每个合格宿主至少被一项覆盖。[相同抽样在素数周期上的证明](prime-period-exceptional-hosts.md)
