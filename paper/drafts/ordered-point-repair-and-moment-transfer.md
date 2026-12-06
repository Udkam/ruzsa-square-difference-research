# 用实际点删改修复有序周期布局

令 \(D(N)\) 表示整数区间 \(I_N=[0,N)\) 的无正平方差容量，令 \(a,b\) 分别为增长指数的下极限、上极限。以下沿用[有序变周期递推](ordered-variable-period-renewal-and-quantile-cuts.md)，但直接删去造成次序冲突的点。剩下的一行可以保留其全部合格点，即使原行的凸包参与了很多不相容关系。

## 一侧切口的平方根费用

设不交的非空点行 \(A_i\subset c_i+m_i\mathbb Z\) 来自同一份真实无平方差集，\(m_i\ge2\)。称 \(x\to y\) 是一个冲突，当 \(x\in A_i,y\in A_j,i\ne j\)，\(x<y\)，且 \(c_j-c_i\) 为模 \(\gcd(m_i,m_j)\) 的平方。模平方允许零。记 \(M_i=|A_i|\)，每个第 \(i\) 行的点带固定正权 \(w_i\)。令
\[
 V_j=\sum_{x\to y,\ y\in A_j}w_{i(x)}w_j,\qquad m=\#\{i:A_i\ne\varnothing\}.
\]
存在删点方案，使剩下的点无任何冲突，所删除总权至多
\[
                  \sum_j c_j\ \le\ \sum_j\sqrt{2V_j}
                       \ \le\ \sqrt{2m\sum_j V_j}.                \tag{1}
\]
这里 \(c_j\) 还有可直接核验的定义。将目标行 \(j\) 从右到左列作 \(y_0,\ldots,y_{M_j-1}\)，令 \(d_\ell\) 为与 \(y_\ell\) 冲突的源点权重之和，令 \(d_{M_j}=0\)。取
\[
                 c_j=\min_{0\le\ell\le M_j}(\ell w_j+d_\ell).
\]
达到最小值的切口删去本行最右 \(\ell\) 个点，以及仍与 \(y_\ell\) 冲突的全部源点。若 \(\ell=M_j\)，删去整个目标行即可。由于源行对该目标行的模平方判定与点位置无关，若某个源点与保留的另一个更左目标点冲突，它也与 \(y_\ell\) 冲突。故这一切口消除所有指向该目标行的冲突。从所有目标行取得删点并集，权重至多 \(\sum_j c_j\)。

由于 \(c_j\le M_jw_j\) 且 \(d_\ell\ge(c_j-\ell w_j)_+\)，将递减函数 \((c_j-tw_j)_+\) 的积分与左端和比较，得到
\[
 V_j=w_j\sum_{\ell=0}^{M_j-1}d_\ell
       \ \ge\ w_j\int_0^{c_j/w_j}(c_j-tw_j)\,dt
       \ =\frac{c_j^2}{2}.
\]
若所有 \(w_i=1\)，离散求和更给 \(U_j\ge c_j(c_j+1)/2\)，其中 \(U_j\) 是指向第 \(j\) 行的点对数。实际方案可以用 \(\sum c_j\) 或删点并集权重，免去 Cauchy–Schwarz 松弛。[Lean 的离散三角形费用](../../MathlibResearch/OrderedPointRepair.lean)

## 左纪录上的按跨度加权判据

取 \(0<\beta<1\)，假设 \(N\) 为左纪录，即
\[
                    D(n)\le D(N)(n/N)^\beta\qquad(1\le n\le N).
\]
令 \(s_i=\operatorname{sf}(m_i)\)，\(Q_i=m_i s_i\)，\(H_i\) 为第 \(i\) 行的原跨度。只考虑 \(H_i>0\) 的行。给定 \(0\le\delta<\beta\)，任选
\[
             0<w_i\le (NQ_i/H_i)^\delta .
\]
若 \(a\le\beta-\delta\)，必有
\[
 \boxed{\displaystyle
  \sum_i w_i(M_i-s_i)_+
       \ \le\ D(N)+\sum_j c_j
       \ \le\ D(N)+\sum_j\sqrt{2V_j}.}                            \tag{2}
\]
因此一个有限左纪录上严格违反上式即可推出 \(a>\beta-\delta\)。

用 (1) 修复后记第 \(i\) 行残留基数和跨度为 \(T_i,H_i'\)。去掉 \(T_i\le s_i\) 的行不损失所计权重。其余行按平方步长 \(Q_i\) 分纤维，再用 \(D(n+1)\le1+D(n)\) 及左纪录，给出
\[
            (T_i-s_i)_+\le D(N)s_i(H_i'/(NQ_i))^\beta .
\]
其中 \(H_i'=0\) 可按零估计。残留实际点对无冲突，故两行的闭凸包在所要求方向上有序。以 \(\lambda_i=H_i'/N\) 得到合法的有序分支布局。已有的取整递推给 \(\sum_i s_i(\lambda_i/Q_i)^a\le1\)。因为
\((Q_i/\lambda_i)^{\beta-a}\ge (Q_i/\lambda_i)^\delta\ge w_i\)，所以
\[
                    \sum_i w_i(T_i-s_i)_+\le D(N).
\]
从原基数到残留基数，正部函数的差至多为删点数。这与 (1) 合并即证 (2)。这里用的是实际场景中可选的 \(w_i\)，故可把削弱的权重分派给高冲突行，把完整伸缩权重留给跨度短的低冲突行。

不需要模数下界趋于无穷的一个充分条件如下。在 \(\beta_j\uparrow b\) 的真左纪录上，若这些行的总大小 \(S\ge(1-o(1))D(N)\)，若 \(\sum_i s_i=o(S)\)，且 \(mU=o(S^2)\)，其中 \(U=\sum_jU_j\)，则 \(a=b\)。因为任何固定 \(0<\delta<b-a\) 和充分晚的纪录均有 \(a<\beta_j-\delta\)。取所有 \(w_i=4^\delta\) 合法，因为 \(Q_i\ge4\)，此时 (2) 要求
\[
               4^\delta(S-\textstyle\sum_i s_i)
                        \le D(N)+4^\delta\sqrt{2mU},
\]
与假设矛盾。事实上可用较弱条件 \(\sum_j c_j=o(S)\)，其中切口以单位点权计算。相反，仅有 \(U\) 的 \(SM_{\min}\) 级上界一般不足以推出 \(\sum_j c_j=o(S)\)。

## 与小素数投影连接

对[逐点对展开的混合布局](small-part-cost-in-mixed-ordered-renewal.md)在投影后记合并行数为 \(m_{\rm sm}\)，记投影的无权冲突数为 \(U_{\rm sm}\)。若投影中模数 \(1\) 的行合计只占 \(o(D(N))\) 个点，可先删除它们。对余行记 \(B_{\rm sm}=\sum_i\operatorname{sf}(s_i)\)，此处 \(s_i\) 为投影后实际采用的模数。若原布局包含 \(1-o(1)\) 比例的极值点，且
\[
          B_{\rm sm}=o(D(N)),\qquad
          m_{\rm sm}U_{\rm sm}=o(D(N)^2),                            \tag{3}
\]
则上一节给出 \(a=b\)，允许所有投影模数都有界。对高素数起点 \(p_*\ge\log(2N)\)，上一份估计表明可以分别检查
\(m_{\rm sm}2^kU=o(D(N)^2)\) 和
\(m_{\rm sm}\rho\mathcal V_\beta=o(1)\)，这里 \(\rho=k p_*^{-(2\beta-3/2)}\)，\(\mathcal V_\beta\) 是其中的小素数容量预算。在已有[投影反例](mixed-period-smooth-projection-cross-conflicts.md)里，误差是跨两类的正比例点对，故不能只由指数近最优代替 (3)。

## 行模数是同一素数的不同幂时

设所有行模数都是同一个 \(p\) 的幂，但幂次可以随行改变。记 \(F_p(n)\) 为没有正差是 \(\mathbb Q_p\) 中平方的容量，\(b_p=\limsup\log F_p(n)/\log n\)。修复后的有序布局同样给出 \(F_p\) 的递推。两行的跨差在某个 \(p\) 幂上为非平方，故在 \(\mathbb Q_p\) 中也为非平方。同一行的平方补全 \(Q_i\) 允许其不同子余类的差在 \(p\) 处具有奇赋值，而同一子余类中的差由舒展后的 \(F_p\) 种子认证。前述严格递推论证因此给
\(\sum_i s_i(\lambda_i/Q_i)^{b_p}\le1\)。原点行所用的左纪录上界仍来自 \(D(N)\)。

若 \(\beta>b_p\)，在单位点权下，实际删点并集必须有至少
\[
             S-\sum_i s_i-D(N)p^{-2(\beta-b_p)}
\]
个点，因为每个 \(Q_i\ge p^2\)，用 \(p^{2(\beta-b_p)}\) 作为常数权即可比较两个矩。[统一单素数上界](single-prime-exponents.md)给 \(b_p\le3/4\)。因此在固定 \(\beta>3/4\) 的左纪录上，若 \(S=(1-o(1))D(N)\) 且 \(\sum_i s_i=o(S)\)，则必须有 \(mU\gg_\beta S^2\)，并且最少删点数也为 \(\gg_\beta S\)，即使 \(p\) 可随尺度改变。这里对每一原行所含的真点使用计数，不要求在原行内再给出 \(p\) 进证书。

同理，若所有周期只使用固定素数表 \(\mathcal P\)，可以把 \(F_p\) 换成每个正差在至少一枚 \(p\in\mathcal P\) 下为非平方的局部容量。上述论证只需该容量的上增长指数。对若干素数同时使用的布局，现有单素数上界不能直接代入。

## 冻结其他素因子后给单个深轴计价

现允许一般 \(m_i=p^{e_i}r_i\)，其中 \((p,r_i)=1\)、\(e_i\ge0\)。记
\[
 Q_{p,i}=p^{e_i}\operatorname{sf}(p^{e_i}),\qquad
 Q_{r,i}=r_i\operatorname{sf}(r_i),\qquad
 w_i=\frac{Q_{r,i}^{\beta}}{\operatorname{sf}(r_i)}
          \left(\frac{NQ_{p,i}}{H_i}\right)^{\beta-b_p},
\]
取 \(\beta\ge b_p\)。则仍有明确的左纪录预算
\[
 \sum_i\frac{w_i}{r_i}(M_i-s_i)_+
 \ \le\ D(N)+
 \sum_j\left(
    \frac{2}{r_j}\sum_{\substack{x\to y,\ y\in A_j\\
                              c_{i(x)}\equiv c_j\bmod \gcd(r_{i(x)},r_j)}}
        \frac{w_{i(x)}w_j}{\operatorname{lcm}(r_{i(x)},r_j)}
                 \right)^{1/2}.                                  \tag{4}
\]
对所有 \(r_i\) 的最小公倍数选一个均匀余类 \(z\)，只留满足 \(z\equiv c_i\bmod r_i\) 的行。当两行均被留下，它们在 \(\gcd(r_i,r_j)\) 上差为零，故原冲突检测等价于只检测模 \(p^{\min(e_i,e_j)}\)。对子布局应用 (1)，得到可以在 \(F_p\) 中重复的 \(p\) 部分。有行投影到模数 \(1\) 时，修复后的布局至多留下这一行，因为模 \(1\) 下两个方向的差皆为平方。此时矩上界也成立。

点数估计还使用原平方补全 \(Q_i=Q_{p,i}Q_{r,i}\)。修复后的行满足
\[
(T_i-s_i)_+
  \le D(N)\operatorname{sf}(p^{e_i})
     \frac{\operatorname{sf}(r_i)}{Q_{r,i}^{\beta}}
      \left(\frac{H_i'}{NQ_{p,i}}\right)^\beta .
\]
因 \(H_i'\le H_i\) 且 \(\beta\ge b_p\)，乘以 \(w_i\) 之后即可用指数 \(b_p\) 的 \(F_p\) 矩控制，得到剩余权重至多 \(D(N)\)。

若被保留，行 \(i\) 的概率为 \(1/r_i\)。冲突对的两行同时被保留的概率，在冻结同余相容时为 \(1/\operatorname{lcm}(r_i,r_j)\)，否则为零。给切口不等式取期望，并在每一 \(j\) 上用
\(\mathbb E\sqrt{V_j(z)}\le\sqrt{\mathbb E V_j(z)/r_j}\)，证明 (4)。后一步特意保留了 \(V_j(z)\) 只在 \(j\) 入选时非零这一事实。

左侧的单点系数是
\[
\frac{w_i}{r_i}=Q_{r,i}^{-(1-\beta)}
                 \left(\frac{NQ_{p,i}}{H_i}\right)^{\beta-b_p}.
\]
因此 \(p\) 轴贡献大而其他素数幂贡献小的行承担更高的权重。式 (4) 允许每行选择不同的外部模数 \(r_i\)，并区分真正可能在同一次冻结中出现的冲突。它尚未控制多个同量级小素数轴共同认证的布局。

## 纯小素数行中可达到的删点量级

取 \(L\ge1\)，\(q=25^L\)，以 \(G=2^L\) 个由低位到高位均在 \(\{0,2\}\) 中的 \(25\) 进数字串作为模 \(q\) 守卫 \(g\)。对不同守卫，第一次不同数字对应的差有偶数 \(5\) 进赋值而单位为模 \(5\) 的 \(\pm2\)，所以两个方向都不是模 \(q\) 的平方。

取 \(t\ge1\)、素数 \(P>3t\)，取 \(e\in\{1,2\}\) 使 \(qPe\equiv1\bmod3\)。对每个 \(g\)，安排两行
\[
 X_g=\{g+qP(3i):0\le i<t\},\qquad
 Y_g=\{g+qP(3i+e):0\le i<t\}.
\]
所有行指定模数 \(3q\)。同一守卫内两点的正差约去平方 \(q\) 后为小于 \(P^2\) 的非零 \(P\) 倍数，不能成平方。不同守卫已由 \(q\) 认证。因此这是同一份真的无平方差集合，所有行模数只含 \(3,5\)。

不同守卫间无冲突。同一守卫内源 \(X_g\) 到目标 \(Y_g\) 的正差方向才可能冲突，且恰在 \(i\le j\) 时发生。这是大小 \(t(t+1)/2\) 的阶梯图，并含 \(t\) 条点不交冲突边。故真实最少删去 \(Gt\) 个点，而 \(m=2G\)、\(U=Gt(t+1)/2\)。此例与 \(\sqrt{mU}\) 同阶，说明在一般真实集合上不能统一改善其幂次。例子未声称达到对应整数区间的真极值。[复算程序](../../work/check_ordered_point_repair.py)

整数复算还检验了 588 份真实精确极值上的分组、4,380 个目标行的切口费用、41 项留点左纪录矩与 785 个冻结 CRT 相位。在一个真实单逆序例中，保留两个原有 8 点行只需删去一个点，而按整行删去至少损失 8 个点。冻结估计的计数以有理数直接求和。[同一复算程序](../../work/check_ordered_point_repair.py)
