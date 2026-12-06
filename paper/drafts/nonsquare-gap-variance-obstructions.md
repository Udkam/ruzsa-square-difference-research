# 真实近极值集的非平方短差方差下界

设 \(I_N=\{0,\ldots,N-1\}\)，\(D(N)\) 为其中无正平方差集的最大
点数。对无平方差集 \(A\subset I_N\)，记 \(M=|A|\) 及
\[
 m_A(d)=\#\{(x,y)\in A^2:y-x=d\},\qquad
 \psi_U(d)=e^{-\pi(d/U)^2}.
\]
令 \(g_J\) 为按质量一归一化、宽度 \(J\) 的整数高斯，记
\[
 V_{U,J}^{\rm ns}(A)
 =\sum_{\substack{d\in\mathbb Z,\ d\ne0\\|d|\ \mathrm{非平方}}}
       \psi_U(d)\bigl(m_A(d)-(m_A*g_J)(d)\bigr)^2 .
\]
短尺度负主弧的反推可以使用平滑后的实际差形状作为背景。
这里检验仅凭真实无平方差性、纪录容量估计以及近极值点数，
能将类似的差方差压到多低。[联合负主弧与实际差形状平滑](short-scale-large-sieve-for-square-peak-pairs.md)

## 单余类上的方差下界

设 \(A\) 位于一个模 \(q\) 的余类中，其中 \(4\le q\le J\le U\le N\)。
如果 \(MU/N\) 大于一个绝对常数，则
\[
                 V_{U,J}^{\rm ns}(A)\gg qM^4 U/N^2 .             \tag{1}
\]
事实上，把 \(I_N\) 用长至多 \(\lfloor U/2\rfloor\) 的子区间分划，
在所需 \(O(N/U)\) 个区间上用 Cauchy–Schwarz，得到
\[
 S_A(U):=\sum_d\psi_U(d)m_A(d)\gg M^2 U/N.
\]
对 \(U'=\sqrt{U^2+J^2}\)，实轴 Fourier 算式
\[
 \frac{S_A(U)}{U}
 =\int_{\mathbb R}e^{-\pi U^2\theta^2}
             \left|\sum_{x\in A}e^{2\pi i x\theta}\right|^2d\theta
\]
给 \(S_A(U')\le(U'/U)S_A(U)\le\sqrt2\,S_A(U)\)。

若 \(q\mid t\)，在 \(e=d-t\) 上配方，线性平移量记作 \(b\)，则
\[
 \sum_{q\mid d}\psi_U(d)g_J(d-t)
  =\frac{\psi_{U'}(t)}{Z_J}
       \sum_{e\in q\mathbb Z}e^{-\pi(e-b)^2/(UJ/U')^2}
  \le \left(\frac1J+\frac1q\right)\psi_{U'}(t),
\]
其中 \(Z_J=\sum_{e\in\mathbb Z}e^{-\pi(e/J)^2}\ge J\) 由高斯
Poisson 公式得出。最后一步可对高斯的层集作积分。每个一维区间
中步长 \(q\) 的格点数至多为区间长度除以 \(q\) 再加一。
由于 \(m_A\) 只支撑于 \(q\mathbb Z\)，平滑后保留在该格点上的
\(\psi_U\) 加权总质量至多 \(2\sqrt2\,S_A(U)/q\)。
因此在 \(q\mathbb Z\) 上，\(m_A-m_A*g_J\) 的有符号加权总和
至少为 \((1-2\sqrt2/q)S_A(U)\)。

除去 \(d=0\) 的损失至多 \(M\)。每个非零正或负平方位置
上的实际 \(m_A(d)=0\)，因此除去它们只会提高上述有符号和。
同理，若需要把剩余位置限制在 \(|d|<N\)，除去其余位置也只会
增加有符号和。由于 \(MU/N\) 足够大，剩余和仍为
\(\gg M^2U/N\)。对剩余位置作带 \(\psi_U\) 的 Cauchy–Schwarz，
用 \(\sum_{q\mid d}\psi_U(d)\le1+U/q\ll U/q\)，即得 (1)。

## 固定比例与保指数的真实例子

取 \(B\) 为 \(I_{\lfloor N/4\rfloor}\) 上的任意精确极值集，
令 \(A=4B\)。平方伸缩保持无平方差性，且分割原区间成至多
八段给 \(|A|\ge D(N)/8\)。当 \(N\) 是 \(D(N)/N^\beta\)
的左纪录时，原纪录比较因此对这个 \(A\) 仍成立，只把常数由
一放宽至八。对 \(\beta>3/4\)、固定 \(h<1/2\)，上述
\(MU/N\) 条件在 \(N^{1-h}\le U\le N\) 上一致成立。
在 \(4\le J\le U\) 上，此例均有
\(V_{U,J}^{\rm ns}(A)\gg M^4U/N^2\)。
令 \(U=N/K\)，这已经达到 \(M^4/(NT)\) 的阈值，只要
分母数 \(T\) 至少与 \(K\) 同量级。

若希望增强单余类效应，可取任意 \(q\ge4\) 的平方自由整数，
\(q^2\le N/2\)，将 \(B\) 改为 \(I_{\lfloor N/q^2\rfloor}\)
的精确极值集，置
\[
                A=q^2 B+q\{0,\ldots,q-1\}.
\]
两个不同低位之差被平方自由的 \(q\) 整除而不被 \(q^2\) 整除，
因此此差不能是平方。同一个低位的真实差约去平方 \(q^2\)
后回到 \(B\)。各行互不相交，所以
\[
              |A|=qD(\lfloor N/q^2\rfloor)\ge D(N)/(2q).
\]
若 \(q=N^{o(1)}\)，此法在任一上峰上保住原点数指数。
在 \(q\le J\le U\) 的主弧相关范围，式 (1) 给
\(V_{U,J}^{\rm ns}(A)\gg qM^4/(NK)\)，所以直接覆盖到
\(qT\) 与 \(K\) 同量级的条件。这一行构造与模平方保护已有
独立的整数核验。[行构造和整数平方排除](planting-rows-near-a-peak.md)

## 在每一份指定精确解附近保留方差

从任一精确极值集 \(E_0\subset I_N\) 出发，取可任意缓慢趋于
无穷的平方自由数 \(q\)，例如奇素数的初始乘积，要求
\(q=N^{o(1)}\)、\(q\le J\)。已有的植入平均给一个
\(A_*\subset E_0\)，删点至多 \(\rho_qD(N)=o(D(N))\)，并允许
植入一份同余类的行集合
\[
             F=t+q^2B+q\{0,\ldots,q-1\},\qquad
             |F|\ge D(N)/(2q).
\]
其中 \(\rho_q\le 2\prod_{p\mid q}(p+1)/(2p)\to0\)。
保留旧点与 \(F\) 之间无平方差且无重合。对任意
\(R\subseteq F\)，\(A_*\cup R\) 仍为真实合法集，和原精确解的
对称差不超过 \(2\rho_qD(N)\)。[一次删点后植入任意完整行](planting-rows-near-a-peak.md#一次删点可以容纳事后指定的所有行)

不需要假设旧背景与植入行的方差同向。独立地以概率 \(1/2\)
保留每个 \(F\) 中的点，所得随机 \(R\) 满足逐差的恒等式
\[
 m_{A_*\cup F}-2\mathbb E m_{A_*\cup R}+m_{A_*}
                  =\tfrac12(m_F-|F|\mathbf1_{\{0\}}).
                                                               \tag{2}
\]
原有点与每个新增点之间的混合项按概率 \(1/2\) 计入，因而抵消。
不同新增点的共同出现概率为 \(1/4\)，对角则是 \(1/2\)。

将线性泛函
\[
 \mathcal L(f)=\sum_{\substack{q\mid d,\ d\neq0\\|d|\ \mathrm{非平方}}}
                      \psi_U(d)(f-f*g_J)(d)
\]
施于 (2)。式 (1) 的证明给 \(\mathcal L(m_F)\gg |F|^2U/N\)。
在 \(\mathcal L\) 所计位置，移去 \(|F|\mathbf1_{\{0\}}\)
只会增加右边，因为平滑去掉了一个非负贡献。
所以存在某个合法选择 \(A_*\cup R\)（允许 \(R=\varnothing,F\)），
使 \(|\mathcal L(m_{A_*\cup R})|\gg |F|^2U/N\)。
再用同一 Cauchy–Schwarz 得
\[
            V_{U,J}^{\rm ns}(A_*\cup R)
                   \gg q |F|^4 U/N^2
                   \gg \frac{D(N)^4 U}{q^3 N^2}.                 \tag{3}
\]
这对所选 \(U,J\) 有效，\(R\) 可以随它们变化。若要求相对
删改量趋零，\(q\) 仍可任选足够慢的增长速度。特别是在
\(T/(q^3K)\to\infty\) 时，(3) 的方差可以超过
\(M^4/(NT)\) 阈值，且 \(M=(1-o(1))D(N)\)。
任一真纪录上的这些近极值集满足固定常数的纪录容量比较。

以上反例约束的是未按分子与分母符号做投影的短差方差。
余类造成的方差信号可以落入已有的受保护主弧。因此这些例子
没有指定哪一段真正的负主弧获得相应质量。对未经修改的精确
极值集仍需更细的结构估计。

## 扣除多组已知周期造成的波动

可以同时从差分背景中扣除多个周期的数据，而无需用这些周期
的最小公倍数选定一个步长。对给定 \(Q\ge2\)，取有限个周期
\(R_i\le R_*\)，其个数至多 \(N^C\)。令 \(g_i\) 为支撑在
\(R_i\mathbb Z\) 上、宽度 \(R_i Q\log N\) 的质量一离散高斯。
定义圆周乘子
\[
                 B(\theta)=1-\prod_i(1-\widehat g_i(\theta)).
\]
Poisson 求和给 \(0\le\widehat g_i\le1\)，故 \(0\le B\le1\)。
若 \(q\mid R_i\) 对某个 \(i\) 成立，\(B(a/q)=1\)。
将差分背景 \(b_A\) 定义为 \(B|\widehat{\mathbf1_A}|^2\) 的
Fourier 系数。这个定义保留所有这些中心的差分谱，
且 \(|b_A(d)|\le M\) 对每个 \(d\) 成立。

设 \(q\in[Q,2Q)\)，\((a,q)=1\)，且 \(q\) 不整除任何 \(R_i\)。
在 \(a/q\) 附近宽 \(1/(8R_*Q)\) 的邻域，
\(\|R_i\theta\|\ge1/(4Q)\)。离散高斯 Fourier 式给
\(B(\theta)\le\sum_i\widehat g_i(\theta)\ll e^{-c\log^2 N}\)。
如果 \(U\ge R_* Q\log N\)，乘物理窗 \(\psi_U(d)\) 就是在
圆周上与宽 \(1/U\) 的质量一高斯卷积。因此
\[
          |\widehat{\psi_U b_A}(a/q)|\ll M^2 e^{-c'\log^2 N}.
\]
这对所选周期及余下分母一致。将其代回共同小尺度的大筛证明，
可用 \(\sum_{d\ne0}\psi_U(d)|m_A(d)-b_A(d)|^2\)
控制这些分母的联合负主弧，背景误差为超多项式小量。
对角的费用仍为 \(O(M)\)。这里方差使用所有非零距离。
[原联合负主弧及平滑背景估计](short-scale-large-sieve-for-square-peak-pairs.md)

## 仅删点仍可在指定频率附近产生非平方差方差

固定 \(\beta>3/4\)、\(h<1/2\)，取任意真实无平方差集 \(A\)
且 \(M=|A|\ge N^\beta\)。令 \(\varepsilon=(\log N)^{-1}\)。
对每个所选圆周频率 \(\theta_0\)，可只删除至多
\(\lceil\varepsilon M\rceil\) 个点得到 \(A'\)，同时有
\[
 \left|\widehat{\mathbf1_{A'}}(\theta)\right|\gg \varepsilon M
           \quad\left(\|\theta-\theta_0\|\le c\varepsilon/N\right).
 \tag{4}
\]
若原频率处已满足所需下界，可保持原集。否则将各
\(e(\theta_0 x)\) 分到宽 \(\pi/3\) 的六个扇区。取最大扇区中的
\(\lceil\varepsilon M\rceil\) 个点删除。被删向量和在扇区中心
方向上的实投影至少为 \(\sqrt3\,\lceil\varepsilon M\rceil/2\)。
与原向量和用反三角不等式比较，再用指数和的导数上界
\(2\pi MN\)，即得 (4)。

对任意实偶乘子 \(0\le B\le1\)，设 \(b_{A'}\) 是
\(B|\widehat{\mathbf1_{A'}}|^2\) 的 Fourier 系数。若 \(B\le1/2\)
在 (4) 的邻域成立，则对每个 \(N^{1-h}\le U\le N\)，有
\[
 \sum_{\substack{d\ne0\\|d|\ \mathrm{非平方}}}
       \psi_U(d)|m_{A'}(d)-b_{A'}(d)|^2
      \gg (\log N)^{-6}M^4U/N^2.                         \tag{5}
\]
证明时先对所有 \(d\) 用 \(\psi_U(d)e(\theta_0d)\) 检验差。
其 Fourier 表达是圆周高斯卷积
\[
 \int_{\mathbb T}\widehat{\psi_U}(\theta-\theta_0)\,
       |\widehat{\mathbf1_{A'}}(\theta)|^2(1-B(\theta))\,d\theta .
\]
被积函数非负，(4) 的邻域内 \(\widehat{\psi_U}\gg U\)，故积分
至少为 \(c\varepsilon^3M^2 U/N\)。去掉对角只损失 \(O(M)\)。
平方距离的实际 \(m_{A'}(d)\) 为零，其他背景系数绝对值至多
\(M\)，故去掉平方距离最多损失 \(O(M\sqrt U)\)。
因为 \(M\sqrt U/N\ge N^{\beta-(1+h)/2}\)，这些损失比刚才的
下界小一个固定幂。最后用 \(\sum_d\psi_U(d)=O(U)\) 及
Cauchy–Schwarz，得到 (5)。

对普通宽度 \(J\) 的高斯平滑，\(J\|\theta_0\|\) 大于一个
绝对常数便可应用 (5)。对前一节的多周期背景，可选择
\(\theta_0=a/q\)，其中 \(q\asymp Q\) 且不整除任何 \(R_i\)。
在 \(U\ge R_*Q\log N\) 的同时该邻域同样满足 \(B\le1/2\)。
因此即使扣除这些预先指定的周期，仍可从任一精确极值集只删去
趋零比例的点，使未投影的方差超过 \(M^4/(NT)\) 的门槛，
例如 \(T/K\) 比 \((\log N)^6\) 大一个趋于无穷的因子时。
结论只约束这样的方差估计。所得短弧信号可以集中在一个
有理分母，尚不能用来声称已经构造了必需的整批负弧贡献。

在四个宽度 \(256,512,1024,2048\) 的真实整数样本上作了 16 次
删点操作，分别核对了 48 个短相位窗口、96 个受保护中心及
16 个离散 Fourier 卷积恒等式。有限核对使用圆周高斯的数值
离散化。非平方距离上的渐近下界由 (4)–(5) 给出。
