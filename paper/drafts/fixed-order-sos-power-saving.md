# 平方差图的一个固定阶平方和幂次上界

记 \(T_r(N)\) 为区间 \([N]\) 上平方差图的 \(r\) 阶独立集矩松弛。可行泛函 \(L\) 作用在占据变量 \(X_n\) 的总次数至多 \(2r\) 的多项式上，满足 \(L(1)=1\)、\(L(P^2)\ge0\)（\(\deg P\le r\)），并在次数许可时满足 \(X_n^2=X_n\) 及 \(X_xX_y=0\)（\(|x-y|\) 为正平方）。目标为 \(L(\sum_n X_n)\)。

**定理。** 置 \(d=(24!)^{161}\)、\(r=d-1\)。有绝对常数 \(c>0,C<\infty\)，对每个 \(N\ge1\) 均有
\[
                         T_r(N)\le C N^{1-c}.                           \tag{1}
\]
可取 \(c=a_0/d\)，其中 \(a_0\) 是 OpenAI 九月论文在最终尺度归纳中选定的常数。下文沿用该论文的素数元组分布、混合估计、平方核及数值参数。原稿对真实集合证明幂次上界；这里证明其多线性递推也适用于固定阶伪期望。固定阶数很大，(1) 没有给出 \(T_3(N)\) 的幂次节省或原增长指数的极限。[九月论文](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/paper.pdf) · [槽数定义](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/tuples.tex#L14-L23)

## 伪期望与有限标签的联合平均

真实标签概率记为 \(\nu\)。对带标签的占据多项式 \(P\)，写 \(\Phi(P)=\mathbb E_\nu L(P)\)。在实情形这仍是截断正泛函。复情形使用 \(\Phi(P\overline P)\)，将实、虚部分开即可。下面计算次数时只计占据变量，标签是外部取样的系数。

若 \(m\le2r\) 为偶数，对任意实的标签依赖一次式 \(h_i\)，有
\[
             |\Phi(\textstyle\prod_{i=1}^m h_i)|
                    \le\prod_{i=1}^m\Phi(h_i^m)^{1/m}.                 \tag{2}
\]
一种证明是对任一平分槽位的切口用伪 Cauchy–Schwarz。两半的乘积次数均为 \(m/2\)。在一份有限输入表上，令 \(M\) 为所有混合赋值平均绝对值的最大值。把某个极大赋值的一半复制到另一半后，两种复制的对角值均非负，且乘积至少为 \(M^2\)，故都是极大赋值。选定原赋值里出现的一种输入，每次选取尽可能多地含该输入的半边并复制，有限次后得到常值极大赋值。因而 \(M\) 等于各常值赋值的最大值。再把第 \(i\) 种输入除以 \((\Phi(h_i^m)+\epsilon)^{1/m}\)，最后令 \(\epsilon\downarrow0\)，得到 (2)。由展开式可得 \(\Phi(h^m)^{1/m}\) 的三角不等式。有限向量输入 \(h\) 也可用 \(\Phi(\|h\|_2^m)^{1/m}\) 的三角不等式：再平均一个独立的实标准高斯向量 \(g\)，因 \(\mathbb E_g\langle g,h\rangle^m=(m-1)!!\|h\|_2^m\)，归结为标量的情形。

设 \(\mu\) 是原稿任一参考素数组的反射正概率，\(Z^L(g)=\mathbb E_\mu L(\prod_{v\in V}g(z_v))\)，每个 \(g(z)\) 是实的一次式。对该参考律的每个反射切口，两个半槽函数是次数 \(d/2\) 的多项式。切矩阵 \(C_\mu\succeq0\) 作用在标签上，\(L\) 的矩阵作用在多项式上，它们的张量积仍是正半定矩阵。故原文的切口 Cauchy–Schwarz 对新的混合泛函逐字成立。原文的有限排序序列和上述极大赋值论证给出反射 Hölder 不等式、三角不等式、平移与平方单位伸缩不变性。对某些素数的标签作均匀平移平均也仍收缩半范数，由线性、三角不等式和不变性即得。这些结论对伪期望后的实数泛函使用，未把依赖 \(X\) 的根号或分母塞进 \(L\)。特别地，设 \(Y_L(N)\) 是对 \(N\) 处的参考律和原稿傅里叶提升所得的 \(Z^L\)。一个槽放该提升，其余槽放一，得到
\[
                   \left(L(\textstyle\sum X_n)/N\right)^d\le Y_L(N).
                                                                         \tag{3}
\]
[参考律及折叠证明](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/functional.tex#L43-L183) · [半范数与坐标平均](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/functional.tex#L184-L245)

## 素数支持数增长，提升矩估计的次数仍固定

在原稿的区间提升中，输入是 \(f(n)=c_n X_{i(n)}\) 或零，其中 \(c_n\in\mathbb R\) 且 \(|c_n|\le M\)，包括取余类、换尺度和补零。于是 \(M^2-|f(n)|^2\) 在布尔关系下有二次 SOS。写 \(A\preceq B\) 表示差有相应次数的 SOS。对任意固定偶数 \(2t\le2r\)，原稿的区间长度条件 \(|I|\ge10Q^6\) 下，完整分母子族的实提升 \(g=\sum_U f_U\) 满足
\[
                \big(\mathbb E_z L(g(z)^{2t})\big)^{1/(2t)}
                        \le M Q^{o_t(1)}.                              \tag{4}
\]
指数损失对区间、允许的素数集、分母子族和 \(L\) 一致。下面核验原证明中依赖占据变量的各处。

1. 对已固定的素数标签 \(z_B\)，原稿以长度 \(|I|\) 的区间上的 Fourier 分析矩阵证明条件平方和界
   \(\sum_{U\supseteq B}\mathbb E_{z_{U\setminus B}}|f_U|^2\preceq4M^2 4^{|B|}\)。
   这是次数二的 SOS。原文先将各系数展开成 \(2^{|B|}\) 个算术级数上的分析向量。每个分析算子的 Gram 范数上界给出一个正半定二次型，各输入 \(|f(n)|^2\preceq M^2\)。最后用 \(\|\sum_{J}v_J\|^2\le 2^{|B|}\sum_J\|v_J\|^2\) 的 Gram 分解，得到同一个常数。完整子族的子和亦可用此界，因为各遗漏项均是平方。
2. 展开 \(\mathbb E_z(\sum_U|f_U|^2)^t\)。固定前 \(t-1\) 个支持及其标签，将条件平方和界乘以这些支持的 \(\prod|f_U|^2\)。乘子是 SOS，故总次数至多 \(2t\)。记 \(k=\max\{|U|:\prod_{p\in U}p\le Q\}\)。原文分组的计数仅涉及标签，照原稿所得 \((2M)^{2t}4^{kt}2^{kt(t-1)/2}\) 仍是这个平方函数矩的上界。[条件平方和与平方函数矩](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/lifts.tex#L91-L220)
3. 对支持大小 \(j\le k\) 固定一种给素数分配 \(j\) 种颜色的着色，仅保留每色取一项的支持。原文的双样本差 \(a_I\) 仍是**实**的一次式，\(I=(i_1,\ldots,i_j)\) 按颜色列出素数，未保留的系数置零。这里使用实性是因为每个完整精确分母的频率按共轭成对，原输入为实。独立符号的估计在多项式 SOS 意义下为
\[
   \mathbb E_{\epsilon}\Big(\sum_I a_I\prod_{h=1}^j
      \epsilon_{h,i_h}\Big)^{2t}
       \ \preceq\ ((2t-1)!!)^{j}\Big(\sum_I a_I^2\Big)^t .            \tag{5}
\]
   为证 (5)，一次把一个符号 \(\epsilon\) 换成实标准高斯 \(g\)。其余外部随机数固定时总式对该变量为 \(A+B\epsilon\)，\(A,B\) 均为占据一次式。高斯矩减符号矩只含非负系数乘 \(A^{2t-2u}B^{2u}\)，是次数 \(2t\) 的 SOS。对余下变量取平均、逐次替换不会增次。全高斯矩按各颜色作 Wick 配对后，有 \(((2t-1)!!)^{j}\) 种配对图。每项是 \(2t\) 份张量 \((a_I)\) 的闭合指标收缩，每个指标连接两份不同张量。

   将 \(2t\) 份张量分作两边各 \(t\) 份，在两边内部先收缩指标，得两个张量 \(U,V\)，闭合值为 \(\langle U,V\rangle\)。每加入一份张量时，一次收缩它通向已加入张量的全部指标。对这样的部分收缩，\(\|A\|_F^2\|B\|_F^2-\|\operatorname{contr}(A,B)\|_F^2\) 有 SOS 分解：固定两个自由多指标，把所收缩坐标视为一个指标，逐项使用实向量 Cauchy–Schwarz 的平方差恒等式，再求和。无公共指标时为等式。由此 \(\|U\|^2,\|V\|^2\preceq(\sum a_I^2)^t\)，中途只乘以平方范数。用 \(2\langle U,V\rangle\le\|U\|^2+\|V\|^2\) 得每份闭合值的次数 \(2t\) 上界，证毕。配对图的边数可增长，决定占据次数的是顶点数 \(2t\)。
4. 双样本差、交换对称化、着色平均分别是精确标签恒等式或 Jensen、Minkowski。上文的标量和向量半范数三角不等式适用于这些平均。特别是以 \(2^j\) 个带符号的 \((f_U)_U\) 之和表示 \((a_I)_I\) 时，直接使用向量半范数。于是可按原文以 \((2eK_{2t})^j\) 乘平方函数矩范数求和，\(K_{2t}=((2t-1)!!)^{1/(2t)}\)。因 \(k=O(\log Q/\log\log Q)\)，得到 (4)。固定素数块上的每个特定标签只损失该块大小的 \(1/(2t)\) 次幂，因为对每个标签的 \(L(g^{2t})\) 均非负。[差与着色恢复、固定标签成本](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/lifts.tex#L220-L370)

## 保留两槽的平方核以及其余槽的乘子

原稿的高分母衰减先将指定槽条件平均到其余槽，得固定标签空间间的算子 \(\mathcal T\)。在分母大于 \(R\) 的子空间，其 \(2\to2\) 范数至多为 \(R^{-\gamma}\)，\(\gamma=1/64\)，与占据变量无关。张量上恒等的伪 Gram 空间后范数不变，对一个一次槽和其余 \(d-1\) 槽的乘积用伪 Cauchy–Schwarz，再用 (2) 处理其余槽各重复两遍的 \(2(d-1)\) 个因子，得到
\[
  \left|\mathbb E_\nu L(\textstyle\prod_v g_v)\right|
      \le R^{-\gamma}\|g_{v_0}\|_{\Phi,2}
                  \prod_{v\ne v_0}\|g_v\|_{\Phi,2(d-1)} .
\]
各单槽范数采用其均匀边缘。这里仅为混合律相应块取真条件平均，未条件化占据变量。高分母截断的 \(N^{o(1)}\) 成本由 (4) 提供。[原文导子衰减引理](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/functional.tex#L271-L389)

在原文的好余类赋值上，按 \(N^\tau\) 个区间分割。二十四个循环槽都落同一区间的标签概率为 \(O(N^{-23\tau})\)，用 (2)、(4) 估计。其余赋值选一条上升的有向查询边，左右两端处于有序区间。其他 \(d-2\) 个槽先截至 \(T=N^\tau\)，误差为 \(O(N^{-\gamma\tau+o(1)})\)。展开这些槽后至多 \(O_d(T^{2(d-2)})\) 项。每项有一个由 \(d-2\) 个占据一次 Fourier 系数乘成的复多项式 \(W\)，标签相位均为已知常数。

每个系数 \(z=\sum a_nX_n\) 满足 \(\sum|a_n|\le M_0\)。有次数二的证书 \(|z|^2\preceq M_0^2\)：用加权 Cauchy–Schwarz 得 \(|z|^2\preceq(\sum |a_n|)\sum |a_n|X_n^2\)，再用布尔关系。逐因子望远镜，并用平方的乘积仍是 SOS，得到 \(|W|^2\preceq M_0^{2(d-2)}\)，次数 \(2(d-2)\)。真实有序平方核与模型核之差的离散卷积范数为 \(O(H^{-1/3})\)，其中 \(H=N^{\beta/2}\)，\(\beta=10^{-5}\)。将 \(W\) 全放到左半的 Gram 向量 \([WX_x]\)，右半用 \([X_y]\)。它们的次数至多 \(d-1\) 和一。真实核各项因 \(X_xX_y=0\) 消失，而
\[
      L(|W X_x|^2)\le M_0^{2(d-2)}L(X_x)\le M_0^{2(d-2)}
\]
由乘以 \(X_x^2\) 的同一次数预算得到。故对模型核使用 Hilbert 值卷积范数，仅比原文增加固定因子 \(M_0^{d-2}\)。同理，两端剩余分母 \(>H\) 的尾部，用 Parseval、\(|\mathfrak g(\xi)|\le q(\xi)^{-1/3}\) 和伪 Cauchy–Schwarz，左边的 \(W\) 仍只增加该固定因子。具体地，\(|W|^2|\widehat g_1(\xi)|^2\preceq M_0^{2(d-2)}|\widehat g_1(\xi)|^2\)，其次数也是 \(2(d-1)\)。[真实平方核的模型与范数界](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/kernel.tex#L104-L134) · [有序查询的截断与平方核配对](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/contraction.tex#L138-L308)

该项涉及的素数分母之积 \(R\le T^{d-2}\)，选定标签后的核模数 \(M_0R\le N^\beta\)。受限区间的长度、标签固定成本和 Fourier 转换因子均为实数，与 \(L\) 无关。上述三类误差相加，按原稿的 \(\tau,\sigma_0=\gamma\tau/4\) 给出同一 \(O(N^{-\sigma_0})\) 好赋值总误差。具体三项为 \(N^{-23\tau+o(1)},N^{-\gamma\tau+o(1)},N^{-\beta/6+(3d+2)\tau+o(1)}\)。这一步并未把两个真实点集的标量平方核不等式直接施加给伪边缘的乘积。

## 保持固定阶数的短尺度递推

记 \(\mathcal Y_r(N)=\max_L Y_L(N)\)，其中 \(L\) 遍历同一 \(r\) 阶松弛。给定固定标签块 \(B\)，令 \(q_B\) 为对应素数之积，\(D=M_0q_B,\ n_B=\lceil N/D^2\rceil\)。短尺度上的占据变量 \(X'_u\) 代入为 \(X_{D^2(u-1)+j}\)；越过 \(N\) 的位置代入零。该代入保持次数、布尔关系，以及 \(|u-v|=h^2\) 时的边关系，因原差为 \((Dh)^2\)。所以每条子数列都给出可行的 **同阶** \(L'\)。这个操作不会随递归深度扣减阶数。

在 \(q_B\le N^\tau\) 时，两次移除高分母的误差分别为 \(O_\epsilon(H^{-\gamma}q_BN^\epsilon)\) 与 \(O_\epsilon(H^{-\gamma}n_B^\epsilon)\)，由 (4) 及导子衰减得到。短数列 Fourier 提升之间的仿射平均是一次式的精确恒等式。对伪期望之后的参考半范数用三角不等式与坐标平均收缩，得到原文的混合短尺度界
\[
   |\mathcal Z^L_{\rm mixed}|
       \le (D^2n_B/N)^d\,\mathcal Y_r(n_B)+O(N^{-\sigma_0}).
\]
需要取最大值的是这些子数列推送下的数值泛函；无需将某个真实集合的极值上界假设为低次多项式证书。[逐条数列的坐标和补零](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/transfer.tex#L239-L288) · [半范数平均与短尺度上界](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/transfer.tex#L298-L395)

剩下的容斥、好标签选择及例外块计数只对外部标签测度操作。大例外块的混合 \(d\) 槽平均以 (2)、(4) 有界，乘上原有的例外质量。小例外块按刚证的短尺度界估计。记原文的好赋值概率为 \(\rho>0\)，例外块质量为 \(\eta_B\)，则有
\[
 \mathcal Y_r(N)\le C_1N^{-\sigma_0}
 +(1+u_N)\left((1-\rho)\mathcal Y_r(n_\varnothing)
   +\rho\sum_{\varnothing\ne B,\ q_B\le N^\tau}\eta_B\mathcal Y_r(n_B)\right),
 \quad u_N=(1+M_0^2N^{2\tau-1})^d-1=o(1).                           \tag{6}
\]
原文确定的 \(0<a_0<\sigma_0\) 满足 \(\sum_{B\ne\varnothing}\eta_Bq_B^{2a_0}\le1/4\) 以及 \(M_0^{2a_0}(1-\rho+\rho/4)<1\)。每个 \(n_B<N\) 且 \(n_B^{-a_0}\le N^{-a_0}(M_0q_B)^{2a_0}\)，所以 (6) 经强归纳给出 \(\mathcal Y_r(N)\ll N^{-a_0}\)。有限基例无困难：合法矩的对角条目介于零与一，Gram Cauchy–Schwarz 给任一可用单项式矩绝对值至多一。可行域因此紧，且固定 \(N\) 的泛函连续有界。最后由 (3) 得 (1)。[递推与例外质量](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/induction.tex#L39-L197) · [正指数的选取和归纳收缩](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/induction.tex#L201-L296)

## 证书的含义与尚缺的阶数降低

每个有限 \(N\) 还存在真正的次数至多 \(2r\) 实 SOS 对偶证书。先用布尔及边关系将行化为 \(|S|\le r\) 的独立单项式 \(X_S\)。在所有真实独立集上给正概率的分布使此 Gram 矩阵严格正定：这些单项式在独立集赋值上的取值矩阵，限制到大小至多 \(r\) 的独立集即为按包含关系排列的可逆三角阵。被消去的矩阵行在商环中为零或已有重复代表。因此在该面上原始 SDP 严格可行，目标有界，有限维 SDP 强对偶给出达到最优值的对偶 Gram 证书。将非负常数差加回去，即得 (1) 所用上界的证书。这是证书存在证明，本稿未枚举如此巨大的 Gram 矩阵，也未作 Lean 形式化。

在原证明的移植中，真正需要的最大行次数来自导子衰减时其余 \(d-1\) 个槽乘积的范数，以及有序平方核左端可能携带的 \(d-2\) 个系数。这里没有给这些步骤所需阶数的必要性下界。用较小的槽阵列重建同一结论，或把所得上指数压到真实小尺度的下极限，仍需额外论证。[72 槽原法与六次算子的可移植部分](degree-six-actual-square-kernel.md)
