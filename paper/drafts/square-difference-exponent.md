# 无平方差集合的增长指数

主稿文献截止 2026-11-23。Ruzsa 令 $D(N)$ 表示 $\{1,\ldots,N\}$ 中无非零平方差集合的最大基数，并在 1984 年论文第 4 节问 $\log D(N)/\log N$ 是否收敛。本文用平移等价的区间 $[0,N)\cap\mathbb Z$。截至 11 月 26 日补充检索，原问题仍待解决。[Ruzsa，第 208 页](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4) [Tao 问题索引](https://teorth.github.io/optimizationproblems/constants/4b.html) [11 月 26 日新文献与迁移检验](recent-ai-methods-2026-11-26.md)

## 全局复盘：哪些结论能区分峰值和低谷

在只用三进和七进非对称轴的相容周期模型中，同一时刻活动的行在两个数位投影上须反向同构。将该约束和全体行的传递锦标赛约束结合，严格给出 \(0.749335977\ldots\) 的上界，允许各行使用不同深度。任意对称轴不能只用半正定正交性来延长这一步：相同双轴活动图的单位向量权重可以超过真活动行数，且差距可反复张量。真实近峰构造还表明，两轴各自的正向点对即使在每个宏观切口都很多，也可以没有共同远距正向点对。[纯三七轴权重](ternary-septenary-depth-kraft-budget.md) · [半正定重叠差距](psd-gap-for-two-axis-active-overlap.md) · [宏观切口的反向例](two-local-directions-at-every-macroscopic-cut.md)

有向时间核把行之间的空间次序直接放进 Fourier 扇区论证。只准一枚固定的非对称素数任意深，另可任意混用模四余一素数时，实际有序周期的临界递推指数严格受 \(3/4\) 上界约束，深二进也包含在内。可调核还给深 \(2,3\) 和任意对称轴的模型一个显式上界 \(4/5\)。因此，继续尝试从真峰值提取周期证书时，需要同时理解多个深非对称轴怎样分担模平方冲突。[单深轴与两轴幅角预算](one-deep-asymmetric-axis-and-time-kernel.md)

固定幂步长的全尺度提取还有一条正向核预算。允许每行使用不同奇素数幂，若模四余三的公共证书深度很小、二进部分也浅，那么任意深的模四余一素数仍不能把相容行权重推过 \(3/4\) 的幂指数。证明用带方向的正规 Paley 核，按实际次序二分控制反对称项。真纪录上的小例表明变周期确可超过同一最小平方步长下的固定周期分数，但所用步长超过原区间。还可在共同的 \(CN^3\) 扩张宽度内检验实际凸包允许位置，据此确认全尺度相容性。[有序权重障碍](ordered-paley-budget-for-private-prime-powers.md) · [变周期有限优势](witness-compression-and-variable-period-gain-at-a-record.md) · [放大根证书](root-window-extraction-and-rough-period-guards.md)

多倍率压缩的共同边可由两个真实平方根作因式分解，在远距上完全互斥。真实近峰构造表明，这种互斥仍允许每个固定倍率出现自己的一族长平方数列，导致逐倍率的固定幂保留损失。在真实纪录 \(N=73\) 的全部精确极值上，固定中间切片也都出现同一个新平方路径，8 份切片甚至超过压缩区间的真容量。后者给出了精确极值上的有限障碍，远未能排除在大尺度上选择其他切片或倍率。[互斥倍率与保留损失](square-root-separation-between-middle-compressions.md) · [全部真极值的有限障碍](root-migration-under-row-permutations-at-a-true-record.md)

固定中间数字后，可在真实模安全低位类上压缩掉这个块，得到一个长度 \(M\lceil N/(MB)\rceil\) 的无平方差区间。由此在真纪录处可以单独检测低谷块与其外部的互信息，低位费用按实际切片的模安全占位收费。删块反例说明这个费用在任意合法集上可以达到固定幂。另一方面，真极值的两个平方换点分量即使可独立实施，也可能分别提高互信息、联合降低互信息，故贪心选分量无法代替真极值结构。[中间数字压缩](middle-digit-compression-and-local-information.md) · [交换分量的有限反例](strict-local-minima-for-digit-cut-information.md)

固定单素数幂的深模检验有另一条边界。即使限制于真实精确极值和实际远距点对，通过任意深模平方检验仍允许大量在整个宿主内都无可用整数根的差。估计可细化到一个真实远距矩形的可见根阈值，说明只保留深模冲突数会混入根空间完全不同的点对。[深模根缺失](root-free-far-conflicts-in-deep-prime-power-rows.md)

真左纪录能把假定的指数间隙定位到一块给定低谷长度的数字。若 \(a<b\)，在给定低谷 \(B\) 后可选一个足够远的真左纪录，使无论该块放在哪里，它两端跨切口的互信息之和都至少为 \((b-a-o(1))\log B\)。因此在这一列实际极值中找出任意一对低信息切口，就能推得指数收敛。指数近极值的数字标签构造表明，仅靠点数增长阶不能保证指定切口的信息量小。[任意低谷块的截面与信息预算](hidden-state-budgets-for-square-peak-compactness.md)

预选一个物理小窗后，可用窗内占位奖励选到损失 \(o(D(N))\) 的同一宿主，让所有真实合法的小窗输入在任意 \(O(D(H))\) 个窗外右标签禁用后仍有只缺 \(o(D(H))\) 的匹配。跨相位的联合流需要计入不同输入共用的真实右标签。按行观察模冲突时，短距冲突可以集中在小窗中一次修复，剩余需要约束的是超过指定物理距离的冲突。[小窗匹配](prefix-weighted-variational-hall-budget.md) · [共同邻点与相位反例](displacement-routing-with-physical-gates.md) · [远距冲突与修复](long-conflict-localization-and-endpoint-repair.md)

有序变周期递推现可直接从整数区间得到，并在临界指数给出统一放大。在趋近上指数的真实左纪录上，若分位截取满足行占位、模数和保留质量条件，且实际模平方冲突至多 \(SM_{\min}N^{o(1)}\)，就能以多种周期的有序分支逼近上指数。反向检验用真平方窗容量在物理二分的各层求和，对任意实际位置得到不带对数损失的有序 CRT 估计。由此逐次扩大共享素因子，证明若全部分支模数只用 \(N^\eta\) 以上的素数，任何满足该占位条件且保留 \(D(N)N^{-o(1)}\) 点的分组仍有固定比例实际模平方冲突。分位区间的具体安排无法补足这一固定幂缺口。[有序变周期判据](ordered-variable-period-renewal-and-quantile-cuts.md) · [不同大素数模数的冲突下界](ordered-square-conflicts-on-common-radicals.md)

在匹配路线中，按根符号分组后先相加同组负载，只支付 \(2^{-s}\) 的匹配因子。固定比例真实翼允许用平方补全界排除平方丰满分母及中档一次素因子较少的分母。真实合法集的混合点对分布表明，仅逐模上界、差的合法性和 Fourier 非负性还允许剩余分母主导。另一方面，共同附加模数可以主动缩短两个相对翼的目标窗口；两侧分别有紧 Hall 阻断的相位可能没有共同紧切口。要继续，必须保留同一个真实宿主的更多信息，例如根和、目标所在平方纤维与随相位切口的联合限制。[根符号筛](root-sign-filters-for-heavy-fibre-matching.md) · [分母与小窗](sparse-denominator-sectors-and-matched-square-substrates.md) · [混合反例](mixtures-obstruct-residue-capacity-control-of-divisor-energy.md) · [相位 Hall 例](forced-backward-matching-loss-on-true-square-hosts.md)

同一相位下两个标签共用真实平方目标时，限制统一根类会使两根之和整除商标签差。逐个根和用较小的真窗口容量 \(D(U)\) 计费，再对所有相位的边负载作 Cauchy–Schwarz。在有重纤维时，平均可用逆向匹配数除以 \(D(N)/p^2\) 从下方控制原中点容量比除以一张指定范围的约数表。这给出一项直接可核验的定量目标，缺口是平均匹配上界、约数表控制和重纤维的存在性。另一方面，每份真极值在宽完整相位表上都有大量不交的高复用长边，仅限制整体可用矩阵质量不足以补上这一步。[联合匹配的中点接口](aggregate-matchings-in-a-heavy-square-fibre.md) · [复用矩阵界与真极值反检验](many-disjoint-high-reuse-pairs-near-true-square-extremizers.md)

即使在真平台上加入全局二阶半正定和单点条件后对多整层的全部加权容量约束，平方频率核仍允许固定幂的基数虚高。单独保留空间位置与同余类的完整联合分布，也可在指数级近最优的精度下逐格指定。两项反检验区分了条件二阶信息、联合边际与实际整份集合的精确最大性。[全局二阶半正定证书](plateau-semidefinite-conditioned-layer-gaps.md) · [联合轮廓](joint-continuum-profinite-profiles.md)

固定总平移为正平方 \(T\)，任意两层真匹配复合的一个始末标签对，至多被 \(6\tau(|c+T-a|)D(U)\) 个平方步长相位重用。总量 \(4^m\) 的对角返回更只有 \(2mD(U)\) 次，圆周上的互逆不能提升到真实整数。取二次平移族另有统一的有向路径长短预算。即使更换为一般的定向相位表，以每个点对的最大重复数收费仍至多得到平方根量级的有效平移数，这个障碍可以保留在真实近极值宿主中。[互补相位复合](complementary-shift-compositions-and-square-step-capacity.md) · [二次有向预算](quadratic-shift-budgets-for-directed-residue-paths.md)

真实平台上，各层对虽都有完美匹配，任意共同标号或随机联合分布的平均一致比例仍可趋零，分数团覆盖也损失固定幂。反向推理同样失败，在真正的五层平移族上逐一省去任意一层都看不见容量增长，完整五层却达到较大区间真容量。接下来若以全层代替局部匹配，需要保留实际共同独立集的制约。[平台层的共同耦合](incoherent-permutations-on-square-capacity-plateaus.md) · [真子族与完整五层](proper-subfamilies-of-true-translated-extremizers.md)

在完整区间中，任意多份精确极值集的并图允许逐连通分量重组，保持精确最大。模平方占位的均值和同时偏差可由真实分量的方差控制，因而把高占位必须存在的假设化为共同小根表或大分量两种结构。允许删点时，实际长平方边匹配可以支付分隔费用。单条满纤维可通过整体平移只支付边界损失，但是多条各自可精确放置的满纤维可能不共用宿主，真实 \(I_{64}\) 已同时出现两个结论。[多份精确重组](mixing-exact-square-extremizers-across-components.md) · [双份强占位](strong-square-root-marks-and-exact-host-separators.md) · [强制满纤维](conditional-completions-of-saturated-square-fibres.md)

假设振荡所需的全部失败宽度可以放到同时成立的真实容量平台，容量比只差 \(1+o(1)\)。每个端点上的精确极值于是对所有亚幂模相位拥有完美平移匹配。用有向模分组后，真实同组下降路径给出任意组子族的跨组匹配预算，强于独立逐切口估计。仍需用真实小尺度容量限制路径覆盖或跨组匹配，或直接产生一档乘法比较。[搬运到共同平台](dyadic-crossings-on-common-capacity-plateaus.md) · [定向路径覆盖](directed-class-path-covers-at-exact-square-shifts.md)

在严格对数接触上，互素根的去重 \(k\) 阶矩支付 \(k(k-1)\) 量级的曲率亏损。取随尺度增长的 \(k\)，在一个亚幂占位阈值以上，例外素数只剩 \(Q^{o(1)}\) 个。固定正阈值时，全部例外整数根也只剩 \(Q^{o(1)}\) 个，聚集在有限个代表根的低高度有理倍数中。非均匀根分布可以用最大原子控制，锚点自选步长则给出条件信息下界。该方向的反检验是真实单根集合的归一化占位等于一，同时所有同量级互素根均有固定幂损失。它以真极值种子构造，并保留外层容量指数。微小改动还可以补齐其全部允许的短带标签差，仍保留孤立根现象。[去重矩与单根构造](distinct-root-occupancy-at-log-contacts.md) · [自选根的信息代价](information-cost-of-adaptive-square-roots.md) · [短差补全](labelled-difference-completion-on-exceptional-square-fibres.md)

决定是否收敛，只需在允许例外的上指数中心各找一档短宽度。例外中心按 \(1/\lfloor j^{1-\kappa}\rfloor\) 计价，或者允许好中心密度为零而其间隙受定量约束。反过来，假设振荡，每次晚期跨谷都必须经过一批付出固定加权费用的中心，其中所有允许宽度的跨尺度比较同时失败。在那些中心，每档宽度都有统一的例外素数常数上界，最宽一档上全部例外整数根至多 \(Q^{1/2+o(1)}\) 个。下一步的实质是利用完整最大性排除这类中心，或构造绕开大占位根的跨尺度比较。[单档跨谷判据](one-width-crossings-through-sparse-exceptional-centers.md) · [跨谷中的高占位根](sparse-root-occupancy-along-dyadic-crossings.md)

若真指数振荡，在真低谷之前最大化 \(\log_2 D(2^j)-\beta j-\psi(j)\) 能选出靠近上指数的严格凹接触。在同一接触上所有收缩宽度均有可比较的正缺损，且前向尺度容量受同一线性斜率控制。利用这一局部上界和增长阶数的素数矩，对任何同一真集合的均匀素数步长占位取得固定幂损失。剩下的是从特殊自选步长或完整最大性排除这些凹接触。二进路径的局部菜单判据可以容许稀疏坏中心，而对受限真整数族，全部平方窗口固定点和统一放大仍能与平方量级振荡缺损共存。[严格对数接触与素数计数](strict-log-capacity-contacts-at-shrinking-widths.md) · [整数菜单判据](dyadic-site-occupation-and-local-midpoint-menus.md) · [真实受限容量反例](prescribed-smooth-capacity-under-all-square-window-bounds.md)

真实上指数峰值的宽 \(p\) 标签条带，即使只在原物理切口合法，也必须在中心商层频带外合计承担 \(D(N)^2/(pN)\) 量级负谱。任意真宿主可作趋零比例删点并保住循环矩，同时使具体模 \(5\) 负带承担同量级至多对数损失的份量。高矩存在性若成立，可以先局部化到亚幂窄角区间并去掉进位，再保留这种负带。原题另有只用较窄相对对数尺度的充分条件，只需在每个晚期上指数带找到一组关于 \(n\) 的对称 dyadic 长度并证明常数乘法比较。[真实条带远负谱](negative-height-spectrum-of-legal-prime-strips.md) · [负带删点稳定性](planting-height-frequency-bias-in-true-cyclic-witnesses.md) · [无进位局部化](angular-localization-of-cyclic-square-witnesses.md) · [收缩宽度判据](shrinking-width-midpoint-crossing-budget.md)

针对孤立高矩三轴，固定小模数可将三族真实方向行和中心分隔，将纯行支持的三次损失压成 \(P D(U)/D(L)\) 量级；这也达到该模型及相应点数范围内的 Finner 界，仍有固定幂亏损。另一方面，可整体删去两种进位都冲突的格对而保住亚幂联合矩。平均其余实际相位仍留下固定负量，甚至各相位共用同一负二次型见证，所以要估计真占位在非零商层频率的相关。更全局地，自适应中点判据只需保留一个宽度公共分量并对上指数带控制可积误差；完全不给公共分量可被真实前缀振荡反例排除。[真实方向行](guarded-row-construction-for-cyclic-fibres.md) · [双进位冲突修补](sparse-carry-independent-conflicts-in-crt-boxes.md) · [真实相位负谱](negative-spectrum-under-crt-cut-rotations.md) · [自适应中点判据](adaptive-midpoint-occupation-criterion.md)

循环平方纤维的高矩见证需要真正的全交纤维碰撞。固定前两个素数后，可在每条共同纤维内用大筛对所有第三轴的新增方差收费。在 \(N\asymp P^8\) 的中间真峰值，全部亚幂阈值见证只会使用 \(P^{2(1-b)+o(1)}\) 个素数轴，小编辑仍共用同一稀疏表。真实进位提供满行背景上界及跨层真平方禁对，未能为任一例外轴组提供高矩的存在性或普遍不可能性。另有完整区间上的真极值例子，排除每次对平方压缩都能得到完整短区间容量的尝试，即使允许任意相位和任意多次同相位移动。[条件碰撞预算](conditional-collision-budget-for-cyclic-square-fibres.md) · [全轴例外集](adaptive-prime-axis-exceptions-for-overlapping-moments.md) · [物理 CRT 进位](physical-crt-cuts-at-square-capacity-jumps.md) · [真极值压缩例](exact-obstructions-to-periodic-square-compression.md)

平方位移在标签与其平移副本间自带真实匹配，可将已有收缩的一阶标签路径逐条展开成物理跨翼路径。对同一真峰值和同一中间切口联合一段平方位移，可在 \(D(U)=o(D(n)H/n)\) 时提取至少 \(\sqrt H\,D(n)Hn^{-1-o(1)}\) 个互异长差见证。两平方和差的约数上界管住单对重复，但仍缺这些见证在真极值上的联合反向估计。只用相对近极值不能补这一步，构造能在 \(o(D(n))\) 编辑后把一个平方移量的路径数推到整翼容量 \(D(h)\)，超过一阶参照量一个正幂。另有真三份极值在保持总重数的两份换色下不连通，说明多份输入不能由逐对重组自动替代。[平方位移与联合长差](directed-wing-cuts-at-square-shifts.md) · [三模板精确换色反例](triple-exact-kempe-obstructions.md)

混合平方长度不能按各带点割分别累计。用共同模方块把许多四点路植入同一对真窗口，保留任一精确极值背景的 \(1-o(1)\)，两种根单独无桥，合起来有至少 \(n^{\alpha_{205}/2+\gamma/4-o(1)}\) 条真桥。有限完整精确例也有相同现象。能统一拼接的相位要由带方向的类型图闭路残差决定，非相容真边的匹配必须另计。对给定实际图，可把混合点割精确表示成带共享界面的区间线性规划，但任由每带先各自达最优，事后取凸包可以超支无界倍数。原极限所缺的是在真实精确极值对上，对混合的例外匹配或共享界面费用给出随小尺度变化的统一估计。[近精确大规模混合例](two-mixed-square-bands-on-near-exact-windows.md) · [类型相位与精确例](compatible-phase-cuts-for-mixed-square-bands.md) · [共同界面线性规划](convex-mixed-square-band-separators.md)

一次正容量二阶差在整段短相移内具有由实际 \(D(U)\) 控制的稳定性。在共同区间内每道物理切口，长度至多 \(U\) 的跨边只能耗用距切口 \(U\) 内的至多 \(2D(U)\) 个旧位置。因而同一个真峰值可在每个切口产生长边，并在不同相移中提取相移、平方根及旧标签都互异的见证。若短相移窗恰落在低谷，这个真实 \(D(U)\) 同时降低稳定误差和每个根的次数上界。尚缺从同一精确极值集反向限制联合见证规模的估计。另一方面，在指定真实外部支撑和固定比例容量的旧宿主中，预先列出足够多合法候选可能需要指数规模，即使允许每个模板在见到旧集后再选子集。该反例留下了利用完整外窗和精确性来选择模板的可能。[小尺度稳定与长边互异计数](stable-thin-wings-and-rainbow-square-cuts.md) · [候选表下界](exponential-catalogues-on-marked-square-windows.md)

给旧点的每条外边赋权为其整窗度数的倒数，得到对所有候选同时成立的加权扩张。先保留低权重点的一份匹配，再匹配其余高权重点，额外损失至多低点秩除以高点权重门槛。对所有大素数删同纤维边后，仍用同一张低权重表，因而处理了高权重部分随素数事后择候选的量词。在宽 \(L^{2/3}\) 的真下穿窗，损失比目标净增量小一个固定幂。分段匹配的共享费用则可精确按旧点重复使用计数，真实例中多个单位可以全部集中于一个旧点。另在逼近上指数的尺度上，每个薄窗宽度的每个模相位都迫出正容量二阶差，且任取两份精确极值集都出现相应数量的真奇长跨翼路径。标量近凹性和放大可以与指数振荡共存，剩下的是对低权重增广或跨翼路径内部实际平方边的估计。[统一低权重归约](weighted-square-guards-and-adaptive-fibre-rank.md) · [共享旧点的分段匹配](partitioned-basis-exchanges-and-shared-square-guards.md) · [薄窗路径与凹性反模型](thin-wing-square-bridges-near-upper-peaks.md)

紧邻外窗的物理跨度给出严格限制。所有跨度宽度至多 \(w\) 的非单点最小增广，其外点均在外窗起头的 \(\lfloor w/2\rfloor^2\) 个位置内。即使并起这些证书的全部坐标重新求精确最优，在下穿窗 \(H\) 中取 \(w=o(\sqrt H)\) 也只能得到 \(o(HL^{\beta-1})\) 的这部分增量。对 \(p^2>2\sqrt{L+H}\) 的大素数平方纤维，纤维外的旧点至多在单纤维内挡住一个候选，因而可原位剪除。临界宽窗上几乎所有 \(p\asymp L^{1/4}\) 的单纤维优化合计也只有低于目标尺度的超额收益。真正的额外净增需要同一旧点跨纤维收费；对固定合法候选，删除全部同纤维边的累计匹配秩损失至多原秩。有限真极值集同时展示了全窗四点联合增广，以及分别选择精确宿主时三点均可放入而四点不能共用一份精确宿主。应进一步控制近距离中长跨度证书重用的旧点，并估计自适应选择的真实跨纤维匹配。[短证书的物理跨度](private-guards-for-short-exterior-hall-witnesses.md) · [大素数纤维](private-guards-in-large-prime-square-fibres.md) · [精确宿主条件合并](exact-host-conditioning-for-exterior-square-subtemplates.md)

允许无条件真换点后，先前受限振荡族的每份低谷极值都有一个明确反证。若指定窗口的真实容量 \(D(U)\) 与旧点数的比值趋于无穷，可在窗口内补入足够点使总数翻倍，只删趋零比例旧点。在宽窗中，整相位的模平方删点恰等于实际平方邻域，改善必须利用所选子集。另一方面，达到上指数且保留固定比例容量的两份真实集合可以具有相同的完整二点差表及所有长度至约 \(N/130\) 的精确图案计数，而指定同一合法插入集时须删旧点数相差固定比例。真正精确的支撑峰值还允许指定外部候选的所有小子集净收益均为零、联合收益为正，构造外部跨度为二次量级。下一步需要对事后选取的独立子集统一估计其实际邻域并集，并把窗口留在近线性的真实放大尺度内。[容量亏损换点](uniform-square-exchanges-in-capacity-deficits.md) · [短窗与全二阶反例](short-window-moments-with-homometric-square-hosts.md) · [精确峰值的高阶联合收益](large-minimal-hall-gains-on-exact-square-peaks.md)

在低谷后主动缩短真平方核，可以要求负谱取证窗不超过指定的 \(R\)，但当前条件 \(R\ge N^{4(1-\beta)+\epsilon}\) 和容量下界均未超过普通分块。真实振荡族也继承上述局部容量与谱必要条件。另从任一真实极值集只删 \(O(M/\log N)\) 个点，便可使指定未覆盖频率附近的非平方差方差达到 \(M^4U/(N^2\log^6 N)\)，即使先扣除多组已知周期。逐素数根权预算已到可达的对数平方量级，剩余视点是实际精确极值上的带符号投影及无限制拼接的容量增益。[低谷与振荡族](negative-arc-scale-selection-and-oscillating-families.md) · [方差和多周期](nonsquare-gap-variance-obstructions.md) · [周期根权预算](weighted-denominator-count-and-root-budget.md)

现在可用同一个 \(U=N/K\) 对 \(T\) 个分母的任意负主弧子集估计，归一化上界为 \(O(\sqrt{KT(U+Q^2)D(\lceil U\rceil)}/M)\)。所以实际负谱必须在某段满足 \(T D(\lceil U\rceil)\ge M^2N^{-1-o(1)}\)，且同段存在足量的非平方差细尺度方差。另一方面，全素数 Ramanujan 尾在真实无平方差集上恰抵消有限核，并有至少 \(M/(\log N)^2\) 量级的负特征空间。小周期根权的凸混合可以保护更多分母，但全子积保护受严格周期预算约束。最直接的目标是用真实极值的短差分布给负主弧联合上界，现有估计仍容许剩余分母承担所需方差。[共同尺度与差分方差](short-scale-large-sieve-for-square-peak-pairs.md) · [全素数负尾](joint-ramanujan-bounds-and-signed-tail-obstruction.md) · [小周期混合](root-weight-mixtures-and-sparse-record-spectrum.md)

真平方核中，模 \(d\) 余类可以只用 \(\operatorname{sf}(d)\) 条公差 \(d\operatorname{sf}(d)\) 的平方数列计价。新的单分母估计保留了 \(D(\lceil N/(Kd\operatorname{sf}(d))\rceil)\)，并支持切除多对数素数范围内、奇次素因子全在指定集合中的主弧。另有真平方支撑的周期根权，把统一误差压到稀疏峰值的主量级以下，残余负质量来自非平方的分母超额。真极值集上的反向检验允许模数超过 \(N\)，同时仍有近满的局部平方匹配，却全部是实际非平方边。剩余缺口是对负主弧总能量使用实际的小尺度容量。[原真平方核的分母切除](rough-squareclasses-and-signed-square-arcs.md) · [带周期根权的真平方核](periodic-root-weights-and-negative-square-arcs.md) · [大模匹配](rank-of-locally-square-record-differences.md)

相容模区间的证书在奇素数幂上已有精确长度矩。用保留差方向的空间与时间核后，还可检验逐行不同周期的布局。若每行周期 \(P_i\) 只用 \(2\) 和模四余一素数，且所有行以两两公因模数保证相容，则 \(\sum_i\ell_i^t/P_i^{3/4}\le 2/((1-t)(2-t))\)。无二进且至多一个模四余三素数也有同一界。均衡的两个定向奇素数轴若仍用于证书，权重须集中在短行。[变周期上界与提升的尺度门槛](compatible-hull-width-moments.md) · [真峰值的局部平方定理](sector-kernels-for-joint-prime-square-bias.md)

真实最少修补费等于把各窗目标状态运输到某个全局合法分布的最小总有向点差，有限对偶仅需逐点单调且单位增量不超过一的状态函数。沿一个树分解各级拼接时，可以只比较分隔上的保留点。即使相邻袋的原状态联合分布完全不交，也可通过对保留点的耦合只支付真正丢失的点。真实反例中，同一全局概率律可以让每个小窗组的删点比例与总变差缺额同时趋零，而整个指定布局仍须删去接近全部点。对于预先给定、独立选取的任意 \(K\) 个长 \(n\) 真模板，统一保证零平方冲突的最小首末起点跨度为 \((K-1)n^2+O_K(n)\)。原指数所需仍是近线性尺度成本下的一份低对数亏损证书。[有向运输与分隔](directed-transport-and-separator-square-repair.md) · [真实概率与临界反例](pairwise-zero-repair-and-square-window-cycles.md) · [任意预定模板的最优平方跨度](sharp-universal-packing-of-prescribed-extremal-windows.md)

固定一个能接受全部外部菜单的精确伴集时，从指定旧极值出发的最少删点由完美匹配的标签蕴涵闭包精确给出。该闭包保持并集，所有嵌套菜单可以按首次强制进入计费。允许重选所有真实极值后，两外点的独立最小代价可分别为 \(2,1\)，联合却为 \(4\)，且完整扩张仍达到真容量 \(D(15)=6\)。一个二色共同支持可覆盖所有宽度直至 \(85\) 的真极值。到 \(86\) 时，在宽度 \(13,38,86\) 分别强制出现 \(12,3,28\)，三者相差 \(9,16,25\)，共同二色支持首次失效。另在完整区间宽度 \(68\) 的逐层精确重选中，最小累计删点为 \(12\)，逐坐标强制出入的预算仅为 \(11\)。[强制闭包、联合失配和真实阈值](forced-closures-for-exact-square-extensions.md) · [多层重选的分割公式与验证](cumulative-changes-of-nested-square-extremizers.md)

固定活度 \(z>0\) 时，令 \(L_X=\log Z_X(z)\)。每段 \((X,25X]\) 都含 \(\gg_zL_X\) 个实际非平方长度，两个端点平方邻域同时为空的概率至少为 \(c_z(L_X/X)^2\)，并且条件于左端可加入，右端也可加入的概率至少为 \(c_zL_X/X\)。这是同一批长度的两种阈值，由真实端点递推中的对数势给出。统一删去正平方的锚点宿主在每个前缀只损失 \(O_z(\log N)\) 自由能。仍需控制两个不同对数尺度带内的归一化累积，才能从局部延续压力推出指数极限。[固定活度下的联合空缺](fixed-activity-simultaneous-square-neighborhood-voids.md)

对于平方模数 \(q^2\)，取出最大的有向素数幂轴与二进同向低位之一，其余用对称 Gram 核，可给真实峰值的共同输出字母数一个乘积界。特别是奇模数中至多用两个不同的模四余三素因子时，有 \(S(q^2)\le(q^2)^{3/4}\)，允许其余对称分量有任意深度。模数低于原区间宽度时，这个界也强制几乎全部真实极值点进入长距模平方碰撞匹配，只需使短间距容量低于已有的 \(3/4\) 盈余。纯二进图的 Lovász 数已由有限 Fourier 壳层线性规划得到精确两阶递推，增长幂约 \(0.7136083677\)。该值对模四余一的奇分量准确相乘。较均衡的多个有向轴仍存活于这一约束。[最大定向分量与真实极值](large-directional-prime-powers-and-exact-peak-transport.md) · [纯二进 Lovász 数的精确递推](exact-lovasz-number-for-dyadic-square-difference-graphs.md)

固定两份实际独立集的并后，任一支持区间的容量等于物理点数减二部最大匹配数。四区间有符号差化为四个公共矩阵的秩。同色两翼给出收缩中段后的行空间交维数；异色两翼给出从右翼列核到左翼行商空间的剩余秩。固定任一中段最大匹配，可选一份全段最大匹配，使扣除两个单翼预算后恰有相应数量的奇长跨翼增广路径。对同一支持的嵌套核心链，所有四容量差的绝对值之和至多最终匹配秩的增加量。固定一份蓝集时，正对数亏损的总预算至多 \(1\)。该预算向真实容量传递时只需扣除共同核心处的缺损。一块物理四区间的最长两个宽度相差至多常数倍，仍需找到能将许多这样的支持预算映到平方／立方带符号平均的共同构造。[四秩与嵌套预算](matching-rank-budget-for-square-bridges.md)

同一个真实双窗口支持中，两翼分别指定任意嵌套优先序，有一组共同的最大不交桥同时达到两边所有前缀的端点容量。任意两翼组配额的精确条件是检查所有源汇组联盟，真实 \(38\) 点例中分别计算的两份左翼需求总量 \(4\) 超过同图最大联合桥数 \(3\)；真实 \(8\) 点精确极值的平移副本还迫使端点交叉配对。正温度配分的跨翼概率排序也可能反转：长度 \(43\)、间距 \(3\) 的真实窗口在正活度域有三个简单交点。平方端点有准确倒数递推，但在固定活度下去掉平方及一定幂宽邻域不改变 \(\log\log Z_N\) 的 \(o(1)\) 精度，故平方约束还须传到其他尺度的双端平方邻域联合空缺概率。[两翼联合路由](simultaneous-endpoints-of-square-bridges.md) · [平方端点与活度交叉](square-endpoint-reciprocity-and-activity-crossings.md)

允许只保留任意固定比例时，从至多 \(k\le\sqrt N\) 个真实点事后选择平方模数和整数仿射式的最坏模数预算是 \(k^2\) 到 \(k^2\log^2(2N)\)。下界由一条真正平方差自由的素数步长行实现，同时阻止全部预算内的模数和斜率。将同一行携带高位精确极值集可在明确的范围内扩大反例；固定正幂规模的小行会损掉真容量的固定幂，因此此下界尚不能移到真实峰值大小的 \(k=D(N)\)。[固定比例预算](affine-recoding-with-proportional-retention.md)

四个相邻区间容量的差可用真实平方图的左右点割检测。设中段宽 \(n\)、左右宽 \(\ell,r\)，取 \(\Delta=D(n+\ell+r)+D(n)-D(n+\ell)-D(n+r)\)。正号时任取全段与中段的精确极值集，负号时任取左两段与右两段的精确极值集，都必须有至少 \(|\Delta|\) 条跨翼、顶点互不相交的平方差交替路径，正号偶长，负号奇长。无桥部分由同一换色双射给出完全相同的配分多项式。在达到真实上指数的幂接触子列上，每个固定比例范围的位移同时强制 \(\gg D(N)\) 条宏观平方边。给定任一精确极值集，从中抽 \(O(\sqrt{D(N)\log N})\) 个点即可保住每个非平方位移的宏观冲突证书。要用于极限，还需对正、负两类桥的尾部权重作同一估计。[四区间换色、接触子列及有限复算](four-interval-alternating-square-bridges.md)

原收敛问题等价于一个同时使用平方与立方的带符号级数，分子为 \(\log D(n)-\log D(n^2)/4-\log D(n^3)/6\)，权重为 \(1/[n(\log n)^2]\)。该判据来自对数尺度上的一次边界积分；对零漂移的对称检验可以用二次边界积分。若步长生成离散群，带符号平均仍允许周期尾轨迹，已在真实的有窗覆盖无平方差集上实现。甚至要求同一集合对每个 \(n\) 在 \(O(n^{1200})\) 内出现恰达 \(D(n)\) 的真实窗，固定原点的前缀指数也可振荡。[有限位移带符号判据](finite-dilation-tests-for-the-signed-capacity-mean.md) · [最优窗和全部有限词在同一真集合内重现](universal-square-free-words-with-prescribed-prefix.md)

仿射重编码的非单位部分可精确拆成真实模 \(s\) 的地址和各地址内的单位扭转。对至多 \(N^\vartheta\) 点的真实输入，若看完整份集合再选一个平方模数和仿射式，并要求全量保留，最坏模数预算的幂为 \(\min(4\vartheta,2)\)。其中下界利用一份真实集合的完整非平方差表和费马四平方等差禁例；若只要求固定比例，可把近 \(D(N)\) 个字母编码在 \(D(N)^{2+o(1)}\) 的模数上。另有同一预定的近线性模数，在每一份真实极值集中，数量为 \(\exp(c\log N/\log\log N)\) 的任意局部样本都能靠分别选择单位乘子全量编码，而该模数的整体 \(3/4\) 容量界强制固定幂的点数损失。[仿射精确公式与最坏成本](affine-recoding-of-square-free-integer-peaks.md) · [同模数的局部和整体约束](local-unit-twists-and-exact-peak-capacity.md)

真实前缀的正亏损积分具有尖锐的误差阈值。设 \(t=\log\log N\)，以 \(\log N\) 归一化前缀对数点数。两条轨迹的差若有 \(dt\) 可积的上界，则正部积分同敛散。每个趋零、非增且不可积的包络内，都有一对真实嵌套集合，同样实现最优下指数及全部固定倍数增长比，仍可使正部积分一敛一散。两者的带符号积分都收敛，且可共用最大空隙幂 \(0.243495\) 的覆盖骨架。在两份近 \(D(N)\) 的宿主上，有符号比较仍稳定，放宽到任意上述非可积包络则至少一份的正部发散。证明使用按点权重的累计取整，有限选取已由 Lean 验证。[慢删薄与尖锐阈值](slow-thinning-and-midpoint-integrability.md) · [同一覆盖下的指定前缀](prescribed-prefix-counts-with-uniform-square-free-coverage.md)

任意多项式范围的事后模数选择仍可能付出真实的投影损失。每个大 \(N\) 有一份大小至少 \(D(N)\exp[-O(\log N/\sqrt{\log\log N})]\) 的真实独立集。对所有 \(m\le N^{(\log\log N)^{1/4}}\)，直接投影为单射、双向无平方差的模字母表至少丢掉 \(1/25\) 的点。对少素因子模数，保留率一致趋零。在 Dirichlet GRH 输入下，全模数范围的保留率至多 \(\exp[-c\log N/\sqrt{\log\log N}]\)。损失仍属亚幂，因此在峰值取到的指数能否传给另行选择的可拼接真布局仍然开放。[直接模投影的损失](direct-modular-projections-of-peak-sized-integer-sets.md)

对同一真布局连续作任意多层单位压缩，所有保留点对的差都停留在同一个相邻平方间隔。用一张非负松量图和随步数改变的路径长度阈值，可精确求每个目标的最少删点。目标宽度 \(L\) 若为平方，压缩点数恰等于原布局的最佳长 \(L\) 平移窗；一般宽度的额外改善至多 \(O(D(\lceil2\sqrt L\rceil))\)。真实相邻跳点 \(97\to92\) 的 13 份极值都不能在删一点后连续压到下一目标。即使允许某些层走两格，若每个保留标签的两格次数为 \(o(\sqrt L)\)，仍只能从原窗外额外取回 \(o(D(L))\) 个点。[全层精确判据](layered-unit-compression-and-square-gap-profiles.md) · [真实相邻跳点](inverse-span-unit-compression-obstructions.md)

单位点割代理在近极值处有定量不稳定性。一个短尺度段包含近线性数量的真实非跳点，每点在小于 \(D(n)n^{-1/4}\) 的编辑预算内就能布置多项式数量的假跳点真路径。替换正核原子可在单个中心产生发散误差。若改用同一宿主的前缀点数序列，有符号对数增量的误差会望远镜相消。现有无限近极值宿主的点数已经可把正亏损积分误差压到可积，尚需控制该宿主的实际增长轨迹。[假跳点与有符号稳定性](false-unit-cut-atoms-in-near-extremal-square-free-hosts.md)

有序区间的预算若达到 \(\sum_i f_i>1\)，可在复合平方模数的固定总秩抽出双向无模平方差的低位字母表。十一项有理预算给出指数 \(0.751624\)。高位真极值集在不同低位类中可作独立随机整数平移。由真实小尺度 \(D(u)\) 得到每个长窗同时拥有定量点数，最小可构造的真实最大空隙幂小于 \(0.243495\)。该覆盖构造还缺与整个区间的真实极值点数相匹配的下界。[平方模层与真实全窗覆盖](equal-rank-modular-amplification-and-window-coverage.md)

对真实最大性，已有二位置压缩的必要路径证书。每个保留点原位或左移 \(t\)，压缩最少删除数是强制两端间的最小点割。对所有真极值取最小，在 \(t=1\) 恰为实际容量跳点，可以直接替换正核的原子振幅。\(38\to32\) 的全部真极值都说明多步并无这样的等式。受限平方窗固定点也可以在单位跳点没有任何强制路径，因为一个真实合法压缩会被额外窗上限拒绝。剩下的通量问题转为同一实际布局及相邻尺度间的路径关联。[定理、反例、Lean 压缩引理](endpoint-implications-in-square-capacity-compression.md)

稀疏样本的证书上界可用有界度子图与 Janson 改善为每块 \(O(\sqrt{D(N)\log(2N)/K}+\log(2N))\)，适用容量比至少八的所有位移。物理点两两不同且容量比有固定正幂时，根号内的对数可去掉。另有宽 \(w\) 的两份真实独立标记，每侧 \(O(w^{1/4}\sqrt{\log w})\) 个点，在整个长 \(\Theta(w)\) 的相位带内每个相位都有平方冲突。只考虑非零位移时，可以对同一个样本平移。覆盖相位带至少需要 \(\Omega(w^{1/4})\) 个标记，因此要将共同证书与正向安置接起来，需使用未经编辑的真实精确极值等额外输入。[改进证书](janson-compression-of-uniform-square-conflicts.md) · [真实两块及同模板门槛](sharp-quarter-power-barrier-for-two-translated-square-free-samples.md)

只要求存在满足全部真实秩切口的极值见证，甚至再要求所有平方窗口缩回后都遵守同一容量，仍不足以推出原指数收敛。已构造一个真实整数无平方差子族，其精确容量保留任意长真实前缀及旧统一放大指数，所有秩切口由同一个见证同时实现，而且将窗口上限替换为精确容量后是固定点。它的窗口容量还可由同一份无限真实独立集沿每个平方步长实现，指数仍振荡。另一构造可保留真实上指数，但只使用普通窗口预算。要区分真实极值函数，必须用任意真独立候选均有资格参加比较，或提供能够转成这一最大性的定量安置结论。[全平方窗口的振荡固定点](square-window-capped-capacity-with-all-rank-cuts.md) · [保留真实上指数](oscillation-with-all-real-rank-cuts.md)

对任意多块，只检验少量实际内点也可能远弱于整模板约束。以真实冲突匹配作随机抽样，能把已知总容量缺额压缩成一份对所有平移有效的稀疏证书。真接近峰值的模板需要达到约 \(\sqrt{D(w)}\) 的每块样本规模，当前贪心只覆盖 \((w/K)^{1/4}\) 量级。另一方面，结合真实小尺度容量和安全模数字，可构造命中大区间每个足够长普通窗的真独立集，尚未控制其接近精确容量。[样本压缩与构造门槛](sparse-cut-repair-and-sample-obstructions-for-inverse-capacity.md) · [真实全窗命中](an-oscillating-inverse-capacity-passes-adaptive-rank-cuts.md)

假设上下增长指数分离，则存在几何中点三尺度 $L^2\asymp NU$ 使 $D(N)D(U)=o(D(L)^2)$。真实交纤维将 $D(U)$ 转成大区间实际点质量的上界。大筛与高阶矩进一步给出一批真实尺度，在任意短固定相对跳步下，所有独立集的均匀根占位都按固定幂衰减，堵住了逐尺度和尺度带平均两种无条件占位下界。只取一个短比例 $h=1/k$ 时，有符号中点亏损的 $\int G_h(z)\,dz/z^2$ 收敛已等价于原指数收敛。正部可积足够，且只须检验靠近上指数的尺度。另一条可比较的路线是从全区间冲突度加权的候选集中选出两个互素根，由实际三元联合占位控制该亏损。尚缺真实容量的正部积分或所需的两根联合下界。[短跳高阶矩反证](high-moment-obstruction-to-short-jump-square-occupancy.md) · [固定比例整合判据](a-fixed-proportional-midpoint-integral-criterion.md) · [两个指定根的加权碰撞](two-selected-roots-and-weighted-fibre-collision.md)

直接用全区间容量得到更强的实际检验。对所有充分大 \(N\)，可在 \(I_N\) 内取同表的真独立集，各距精确极值小于 \(D(N)N^{-1/4}\) 的量级，而两两的真正平方匹配可接近 \(D(N)\)。同表类内真实指示函数的仿射表示仍有多项式维数要求。原跳点通量还可带着幂次误差移到可取精确同表平移的双平台上。保留任意长真实前缀和平方隔跳少一、少两规则后，标量层依然容许振荡和无穷正亏损。因而需对同一份实际极值集的多个真实切口作联合估计。对含 \(3^a7^b\) 的双根构造，单靠反向排序保证相容也有固定幂损失。[同表真匹配和 Gram 估计](equal-residue-tables-with-almost-complete-square-matchings.md) · [双平台保权搬运](plateau-translates-and-old-prefix-nonidentifiability.md) · [标量反例](oscillating-capacity-with-real-prefix-and-square-jump-laws.md) · [有序 CRT 的专用上界](reversed-crt-order-barrier-for-ternary-septenary-roots.md)

三个切口相邻间隙的单单位修补已给出新的真约束。名义跨度 \((10,5,10)\) 同时要求总和避开平方 \(25\)，两对相邻跨度避开平方 \(16\)。所以 11 点的总跨度不能为 26，虽然这个伪容量通过全部两段秩条件。开放的规模化步骤是控制这类由修补产生的新平方差，在真实跳点权重中能否反复提供足够的总余量。[三段证明与有限反例](inverse-capacity-span-and-square-endpoint-tests.md#三段的单位修补会产生新的平方差)

两个指定根的近满联合矩可剥离成同一真子集上逐点都满足两条轴向纤维和交格容量下界的核心。若两根是奇素数，约四分之一的三元组端点差在两枚素数上同时为单位平方，却在整数上是非平方。完整区间每份真极值集都有许多短平移，完整交格表逐项相同，仍存在至少 \(D(N)N^{-(1-\gamma)/2-o(1)}\) 条互不共物理端点的跨集平方差，来自按平方根差分组后用 \(D(\lceil\sqrt N\rceil)\) 控制度数二次和。正向的有序 CRT 构造可以让两根共用高位高度预算，十四素数实例保证每条入选纤维至少有 \(cQ^{1.4507177\ldots}D(U)\) 点，距 \(D(L)\) 仍有固定幂。另一条直接路线把固定比例的有符号积分写成真实容量跳点的正权局部和，便于用精确端点约束检验。[逐点核心及符号等分](three-fibre-core-at-two-selected-roots.md) · [同表平移的强化匹配](smaller-scale-second-moment-for-equal-crt-table-shifts.md) · [有序 CRT 构造](ordered-crt-two-root-joint-capacity.md) · [容量跳点的正核](positive-tent-kernel-for-capacity-jumps.md)

若假设上下增长指数分离，可在相应峰谷区间上取 $D(n)-n^\beta$ 的最大点。这个尺度保有右端原来的绝对净增长上界，同时比较两侧区间的共同凹支撑。用交并计数再转成二分匹配，在间距 $\asymp\sqrt{LH}$ 的两个长 $L$ 窗内，任意两份各自精确的真实模板合并至少付出 $\gg D(L)H/L$ 个删点。遍历同一全局解的所有平方步长窗口，能在此预算内达到局部容量的切点只占 $O(L^{-1/8})$。精确全局解仍可能集中在少量特殊窗口，计数稀少性本身无法限制这部分质量。[支撑尺度与真实跨窗匹配](overlapping-nearly-saturated-intervals-at-supporting-scales.md)

选择大区间极值解后，最优平移截取的绝对亏损等于两端相距至少 $L$ 的不交点对数减真实容量净增。在 $I_{97}$ 和 $I_{121}$ 的全部真极值集上，任意保序压缩到 $I_{92}$ 再最优修复都只得至多 22 点。比较两份大区间最优解可按对称差分量独立翻转，跨一对嵌套切点的局部选择代价至多 $D(s)/2$，对许多切点的累计代价由分量的正负前缀差决定。在 $I_{40}$ 及 $I_{53}$，各自可由全局极值集达到的两种局部容量不能交给同一份全局极值集，即使分别移动每种窗口。因此，仅依靠每个小尺度分别有精确见证，无法得到一个可跨尺度复用的共同模板。[截取与压缩](sliding-prefix-defects-and-long-pair-matchings.md) · [共同模板的分量费用](incompatible-optimal-prefix-profiles.md)

欧氏张量平均宽度可转化为同时含共享旧点和真实外部平方边罚的高斯阈值证书。连续窗的勾股三角形说明均匀赋值的逐边修复开销达 $\Omega(H^{3/2})$。预先固定的低维嵌入仍能用同一份抽样复核全部阈值候选，将截断成本误差降到 $o(D(L)H/L)$。在已有的真实拼接不等式里，小尺度 $D(U)$ 已能控制局部收益频率，尚缺对精确极值输入的局部收益质量作统一估计。连续平铺逐窗近满也能与联合容量相差一个幂。近极值旧集上可采用互不共用的旧邻点同时阻挡所有外点，这进一步要求正向论证明确使用精确性或绝对编辑预算。[几何证书](gaussian-width-square-exchange-certificates.md) · [真实拼接](packing-certified-local-exchange-gains.md) · [连续联合容量](multiwindow-square-costs-and-simultaneous-capacity.md) · [全窗专属邻点](private-square-neighbours-for-an-entire-exterior-window.md)

精确固定宿主换点可以漏掉实际容量的首次上升。$L=92,93,94$ 时，$D(L)=23,D(97)=24$，但从任意 23 点旧集换入任何合法外集均不净增。每份 24 点解的前缀只有 22 点。对一般 $H$，令 $\Phi_A$ 为固定旧集的最佳外窗净增量，$M=D(L)$，则真实全窗容量增加量为
\[
 D(L+H)-D(L)=
 \max_{\substack{A\subset I_L\text{ 合法}\\0\le M-|A|\le D(H)}}
                      \left(\Phi_A-(M-|A|)\right).
\]
一个全窗最优解的旧段 $P$ 足以在右侧取等。若以任一精确旧集 $A_0$ 及该全窗解的同一外段评估净增量，则至少得到 $D(L+H)-D(L)-|P\setminus A_0|$。这给出了固定宿主能够接回全窗容量的直接条件。需要在相关自然宽度上估计某个最优前缀与某个精确旧集的单侧编辑距离，或者在对足量外点进行赔付时直接保留旧段亏损变量。有限反例限制把最优前缀和精确旧集视为免费互换的做法。[全体旧宿主的有限反例](first-capacity-increment-can-require-a-nonexact-old-host.md)

宽外窗的旧标签选位损失等于一个带共享端点的有向路径切断问题。将静止旧点的两种角色拆开时，单位容量最小割与真实损失相差至多二倍，且真实整数例达到二倍。假定下穿，存在与具体左右布局无关的一整族标签不交路径。与此同时，可以在任意精确极值集附近，对任意预定的多对数份宽窗外集同时植入真实障碍。沿下指数的实际尺度上，几乎全部宽窗本来就要付出接近全部外集大小的旧点成本。因此，分析下穿需要解析净收益的绝对差额，并允许看到真实内集后选择外集。[路径与割](layout-independent-paths-in-the-wide-exterior-window.md) · [固定菜单及一般宽度的障碍](wide-window-obstructions-for-prescribed-exterior-sets.md)

扩大可选布局时，可让差二旧点作为同一组移动。取外集在同一个模十六类，组内原来的平方差四可通过共同平移避免。剩余的组内失败须由两个不相同的外点同时提供真正的平方边。跨组冲突仍可用资源互异的真平方证书编码。利用互相兼容的平方模纤维，已能将方向性候选选成一个合法中心集。进一步用独立的三进叶平移，同一个合法中心集可对任一事后选定外部极值集中的几乎每个点，给出 $D(H)H^{-1/2-o(1)}$ 个真邻点。借用 Waring 新证明的相位 Gram 矩阵，可在该中心集上把能够容许大相位提升的模 $p$ 余类比例压到 $H^{3/4-0.75807627+o(1)}$。中心之间的分配成本和对旧背景的绝对编辑量仍需控制。对精确背景和每套可事后优化的单余类相位，在假设下穿时至少有 $D(H)H^{-o(1)}$ 个旧点无法获认证，范围可至 $P\le H^{2-\varepsilon}$。[成对移动](coupled-domino-moves-in-wide-square-windows.md) · [平方模纤维](one-independent-guard-set-for-a-wide-window.md) · [三进中心](ternary-centres-with-many-true-square-neighbours.md) · [Waring 迁移](recent-ai-methods-2026-11-26.md#waring-的同余纤维法) · [绝对同余成本](absolute-cost-of-directional-prime-phases.md)

若允许较长移动，在假设下穿时，可以保留精确极值集的全部标签，将全部残余边同时限制为两个移动标签之间、且长度大于 $L^{1-\varepsilon}$ 的真实平方边。单纤维储备布局即使没有外点也会付出至少 $cD(L)/\log L$ 的实际删点。使用全部相容纤维后，单相位的真实增量由纤维容量增量减去重组缺额给出。各相位的容量增量最多相差一个点。若同一模数下多个相位相容，旧点被重复判作冲突的费用只扣一次，这可以产生单相位都没有的真实收益。[保全原标签及多纤维增量](avoiding-prescribed-square-roots-in-exterior-exchanges.md) · [相位公式](limits-of-phase-optimized-full-fibre-gains.md) · [联合收益的整数例](sieving-compatible-phases-at-an-exact-peak.md)

在任意充分大的单素数 $p\le L$ 下，所有可能不亏的相容相位组的成员都落在固定的 $O(\log p)$ 个相位中。允许在宽窗绝对预算内事后修改旧极值集，仍可用同一个相位表。另一方面，在一列达到上增长指数的宽度上，即使同时优化所有合法旧集、所有相容相位和重复费用，任意固定非平凡允许模数仍会漏掉 $\gg D(L)L^{-1/4}$ 个真实增量。对每份精确旧集，在多项式模数区间中，固定素因子数的可用模数也只占幂次稀少的部分。[相位短表与上指数纪录](joint-prime-exchange-phase-shortlist.md) · [跨模数大筛](sieving-compatible-phases-at-an-exact-peak.md) · [零缺额时的真实匹配代价](zero-phase-deficit-and-additional-residue-classes.md)

开放任意部分余类后，可以出现该余类的每份最大模板都做不到的真实增量。精确旧集上的任何最小净增量 $g$ 可表示为 $g$ 个外根的森林。每个实际需要删去的旧点恰用一次，且同时与它所链接的两个新位置相差真平方。允许比最后达标预算小一个固定幂的旧集编辑时，可以植入含 $L^{1/4-\varepsilon}$ 个外点的最小增益路径；这限制了只查短见证的办法。另有真实公邻计数，给出删点预算下必须从同一精确背景挑选多少低度外点，以及对任意预先指定根表或过短的事后根表同时漏检的宽窗实例。[部分余类的正例与低度候选条件](partial-fibre-exchanges-and-unit-trees.md) · [外根森林及长路径](minimal-partial-exchange-forests.md) · [长根截断的障碍](deep-square-roots-in-partial-phase-exchanges.md)

在固定模相位中，若未被同余排除的旧点质量足够小，真实低度外点便能保住该相位的近满独立容量。绝对小编辑只在放宽常数倍门槛的两侧造成 $o(D(L)L^{-1/4})$ 的容量误差。单独指定的一组外点，其逐项完整二阶共邻矩阵仍不足以判定共享费用。若保留整个连续外窗的具名一阶与合法二点交数，就能恢复每个实际合法外集的真实并邻费用。在自然宽窗中，仅用一段根号宽度的 $L$ 次二点查询便可逐点恢复旧集，带权反演还有多项式误差界。[低度容量与稳定性](low-degree-exterior-capacity-by-phase.md) · [整窗数据与指定子集数据](reconstructing-shared-square-neighbours-from-local-moments.md) · [短区反演和误差界](square-incidence-short-block-probes.md)

11 月 24 日的张量和 LP 新方法给出了原问题的三个精确有限表示。欧氏张量带原点锚后，其共享位价格恰是实际删点费用的 Lovász 延拓。两个精确旧集的并可用偏序变量表示，分数低度检验有明确 Farkas 证书。已核验的 Dirichlet GRH 则给出有限批非平方差的共同素数见证界，且最少测试数可用二元拟阵临界指数计算。这些表示仍需配合跨尺度的真可行性估计。[九篇论文及两项千禧年方法的拆解](ai-research-tools-tensor-lp-and-millennium-2026-11-26.md)

将最后达标尺度的净增量分作两类。固定旧集并允许双端换点时，深处旧点在每侧至多挡一个外点。它们给出外点间的多重边或单点罚。最优新增集可以限制为完整的无罚树分量，每选一棵贡献一个单位，再扣近边界旧点。在任一精确极值集附近，可以植入深处私有阻挡，精确实现从零到外窗独立数的每一个净增量。允许每个标签取原位或移一格后，甚至可以让每个单外点都无损可加、任意两个外点合用都必须支付一个旧标签。这些是真实整数的临界窗反例，适用于经过少量编辑的近极值输入。若要求参考集的绝对点数损失低于阈值预算，仍缺估计。[树分量等式](two-sided-exterior-tree-exchanges.md) · [静态费用](private-square-neighbours-in-two-exterior-windows.md) · [动态双点费用](pairwise-costs-for-exterior-square-exchanges.md)

取阈值指数 $\beta$ 足够接近假设的下指数 $a$，外窗可选为 $H=\lfloor L^{3/4}\rfloor$。选其一个模四类中的实际极值集 $B$，仅让确实与 $B$ 有平方边的旧点向左或向右移两格。其他旧点保持原位。全部允许旧位与 $B$ 无平方边，跨标签的位置也互异，故得到一个精确的真实图删点量。在任一假设的最后达标尺度、任一真正极值输入上，每个许可布局必须产生 $\gg\sqrt L$ 条端点互异的实际平方边。短窗植入构造的槽数小于根号量级，尚未覆盖这个测试。足以反驳下穿的不等式是让最小可修复点数不超过 $|B|+D(L)-(L+4+H)^\beta$。[宽窗及精确阈值](wide-window-signed-exterior-exchanges.md) · [最初的两态外窗命题](two-position-exchanges-in-a-short-right-interval.md)

更换三个低位字，按全部有向平方约束反复重排两层串接的 \(3645^2=13286025\) 个区间，并再分配九个分量的有理预算，得到 \(D(XM)\ge cX^{0.758076425}D(M)\)，对所有正整数 \(X,M\) 成立。九项贡献比该目标多 \(26890/10^{13}\)。取 \(M=1\) 给出下增长指数的下界。若取达到上增长指数的高峰尺度作输入，现有构造仍只能按这个固定速率放大。所缺的是将峰值本身的速率传播到其余任意大尺度。Naslund 2026 年 11 月预印本定理 1.1 给出上指数至多 \(1-1814179/141970826000\)。两端数值相减约为 \(0.24191079647\)，而实际振荡幅度能否为零仍待证明。[三处替换](three-low-word-exchanges.md) · [双层重排](nested-interval-amplification.md) · [九分量有理证书](../../research/nested_interval_bound.py) · [Naslund 上界](https://hexagonmath.org/pdf/2611.00293v1#page=9)

二进分量中，对所有可行区间布局优化后，深度相加时的最佳矩与各深度最佳矩的乘积仅相差至多因子 2，因而这一分量的对数增长率存在。该结论覆盖任意深度的二进布局。[二进区间矩的深度误差](unrestricted-binary-interval-moments.md)

在依赖高差 \(h\) 的实二次域内，可以对整个自然根窗口作一次精确归约。存在共同整数 \(L\)，\(\log L\ll\sqrt K\log(2K)\)，使每个宽度 \(N\) 内的非零有号低差 \(d\) 和每个非平方高差 \(2\le h\le K\) 同时满足：经平方伸缩后的真实格点对在某个 \(L^2N\le q^2\le2L^2N\) 上有边，当且仅当 \(d\) 是 \(a^2-hb^2\) 的有理值。它给出整个边集之并，允许不同高行各选低集。即使只考察低差 \(1\)，沿高位峰值要求对所有高差统一生效的这种 \(L\) 也至少是高标签数的 \(1-o(1)\) 次幂。若要从此走回原问题，需要同一根承载哪些边的估计，并克服公分母按高位尺度计的损失。[有理范数与自然根窗](rational-norms-in-natural-root-windows.md) · [共同倍率的上下界](quantitative-norm-denominators.md) · [Lean 等式及非范数实例](../../MathlibResearch/RationalNormRows.lean)

从相反方向检验，各行分用不同的模数，也会遇到由两行公共见证所强迫的余类占用上界；真实整数中，各自接近低位极值的四行还可被不利平移成最多只能保住一行点数的布局。对九月的解析幂次上界，逐个截断分母并把绝对误差直接改成两点相对误差，在任意精确极值集附近都有反例；跨分母有符号相加可产生该反例的精确消去。这些结论限定了各自的证明路线。[逐行素数见证](row-specific-prime-witnesses.md) · [四行平方边](four-high-rows-and-euler-squares.md) · [截断分母的双线性模型](omitted-conductors-near-square-extremizers.md)

固定 \(K\) 后，有同一低集 \(X\subset I_N\)，其点数至少为 \((1-o_K(1))D(N)/(2\log N)\)，差集包含除端部常数以外的全部非平方差。对比例趋一的自然根 \(q\) 和每个合法高集 \(B\subset I_K\)，在 \(X+q^2B\) 的全部真实平方边上，只需删去同一批至多 \(N^{1/2+o(1)}\) 个低标签。代价可量化：在该素数幂数位构造中，为保护 \(d=|B|\) 个高标签，低集的主体占 \(D(N)\) 的比例至多 \(10d^{-(2\log_{25}10-1)}\)。固定高宽所得的几乎无损拼接仍缺随峰值 \(K\) 增长的容量估计。[素数幂保护、全部平方边与精确代价](prime-power-protected-rectangles.md)

对允许每个前缀重选普通数位集的编码，若固定位置规则下已经有幂次损失，则逐行添加平方根量级的见证点也不能在任意深度填平损失。另在双高行真实平方图上，删坐标和选极大匹配所得的最佳证书可以只达到真正独立数的三分之二；在有界共邻的抽象图中损失甚至可达幂次。将这些障碍用到原问题，仍须处理可自由重选的精确极值输入。[前缀改动的路径计数](adaptive-edits-in-long-square-codes.md) · [真实矩形证书](rectangular-thinning-and-matching-deficits.md) · [无四圈抽象图](projective-plane-rectangle-matching-obstruction.md)

对任意无平方差集 \(A\subset I_N,B\subset I_K\)，把整数 \(x+q^2y\) 排成以 \(y\) 为行的矩形，\(N\le q^2\le2N\)。从实际平方差边中选取边集 \(F\)，使每点至多使用 \(T\) 次，且同一对行之间的边是匹配。一旦无法再加边，就有 \(T|A||B|-2|F|\le T^2D(W)\)，其中 \(W=N+(K-1)q^2\)。即使同一矩形有完美匹配，另一组无法再加边的匹配仍可能提供正亏损。包括边数在内的有限不等式已经 Lean 核验。[证明与整数证书](bounded-load-square-branching.md) · [Lean 加权边数定理](../../MathlibResearch/BoundedSquarePacking.lean#L217)

令 \(P_K(N)\) 为上述亏损除以 \(T^2\) 后对所有输入、进位、度数上限和极大边集的最大值。若沿一列峰值 \(K\) 能证明 \(\log(D(N)D(K)/P_K(N))\) 在整数 \(N\) 上以 \(1/N\) 为权的上对数平均是 \(o(\log K)\)，就得到原极限。反过来，假若上下指数 \(a<b\)，固定 \(a<\beta<b\)，沿任何下指数序列 \(X\) 都有至少 \((\beta-a)/(\beta-\log_{25}10)\) 的渐近对数比例的 \(N\)，使 \(D(v)<10(v/N)^\beta D(N)\) 对全部 \(N<v\le X\) 同时成立。缺口是从真实整数平方条件控制前述平均损失。[跨尺度平均、有限区间证明及 40 点实例](logarithmic-frequency-of-square-packing-deficits.md)

局部邻点数与这个全局条件之间有实际差别。宽度 29、12 的两组精确极值集给出 13 个剩余格点，每点各有至少两个高低标签互异的邻点，却只能同时配出 12 条度数至多二的边。在反方向，对任一低位精确极值集只改动占比趋零的点，就可让几乎全部格点在几乎全部素数进位上看见大量高标签；许多边可以共用少数到达点。另有真正的无平方差矩形允许收发完全均衡，两轴在最终宽度是否达到极值尚待证明。即使保留真实平方根所在的区间、位移正负和模 \(q\) 的平方剩余，宽度 29 的精确极值输入上仍可把真实的最大 4 对错算为 10 对。差别出在由同余恢复整数等式时遗漏的商。[近极值集上的局部分支](many-protected-progressions-at-a-downcrossing.md) · [均衡传输、模数检验及其整数反例](diagonal-square-matchings.md)

对原区间的每个精确极值集，给定奇数 \(q\) 且 \(q^2\le N/9\)，至少有 \(D(N)/24\) 对互不共端点的原标签，使其中一个原点平移 \(q^2\) 后，与另一个原点相差正平方。当 \(5\nmid q\) 时相应下界为 \(D(N)/30\)。三层构造的有限边界不等式及模四、模五推论已经 Lean 核验。一般二部图的 Hall 匹配步骤有独立穷举核对。仅合计所有根，强迫的不同点对数量仍可由 \(D(N)^2\) 容纳。[三层交换](three-layers-at-one-square-shift.md) · [Lean 定理](../../MathlibResearch/SquareShiftExchange.lean) · [真实输入的四、五点锐例](uniform-guards-for-the-outer-two-layers.md)

完整三阶伪矩阵也承受类似的约束。对指定的可用 \(q^2\)，在目标达到 \(S=T_3(N)\) 时，有与 \(S\) 成正比的标签不交接触，每个相关二点伪矩超过逆多项式门槛。目前的显式门槛为 \(cN^{-11}\)。此外，把九月论文的算术估计移植到一个远高于三的固定阶 \(r\)，可得 \(T_r(N)\ll N^{1-c'}\)。移植与次数已作独立数学审查，尚无相应 Lean 定理。[保阶交换和二点矩阈值](level-preserving-square-shift-exchange.md) · [固定阶幂次估计](fixed-order-sos-power-saving.md)

若原上下指数确有落差，那么把一个早期峰值 \(B\subset I_K\) 和后来下穿处的极值集 \(A\subset I_N\) 编成 \(x+q^2y\)，即使反复删去局部平方邻点过少的点，大部分格点仍必须存活。若平方根选为合适素数，幸存的每个点都能继续走向 \(K^\theta\) 个低坐标各异、高坐标也各异的邻点，任意固定 \(\theta<b-a\) 都适用。要由此得到原极限，仍缺对某些精确极值集和自然宽度进位的反向估计。[下穿时的两坐标分支和原指数判据](downcrossing-coordinate-matching-cores.md)

把所需结论写作 \(a=b\)，其中 \(a,b\) 分别为原区间极值 \(D(N)\) 的下、上增长指数。已有素数盒能在 \(O(Y^2J)\) 的宽度内保留一个完整宽 \(Y\) 种子的 \(J\) 份副本。然而，对于 \(J\le Y^{3.13352666\ldots}\)，仅计算总点数时，已有的统一放大 \(D(kY)\gg k^{0.7580758318}\,D(Y)\) 给出同阶或更强的保证。若要凭这种复制传递指数为 \(b\) 的峰值，所需门槛是 \(J\ge Y^{b/(1-b)-o(1)}\)。这是只保留总点数后可严格证明的障碍。[标量不等式与精确反模型](scalar-consequences-of-square-scale-copying.md) · [慢增素数盒的最优宽度](packing-scale-prime-period-boxes.md) · [随机素数盒的典型平方间隙](typical-prime-box-square-gaps.md) · [非对角大间隙的概率](rare-prime-box-square-gaps.md)

原问题还有一个可在两个相邻区间直接测试的精确式。要使 \(D(L+H)\ge s\)，等价于存在独立的内外点集 \(A,B\)，其中 \(|A|+D(H)\ge s\)，且 \(|A|+|B|\ge s+|\Gamma_A(B)|\)。这里 \(\Gamma_A(B)\) 计入与外点相差正平方的所有不同内点。只取 \(I_L\) 的精确极值集会漏掉解。在 \(L=23,H=15\) 时，整段能取 12 点，唯一的前段极值集加上全部外部候选却至多取 11 点，即使可自由撤去原点也一样。对相隔 \(m\in[X,2X]\) 的两个副本，每个精确极值集附近已有一个同一实际种子，能对每个 \(m\) 强制删除 \(\sqrt X\) 乘一个超对数因子。固定 \(m\) 可选不同的匹配，已证删除数的指数仍为 \(1/2+o(1)\)。[相邻区间正向判据与反例](exterior-square-coverage-at-downcrossings.md) · [Lean 等价定理](../../MathlibResearch/ExteriorExchange.lean) · [全部周期的平方匹配](residue-protected-period-matchings.md) · [远区间的小平移拼接](short-shifts-between-distant-blocks.md)

完整三阶矩阵上，真实平方卷积核的算子逼近给出一个带任意二次端点权的全区间六次平方和证书。现有幂次节省证明还要用 72 个位置的联合统计，六次矩相同的两种真分布可使相关密度矩不同。抽象地，同时保留所有固定小图案、平方伸缩及全部窗口的真实局部容量，高阶限制仍可把下指数降到任意 \(s\le a\)，同时保留原上指数 \(b\)。另一个仅由成对平方类决定的整数图也可严格振荡，但它增加了原题不禁止的差；反例均未建立原题的指数分离。[六次算子证书与次数障碍](degree-six-actual-square-kernel.md) · [完整秩一矩阵上的窗口反模型](oscillation-under-square-window-capacities.md) · [成对平方类的振荡图](oscillating-squareclass-distance-graphs.md)

若将整个区间的平方差图同态映入长 \(U\) 的小区间，归一化有限图核可给跨度上界 \(N\le U^{3/2+o(1)}\)。若要求模小素数的商具有仿射对称性，可进一步限制跨度。由核在各平移上的排列还可推出相应坐标多项式的圆分因子条件。这些结论限制以同态压缩整区间的路线。[整区间跨度上界](interval-homomorphism-span.md) · [仿射商](affine-quotients-of-square-graph-cores.md) · [圆分因子](cyclotomic-tests-for-square-graph-cores.md)

三个可比素数周期的各个面可以同时达到容量，合用后却有真平方边。在已由 Lean 验证的 54 点例子中，原地至多保留 40 点，恰好右移其中 14 点一格即可保住全部点。对一般素数地址盒，若输入宽度与周期相当，先筛出仍具有原增长指数的种子后，修复完整盒所需的最少平移种数恰好等于小尺度平方差图的色数。若必须完整保留任意原种子，固定地址盒大小时，能够统一处理的宽度是周期平方根的量级；正向可用同一组周期和简单的逐地址平移，反向由每个极值集附近的单个实际种子同时否决全部选择。点数保证尚不足以推动原增长指数跨越一个固定幂尺度。[可保留点数与最少平移种数](repairing-prime-box-phases.md) · [完整种子的定理及反例](full-seed-prime-phase-repairs.md) · [真实平方差及最优十四次移动的 Lean 证明](../../MathlibResearch/HiddenSquareDirections.lean) · [多周期同时修复一个输出时的上下界](pointwise-period-repairs.md)

有一条直接保留原上下指数的周期化结论。设 \(\log(2K)\log\log X=o(\log X)\)。对预先指定的精确极值集，从 \(I_X\) 中保留 \(D(X)X^{-o(1)}\) 个原点，使它们以素数 \(m\in[X,2X)\) 为周期时避开所有 \(1\le r^2\le Km\)。每个二进块至多有 \(X^{o(1)}\) 个例外素数，所留子集可以随 \(m\) 变化。因而删去例外素数后，周期容量的上下指数分别等于原题的上下指数。对一般整数 \(m\)，平方自由核 \(\operatorname{sf}(m)\le K\) 时容量必为零；从总数中扣去这些周期以后，额外例外数为 \(o(\sqrt{KX})\)。当前 \(Km=X^{1+o(1)}\)。逐次放大也可排除振荡，但还需要每步保住足够多的点，使这些误差之和受控。[阈值末端和逐步积累的费用](periods-at-a-downcrossing.md) · [整数周期例外数的加强估计](integer-periods-gallagher.md) · [素数的高阶矩估计](prime-period-exceptional-hosts.md) · [逐个二进块恢复上下指数](prime-period-hosts.md) · [整数周期的主要例外](integer-period-exceptions.md) · [指定素数的模数代价](prime-period-fixed-host.md) · [平方伸缩的限制](prime-period-square-dilations.md)

逐窗计费已有精确的反例。取 \(X=11,U=4\)，窗口宽至多五时，三个精确极值集各有五个点，全覆盖都须付三，低谷预算二仍可覆盖四个点。对 \(U\to\infty,\ U=X^{o(1)}\)，也已构造出具有原增长指数的真实无平方差集，覆盖任何指定比例时，费用与对整个区间覆盖相同比例渐近相同。这些集合的点数保证比 \(D(X)\) 少约一个 \(U\) 因子；此前排除振荡的判据只要求从某个精确极值集覆盖 \(U^{-o(1)}D(X)\) 个点，这个差距仍在。跳跃尺度的两个端点还会使某些对全部窗口都分布均匀的支撑与每个精确极值集完全不交。[有理数证书与原点](first-exact-peak-cover-excess.md) · [大尺度构造和无限前缀](dispersed-square-windows.md) · [端点强制排除的支撑](forced-endpoint-square-duals.md)

正向复制方面，若每轮先选一个模素数平方的余类，再叠加至多该素数个等距副本，则任意轮数、任意交错选择的最终点数都至多为 \(O(\max(D(X),\sqrt W))\)，其中 \(X,W\) 分别为输入和输出宽度，且各次周期至少为上轮宽度。在 \(W\ge X^{1+\epsilon}\) 时，此法无法保持峰值指数。改用多个余类，可以把每个指定极值集的一部分送到一个近周期模型，排除多达 \(Km\) 的所有正平方差。对于接近 \(K\) 的奇平方自由参数 \(P\)，通用筛选能保留多少类由 \(r(P)\) 精确决定。需要进一步控制真实极值集在可用余类中的点数。[单余类多轮上界](repeated-single-residue-period-lifts.md) · [素数平方的最优筛选](prime-square-truncated-lifts.md) · [平方自由模数的精确分类](squarefree-truncated-lifts.md) · [普通区间与周期端部](periodic-square-template-converse.md)

对每个充分大的 \(X\) 上的精确极值集，记 \(\delta=D(X)/X\)。已经能保证某个 \(q\ll\delta^{-2}\) 在一组长度约 \(Xq\delta^{7/2}\) 的区间内产生局部偏差，按区间点数加权的余类分布偏差至少为 \(c\delta^{3/2}\)。仅看整段的同余统计，可能完全错过靠近有理频率而偏移 \(O(1/X)\) 的信号。局部不均匀能否在现有点数下支付一次足够强的跨尺度放大，尚待证明。另有涵盖全部非负点权的等价判据，将原问题写成同一真实概率模型的端点下界。[有限 Fourier 二择一及具体边界](local-residue-major-arc-dichotomy.md) · [全尺度点权等价式](all-scales-weighted-exchanges.md)

从大尺度极值集反推时，可以在一个低谷上精确比较任意等差窗口的费用。设 \(X\) 是 \(D(j)/j^s\) 的上纪录，\(U\) 是 \(D(j)/j^t\) 的下纪录，\(0<t<s<1\)。每个窗口按步长的平方自由部分分成互不干扰的平方步长子窗。若各子窗至多有 \(\delta X\) 个位置，要覆盖某个精确极值集的 \(\eta\) 比例，即使自适应选择、交叠并使用分数权重，在 \(U\) 处按逐子窗向上取整的容量计费，总费用也至少为 \(\eta\delta^{-(s-t)}D(U)\)。该最优费用有有限线性规划对偶。\(X=28,U=7\) 时，一组十点精确极值集的最优费用是 \(8/3<D(7)=3\)，已核对相等的有理数原始与对偶证书。原问题还需证明随尺度增大总能找到足以覆盖真实峰值的低费用窗口，或使用跨窗的平方差约束给出其他上界。[两处纪录、取整陷阱与精确优化](peak-valley-progression-covers.md) · [平方边分解及纪录比较的 Lean 证明](../../MathlibResearch/PeakValleyCovers.lean)

行形状的分析给出另一条可检验的判据。对宽度为平方数 \(P\) 的分块，若 \(K\) 个低位支点可命中占总点数 \(p\) 比例的行，则 \(|A|\le K D(P)D(\lceil X/P\rceil)/p\)。允许每行混合 \(K\) 个概率模板，也可化回同样多的确定支点。真实近峰值反例表明，即使行形状的 VC 维等于一，也可能需要 \(\gg\sqrt P\) 个支点才能命中固定比例。其他有限障碍分别约束按列付费、以及用多个平方类表示稠密乘积图的边。[行字典与反例](row-dictionaries-and-vc-traces.md) · [低位列的费用](fractional-column-payments.md) · [多平方类的边覆盖](personal-squareclass-edge-covers.md)

现在可用两个较小尺度的真实容量来约束一类跨尺度重组。给定 \(I_n\) 中的任一精确极值集，仅编辑 \(O(D(n)/\log n)\) 个点，就能得到带稀疏见证的输入。将它切成任意多个长度至少为 \(L\) 的片段，各段分别平移、翻转和平方伸缩，保留规定见证且实际并集 \(E\subset I_X\) 无平方差，则
\[
 |E|\ll (1+\log(n/L))\max_{L-2h\le u\le n,\;u\in\mathbb Z}D(u)D(\lfloor X/u\rfloor),\qquad h=\lfloor L/\log(2n)\rfloor.
\]
参数范围为 \(n\le X\le n^2/\log^{32}(2n)\) 和 \(L\ge\sqrt n X^{1/4}\log^6(2n)\)，\(L\le n\)。证明允许适应输入选择长度、保留点和变换。若上指数大于有秩块的可达指数，沿某列真实峰值还可求出这类输入的最优放大指数。要用此式控制一般的 \(D(X)\)，仍需把足够多的大尺度极值点逆向分解，并控制右侧两个尺度容量的乘积。[跨尺度估计、证明与短片段障碍](reassembling-unequal-square-fragments.md) · [变宽区间拼接的 Lean 定理](../../MathlibResearch/MixedResidueIntervals.lean)

对任一原始精确极值集，保留各块形状并均匀随机重排约 \(\sqrt n\) 宽的平方宽度块时，以趋于一的概率，即使事后决定删点也只可保住 \(n^{-c}\) 比例，\(c>0\)。另一种抽样允许不同块独立平移，也得到以小尺度容量衡量的典型上界。这些概率估计均容许极少数特别协调的排列保住全部点。另一个确定性反例表明，每个精确极值集附近都存在真实无平方差输入，即使再删少量点，按任意预给定的有界色数分组，仍有一组含两倍平方差。此性质限制了通过固定种数消掉额外平方类的分解方法。[共享排列](shuffling-square-blocks.md) · [独立平移](random-phase-reassembly.md) · [额外平方类的着色障碍](rank-one-squareclass-coloring.md)

每轮以同一个问题收束：结论约束了原函数 \(D\) 的哪两个尺度，误差是否会改变增长指数，最强反例是否满足原题的全部禁差。先前补全六点矩阵定位了短窗容量的失效步骤，整区间 \(T_3\) 的上指数与真实 \(D\) 的下指数之间仍没有所需上界。[六点矩阵的结论与适用范围](six-point-repartition-and-capacity.md)

本轮对同一三点图案禁止出现三次的容量 \(F_3^+\) 得到两个独立证明。对每个充分大的 \(N\)，都有 \(F_3^+(N)\gg N^{2\alpha_0/(1+2\alpha_0)}\)，其中 \(\alpha_0=0.7580758318008816\)，所得指数为 \(0.60256767727246\ldots\)。一条路线先在有秩块内填满各行，再按实际平方边数抽取无平方差的广义 Sidon 集。另一条路线把有限域样板的最后两坐标放在行内，控制平方边后逐级作无进位的整数编码。[任意图宿主上的抽取与优化](sumset-free-products.md) · [有限域构造](sidon-square-construction.md) · [整数编码的 Lean 定理](../../MathlibResearch/TaggedRows.lean)

从假设的峰谷差向回检验，若真实下、上指数 \(a<b\)，对任意 \(a<\beta<b\) 可固定充分大的 \(t\)。在无穷多个宽度 \(n\) 的真实峰值中，可以从指定极值集保住至少 \(n^\beta\) 个原点，连同 \(O(\sqrt n/\log n)\) 个见证构成既无平方差又禁止 \(t\times t\) 和集的输入。在任一固定 \(0<\theta<1\) 的宽度比 \(Y\asymp n^\theta\) 上，即使各行独立选择平方伸缩、平移、少量缺点，复制行数也只能达到上界 \(Y^{a+o(1)}\)。因此仅靠禁图案不能保证每个峰值输入均可按自身指数继续复制。对原问题仍缺能从任意峰值传到所有后继大尺度的构造，或对全部真实集合的上界。[同时成立的反向估计](sumset-free-hard-seeds.md)

进一步，对任意指定的精确极值集和任意亚幂斜率比上限 \(Q=n^{o(1)}\)，可在原位置保住 \(D(n)n^{-o(1)}\) 个点，加入一组实际平方差见证，使新的真实集合中所有允许的完整仿射表都没有物理位置重合。在固定幂宽度比 \(Y=n^\theta,\ 0<\theta<1\) 上，即使复制时允许任意平方伸缩和逐行少量缺点，仍至多 \(Y^{a+o(1)}\) 行。因而假如有 \(a<b\) 的峰值，关闭这些重合后仍能有指数 \(b\) 的输入遇到复制上限。[同一峰值上同时实现的两种性质](sumset-free-hard-seeds.md) · [仿射碰撞的上限与有限区间反例](disjoint-affine-rows-and-cubes.md)

对每个预给的小尺度精确极值集，可以在其 \(O(D(n)/\log n)\) 的对称差内选取近极值集，并给每一种预给输入分别选一组平方差见证点。若各行各自选择平方伸缩、平移与少量缺失标签，仍可从实际布局推出对所有 \(L\ge1\) 成立的 \(kD(L)\le D(\lfloor ZL\rfloor)\)，其中 \(Z=(1+O(1/\log n))X/n\)。例如在 \(X=n\lfloor n^{1/6}\rfloor\) 时，各行可分别漏掉 \(c n^{1/12}/\log^2 n\) 个本行标签，行数仍至多为 \(D(\lfloor n^{1/6}\rfloor)\)。一般情形的上界覆盖 \(n\le X\le n^2/\log^{16}(2n)\)。[异模数、独立删点及精确的小尺度界](mixed-square-rows-and-missing-points.md) · [实预算放大的 Lean 证明](../../MathlibResearch/MixedResidueIntervals.lean)

从大集合向回提取时，相同图案可以被极少量编辑破坏。每个精确极值集附近都有包含式极大集，用真实平方边挡住所有满足文中规模条件的大型仿射图案；即使准许任意补点，植入一个完整图案也需要先删除已有点。反向也能在同一精确极值集附近植入两个轴都按幂增长的真实图案。因此只掌握宿主点数及其近极值性，还不足以选择哪一种结构。[可植入的规模和必须删除的宿主点数](planting-rows-near-a-peak.md)

另一个充分条件只涉及固定大小的禁图案。在真实无平方差集内再禁止同一 \(t\) 点图案的 \(t\) 个不同平移，记容量为 \(F_t^+(X)\)。对每个固定 \(t\ge2\)，有 \(c_tD(X)^{(t-1)/(t+1)}\le F_t^+(X)\le D(X)\)。因此若能对无穷多个固定 \(t\) 证明相应增长指数存在，就能得到 Ruzsa 的极限。已有 \(F_2^+(X)\asymp\sqrt X\)。对 \(t=3\)，从指定宿主作随机仿射投影，结合整数广义 Sidon 构造，得 \(F_3^+(X)\gg D(X)^{2/3}\)。代入 Naslund 2026 年 10 月的下界，受限容量的下指数至少为 \(0.5053838878672544\)。原函数上下指数的差，以及每个固定 \(t\ge3\) 的收敛，仍待确定。[提取定理、端点与收敛判据](affine-patterns-after-thinning.md) · [Naslund 的定量下界](https://hexagonmath.org/pdf/2610.00151v1)

更精确地，设 \(\Delta\) 为原函数对数增长的上极限减下极限，\(\Delta_t\) 为 \(F_t^+\) 的对应差。上述幂次界给 \(|\Delta_t-\Delta|\le 2/(t+1)\)。于是证明 \(\Delta=0\) 等价于找一列趋于无穷的固定参数，使 \(\Delta_t\to0\)。当前只确定了 \(\Delta_2=0\)，以及 \(F_3^+\) 首次低于 \(D\) 的有限区间宽度为 18。两者均未给出这列参数的振幅上界。[振幅的双向估计和宽 18 的手算证书](affine-patterns-after-thinning.md)

在每个精确极值集附近，可以选取一个真实种子 \(B\)，使它的完整复制受到**原问题下增长指数**的统一约束。设 \(a=\liminf_{u\to\infty}\log_uD(u)\)。若在 \(n\le X=o(n^2/\log^2 n)\) 内放得下 \(k\) 份 \(t_i+q^2B\) 且并集无平方差，则对任意共同正整数 \(q\) 都有 \(k\le(1+o(1))(X/n)^a\)。证明把这一次布局重排为对所有输入宽度 \(L\) 同时成立的 \(D(ML)\ge kD(L)\)。当 \(X=nY\)、\(Y\) 为 \(o(\sqrt n/\log n)\) 的整数时，最难复制的种子恰能复制 \(R_*(Y)\) 份，其中 \(R_*\) 是只靠模数、箱数与余类计算的容量，而且 \(R_*(Y)\le D(Y)\)。这个完整复制模型已有确定的增长指数 \(\kappa\)。要推出主问题，还缺一个反方向的结构结果，把大尺度真实峰值变成足够多这样的副本或可比较的子集。[跨尺度传递、最坏种子的精确份数及指数](scale-transfer-from-whole-copies.md)

只考察原样复制会有实质损失。两个仅差 \(O(n\log n/D(n))\) 个点的嵌套近极值集，在同一个 \(n^2\) 长区间内，一个至多可完整平移复制 65 份（充分大的 \(n\)），另一个至少可放 \(\lfloor n/(D(n)\log^2 n)\rfloor\) 份，而均匀六点抽样的全变差距离为 \(O(n\log n/D(n)^2)\)。两份相同种子的最短通用平移首项则为 \(n^2/16\)，其精确值归入两个显式数族。以上都发生在实际整数集合中，整区间 \(D\) 的上下指数数值未变。[最短平移、删点与完整三阶统计](universal-two-copy-shift.md) · [不同平方伸缩及删点量](whole-seed-square-dilations.md)

取 \(h=\lceil\log_9 N\rceil\)，只要求出现的平方差根都被 \(3^h\) 整除。**在长 \(N\) 的有限区间中这个问题与原题完全相同**。在无限整数轴上，所有精确最大密度周期解却都有周期 \(12\cdot36^{h-1}\)，这个统一周期不能缩小。它们在任何长 \(N\) 的窗口内至多有 \(12N^{\log_{36}12}\) 个点，指数约 \(0.69343\)，低于实际 \(D(N)\) 的已证下指数。若准许近最优周期解，任何指定的有限合法图案都能嵌入，但要保住 \(s\) 个点，必要周期至少为 \(s^2/54\)。这把有限端与周期端的尺度损失落实到了允许自适应挑选的全部最优模板上。[周期刚性、窗口界与例外图案](ternary-periodic-maximizers.md) · [模 12 的 Lean 分类](../../MathlibResearch/NonternaryRootRigidity.lean)

允许很小的密度损失后，周期代价仍可量出。以 \(h=1\) 为例，\(0,13\) 是真正的无平方差点对，却不同时属于任何最优周期解。若要求某个周期解同时含有它们且密度至少为 \((1-\varepsilon)/3\)，最短周期的对数渐近于 \(H\log H\)，其中 \(H=\log_2(1/\varepsilon)\)。这个估计固定 \(h\) 和图案。[定量稳定性及最短周期](period-cost-of-local-exceptions.md)

从下界方向，若 \(S\) 表示许可出现的平方差根，则将所有许可根乘以 \(q\) 的最坏统一增益 \(\inf_{S,M}D_{qS}(q^2M)/D_S(M)\) 恰好等于已有的通用拼接常数 \(\eta(q^2)\)。对 \(q=145\)，逐素数独立相乘将极值密度从真实的 \(10/145\) 低估为 \(8/145\)，这个相对偏差在 \(145^k\) 上至少为 \((5/4)^k\)。若使用原题的空许可集，所有素因子模四余一的 \(q\) 上已能超过最坏增益一个固定幂；该下界的指数仍是固定的构造指数。[真实集合的两尺度传递与锐性](divisible-root-transfer.md)

从上界方向，把已有傅里叶递推截停在首次小于 \(U\) 的尺度，确实能写出含 \(D(U)\) 的上界。加性误差在 \(N=U^2\) 时仍有固定的幂次。一个额外禁止非平方差的整数模型保留同一套递推与平方步长切片，却在无穷多个 \(U\) 使 \(D_F(U^2)/D_F(U)^2\ge U^{0.06932344\ldots-o(1)}\)。该模型排除了仅凭这套递推推出所需乘法上界的可能。[截停公式、真实余类分布与算术反例](fourier-stopping-scale.md)

对真实整数集，可构造一条在每个根截断都只删点的序列，每次被删的点都有新加入的实际平方边作为见证。其密度与各截断独立优化的最大密度至多差一个对数平方因子。这排除了“高低尺度一定要分别选择互不相容的集合，因而无法在同一对象上比较增长指数”的障碍。周期 40 的精确例子则表明，固定某个旧极值集仍可能低估重新优化后的容量。原题尚缺对所有充分大 \(K\) 的跨段密度损失 \(\log(\beta_K/\beta_{K^2})/\log K\) 的收敛估计。[嵌套构造、算术记账和远近端估计](nested-square-cutoffs.md) · [双根精确前沿与 Lean 核验](two-root-repair-frontier.md)

只漏去倒数和任意小的一族平方根，修改后问题的上下指数就可以分别等于 \(1\) 和原来的下指数。反过来，若一个长 \(N\) 的区间中实际放入 \(N^{1-o(1)}\) 个点，它必产生 \(N^{1/2-o(1)}\) 个不同的平方差根。新的门槛按素数检查整条平方步长数列。它解释了反例怎样在特定尺度凑齐大量例外，也说明全尺度平均误差很小仍不足以证明原题。[反例和必要根数](summable-missing-square-roots.md)

从相反方向放大真实峰值：若上下指数有间隙，则反复拼接峰值极值集所得的整数词，在某个连续字长区间内必须包含大量短奇圈；在末端字长，还能预先指定所有边的平方根的公因子，覆盖一段随尺度增长的整数。普通除数计数只在上指数大于下指数两倍时能排除这些圈，该条件超出本题范围。对各个变化因子的数位纤维能否同时支撑这些圈，是一个可证伪的算术问题。[短奇圈的数量、整除性与现有估计的差距](odd-cycle-peak-transfer.md)

## 哪些证据足以支持跨尺度放大

在宽 137 的真实素数表上，最少冲突与最多相容点有不同的唯一最优标号。一个有限域反模型更表明，即使各尺度的独立指数存在、每层有正则极值支撑，所有适配的固定张量种子仍可能损失固定幂。保留整数坐标但漏记稀疏集合内部的平方边，还能保留稠密子集上固定维算术立方体的渐近计数。基于这些反例，优先检验从小尺度 \(D(U)\) 推出稀疏整数输入中真实平方边的下界；固定模板保留为构造下界和有限试验的工具。新的稀疏估计尚未证明。[反方审查、稀疏估计与其边界](template-adversarial-audit.md) · [有限域反模型](planted-template-countermodel.md) · [近期 AI 辅助证明及可复用工具](ai-proof-methods-2026-11-23.md)

## 低谷上界的局部检验有多强

把同列两点、三点行补回并实施全部六点重拆后，完整三阶矩阵强制全局六点总量至少为 \(\binom{s}{6}\)（\(s\ge5\)）。但一个 18 点的完整正半定例子使短窗容量的特定六阶提升取值 \(-389/4096\)。另有 3744 点的整数支撑，完整矩阵可行值比真实最大点数大 \(1/4\)。两个例子定位了局部转全局的具体障碍，整个区间的增长指数仍待判定。[重拆后的估计与反例](six-point-repartition-and-capacity.md) · [指定支撑的严格间隙](subdivided-cut-moment-gap.md)

把全部平方差同时作为合法三元组之间的冲突边，所得图的 Lovász 数开立方后，与原点图的 Lovász 数只差常数因子。实际完整三阶矩阵还要求同一批点在不同划分下的矩值相同。另有真实的近最优集合，能让 \(\asymp\sqrt N/(\log N)^2\) 对平方间距的八点窗各自恰少一点，而所有指定窗口合计只少同一点。[所有位移的容量、三元组冲突图及矩阵卡点](all-square-gaps-third-moment.md) · [真实集合的构造](square-gap-saturation-stars.md)

完整的全局三阶矩阵允许用任意三个独立平移的平方步长窗口构成一行。对 \(U=N^{o(1)}\)，加入全部长度不超过 \(U\) 的精确容量及二次平方乘子的约束后，矩阵最优值的对数除以 \(\log N\) 仅改变 \(o(1)\)。另有距全局最优值只差 \(o(D(N))\) 的真实集合，能在 \(N^{1/2-o(1)}\) 个彼此远离的窗口中同时取满。三阶如何给出与 \(\liminf_U\log_U D(U)\) 一致的全局上界仍待证明。[全局三阶矩阵、远窗反例与有限平方和证书](global-third-moment-capacity.md)

取 \(T=\{0,2,5\}\)，在真无平方差集中统计 \(x+T\) 和 \(x+12+4T\) 同时出现的次数，最大值 \(J(N)\) 对 \(N\ge808\) 满足 \(D(N)/26\le J(N)\le D(N)/6\)。从另一方向，任给 \(U=N^{o(1)}\)，却总有大小至少 \(D(N)\exp[-O(\sqrt{\log N\log(2U)})]\) 的真无平方差集，在所有长 \(U\) 的等差窗口里都至多有两个点。故同一六点统计可在两组具有相同增长指数的实际集合中分别恒为零或高达 \(D(N)\) 的常数倍。有限奇偶编码例子还表明，跨步长的三元组联合矩能排除所有五点边缘都可真实实现的形式解。当前对一般远尺度求和时仍只得到按块数线性增长的界。[三元组联合计数、实际反例及卡点](triples-across-square-windows.md) · [整窗矩阵的限制](window-pattern-gram-barrier.md) · [全根的六点计数上界](square-dilated-triple-packing.md)

固定长度 \(U\) 的不同平方步长窗口可以给出严格的联合上界。若 \(U|\sum_i\epsilon_i d_i^2|\) 是非零平方，则
\[
 (kU+1)D(N)\le (kN+U\textstyle\sum_{i=1}^k d_i^2)D(U)
\]
对所有 \(N\) 成立。对 \(U=5\)，所有平移上检查步长 \(1,25\) 的窗口，最优渐近密度为 \(5/13\)；再加步长 \(4\)，精确降到 \(9/26\)。模 26 的见证同时通过无穷多个步长，却保留了真正的平方差 \(11-2=9\)。上述一般不等式的密度改进只在相隔至少平方的尺度间生效，逐步连乘无法产生固定幂节省。即使使用所有步长的全局线性窗口计数和有限图案条件下的联合二阶矩阵，仍有 \(N^{1-o(1)}\) 的伪占用量。[本轮联合计数、精确证书与方法下界](joint-square-window-bounds.md) · [达到极值的周期构造与循环上界的 Lean 证明](../../MathlibResearch/JointWindowThirteen.lean)

在同一个真实平方差图上，可以写出任意 \(t=N^{o(1)}\) 点都相容的局部分布；即使按任意至多 \(h=o(\sqrt{\log N/\log\log N})\) 个入选点分别对全区间施加协方差半正定条件，它们仍容许 \(N^{1-o(1)}\) 的总占用量。这里要求 \(h+2\le t\)。一个有理数例子表明，全局三元组数的方差可以揭穿通过所有六点局部检查的数据。另一种构造能抵抗正负点位条件化的局部线性不等式，并精确满足指定总基数的矩恒等式。这两个一般构造各有自己的可行数据。[条件矩、反例与全局检验](conditioned-square-moments.md) · [固定基数的局部障碍](local-cardinality-obstruction.md) · [五点例及窗口形状](block-state-moment-bound.md)

平方步长窗口和加权傅里叶估计还能给出随机删去部分平方根后的多尺度上界。删根数量具有同一增长阶时，随机选根与集中选取某个整数的倍数可以使允许的集合大小相差固定幂。因此要将随机结果用于确定的极值集合，还须控制冲突根的算术分布。原问题所需的随 \(D(U)\) 变化的远尺度上界仍待建立。[随机与集中删根的比较](root-deletion-multiscale.md)

## 给定小表的配对在大表中可以保留多少

令 \(M\) 表示目标素数表的行、列区间宽度，乘积落在长 \(24M^2\) 的窗口内。对一张任意给定的双侧正则模板，若它有 \(K=M^{\alpha+o(1)}\) 条边、\(\alpha>1\)，随机标号并按模 \(205^{2j}\) 筛选后，能保留至少 \(M^{1+(\alpha-1)(2\mu-1)-o(1)}\) 个无平方差乘积，其中 \(\mu=\log_{42025}2460\)。对近峰的直积模板可同时保住每侧的行列数至多损失对数因子，并恢复精确正则性。这个下界适用于每个充分大的深度；所需的指数仍为 \(\alpha\)。对均匀随机的原标号，也可证明一个相反方向的界：当 \(K\ge M^{1+\epsilon}\) 时，典型标号至少要改变常数比例的行、列标签，才可能把全模板的真冲突降至 \(O(K)\)。[模筛构造、证明和重标距离](prime-template-square-root-filter.md) · [全表的算术计数与相关的指派方法](random-prime-assignments.md)

从给定大尺度集合反向提取时，可作一次平移，把 \(D(N)N^{-o(1)}\) 个原点表示为互不相交的素数表各取一项的乘积。所有因子投影同时满足纤维基数界。给任意指定的小尺度极值集作行、列约束，适当的不对称划分中，每个留下的点都属于同一批点内的完整 \(2\times\lfloor N^{0.0323033272-\eta}\rfloor\) 矩形，其中 \(\eta>0\) 固定且小于所示指数。另有能在任意深度重复的有限仿射素数构造，但不同副本占用不同行，固定种子经此法只能得到 \(O_S(M/\log M)\) 个目标点。[同时投影与矩形](smooth-transversal-projections.md) · [平方自由层的公因子和局部反例](smooth-layer-square-edges.md) · [素数仿射复制及其行数上限](prime-pair-lifts.md)

## 本轮的素数配对与乘法模型

任一足够大的无平方差集经一次平移，可以按素数乘积排列成许多共用两端素数集、格点互不重合的双射。若每端至少使用 \(n/\log^3(2n)\) 个素数，则最大双射数 \(B(n)\) 满足 \(\log D(n^2)/(2\log n)=1/2+\log B(n)/(2\log n)+O(\log\log n/\log n)\)。把一个种子的配对支撑反复作直积后，若能为各层元组指派素数，使远距离平方差对仅与候选点数同阶，就能推出原极限。这项指派尚待构造。[配对定理与充分条件](regular-prime-pairings.md) · [近距离冲突与平移反例](translated-prime-product-boxes.md)

固定大小的实数字母表逐位置相乘，在长 \(C^j\) 的窗口内只产生 \(\exp(o(j))\) 个整数，统一实数伸缩、平移和删选均计入上界。另一方面，把宿主改为固定个数的小素数之平方自由积，可在适当增长的光滑界下保留原上下指数。在数位笛卡尔积和反向分数覆盖两条路线上，也已找出具体的平方根区间或公共邻点约束。[乘法编码与光滑数归约](multiplicative-word-windows.md) · [完整数位词的平方根覆盖代价](cartesian-root-cover-cost.md) · [反向分数覆盖](reverse-fractional-product-covers.md)

## 哪些尺度可以连续保持峰值增长率

一个可直接替代原题的模型来自素数乘积表。行素数在 \([10n,11n)\)，列素数在 \([13n,14n)\)，都取模四余三者。若两格的整数乘积相差非零平方就连边，记独立数为 \(\alpha_n\)。平移平均给出 \(cD(n^2)/(\log n)^2\le\alpha_n\le24D(n^2)\)，故两者有完全相同的上下增长指数（分母均取 \(2\log n\)）。任何两行之间的全部冲突只构成一个匹配，列对也是如此。将已知的固定幂次上界与二次高斯和结合，还能证明每张充分大的表至少有 \(n^{3/5}\) 个邻接矩阵特征值小于 \(-n^{11/20}\)。这些相关性属同一尺度。怎样利用它们比较不同宽度的独立数仍待证明。[素数表的等价定理、谱界与匹配反例](prime-product-square-graph.md) · [匹配所需的模根唯一性 Lean 证明](../../MathlibResearch/PrimeProductMatching.lean)

记 \(b=\limsup_{N\to\infty}\log_N D(N)\)。在看任何极值集之前，先定下尺度 \(M_j=2^{j^2}\)、倍率 \(P_j=2^{2j}\)，并在每个 \(M_j\) 任选一个精确极值集 \(A_j\)。可找到同一个无限无平方差集 \(C\) 和一列 \(j\to\infty\)，在这些起点上有 \(|(C\cap[0,M_j))\triangle A_j|=o(D(M_j))\)、\(D(M_j)=M_j^{b+o(1)}\)，且
\[
   |C\cap[0,M_jP_j^h)|\ \ge\ D(M_j)P_j^{\,h(b-o(1))}
           \qquad (1\le h\le j/\log(2j)).
\]
误差对这里的整数轮数 \(h\) 一致。证明在对数尺度上选出从当下到下一个峰都能维持增长的起点，再用不同的四进制余类隔开新添的环带。起点来自预定尺度表，但其编号仍可随峰选择；上述最长终点为 \(M_j^{1+O(1/\log j)}\)。预先锁定一个起点后怎样跨过任意远的低谷，仍是开放的一步。[固定尺度表的证明与反例](peak-growth-corridors.md)

有理平方伸缩给出放大方法的一项限制。若每层只用 \(N^{o(1)}\) 对平移，将长 \(N\) 的整数窗口中的字母放大到长 \(N^2\) 的窗口，即使每个字母可独立挑选任意多个有理平方倍率，反复迭代的上指数仍至多 \(3/4\)。已知真实集合在所有充分大尺度都能超过这一指数。证明借用 Bombieri–Zannier 的等差数列平方项计数；即使倍率来自共同的代数数域，除非该域次数极大，同样的限制仍成立。若允许中间宽度任意大，则有反向构造：从一个点用两步就可得到任何已指定的有限无平方差目标，并保持中间集无平方差。因此限制的实质是各阶段所占的整数区间宽度。[有理与代数倍率的证明](rational-square-orbit-growth.md) · [Lean 中的 Pell 延拓与三层递推](../../MathlibResearch/RationalSquareStages.lean) · [Naslund 构造的固定 GitHub 版本](https://github.com/enaslund/sarkozy-lower-bound-0.758/tree/5a83f4174578c242ff3ea9373c2d4b9e406a9ffb)

另从 Fan、Lott、Magyar、Matolcsi 和 Ruzsa 在 2026 年 11 月关于立方差的 AI 辅助论文检验了傅里叶方法。对平方距离 \(1,4,16,\ldots\) 同时设禁，整数集的最大密度恰为 \(2/5\)，两个模五余类即可达到。最优非负余弦多项式见证的常数项恰为 \(1/\sqrt5\)，无限多个尺度在此例中由头两个频率就能控制。稿中给出一般分离根段对真实 \(D(N)\) 的有限比较。此外，在有限区间恢复最高一小段平方根的相对损失可控，而在截断后的逐点扫描中，要对所有指定的近极值输入同时判断合法性，可能需要指数多个状态。[傅里叶见证与整数密度](lacunary-square-witnesses.md) · [最高根段的有限误差](terminal-square-bands.md) · [逐点扫描的限制](truncated-square-transfer-width.md) · [原论文及其 AI 说明](https://arxiv.org/html/2611.05267v1)

### 从稀疏根段返回极限问题的一个充分条件

取趋于无穷的峰值进位 \(P\)，使 \(\log_P D(P)\to b\)。对每个这样的 \(P\) 和全部充分大的整数 \(j\)，假设可在 \([0,P^j)\) 选出一个集合 \(X\)，大小至少 \(D(P)^jP^{-\varepsilon_P j}\)，其中 \(\varepsilon_P\to0\)。允许 \(X\) 的平方差根分布在若干族
\[
   \bigcup_i q_{k,i}\{1,\ldots,H_k\}\qquad(1\le k\le m)
\]
中，族与族之间可任意重叠，但同一族内相邻正整数 \(q_{k,i}\) 的比至少 \(C(H_k^2+1)\)，\(C\) 为充分大的绝对常数。若对所有这些 \(j\) 一致地有 \(\sum_{k=1}^{m}\log(2H_k)\le\varepsilon_P j\log P\)，便能推出 Ruzsa 原极限存在。

事实上，单族旋转筛能从任何已有的有限点集原位抽取至少 \(cD(H_k^2)/H_k^2\) 比例的点，排除该族中的所有平方差，代价与该族的伸缩项数无关。逐族抽取只会删点，先前消除的边不会重现。用 \(D(H_k^2)\ge1\) 得到总损失因子至多 \(\exp(O(\sum_k\log(2H_k)))\)，因而 \(D(P^j)\ge D(P)^j P^{-O(\varepsilon_P)j}\)。固定 \(P\)，对 \(P^j\le N<P^{j+1}\) 用单调性填充，再让 \(P\) 趋于无穷即可。该条件允许一个族出现任意多个相距很远的根段；目前没有证明在任意大峰值上存在满足上述覆盖代价的 \(X\)。[旋转筛及从给定输入抽取的证明](lacunary-square-witnesses.md)

## 近期 GitHub 证明对原问题的影响

模数费用现在可以直接计入真实递推。若每个低位带一个不同甚至非平方的周期 \(m_i=q_i^2s_i\)，两向最大公因数证书给 \(D(N)\ge\sum_i s_iD(\lfloor N/(m_i s_i)\rfloor)\)，并给严格的下指数权重预算。低熵模相位重复与少量未认证物理点对足以回抽可迭代字母表。逐树选小素数、由首次不同数位逐对作证则受到 \(N^{3/4}Q^{1/4}\) 上界限制。对原指数尚缺的是一列真实峰值上足够强的关系特定证书，或能直接替代其全尺度收益的无模数构造。[逐周期递推](variable-nonsquare-period-renewal-budget.md) · [低熵模相位回抽](returning-modular-profiles-and-two-sided-square-codes.md) · [首异位预算](adaptive-first-digit-square-certificates.md)

在 \(n=K^{o(1)}\) 的临界跨度内，等距布局的一列容量由公共步长的平方自由核控制，可以在总宿主容量足够时仍只能保留 \(o(K)\) 个点。用真实高位峰值选不等距中心，则在 \(\log n(\log\log(3n))^2=o(\log H)\) 下确能保住所有整窗的完整硬核边际且零修补。另一方面，两个完整 26 点窗的容量恰可相加，但固定均匀极值的逐点边际就已强迫正修补。原指数所需的是高低尺度对数可比、能反复执行的正向传递。[任意步长限制及不等距耦合](equal-step-squarefree-kernels-at-critical-span.md) · [固定边际的真实反例](point-marginal-coupling-obstructions-at-square-capacity.md)

给真实跨边定向后，如果每点的出度足够低，指定的各窗极值模板可短移位后联合保留。在稠密情况下，最小删点数区分重复命中的边，并给出独立与相关取样的压强预算。任意真实峰列附近，子临界跨度中的独立样本即使自适应摆放也通常需要大量删点。另一方面，在近极值诱导子宿主上，两侧容量可精确相加而独立随机样本仍大量冲突。跨尺度的正向结论需要直接控制临界跨度附近的真实布局，并保留完整区间的容量条件。[修补配分与相关性](minimum-square-repair-pressure-and-tail-cuts.md) · [真实峰值自适应摆放](adaptive-placement-and-occupied-square-covers-near-every-peak.md) · [容量相加与随机匹配反例](large-random-square-matchings-with-zero-capacity-defect.md)

11 月 27 日复核 OpenAI 两组九篇、Claude 相关两项结果及 Ying Xie 的 38 族方法综述后，本项目证明了一个全尺度稀疏接口定理。若若干原位置整数窗的交界平方度足够小，则可保留各窗容量之和的 \(1-O(n^{-\epsilon})\) 比例。一般相邻大窗的跨平方度为 \(\Theta(\sqrt n)\)，降低全部候选位置的度需要删除具有固定比例容量的集合。两站点谱与单一活动度的配分也不足以恢复真实容量，具名的两种整数布局可分别放大至容量 \(5m,6m\)。对于原增长指数，仍需在近线性跨度内控制被占跨边的最小顶点覆盖损失。[研究报告与原件](ai-research-tools-tensor-lp-and-millennium-2026-11-26.md#11-月-27-日复核与新推导) · [稀疏拼接定理和稠密障碍](translated-hard-core-prefixes-and-sparse-square-interfaces.md) · [张量反例](locally-equivalent-tensor-interfaces-at-true-square-peaks.md)

固定活度一时，端点联合空缺概率 \(K_t\) 给出三角质量 \(\sum_{a<t<b}(b-t)K_t\)。可放置的最大两两内部不交、质量至少一的窗口数 \(M_N\) 可由最早结束的贪心精确算出，且 \(M_N+1\) 和真实 \(D(N)\) 至多相差对数因子。因而上下指数均可由窗口数读取。即使要求每个倍长段的联合空缺总量为确定的幂次，并保留平方零点及非平方严格正，抽象递推仍可有两个指数。这个反例定位了所需的真实短窗质量分布，而非单纯的粗尺度总量。[窗口等价与集中反例](triangular-window-packing-for-square-endpoint-pressure.md)

对连续尾窗，在混合的旧域与完整域两份硬核样本上，交换一个平方连通分量，其贡献由分量内的尾点数精确记录。出现明显尾压却无单点可加时，实际样本必须经常有多尾点连通分量。真实诱导宿主能通过只删去旧段的相对极少位置，得到常数尾压与伸展指数稀有的旧配置。该旧域仍保有几乎全部容量和对数压力。完整旧段的端点赔率有额外下界，尚缺关于其多尾点分量的全尺度估计。[换色恒等式与四步实际连接](disagreement-components-in-tail-pressure.md) · [连续尾的稀有反例](rare-old-configurations-and-contiguous-square-tail-pressure.md)

随机标记可使条件双样本的尾点大多孤立。固定任意 \(\delta>0\)，独立保留 \(N^{-\delta}\) 比例的已占旧点为未标记，给定标记后的真实余图最大度以任意多项式高概率是次幂。这里使用同一 Gibbs 样本中所有少量被占旧邻点位置的交换界。原尾压精确分解为标记集合区分两种宿主的相对熵与平均条件尾压。相对熵的导数可以写成真实条件占据率的非负局部散度。目前尚缺在完整前缀的足够多短窗中、对进入低活动度之前的标记信息的上界。[标记后余图及精确导数](marked-prefix-tail-divergence.md)

一次标记的直接尾点封堵可以按平方损失结算，远端守点至多接一个尾点，其累计平方损失由尾点占据后验的总方差控制。少卫点论证保留矩次数依赖后，未标记比例可提高到 \(N^{-o(1)}\)，仍保有足以控制条件换色的次幂剩余度。完全显露直接守点已恢复全部旧边际信息，但有限真实完整区间中，不接尾窗的旧点也能在高活动度复制几乎全部信息。须额外控制间接旧配置重排。[直接封堵与余图参数](direct-blocking-and-quantitative-prefix-thinning.md) · [直接守点与间接标记](direct-square-guards-and-indirect-prefix-marks.md)

逐实际平方边施加固定 Boltzmann 代价得到的对数软配分，在所有 \(N\) 与原对数配分至多差一个对数因子，两者具有相同上下增长指数。有两个真实硬核块的位移实例表明，若用平均跨边数经 Jensen 估计软拼接代价，损失会比实际拼接压强损失大一个固定幂。软模型的跨尺度手段仍需实际控制低冲突尾部。[有限惩罚和真实跨界能量](finite-penalties-for-real-square-edges.md)

低冲突与零冲突之间可比较到准线性阈值。记 \(L\) 为整段硬对数配分，任意分块独立抽样，允许 \(L/\log N\) 阶的跨块冲突，相对于完全不许冲突，只能增加 \(o(L)\) 的对数概率。这里的比值界保留平方图的真实邻域着色，剩下的是低冲突概率自身是否能从小尺度控制。[真实低冲突概率界](low-square-conflict-tails-by-conditioning-on-neighbors.md)

在同一个真实硬核样本内，占据和可直接加入的差有特别的协方差结构。非平方的异点交叉项精确消去，真实平方边上的正交叉项可以用单点平方平移交换压到次幂的平均行和。同一份样本对全部平方步长窗口具有 \(N^\eta\sqrt{D(H)}\) 的统一计数误差，同一份样本的小核也可同时控制满匹配失败的平方根。这里的结论使用固定长度的真实样本。要将它们转给三角窗口，仍需估计在不同尾窗为空的条件下，硬核分布怎样随长度变化。[占据与可加入点](occupation-and-available-square-sites.md) · [同样本的小核 Hall 匹配](gibbs-square-shifts-with-simultaneous-hall-matchings.md)

OpenAI 11 月 24 日的向日葵与欧氏张量提供了共同核心、共享删点和局部限制的可复用结构。利用精确极值性和真平方算术，得到同一 \(s\) 点核心的平方平移在旧集中的加权 Hall 亏损上界。若只容许损失固定比例，例外根数降为 \(s^2N^{o(1)}\)。同一批中的符号校正给模平方差的奇偶筛一个对照，也导出了对 Ford–Gabdullin 模界的改进。对完整整数区间则仍需补上指数保真的跨尺度传递。[原文、方法与量词汇总](ai-research-tools-tensor-lp-and-millennium-2026-11-26.md) · [真平方平移](rh-tauberian-and-sunflower-square-shifts.md) · [模平方上界](sector-bounds-for-mixed-square-difference-moduli.md)

模路线的例外尺度现可定量。对全部正整数 \(m,q\)，\(S(m)/\sqrt m\) 和 \(S(q^2)/q^{3/2}\) 的前 \(X\) 项和均至多 \(X^{1+o(1)}\)。因此在 \(q^2\) 自然宽度内，具备容量承载已经知道的整数下增长指数的根只有负幂比例。多个平方进位可共同重编码且根不必互素，合格历史数仍至多为总历史数的一个固定负幂比例。这个障碍不取决于映射的具体形式，只限制最终模安全表的大小。[全模数均值及多进位量词](mean-modular-capacity-and-multiscale-radix-histories.md)

受 Alpöge–Claude 平滑统计启发，原容量跳点级数的二倍和三倍实轴比值若有同一正幂，即可恢复原指数。一个真无平方差宿主通过单一二倍比值，仍有两个不同的前缀指数。无外力流体论文中的稳定性架构则在固定活度端点递推中给出显式传播预算。全体平方位置允许任意替换，仍只有 \(O(\sqrt N\log N)\) 对数配分误差。可试图在每个长 \(t^\alpha\) 的真实移动窗中估计联合概率总和 \(t^{-\alpha+o(1)}\)。现成的公开证明与本项目已有的峰值接触点结论均尚未提供该输入。[跳点判据和反例](rh-tauberian-and-sunflower-square-shifts.md) · [扰动传播、短窗判据](stability-of-propagated-square-endpoint-errors.md)

平面单位距离图的 Lean 仓库用平移后的独立集作分数着色。把平移计数用于这里，可以求出预先选定取样分布的准确指数。若每次至多察看 \(m=N^{\theta+o(1)}\) 个位置，面对所有大小至少 \((1-\varepsilon)D(N)\) 的真无平方差输入，其中 \(\varepsilon\to0\) 且 \(\varepsilon=N^{-o(1)}\)，最优的最坏情形期望命中比例是 \(N^{\theta-1+o(1)}\)。下界只要随机平移一个普通窗口，上界允许对任意位置集合使用非均匀抽样。允许根据原集合构造新探针时，有待利用的信息正是这种适应性。[真实近极值输入的取样定理](fractional-square-sampling.md) · [上游分数着色源码，2026 年 7 月固定提交](https://github.com/bbeatrix/unit-distance-graph-independence-ratio/blob/62f17656f8788ebc7f244c87af24ed5435e69a5a/UnitDistanceGraphs/SecondBlowUp.lean)

将一个给定极值集只平移一次，再选择若干平方倍率，可以复制同一个删薄后的种子，并保证并集无平方差。在长度 \(M\ge12N\) 的区间内，即使忽略全部冲突，允许任意输入、输出平移，允许每点独立使用所有正负平方倍率，单对平移最多提供 \(O(D(N)\sqrt{M/N})\) 个不同候选。这一数量级可以达到。故在 \(D(N)=N^{b+o(1)}\) 的峰值处，若只要求在平方级宽度中产生至少固定小常数乘 \(D(N)^2\) 个不同候选，最少的平移参数对数恰为 \(\Theta(D(N)/\sqrt N)\)。若每个字母至多用于 \(N^{o(1)}\) 份，则所需平移数至少为 \(N^{b(2b-1)-o(1)}\)；反过来，\(O(1+D(N)^2/N)\) 份就足以产生这么多候选，每个字母仅需使用一份。这些候选之间的平方差仍须处理。[共同伸缩、候选数的正确阶及真实平方冲突的双侧界](common-square-dilation-levels.md)

从另一个方向，任何递增重标号若要对任意输入保持平方边，在长度不超过 \(n^2/(\log n)^A\) 的目标区间内必为平移后乘以平方。这里 \(A\) 是某个绝对常数。允许预先去掉至多 \(n^{1/2-\eta}\) 个输入位置、总变差至多 \(n^{2-\epsilon}\)，仍有同样的刚性。去掉端点的全部平方邻点可用 \(\lfloor\sqrt{n-1}\rfloor\) 个缺口打破它。对依赖具体极值集的编码，图的直积给出正向标准：若在边长约为 \(n\) 的箱中从该输入造出密度至少 \(\sqrt{D(n^2)}\,n^{-1-o(1)}\) 的直积独立码，则能抽取 \(D(n)\ge\sqrt{D(n^2)}\,n^{-o(1)}\)。还须证明这种密度能够达到。[平方差图刚性与缺口反例](square-graph-rigidity.md) · [对数级改进](square-graph-divisor-mean.md) · [直积投影与密度门槛](categorical-square-codes.md) · [Lean 验证的局部恒等式及拉回判据](../../MathlibResearch/SquareGraphRigidity.lean)

另有一个能真正逐层迭代的小例子。取模 \(225\) 的四个原字母，若每一位只允许一张模平方差完全分离的表，至多能选一个字母。用两个余数状态决定下一位，就能在每层保留两个分支，得到 \(D(9\cdot225^kM)\ge 2^k D(M)\)。其意义是展示有限记忆如何解除单层限制，要解决原问题仍需要在任意大峰值上保住相应的分支数。[二状态构造与一般递推条件](stateful-square-branches.md)

沿不同的素数平方切分时，Pell 方程给出一个正向结果。对所有充分大的 \(N\)，能在 \([N^{1/4},2N^{1/4}]\) 内预选五个素数根，其中头两个不同素数可以任意指定。对每个不超过 \(N\) 的正非平方差，总有一个对应的平方进位，使它无论从哪个整数开始，插零后仍是非平方差。放宽两处切口的尺度，三个进位就够。然而预选的平衡素数平方进位只要有 \(o(\log N)\) 个，就存在一个点数达 \(D(N)N^{-o(1)}\) 的真实输入，使每个单独进位在任意相位都只能留下趋零比例的真实无平方差点。这包括前述足以保护全部点对的同一批五个进位。将多坐标联合选码还原成单个整数区间，同时维持可迭代的点数增长，是具体的后续问题。[五切口定理、三切口变体与反向构造](pell-square-cuts.md)

借鉴香农容量项目的联合选码，模 \(145=5\cdot29\) 的最大无平方差余数集恰有十点，单独在两素数坐标选字至多得到八点。这给出对任意真高位输入都可迭代的 \(D(21025M)\ge1450D(M)\)，且 1450 恰是模 21025 的最大安全字母数。增长指数约为 \(0.731335\)，未提高已有全局下界。在由 \(1\bmod4\) 素数组成的任意模数上，还能求出每个偶数次强积中的精确容量。在两个同样最优的 145 字强积码中，一个合写成整数后恰能保留 81 字，另一个可保留 145 字。后者再接两点真高位，仍会出现平方差。[完整推导与显式反例](paley-pair-capacity.md) · [模证书与全尺度放大](../../MathlibResearch/PaleyPair.lean)

反过来，任给一列预先确定的次幂预算，在每个充分大的区间内都能构造一个点数达到 \(D(N)N^{-o(1)}\) 的真无平方差集。同一个集合的四进制表示在任何平衡位置插入一个零后，即使所有候选表各自另选切口、平移和一定范围内的平方伸缩，合计仍只能保住趋零比例。这个比例结论允许构造随预算改变，仍留下为每个尺度专选结构良好的极值种子的可能。[覆盖全部切口的同一个输入](adaptive-zero-insertion.md) · [任给精确极值集的局部扰动](single-digit-padding.md) · [两种有限恒等式的 Lean 证明](../../MathlibResearch/DigitPadding.lean)

逐位合法的树即使构成整个区间的不交分割，且总数达到最佳指数，逐棵选普通表仍可损失几乎全部质量。允许各棵树自行分配预算也会遇到该现象。转向整数纤维后，对每个大平方 \(m\) 能构造同一个无平方差高位集，使相对宽度趋于一时，真实平方差恰好见证全部模冲突；这对各纤维独立删去一定数量的点仍成立。[完整分割与预算](bulk-square-cover.md) · [两层树中成批的等差数列](progression-forests-in-digit-trees.md) · [高位集的构造与所需宽度](universal-high-template.md) · [平方自由长行的正向递推](squarefree-row-packing.md)

取 \(N=n^2\)，在任一真实极值集上按平衡的素数平方 \(Q\asymp n\) 分成高、低两位。在几乎所有这样的进位上，若每张表的低位数字必须无平方差、高位按前缀任意自选，为保留半数的原点恰需要 \(\Theta(Q/D(Q))\) 张表。若允许一张表在每个节点另选进位并继续分解低位，其最优覆盖数经文中规定的两个极限后具有指数 \(1-b\)，其中 \(b\) 为 \(D\) 的上增长指数。两种表示所需表数的最坏比值，其指数恰为原问题的振幅 \(b-a\)。一族真实的平方步长等差数列排除了把每棵树的全部叶子逐棵重着色来消除这个差距。[覆盖数等式与反例](carry-language-normalization.md) · [固定进位下达到上指数的反例](entropy-dimension-and-square-interfaces.md)

在平方进位 \(P=42436\) 上，有一个显式的十六点无平方差种子。如果每个高位必须用同一组模 \(P\) 完全分离的数字，最多用三个。若允许高位模四的余数决定低位，任何给定的合法高位集合都恰能放大四倍，且可重复。这使此前的 \(4/3\) 比值上界取等。另一方面，对任意大尺度极值种子，只用十六种固定数字集便能组成一棵无限前缀树，其每个节点都有至少 \(D(P)/16-1\) 个子数字，同时实现离端部一个绝对常数以外的所有和及所有非平方差。证明控制了各个词长的实际码数，仍以原种子在相应词长已有的无平方差码为输入。[周期四的取等例](mask-local-sections.md) · [数位树的定理及进位证明](carry-language-normalization.md) · [逐点赋值清单和跨窗口上界](periodic-polynomial-density.md)

Lin–Li 的 AI 辅助和差集证明用 39 进制整数列调节和、差两种运算。把列换成随机完整余类，并按照整数端点间距排放，得到一个关于真实极值集的结论。对任意预先指定的极值集，仅改动 \(o(D(N))\) 个点，就能同时实现距取值端点一个绝对常数以外的全部和及全部非平方差，所有平方差仍被排除。同一个 \(N^{1/2+o(1)}\) 点的子集就可见证这些性质。因而高峰能否重复，不能由近极值种子的差集中缺少哪些单个非平方数来决定。Jones 的另一个高次幂仓库记录了模 21 的强积反例：\(\{0,2\}\) 在整数模 21 避开双向平方差，各素数坐标上的无向图却都连接这两个投影。这也限制了逐坐标推断的适用范围。[完整覆盖的证明与端点反例](complete-nonsquare-differences.md) · [由整数列开始的推导](near-extremal-sum-difference.md) · [Lin–Li 固定版本](https://github.com/linhaowei1/sum-diff-proof/tree/f53f84223b48457ac922836b661227309d9340c3) · [Jones 的更正](https://github.com/JD-Jones-ASES/rk-lean/commit/e8a9ff1130b69a858db600c6536b56052ecf65a6)

十码字的函数域反例可以产生一个真实的整数放大式 \(D(4389^{2j}M)\ge43890^jD(M)\)。将同一思路推广到任意多个模四余三素数、任意深度的局部三圈、相关选词和整数的实际先后顺序，其单向模检验仍至多认证 \(O(N^{0.725154})\) 个点。去掉三圈条件，每个偶数位任选至多三个数字，对素数 3、7 及所有不小于 11 的素数，仍至多 \(O(N^{0.731656})\)。用各余类投影的熵代替字母数，还得到对任意整数集适用的必要条件，量化投影分布与模平方差后继数之间的关系。这些边界来自循环三角形的低秩表示及真实整数在固定余类中的纤维。原多项式定理及整数版本的 Lean 主定理使用不同的元素类型。[整数转移、秩证明与纤维上界](ternary-integer-transfer.md) · [整数证书](../../MathlibResearch/TernarySquareTransfer.lean) · [有序三元词的 Lean 秩界](../../MathlibResearch/OrderedTernaryRank.lean) · [函数域源代码](https://github.com/JD-Jones-ASES/ns-lean/blob/035e9b0c147630e35631e4401433660f695d1fba/Solution.lean)

两项 AI 辅助上界有不同的形式验证范围。九月 OpenAI 主定理给出某个固定 \(c>0\) 的 \(D(N)\ll N^{1-c}\)。十一月 Naslund 纸面预印本给出 \(D(N)\ll N^{0.9999873}\)，配套 Lean 定理带有解析和数值假设。在每个充分大尺度上，代入五进纤维计数可知，对于达到本项目已得全尺度下界固定比例的任一真无平方差集，至少一半的点各有 \(\gg N^{0.15013931864846}\) 个更大的点，正差在 \(\mathbb Q_5\) 中为平方。在稠密集合内，这个上界还强制出现可逐步选择根素因子的长平方差路径。[五进正差的计数](local-square-conflict-distances.md) · [有向路径的证明](multiscale-containers.md) · [九月的正式定理](https://github.com/openai/math/blob/main/lean/OAI/Combinatorics/SquareDifference/Main.lean) · [十一月的形式化假设](https://github.com/enaslund/sarkozy-upper-bound-0.9999875/blob/bddc800fadcb7efc3397d8a3dfe7a3ce2d7fbe84/lean/TRUST_MAP.md)

另一个可用于原题的外部结果来自图论。若 \(a=\liminf\log_ND(N)<b=\limsup\log_ND(N)\)，在后继低谷上取由峰值字母组成的全体词，其平方差图的色数至少是尺度的一个正幂。Li 在边数受色数多项式控制时的定理给出任意固定围长、色数仍为正幂的子图。这里可以删边，可同时预先剔除只涉及很少数位的边。若要借此解决原题，尚须证明这些特定整数词集无法支持所要求的子图。另一路来自 Shallit 十一月的六字母词，Pell 方程给出无穷多个平方进位上的实际整数平方冲突。[图论推论与条件](personal-square-root-scales.md) · [六字母词的反例](balanced-square-words.md) · [Li 的定理](https://arxiv.org/abs/2606.17901) · [Shallit 的预印本](https://arxiv.org/abs/2611.24441v1)

## 怎样把一个峰值尺度传到所有更大的尺度

对 \(D(n)\) 个预选极值种子，可在平方级宽度的共同目标区间中给每个种子同时保留至少 \(n^{0.508336708106-o(1)}\) 个抛物线像，总量至少 \(n^{1.266412539971-o(1)}\)。概率版本显示即使各行独立平移，全局选择也能越过只删高端点所得的 \(n^{1+o(1)}\) 门槛。控制目标集合的密度和平均平方度所能保证的比例，仍受较短区间的 \(D(u)/u\) 约束。在模数和伸缩方面，还可分别限制全部有界素因子复杂度的方模，以及自然位宽下远高差能命中的素数根数。[每行配额、Lean 归纳及指数缺口](packing-row-quotas.md) · [随机下尾和全局选点上界](random-fiber-translations.md) · [逐个复合模数的约束](ternary-integer-transfer.md) · [自然位宽的远高差分离](polynomial-cartesian-dilation.md)

若把逼近极值的整数种子逐行做有理函数重排，在保持输入点数指数、输出宽度至多 \(n^{2+o(1)}\) 的条件下，任意固定次数的有理函数只需考察多项式，而且可再保留同一指数数量的输出，使各行共用二次项和小公分母。在固定输入差 \(h\) 后，新的平方冲突是输入位置 \(x\) 的一次式等于 \(dr^2\)。作为可行的拼接例子，抛物线 \(x(x+1)\) 上预先选好的 \(o(\sqrt{\log n})\) 个无平方差图案可用不同整数平移放进长度 \(2n^2\) 的区间，保住总点数的 \(1-o(1)\)。还可从原始整数种子出发，用同一个二次函数和不同平移，把任意预选的 \(\lfloor n/D(n)\rfloor\) 个极值集几乎完整地放在宽 \(O(n^2\log^4 n)\) 的区间内。对独立均匀选行平移、将每条跨行冲突的较高端点同时删除的规则，总存留的期望至多为 \(n^{1+o(1)}\)。对固定 \(\delta>0\)，取得 \(n^{1+\delta}\) 个点的概率至多为 \(\exp(-n^{\delta-o(1)})\)。若某个共用非零二次项的方案在峰值达到 \(n^{2b-o(1)}\) 个不同的无平方差输出，则其行判别式至少得占据 \(n^{3b/2-1-o(1)}\) 个宽 \(\sqrt n\) 的窗口。[有理函数的归约与抛物线拼接](quadratic-row-gluing.md) · [整数平方冲突的 Lean 等价定理](../../MathlibResearch/QuadraticRows.lean)

对另一条直接用整数平方 \(q^2\) 拼接的路线，若下、上增长指数不同，则同一个低位峰值集与同一个高位极值集，在连续一段 \(q\) 上必须各自出现多项式数量的平方冲突，并且不同 \(q\) 的冲突不能共用同一对顶点。只从同尺度的两个素数构造模数也受到限制：对大小至少 \(N^{0.758075831865}\) 的集合，在预先指定的 \(N^{o(1)}\) 行内任意重排模余类后，凡能以 \(N^{-o(1)}\) 比例保留点数的素数对，都必须碰到一张至多 \(N^{0.116925+o(1)}\) 个素数的名单。图的分割给出独立的检验：平衡切开任何精确极值集的环境时，若要求保存全部近极值配置的相容性，则两侧不能只用少量笛卡尔块合并。[多幅互不共边的真实平方差图](polynomial-cartesian-dilation.md) · [例外素数集](ternary-integer-transfer.md) · [每个极值集附近的两侧相容矩阵](local-square-marginals.md)

在 Naslund 的九个分量上重新分配区间宽度，得到 \(\alpha=0.758075831865\)。存在与尺度无关的 \(c>0\)，使所有正整数 \(X,M\) 都满足 \(D(XM)\ge cX^\alpha D(M)\)。与 Naslund 预印本定理 1.1 所列指数相比，增量为 \(6.41184\cdot10^{-11}\)。反过来，固定这六条素数链、两张低位图及其提升方式，以及二进状态和分支后，允许调节全部九项预算与两图的可行宽度，这组矩判据能认证的指数上确界至多为 \(0.758075831980\)。夹逼区间宽 \(1.15\cdot10^{-10}\)。[有限块的放大与基线复算](repacked-interval-exponent.md) · [改进证书与固定规则的上限](fixed-alphabet-optimality.md)

两个小例子能区分不同的拼接方法。九进制最优四字母表 \(\{0,2,5,8\}\) 重复两位时，16 个词恰能保留 13 个。改用四进制字母 \(\{0,3\}\)，即使任意联合选词，若每对词的两个方向差都须在二进整数中非平方，\(n\) 位词也至多保留 \(2^{\lceil n/2\rceil}\) 个，且可达到。结合真实整数的先后顺序，只对正方向排除平方，两个秩窗口就能确定性地保留至少 \(c\,2^{0.5597726020\ldots\,n}\) 个。这个指数在仅检查首个不同十六进制块的模 16 规则下还有匹配的渐近上界。进一步保留下一位信息，四种窗口可达到 \(c\,2^{0.5628n}\)。若坚持仅以正差在二进整数中非平方为证，97 个窗口状态给出该模型下所有相关码的上界 \(C\,2^{4n/7}\)。要将此构造用于原题，还须对逼近上增长指数的一列字母表证明相应的保留量。[局部检验的精确容量与联合选词构造](digit-position-density.md) · [九进制反例与长程冲突](entropy-dimension-and-square-interfaces.md) · [有限宽度拼接的精确门槛](finite-transfer-rigidity.md)

大集合也不能由低倍增来解释。若固定 \(2^d\le K<2^{d+1}\)，添加 \(|A+A|\le K|A|\) 约束后的逐尺度极值，与避免正平方的中心对称秩至多 \(d\) 广义等差数列的最大基数只差常数因子。由二维界，大小达到 \(N^{20/27+\sigma}\) 的无平方差集必有 \(|A+A|\ge(8-N^{-c_\sigma})|A|\)。另一条直接面向峰谷的检验使用每个点的平方邻根，看它们是否同时散布在互不相同的差长档和素数赋值档。外部邻根可以很密，最后保留的子集内部如何分布才决定能否拼接。[小倍增极值的等价与和集下界](small-doubling-square-differences.md) · [逐点尺度匹配、收敛判据与反方构造](personal-square-root-scales.md)

设 \(\gamma=0.758\)，取 \(D(N)/N^\gamma\) 达到此前纪录的尺度 \(N\)。给每个点自选一个至多 \(N^{0.506}\) 的模数，其素因子都至少为 \((\log N)^{62.5}\)。每个精确极值集几乎全部点都可两两配成 \((x,y)\)，秩差至少为集合点数的一半向下取整。存在 \(1\le r\le\sqrt{N-1}\)，使 \(r^2\equiv y-x\pmod{\gcd(M_x,M_y)}\)，且 \(0<(y-x)-r^2\ll N^{0.996}\)。其中 \(M_x,M_y\) 是两端的模数。对较早的低谷，匹配估计还可直接代入该处的 \(D(n)\)，从而缩短与此低谷相应的根窗口。[短根匹配、具体参数及低谷估计](quadratic-sign-matchings.md#L86)

现在可以在原位置把多个先前各自安全的组拼起来。对 \(k=o(\log N)\) 个预先指定的组 \(X_i+F_i\)，若每个固定形状只有有界多个点，形状和起点集的直径均至多 \(N\)，且每个起点集至少有 \(N^\beta\) 个点（\(\beta>0\) 固定），可用共同的两个模四余三素数，使每组保住 \(N^{-o(1)}\) 比例的起点及其全部形状，并保护所有跨组差。反方向，在 \(\gamma>3/4\) 的左纪录上，即使每点各选一张只含大奇素数的名单，若每张表的素数乘积至多 \(N^{2\gamma-u}\)，其中 \(u>0\) 固定，素数均至少为 \((\log N)^{1/(2\gamma-3/2)}\)，仍可把几乎整个极值集配成实际距离至少 \(2^{-1/\gamma}N-1\) 的点对。每个差在两端全部共同素数的任何幂次下都是平方。这说明宏观拼接必须处理这些局部检验漏过的真实非平方差。[逐点变模、远匹配与两素数拼接](quadratic-sign-matchings.md) · [有界冲突度时同时保留每个组](simultaneous-high-fibre-gluing.md) · [固定平方进位时对高位模板作短平移](simultaneous-square-columns.md)

若放松实际的平方差条件，跨尺度估计需要检验放松了哪些根。当误差根很稀疏，且在一个固定幂次范围中对一段随尺度增长的小整数伸缩都只有亚幂个例外，可以原位删除冲突并保住点数指数。只逼近平方步长的 Fourier 算子则仍容许增长指数振荡。[误差根的传播、有限恢复定理与反例](sparse-root-spectral-stability.md)

令 \(b=\limsup_{N\to\infty}\log D(N)/\log N\)。在达到上指数的一列尺度上，每个精确极值集都含有 \(x+p^2U+V\)，其中 \(|V|=4\)，\(|U|\ge N^{4b-3-o(1)}\)。四点形状的直径至多为平均间距 \(N/D(N)\) 的 \(O(\log^2 N)\) 倍。一个素数 \(p\equiv1\bmod4\) 同时见证 \(V\) 的全部非零有向差为二次非剩余。因此对每个 \(v\in V\) 可以独立换入任意整数无平方差集 \(U_v\)，并集 \(\bigcup_{v\in V}(x+v+p^2U_v)\) 仍无平方差。证明先用 Gallagher 较大筛在短窗内找到可被单个素数分开的四点，再计数同一形状的平移。不同四点组可以覆盖极值集的 \(1-o(1)\) 比例，跨组同时替换时如何排除平方差仍待证明。[四点抽取与重复次数](coprime-square-rectangles.md) · [整数同余矩形的 Lean 定理](../../MathlibResearch/ResidueRectangles.lean#L30)

若改由实际点对放大，可以把困难定位在余类之间。对任意 \(D(j)/j^\gamma\) 的左纪录 \(N\) 和任意平方模数 \(4\le M\le D(N)/2\)，每个非空余类取两个极端点，它们除以 \(M\) 后的跨度 \(d_r\) 满足 \(\sum_r(d_r/(N-1))^\gamma\ge 1/2\)。若 \(M\ge N^\epsilon\)，只需从中保住 \(N^{-o(1)}\) 的相容权重，便可以把逼近 \(b\) 的指数传至所有大尺度。然而，若每对可自选 \(M_i=q_i^2<N\) 且 \(\Omega(q_i)=o(\log N/\log\log N)\) 一致成立，有序相容族至多有 \(N^{3/4+o(1)}\) 对。这一限制只针对该放大判据。两个跨区间反例则表明，只控制冲突平方根的数量，或只调节两个图案的有理平方缩放比例，都不足以保证全部点相容。[跨度与相容上界](ranked-pair-period-budget.md) · [按素数模四余类加强的界](ranked-pair-prime-signs.md) · [稀少平方根的反例](exceptional-square-roots.md) · [有理平方缩放的反例](rational-square-slopes.md)

若一个周期集 \(B+t\mathbb Z\) 避开 \(1^2,\ldots,H^2\)，且 \(t-2H\le |B|/64\)，则其一个固定正比例的子集完全排除非零模平方差。这部分余类可以反复放大。取 \(Q\) 为 \(t\) 的最小完全平方倍数，每个模 \(t\) 余类在模 \(Q\) 下的全部 \(Q/t\) 个提升都能保留；任意次重复及最终高位的整数极值集均已通过 Lean 验证。短周期路线有一项额外的数学代价。若它在逼近真实上指数 \(b\) 的尺度保住密度，会同时产生奇平方自由 \(q\) 上大小为 \(q^{2b-1-o(1)}>\sqrt q\) 的模分离集，从而反驳 Ruzsa 的另一个猜想。[短周期抽取与两个猜想的关系](short-period-root-orbits.md) · [初等短缺口证明](short-period-half-root.md) · [全尺度放大的 Lean 定理](../../MathlibResearch/ShortPeriodLift.lean#L68)

对四点抽取，还可算出反复使用这一规则的最佳指数。若每个节点任选一个模四余一素数、至多四个彼此分离的模 \(p\) 余类，甚至允许它们在模 \(p^2\) 的全部提升，则最佳指数是 \(\log_{25}10=0.715338\ldots\)。限定每次使用恰好四个低位余类时，最佳指数是 \(\log_{29^2}116=0.705846\ldots\)。两者均有取等构造。更一般地，允许任意多个低位和逐分支改换模数，若想在累计模数 \(N^\delta\) 到 \(N\) 的路径终端保住 \(N^{-o(1)}D(N)\) 个原点，在 \(\gamma>3/4\) 的左纪录上，绝大多数保留点的路径必须让 2 与模四余三素数在累计模数中的对数份额接近或超过 \(4\gamma-3\)。[两至四个余类的最佳指数与一般路径估计](record-residue-trees.md)

对一般截断周期，所有未检测平方的局部平方根都须同时接近一组有界分母有理数。根截断 \(H\) 与奇平方自由周期 \(t\) 同阶时，这允许用素因数的大小与模 4 余类排除一批候选周期。对于具有许多小素因子的周期，还能直接从指定的解中抽取保指数的模分离子集。[有理逼近、加权计数及素因子限制](short-period-rational-arcs.md) · [按素因子分组的原位抽取](short-period-many-primes.md)

另一条路线允许有次序的模平方差。它从同一个整数无平方差集里的若干对端点出发，给每对一个平方模数，并要求跨对的模平方方向与两个实际区间的次序一致。若有 \(K\) 对满足这些条件，则每个 \(0<v<\log_{N-1}K\) 都给出对所有 \(X,M\ge1\) 的 \(D(XM)\ge c_vX^vD(M)\)。在大小至少为 \((1-1/\log N)D(N)\) 的集合中，可认证的最大配对数本身已有增长指数。证明原题仍需把配对数与实现上指数的 \(D(N)\) 做足够紧的比较。反方向，若上下指数确实不同，峰值极值集的高低位重组点绝大多数都必须被第三个点以长平方差阻塞。[变模配对与已存在的配对指数](ranked-type-homogenization.md) · [极值集的重组与长平方差](trough-square-progression-recombination.md)

长度 73 给出可以逐点核验的例子。其十二个精确极值集均有 20 点，其中一个能把全部点用十个模 25 的对子覆盖。重复该例的十个低位数字 \(j\) 次，以 \(\{0,2\}\) 作高位，共有 \(2\cdot10^j\) 个点。在 \(j=1\) 时恰好达到 \(D(73)\)，但这套构造的渐近指数为 \(\log_{25}10=0.715338\ldots\)，低于已知的 \(0.7580758\ldots\) 下界。原配对判据所要求的逼近上指数的一列尺度在这里确实不可省略。[十二个极值集的配对与证明](ranked-type-homogenization.md) · [配对穷举](../../research/ranked_extremizer_pairs.py) · [Naslund 的全尺度下界](https://hexagonmath.org/pdf/2610.00151v1)

## 指数振荡需要多长的纪录空档

令 \(b=\limsup_{n\to\infty}\log_nD(n)\)。存在一列达到上指数的区间长度 \(N_j\)，使每个 \(I_{N_j}\) 中的精确极值集都包含两个相邻、等宽、宽度为完全平方 \(n\asymp N_j\) 的窗口中的见证点。每窗至少含 \(\big((2^{1/b}-1)^{-b}-o(1)\big)D(n)\) 个点。取已知下指数界，系数至少约为 \(0.73718\)。证明把点按次序平分，再用 \(D(x)/x^\alpha\) 的纪录控制两半的跨度。另有一个可精确核对的例子：在相邻长 49 的窗口各取 12 点可行，两窗都取 13 点已不可能。[抽取证明和有限例子](quantile-square-windows.md) · [端点窗口计数的 Lean 证明](../../MathlibResearch/TranslateUnionGrowth.lean)

若预先指定两组允许位置、排除所有跨窗平方差，则当间距 \(h\ge n\) 满足 \(h/n^{4/3}\to0\) 时，较小一组的最大规模为 \((3/8+o(1))n\)。当 \(h/n^{4/3}\to\infty\) 而 \(h/n^2\to0\) 时，该值变为 \((1/2+o(1))n\)。这两个常数是相对于全部位置的密度。对于实际的无平方差图案，当 \(h/D(n)^2\to\infty\) 时，可在每个指定右窗保留预给极值图案某个平移的 \((1-o(1))D(n)\) 个点，左窗则保留全部输入。[临界幂次 \(4/3\) 两侧的证明](square-window-spacing-threshold.md) · [线性间距的平方和估计](separated-window-square-sums.md) · [远窗构造](separated-window-correlations.md)

对每个事先指定的精确极值集 \(A\subset I_n\)，可以在原位置抽出同一个 \(B\subseteq A\)，使 \(B\cup(K_i-B)\) 对每个给定整数 \(K_i\) 都无正平方差。当中心数 \(k\) 满足 \(\log(k+2)\log\log(k+3)=o(\log n)\) 时，能保留 \(D(n)n^{-o(1)}\) 个点。若允许自行选择包含 \(B\) 的余类而不指定输入，最坏的最小排除模数 \(Q_*(k)\) 满足 \(\log Q_*(k)\sim\log k\log\log k/\log2\)。原题仍需控制从一个尺度到另一个尺度时 \(D\) 增长了多少。[原位抽取的大筛证明](in-place-square-reflections.md) · [自由选择余类的模数上下界](separated-window-square-sums.md) · [有限余类的 Lean 证书](../../MathlibResearch/SquareSumMasks.lean)

一个等价的单序列判据是考察从 \(2^j\) 到 \(4^j\) 的增益。对任意实数 \(L\)，若 \((\log D(4^j)-\log D(2^j))/(j\log 2)\to L\)，则 \(\log_nD(n)\to L\) 对全部整数成立；原指数收敛也推出这列增益收敛到同一个 \(L\)。正反方向已有 Lean 验证。增益本身能否收敛仍待解决。[定理及定量形式](power-contacts-and-windows.md) · [Lean 证明](../../MathlibResearch/PowerScaleGrowth.lean)

令 \(a,b\) 分别为增长指数的下极限和上极限。对固定 \(\gamma<b\)，列出 \(D(n)/n^\gamma\) 严格创新高的尺度 \(r_i\)。若指数收敛，每个 \(0<\gamma<b\) 都满足 \(\log r_{i+1}/\log r_i\to1\)。若 \(a<b\)，则对每个 \(a<\gamma<b\) 都有一列从 \(r_i\) 延续到 \(r_i^{1+\eta}\) 的纪录空档，\(\eta>0\) 固定。低谷两侧的长度可以利用命题 1 和区间分割分别定量估计。另在一列实现 \(b\) 的尺度 \(n_j\) 上，每个精确极值集的首个安全平移都至少为 \((2^{1/b}-1-o(1))n_j\)。用于后一结论的三个有限集不等式均已用 Lean 证明。[纪录判据、窗口不等式与检验](power-contacts-and-windows.md) · [Lean 定理](../../MathlibResearch/TranslateUnionGrowth.lean)

对每个固定的 \(1<\lambda<2^{1/b}-1\)，使每一个精确极值集都不能在正距离 \(h\le\lambda n\) 内完整复制的整数尺度 \(n\)，具有正的下对数密度。有限问题中，若同一无平方差集合的两个长 73 窗口都含 20 个点，起点的最小可能距离恰为 125。证明给出达到该值的两个窗口，独立穷举核对了所有极值图案。[尺度密度的证明及 73 格的精确例子](power-contacts-and-windows.md) · [复现实验](../../research/record_window_check.py)

精确极值集还有另一种跨尺度计数方法。把一个极值集按长 \(n\) 的区间切开，在保留块内原有点的前提下任意补全。以真实的长平方边与原极值集做最大匹配，所有块的未匹配点数之和可在相对误差 \(O(1/\log n)\) 内恢复原集点数。可用它检验放大时丢失的点数。对纪录尺度的进一步分析，另有有理主弧分母数与小尺度实际极值的估计，以及一个三素数模字母表严格落后于整数区间的例子。[局部替换与匹配](exact-extremizer-exchanges.md) · [纪录极值集的平方和频谱](record-square-spectrum.md) · [三个素数分量的例子](mixed-prime-prefix-modules.md)

## 在平方尺度上复制同一个低位集合

对任何预先指定的精确极值集，可以在原位置微调 \(o(D(n))\) 个点，得到大小仍为 \((1-o(1))D(n)\) 的无平方差集，使全部 \(1\le h\le n^2/(\log n)^8\) 都不能将其完整复制两份，而 \(h=n^2+n\) 对任何输入都能复制。若允许从每份统一删点，对 \(k=\lfloor n^\theta\rfloor\) 个不同平移、总宽 \(O(n^2)\)，同一坏输入至少需要删去 \(n^{\min(2\theta/3,1/2)-o(1)}\) 个点；平移量为等差数列时，至少须删 \(n^{\min(\theta,1/2)-o(1)}\) 个。这里 \(0<\theta\le1\) 固定。证明同时在许多整数位移上植入端点互不重叠的平方冲突。[平移距离、两种删点下界与有限枚举](translation-matchings.md)

从大尺度往回抽取，在每个精确极值集 \(E\subset I_N\) 内，可用若干块覆盖除 \(D(N)/\log N\) 个以外的点。每块含 \(\gg D(N)^4/(N^3(\log N)^4)\) 个不交的同形四点平移，一条方向在自然宽度的行内移动，另一条只改变行号。不同块可以使用不同方向。另在固定平方进位 \(Q=1\,750\,329\) 的模平方差模型中，联合选择两位可以比最优单块的独立重复多出至少 \(53/49-1\) 的比例，对任意起始的整数区间都可应用。[反向抽取的定理](reverse-square-rectangles.md) [两位与多位的容量证明](mixed-ternary-seven-alphabets.md)

令 \(a=\liminf\log_nD(n)\)。在所有无限无平方差集 \(C\) 中，把其最不利起点的放大指数定义为 \(s(C)=\lim_{r\to\infty}\log_r\inf_m (1+C(mr))/(1+C(m))\)，其中 \(C(n)=|C\cap I_n|\)。有 \(a=\max_C s(C)\)，达到最大值的 \(C\) 可使 \(C(\lfloor\lambda n\rfloor)/C(n)\to\lambda^a\) 对每个固定 \(\lambda>0\) 成立。这个无条件构造实现了下指数。若还要判定原极限，需让这样的正则变化计数在所有尺度满足 \(\log C(n)=\log D(n)+o(\log n)\)。[无限集的构造及与原问题的等价性](stable-dilation-extremizers.md)

取任意实现 \(D(n)\) 的集合 \(A\)。只要 \(kD(n)\log(2k)=o(n)\)，就能从 \(A\) 统一删去 \(o(D(n))\) 个点，将余下集合沿等差数列完整复制 \(k\) 份，所有点都在 \([0,n^2)\) 内，任意两点均无正平方差。可取 \(k=\lfloor n/(D(n)(\log n)^2)\rfloor\)，已知幂次上界保证这个份数按固定正幂增长。证明利用不同高位对可能有同一个差，使一次删点能消除多行的平方冲突。若高位也预先指定为某个近极值集，则可从中随机选 \(k\le n^{-\varepsilon}\sqrt{n/D(n)}\) 个高位，得到同样的低位保留比例，输出在 \([0,2n^2)\)。[共同删点的估计与有限枚举](common-alphabet-amplification.md)

在同一批特定的近极值输入上，若要在宽 \(O(n^2)\) 的区间内放入 \(k=n^\theta\) 个不同平移，所有平移使用同一个低位子集，则共同删去的点数至少为 \(k^{0.7580758318008816/2}n^{-o(1)}\)。对足够小的固定正数 \(\theta\)，这个必要量和上段的 \(o(D(n))\) 保证同时成立。另从反方向将大区间编码到两个小坐标，若要求每张映射对其定义域内的所有无平方差集都有效，则最小分数覆盖代价为 \((1+o(1))(n/D(n))^2\)，只产生渐近平凡的上界。[允许局部删点的障碍](periodic-row-product-obstruction.md) [投影的分数覆盖代价](reverse-square-projections.md)

在同时禁用 \(r^2-1,r^2,r^2+1\) 的问题里，记相应极值为 \(B_1(N)\)。同时使用对数多个素数余类可得 \(B_1(N)\gg N^{1/4}\log N\,D(\lfloor\sqrt N\rfloor)\)，较单余类构造多出一个对数因子。[多余类构造和纤维匹配证明](multiple-residue-square-bands.md)

## 平方尺度上的复制成本和区间分布

即使高位只选 \(\{0,2\}\)，完整复制指定低位集也可能要求接近二次的位移。对所有充分大的 \(n\)，有同一个无平方差 \(A\subset[0,n)\)，满足 \(|A|=(1-o(1))D(n)\)，而对每个 \(1\le q\le n/(\log n)^8\)，\(A\cup(A+2q^2)\) 均含有正平方差。另一方面，对任意无平方差低位集均可找到 \(q=O(n)\) 安全复制。因此，最坏的近极值输入所需最小 \(q\) 的对数指数恰为一。证明用少数无平方差点组同时实现所有这些 \(q\) 的冲突；允许删去植入的少量点后，仍可能保住原增长指数。[两尺度定理和反例的完整证明](polynomial-cartesian-dilation.md)

对于固定高位 \(\{0,2\}\)，舍去固定比例即可恢复自然尺度。取 \(3\nmid q,\ q^2\ge n\)，保留 \(A\) 中点数最多的模三余类 \(A'\)，则 \(|A'|\ge|A|/3\)，跨两份的正差恒为 \(2\bmod3\)。另一种整组复制适用于任何固定的正整数无平方差图案 \(B\)：能选一个模数 \(W\)，使 \(p\equiv-1\bmod W\) 的素数生成的半群中的每个 \(k\) 都给出一份 \(k^2B\)，全部拷贝两两不交，且其并仍无平方差。这个轨道自身的点数指数为 \(1/2\)。[同时允许的平方伸缩及其全尺度点数](square-orbits-of-finite-patterns.md)

从上界一侧，把 \([0,n^2)\) 划为 \(n\) 个长为 \(n\) 的区间。若 \(k=o(n/D(n))\)，则在比例趋于一的 \(k\) 元区间组中，可以逐区间预先指定任意极值模板，经一次短平移并仅删去 \(o(D(n))\) 个点，将它们同时放入同一个有 \((1-o(1))D(n^2)\) 个点的真实无平方差集。对此类近极值集合做覆盖，若每个容器大小至多为 \(D(n^2)n^{o(1)}\)，沿逼近上指数 \(\overline\alpha\) 的尺度至少需要 \(\exp((1-\overline\alpha-o(1))n/D(n))\) 个容器。[区间饱和、容器数和仅检查部分区间的损失](block-saturation-and-marginals.md)

两侧都禁用 \(r^2-1,r^2,r^2+1\) 时，在素数 \(p\equiv3\bmod4\) 的倍数中有一个可精确比较的极值。在 \([0,p^2n)\) 中，若 \(p/\sqrt n\to\infty\)，这条数列最多能取 \((1+o(1))pD(n)\) 个点，且用任何一个普通极值集都能构造出这么多。对全区间，令 \(B_H(N)\) 禁止 \(r^2+[-H,H]\) 中的正差，则 \(B_H(N)D(H+1)\le D(N+H)\)；在 \(\log(3H)(1+\log\log(3H))^2=o(\log N)\) 时又有 \(B_H(N)\ge N^{1/4-o(1)}D(\lfloor\sqrt N\rfloor)\)。[双侧加厚的证明、精确实例与实验](two-sided-square-bands.md) [Lean 进位引理](../../MathlibResearch/SquareOffsetLift.lean#L50)

## 把单个平方差加厚成一个区间

若 \(D_H^+(N)\) 禁止每个整数区间 \([r^2,r^2+H]\) 内的正差，\(r\ge1\)，则在 \(\log H(\log\log H)^2=o(\log N)\)、\(H\to\infty\) 时，无条件地有
\[
 \frac{\log D_H^+(N)}{\log N}
   =\frac{\log D(N)}{\log N}+o(1).
\]
证明在一个真实极值集合里取点最多的模 \(P\) 余类，其中 \(-1,\ldots,-H\) 在模 \(P\) 下都不是平方。这样至少保住 \(D(N)/P\) 个点。用多尺度乘法大筛可取 \(\log P\ll\log H(\log\log H)^2\)。若同时要求检测所有有符号整数 \(|d|\le H\) 并让 \(P\) 为完全平方数，则任何通用模数均须 \(\log P\ge(1/\log2-o(1))\log H\log\log H\)。这种模数可以无损复制任意有限种子，但它的位宽代价阻碍了直接迭代。[上下界、单侧加厚与最小模数实验](universal-square-modulus.md) [多尺度大筛证明](universal-modulus-large-sieve.md) [Lean 极值不等式](../../MathlibResearch/UniversalSquareRadix.lean#L166)

另一条直接针对原题的判据只涉及平方尺度及一条立方轨道。若平方亏损 \([2\log D(n)-\log D(n^2)]_+\) 对权重 \(1/(n(\log n)^2)\) 可和，则归一化指数具有连续的 \(\log_2\log n\) 周期轮廓。在此条件下，仅需 \(N_j=2^{3^j}\) 上的归一化立方负亏损平均下极限为零，轮廓就必须是常数。两项关于真实 \(D\) 的亏损估计仍待证明。两个整数值反例表明继续削弱这些条件时可能出现何种振荡。[完整证明和两个反例](power-defect-criterion.md)

还有三种检验种子的方法。每个结点自行选素数的数位树仍有 \(3/4\) 的指数上界。用一个九进制极值种子生成长度 \(k\) 的词时，精确识别真正整数平方差的分层判别程序需要 \(\Theta(3^k)\) 个状态。在连续尺度上，保留 \(D(N)N^{-o(1)}\) 个点可以实现指定的任意宏观概率分布，故仅指定该分布无法约束 \(D(N)\) 的指数。[自适应素数树](adaptive-prime-trees.md) [九进制整数差判别](word-square-state-complexity.md) [连续分布和离散能量](continuum-profiles.md)

## 在同一个集合内比较两个尺度

对每个充分大的 \(N\)，若要求包含一个给定种子的所有无平方差集都至多有 \(N^{-0.04}D(N)\) 个点，做到这一点所需的最少种子点数介于 \(c\sqrt N\) 和 \(C\sqrt N\log N\) 之间。因此该点数的对数指数恰为 \(1/2\)。上界把 \(O(\sqrt N\log N)\) 个互无平方差的点放入各个素数倍数余类，使它们的每个扩张都只有 \(N^{2/3+o(1)}\) 个点。下界在原位置保住任意足够小的种子。这是对指定点的延拓问题的结论，Ruzsa 所问的最大点数 \(D(N)\) 仍须独立比较。[种子大小的双向界和完整证明](small-maximal-extensions.md)

若事先指定 \(o(\sqrt N)\) 个互无平方差的整数，可以把它们全部原位保留在同一 \(N\) 点区间的一个无平方差集里，且总点数达到 \((1-o(1))D(N)\)。因此，在任意给定的、含 \(m\asymp\sqrt N\) 项的平方步长数列中，每一个最优集合都能与大区间的近极值同时实现。这也给出了一个无限无平方差集，在预定尺度 \(N_{j+1}=N_j^2\) 上的点数与 \(D(N_j)\) 之比趋于一。对任意固定 \(q=\lfloor N^{1/4}\rfloor\)，指定余类的最大占比还给出原极限的等价判据。[原位延拓、误差与无限集证明](fixed-pattern-extension.md) [任意指定区域的构造与极限等价证明](near-extremal-square-fibres.md)

根号量级有反例。在无穷多个尺度上，预先保留约 \(\sqrt N\) 个按素数步长排布的点，会迫使每个无平方差扩张最多达到 \((1/\sqrt2+o(1))D(N)\)。有限区间中的中心阻塞与点数上界已由 Lean 验证。[临界种子的构造与频率](fixed-pattern-extension.md) [有限反例的 Lean 证明](../../MathlibResearch/PrimeMultipleObstruction.lean)

对每个整数中心，距离的最大平方因子还有统一矩上界。这给出同时要求许多素数平方膨胀时保留真实增长指数的充要条件，允许素数数量随尺度增长。直接拼接两个近极值集时，即使只看平方因子有界的低位差，在所有充分大的奇素数平方进位上也可构成大量实际的平方冲突。[平方因子的矩与同时膨胀判据](square-parts-and-dilations.md) [有界平方因子的整数拼接冲突](bounded-squarepart-collisions.md) [平方步长纤维和模 25 的 Lean 证明](../../MathlibResearch/SquareStepFibres.lean)

## 整词选点的构造与平方差计数

在真实整数区间中，保留乘法链有一个可定量计算的代价。若 \(A\subset[1,N]\) 无平方差，且至少 \(1-1/L\) 的点乘以 \(4\) 后仍在 \(A\) 中，记最大可保留点数为 \(P_4(N,L)\)。取 \(n=\lfloor N/4^{L-1}\rfloor\)，当 \(n\gg L^4\) 时，
\[
       L D(n)/O(L^4)\ \le\ P_4(N,L)\ \le\ L D(n).
\]
上界数真正连续的链，下界将一个宽度 \(n/O(L^4)\) 的极值集无损复制到 \(L\) 层。\(L\to\infty,\ L=o(\log N)\) 时，近似乘法不变性可与保留 \(D(N)N^{-o(1)}\) 个点同时实现。更一般的有限仿射变换在下文有算术充要条件。[乘法链与真实区间极值的双向估计](dilation-runs-and-growth.md) [仿射变换判据](affine-invariance.md) [微小平移的最优误差](sparse-translation-invariance.md) [链起点的 Lean 计数](../../MathlibResearch/DilationCovers.lean)

对于乘 \(2\) 的链，等式精度相同，但缩小区间须同时禁止平方与两倍平方。十条模 \(8\) 余 \(7\) 的素数上的 Paley 链给这个联合问题一个全尺度下指数 \(0.7373418212\ldots\)。比较两个尺度的平方差图时，分数覆盖到小图的 OR 积还给出一条足以推出原极限的条件；满足所需成本的覆盖目前仍待构造。[联合平方类构造与整数证书](several-squareclasses.md) [加权图松弛、同态与跨尺度条件](square-graph-theta.md)

若规定整个集合的每个正差都在同一个 \(\mathbb Q_p\) 中非平方，记其区间极值为 \(F_p(N)\)。允许在每个尺度重新挑选素数后，\(\max_p F_p(N)\) 的增长指数仍然存在，等于 \(\sup_{p\equiv1\bmod4}(1+\log_p u_p)/2\)，其中 \(u_p\) 是模 \(p\) 双向无非零平方差的最大余类数。该指数介于 \(\log_{25}10\) 与 \(3/4\) 之间。素数 \(2\) 单独的指数也存在，介于 \(0.64624062\ldots\) 与 \(0.70541663\ldots\) 之间。因此单个素数即使随尺度改变，也达不到真实区间的已知下界。每一对点可以换用不同素数时，这个约束消失。[全部素数的证明与变素数极限](single-prime-exponents.md) [首个不同数位与实序的区间变分公式](first-difference-interval-capacity.md) [多素数覆盖与乘法字符](signed-prime-difference-covers.md)

对真正的无平方差集合，只要 \(|A|^3>2N^2\)，其正差中就必有 \(d,e,de\)。三者给出有理数模平方群中一个二维子空间的全部非零向量。对大小达到 \(D(N)\) 固定比例的集合，可以选出至少 \(N^{0.0323033272035264-o(1)}\) 个线性无关的差的平方类，每个都位于这样的二维子空间。另一个直接针对整数平方的结果是，对固定 \(R>1\)，如果只禁止 \(H^2<r^2<RH^2\) 的平方差，则在 \([0,RH^2)\) 内的极值为 \((1+o_R(1))H^2\)。这项正密度估计还未控制稀疏极值 \(D(N)\) 的增长率。[正差的平方类与区间计数](squareclasses-in-extremal-differences.md) [乘法三元组的 Lean 证明](../../MathlibResearch/DifferenceDilates.lean) [宏观平方差区间的证明及稀疏障碍](macroscopic-square-band.md)

在每个充分大的区间中，存在大小为 \((1-o(1))D(N)\) 的无平方差集，需要 \(\Theta(\log N)\) 个素数才能逐对为所有正差作证。另一方面，对任意有限无平方差种子 \(H\) 和固定颜色数 \(r\)，可以在无平方差类内构造一个有限集合，使其任一 \(r\) 色着色均含某个同色的 \(x+s^2H\)。因此，对任意固定的 \(r,k\)，有大小为 \(D(N)\) 固定正比例的真实集合，即使删去 \(o(D(N))\) 个点，也不能让余点分属 \(r\) 张各用至多 \(k\) 个素数的表。这些结论仍容许只取一个指数接近原值的子集。[见证数、删点代价与不同表的覆盖](prime-witnesses-near-maximum.md) [无平方差集合内部的有限着色定理](ramsey-square-copies.md)

九进制字母表 \(B=\{0,2,5,8\}\) 在一位上达到 \(D(9)=4\)。用高位记录低位零数字的位置，可以在所有大词长中取无平方差子集，其每位增长底数下极限至少为 \(3.00305\ldots\)，严格超过逐位自由使用安全的三个非零字母所得的 \(3\)。这证明了固定极值种子上相关选词的全尺度收益。对 Ruzsa 原问题，所需的是让一列趋于无穷的进位保住各自接近上极限的指数。[构造、全词长证明与有序标签的限制](ordered-word-tags.md)

这个限制也直接作用于真实区间极值集。取非空不交整数窗口 \(I_1,\ldots,I_J\subset[0,N)\)，长度为 \(L_j\)。允许根据整个输入选择窗口，并在每个窗口单独选择进位 \(Q_j=p_j^{2d_j}\asymp L_j\)，其中 \(p_j\equiv3\bmod4\) 为素数，比较常数在各窗间一致。若每窗至多保留 \(K\) 张模 \(Q_j\) 无平方差表所覆盖的点，则总数至多
\[
 O\!\left(K\sum_{j=1}^J\sqrt{L_j}\right)\le O(K\sqrt{NJ}).
\]
确实，模 \(p^{2d}\) 的无边表至多有 \(p^d\) 个余类：在模 \(p\) 的不同低位之间总有一个方向是非零平方，其单位根可提升；因此所有低位须相同，下一位有至多 \(p\) 种取值，然后剥去 \(p^2\) 递归。取所有 \(p\) 进偶数位置固定为零、奇数位置自由的类可达 \(p^d\)。窗口中每个模 \(Q_j\) 类至多重复 \(\lceil L_j/Q_j\rceil=O(1)\) 次。对长度求和的最后一步是 Cauchy–Schwarz。故即使允许每点进入任意一张表，在 \(J\le\sqrt N\) 个窗口内只用一张表每窗也至多留下 \(O(N^{3/4})\) 点；对于任何 \(S\gg D(N)\) 点的真实无平方差集，这只占 \(O(N^{-0.0080758318008816})\) 的比例。若须保留 \(S N^{-o(1)}\) 点，就必须在某一窗使用至少 \(N^{0.0080758318008816-o(1)}\) 张表。该结论允许各窗的素数、幂次及选表规则不同，要求每张表的不同余类在两个方向都无模平方差。[奇素数幂的模容量](typical-square-radices.md) [所用全尺度幂下界，定理 1.1](https://hexagonmath.org/pdf/2610.00151v1#page=3)

对于精确分割 \(N=P^{m+h},\ P=p^2,\ p\equiv3\bmod4\)，还有不限制标签数量的权衡。将 \([0,N)\) 内任意 \(S\) 个不同整数分成低 \(m\) 位和高 \(h\) 位，令 \(U\) 为任一低词上最多有多少种高词，令 \(V\) 为使每种高词下的低词能用至多 \(V\) 张模 \(P^m\) 无边表覆盖的最小公共上界。按低词和按高词分别计数得 \(S\le U P^m\)、\(S\le V P^{h+m/2}\)，从而 \(U V^2\ge S^3/N^2\)。对 \(S\gg D(N)\) 的真实集合，每种切分都必须满足 \(UV^2\gg N^{0.2742274954026448}\)。特别地，若每个低词只配 \(N^{o(1)}\) 个高词，就有一组固定高词下的低词至少需要 \(N^{0.1371137477013224-o(1)}\) 张表才能覆盖。[单标签界、可达的计数上限与适用范围](ordered-word-tags.md)

回到九进制字母表 \(\{0,2,5,8\}\)，其 \(n\) 位完整差集有 \(2\cdot9^n-7^n\) 个不同值。小于 \(3^n\) 的正根中，至多 \(O(7^{n/2})\) 个没有给出实际词差。典型根 \(r\) 的平方具有 \(\exp((\lambda+o(1))n)\) 种表示，其中 \(\lambda\) 是由两个进位状态确定的随机矩阵指数。有限矩阵和给出的端点约为 \(0.43746\) 和 \(0.49319\)。因此构造新子集时，必须同时处理许多来自不同词对的平方冲突。[差集计数](nine-digit-difference-counts.md) [表示次数与进位](nine-digit-square-multiplicity.md) [连续区间的 Lean 证明](../../MathlibResearch/WordDifferenceIntervals.lean)

对任意固定进位，若数位差多项式与小系数平方恒等式之间只需一个低能量进位修正，这一族真实平方差可用次指数种颜色全部排除，整词独立数的增长指数因此保持。上述九进制例子中，几乎所有可能的根都实际出现，并且无法这样排除。另一方面，每个充分大平方进位都有接近区间极值的字母表，使任一非空、总次数足够小的有限域校验取值类内，仍有至少 \(2^{c\sqrt n}\) 条端点不交的平方边。[分桶、实际进位与证书删边](balanced-square-words.md) [根数与低次数校验](word-square-roots.md) [布尔支撑下界的 Lean 验证](../../MathlibResearch/BooleanSupport.lean)

从上界一侧，有限长度的平方步长切片即使在每个交集上给出一致的完整联合分布，局部数据仍可容许总质量超过真实极值一个幂次。另一条途径把问题化为有限禁距的周期密度，短周期在 \(H=5\) 时已失去密度，全部周期的最优值为 \(5/17\)。[切片分布能推出什么](local-square-marginals.md) [截断平方差的周期密度](truncated-square-periods.md)

## 接近极值的种子怎样重复使用

在每个平方进位 \(P=q^2,\ q\ge12\)，从任意一个区间最优集合出发，最多删除 \(6(q-1)\) 个点并加入三个点，就能得到相对大小仍趋近最优、但相邻位置绝不能同时自由取值的种子。三点为 \(0,8,q^2-6q+1\)，它们本身无平方差，却组成两位词差 \((3q-1)^2\)。对同一批种子，若容许数位之间相关，最优整词子集与最优自由选位词集的大小比，按每一位的 \(\log_P\) 计算至少有 \(0.1371137477013224-o(1)\) 的增长差距。改变这三个点及其冲突邻点，还能保留“整词能否达到种子指数”这一充分条件的真值。余下问题是证明整词在一列逼近上极限的种子上确实达到所需基数。[位置密度、整词比较与精确实验](digit-position-density.md) [Lean 的三点反例及四进制分类](../../MathlibResearch/DigitPositionExample.lean)

固定两个有限无平方差集后，任一充分大的平方进位幂次间隔都能把它们无损拼接。间距阈值会随输入变化。在相距 \(P\asymp N\) 的两层中独立随机平移各行，则任意预先指定的行极值集以趋于一的概率产生至少 \(D(N)^2/256\) 条不交的真实平方差边。后一个固定比例仍与保留 \(D(N)^{2-o(1)}\) 相容。[固定集合的乘积定理与间距成本](spaced-digit-products.md) [独立行平移的匹配下界](random-fiber-translations.md)

对任意大小 \(S\gg D(N)\) 的无平方差集，平方进位 \(Q=p^2\asymp\sqrt N\) 在几乎所有相应素数上给出近均匀的低位分布，同时高、低位的互信息至少为 \(\log(Q/D(Q))-o(1)\)。另取 \(p\asymp\sqrt N\)，此时 \(p^2\asymp N\)，在除比例 \(O(1/\log N)\) 的例外素数外，抽出一个模 \(p^2\) 平方差有向图无圈的子集，至多保留原集合的 \(O(N^{-1/4})\) 比例。若要用多张无圈表保留 \(N^{-o(1)}\) 比例，则在同一个好素数上至少需要 \(N^{1/4-o(1)}\) 张。[大筛、可保留的点数与多表下界](square-radix-equidistribution.md)

## 单一无限集同时实现上下增长指数

存在一个无限无平方差集 $A\subset\mathbb N$ 和绝对常数 $c>0$，对所有充分大的 $N$ 均有

$$
c\,D(N)(\log N)^{-\log4/\log(1+\sqrt5)}
\ \le |A\cap[0,N)|\le D(N).
$$

因此把 $D(N)$ 换为这个固定集合的计数函数，只使对数增长指数改变 $O(\log\log N/\log N)$。证明用六个有序剩余类把同一期内各有限极值集分开，隔三期后重复使用相同的剩余类，并通过平移控制与旧点的冲突。Ruzsa 在极限问题之后还问能否让一个无限集合始终达到 $D(N)$ 的固定正比例；目前的因子为 $(\log N)^{-1.180468966\ldots}$。[证明与适用范围](infinite-near-extremizer.md) [Ruzsa，第 208 页](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4)

## 对任意起始尺度成立的下界

**命题 1.** 取 $\alpha_0=473797394875551/625000000000000=0.7580758318008816$。存在绝对常数 $c>0$，对所有正整数 $M,N$ 都有
$$
D(MN)\ \ge\ c\,N^{\alpha_0}D(M).
$$
这里的额外信息是对一切 $M$ 一致。从一个给定的无平方差集合出发，放大后还能保留其全部基数作为乘数。常数取决于下述固定证书，可能极小。数值指数沿用 Naslund，证明是对 Krachun、Naslund 构造的推论，优先权未定。[Krachun，引理 4](https://arxiv.org/html/2608.01325v1#S2) [Naslund，定理 1.1、命题 2.10 与 3.10](https://hexagonmath.org/pdf/2610.00151v1)

**单次放大。** 令 $P=q^2$，$q\ge2$。设 $B\subseteq[0,P)\cap\mathbb Z$ 大小为 $K$，有一个取值于 $\{0,\ldots,H-1\}$ 的函数 $h$。要求若 $x,y\in B$ 不同且 $y-x$ 模 $P$ 为平方，则 $h(y)<h(x)$。这采用 Krachun 的秩方向，等于把 Naslund 的秩反转。对任意无平方差 $U\subseteq[0,M)$，令
$$
T(x,u)=x+P\bigl(u+Mh(x)\bigr)\quad(x\in B,\ u\in U).
$$
所有编码都在 $[0,PHM)$。先模 $P$ 取回 $x$，再取回 $u$，故共有 $K|U|$ 个不同的整数。若 $T(y,v)-T(x,u)$ 是正平方，分两种情形。

- 若 $x\ne y$，模 $P$ 得 $h(y)\le h(x)-1$，故该差至多为 $(P-1)+P(M-1)-PM=-1$，矛盾。
- 若 $x=y$，有 $P(v-u)=k^2>0$。由 $P=q^2$ 得 $q\mid k$，从而 $v-u=(k/q)^2>0$，与 $U$ 无平方差矛盾。

取 $U$ 为极值集，得到 $D(PHM)\ge K D(M)$。由此可对任意初始 $M$ 反复放大。

**代入记录指数。** Naslund 的命题 3.10 及第 6、7 节的证书给出一个固定的 $P,H,K$，满足 $K\ge (PH)^{\alpha_0}$。记 $L=PH>1$。对 $t\ge0$ 迭代得到 $D(L^tM)\ge K^t D(M)$。给定 $N\ge1$，取 $L^t\le N<L^{t+1}$。此时 $N^{\alpha_0}\le K^{t+1}$，再由 $D$ 的单调性得到命题 1，$c=1/K$。本地 Lean 工程验证一般的有限编码与放大步骤。具体大证书引用作者的公开证明。[Naslund，第 10 页](https://hexagonmath.org/pdf/2610.00151v1#page=10) [原始 Lean 证书](https://github.com/enaslund/sarkozy-lower-bound-0.758)

**本地数值实例。** 从模 205 的 12 个剩余类取低位，第二位自由，得到 $12\cdot205=2460$ 个数字，宽度为 $205^2=42025$。本地 Lean 证明对每个 $M>0$ 都有 $D(42025M)\ge2460D(M)$。迭代给出熟悉的指数 $\log(2460)/\log(42025)=0.733411797\ldots$。这个实例从有限证书一直验证到 $D$ 上的不等式。[有限证书与传递证明](../../MathlibResearch/Transfer205.lean) [可换用其他块的一般定理](../../MathlibResearch/Extremal.lean)

## 距离极限存在还差的估计

定义每个放大倍数在最不利起点上能保证的基数增长
$$
F(n)=\inf_{m\ge1}\frac{D(nm)}{D(m)} .
$$
总有 $1\le F(n)\le D(n)$，后一式取 $m=1$。$F$ 单调，且 $F(ab)\ge F(a)F(b)$，因为对每个 $m$，可在 $bm$ 处分解比值。因而
$$
\sigma_{\mathrm{st}}=\lim_{n\to\infty}\frac{\log F(n)}{\log n}
       =\sup_{b\ge2}\frac{\log F(b)}{\log b}.
$$
确实，固定 $b\ge2$，当 $b^k\le n<b^{k+1}$ 时，$F(n)\ge F(b)^k$。除以 $\log n$ 后取下极限，再对 $b$ 取上确界。反向不等式直接来自上确界的定义。命题 1 给出
$$
\alpha_0\le\sigma_{\mathrm{st}}\le\liminf_{n\to\infty}\frac{\log D(n)}{\log n}
                  \le\limsup_{n\to\infty}\frac{\log D(n)}{\log n}.
$$
一个足够的突破是找到逼近最右端上极限的一列 $n_j$，同时证明 $\log D(n_j)-\log F(n_j)=o(\log n_j)$。这样上极限也至多为 $\sigma_{\mathrm{st}}$，一切不等式在 $\sigma_{\mathrm{st}}$ 右侧合为等式。这个条件允许选择有利的种子集合和尺度。

还有一个便于直接形式化的充分条件。令 $u(k)=\log D(2^k)$。若能对所有 $n,m$ 证明
$$
u(n+m)\ge u(n)+u(m)-e(m),\qquad e(m)/m\longrightarrow0,
$$
则 $g(m)=\inf_n(u(n+m)-u(n))$ 满足 $g(a+b)\ge g(a)+g(b)$，且 $u(m)-e(m)\le g(m)\le u(m)$。Fekete 引理推出 $u(m)/m$ 收敛。对 $2^k\le N<2^{k+1}$，将 $D(N)$ 夹在端点的值之间，即得原极限。从这个条件到 Ruzsa 原命题的整段推理已由 Lean 验证。[具体极限命题与充分条件](../../MathlibResearch/GrowthExponent.lean) 命题 1 只能给 $g(m)\ge \alpha_0m\log2+\log c$。缺少的正是对 $u(m)-g(m)$ 的次线性控制。

## 重复同一尺度的充要条件

令 $a_m=\log D(2^m)/m$，$S=\limsup_{m\to\infty}a_m$。原极限存在当且仅当，对每个 $\varepsilon>0$，存在一个 $m\ge1$ 满足

$$a_m>S-\varepsilon,\qquad a_{jm}\ge a_m-\varepsilon\quad\text{对所有充分大的 }j.$$

这里每个 $j$ 都可以选不同的集合。充分性的理由是，固定 $m$ 后，任意大整数 $n$ 落在 $jm$ 与 $(j+1)m$ 之间，两端的比值趋于一。用 $D$ 的单调性填入间隙，再让 $\varepsilon$ 趋零。必要性直接来自收敛。若条件成立，原极限为 $S/\log 2$。[Lean 充要条件](../../MathlibResearch/RepeatedScale.lean)

构造候选集合时可以容许某些平方差。若 $A\subseteq[N]$ 的所有正平方差都落入 $h$ 个区间 $[w_i,2w_i]$，其中 $w_i$ 是正整数，则 $D(N)\ge |A|/3^h$。对每个区间用 $\lfloor x/w_i\rfloor\bmod3$ 染色，差在该区间内的两点颜色必不同。最大的联合颜色类即满足结论。特别地，若 $[2^{jm}]$ 内有大小 $D(2^m)^j$ 的集合，且所需区间数不超过 $Cj$，则 $a_{jm}\ge a_m-C\log(3)/m$。对趋于无穷的近上极限种子得到这样的构造就已足够。[Lean 频带引理](../../MathlibResearch/SquareBands.lean)

精确乘法在有限尺度已有反例。Lean 内核验证了 $D(3)=2$、$D(18)=8$ 和 $D(54)=15$。因此不能在所有 $m,n$ 上使用 $D(mn)\ge D(m)D(n)$。这三个数仍允许重复尺度条件成立。[Lean 极值证书](../../MathlibResearch/ScaleCounterexample.lean) [Rice 等，表 1](https://alexricemath.com/wp-content/uploads/2025/08/ForbiddenDifferencesPaper4.pdf)

## 直接重复低位数字的局限

可以允许每个高位位置使用不同的低位数字。若规则预先固定且须对每个无平方差高位输入有效，则对 $P=16^a$，在趋于无穷的高位窗口上，平均每个位置最多能容纳 $6^a=P^{0.646240625\ldots}$ 个数字；固定六字母的十六进制构造恰好达到此界。这里也允许非周期规则和随窗口长度变化的规则。证明先把最佳密度化为有限周期问题，再计算二进模独立集的大小。若平均超出阈值一个固定量，甚至能找到大小为高位极值固定正比例的输入，使所得集合有正比例的互不相交的冲突边。[纸笔证明和数值实验](universal-mask-capacity.md) [模数约化](mask-local-sections.md) [Lean 拼接与自选相位定理](../../MathlibResearch/MaskedTransfer.lean)

固定 $P=q^2$、$q\ge2$ 和 $B\subseteq[0,P)\cap\mathbb Z$。对**所有**无平方差高位集 $U$，拼成的 $B+PU$ 都无平方差，当且仅当 $B$ 中每个非零有序差都不是模 $P$ 的平方。必要性有一个同尺度的有限见证。设 $d=x-y\ne0$ 且 $d\equiv k^2\bmod P$，其中 $|d|<P$。在两个相反根中选代表 $P/2<r<P$。零根将迫使 $d=0$。若根位于中点，则 $q$ 为偶数，$P/2=q(q/2)$ 的平方模 $P$ 也是零。由此
$$
t=(r^2-d)/P\in\{1,\ldots,P-1\}.
$$
上下界来自 $2r-1\ge P>|d|$ 和 $r\le P-1$。若 $t=s^2$，则 $(qs)^2$ 与 $r^2$ 相异而相距 $|d|<2r-1$，小于 $r^2$ 至最近其他平方的距离，矛盾。于是 $\{0,t\}$ 无平方差，但 $(Pt+x)-y=r^2$。充分性由模 $P$ 降低位、同低位时约去 $q^2$ 即得。[双向判据的 Lean 证明](../../MathlibResearch/SquareBlocks.lean)

带秩模板也有反向判据。固定秩函数，若所有宽度及所有无平方差高位集代入编码都能保持无平方差，则每条非平凡模平方有向边上秩必须严格下降。违反秩条件时，以两个高位数字就能构造冲突。[有秩模板的充要条件](../../MathlibResearch/RankedPadding.lean)

一个直观例子可取 $P=4$、$B=U=\{0,3\}$。两个输入都无平方差，而 $B+4U$ 包含 $3$ 与 $12$，差为 $9$。对允许有秩的直接投影，另有把许多模冲突同时植入同一近极值集合的纸笔证明。[近极值集合的模投影障碍](modular-obstruction.md)

若只在 $D(N)/N^\beta$ 创历史新高的尺度选择种子，可以研究该尺度的**每个精确极值集合**。它与任何长度为 $\ell\le N$、公差为正整数平方的等差数列，交点数都不超过 $D(N)(\ell/N)^\beta$。取 $3/4<\beta<\limsup\log D(N)/\log N$，这个上界配合有限域的平方特征和，限制了能从种子直接投影得到的有秩块。它为检验“选一个更好的种子”提供了一个限制。[纪录尺度上的分布与模投影](record-scales.md)

短高位也可能足以见证拼接失败。取 $P=p^2$，$p$ 为充分大的奇素数，则 $[P]$ 的每个极值集 $B$ 都有一个非平方高差 $t\ll P^{0.4838483363982368}$，使 $B+P\{0,t\}$ 出现整数平方差。证明在 $r\asymp\sqrt{PM}$ 上用三角形权计算 $r^2\equiv x-y\bmod P$ 的解，扣除高位差本身是平方的解。宽度再增长时，可在同一个高位区间找到多个不同的坏差。[完整纸笔证明](short-square-collisions.md) [有限宽度的充要条件](../../MathlibResearch/BoundedTransfer.lean)

从上界一侧，把 $[n^2]$ 写成 $n\times n$ 网格，只对每条行列切片施加完整的无平方差条件，再额外禁掉指定的 $K$ 个整数平方差，仍允许大小至少为 $nD(n)/(3(2K+1))$ 的集合。当前固定幂上界意味着只额外检查 $n^{o(1)}$ 个差值不足以由此得到 $n^{o(1)}D(n)^2$。[切片下界的构造及进位的影响](fibre-upper-bound.md)

即使预先准备任意固定条数的规则，再看整个高位集选择其一，同一上界依然限制对每种输入都能保证的增益。证明构造一个大小至少为 $cD(M)$ 的输入，使每条规则要么增益小，要么有正比例的互不相交的平方差。常数依赖规则条数和精度；即使容许删去 $o(|U|)$ 个输出点，结论也成立。十六进制的有限模上界与达到它的字母表已有 Lean 证明。关于任意位置规则的上界及有限条规则的共同输入，目前是纸笔证明。[有限条规则的定理](universal-mask-capacity.md) [稠密起点集的同时选取](adaptive-mask-tests.md) [Lean 模独立集最优性](../../MathlibResearch/Base16Upper.lean)

## 有限实验和仍可检验的方向

对 Younis 比较的两种自由数字构造，若 \(r(m)\) 为模平方差独立数，则每个无平方因子 \(m\ge2\) 都有 \(m r(m)\le r(m^2)\le2m r(m)\)。奇数 \(m\) 总取下界，\(m=2p\) 且 \(p\equiv3\bmod4,\ p\ge7\) 为素数时总取上界。最小的偶合数已给出严格不等式 \(r(36)=9>6r(6)=6\)。两种指数沿 \(m\to\infty\) 的差仍趋于零。[一般证明](typical-square-radices.md) [有限反例的 Lean 证明](../../MathlibResearch/ModularSix.lean) [Younis，命题 5.1](https://arxiv.org/pdf/1908.06058#page=9)

若按 \(q\) 自然计数，除密度为零的例外外，进位 \(P=q^2\) 上这类规则能统一保证的最佳增益满足 \(\eta(P)\le P^{3/4}\exp(-\sqrt{\log q})\)。这与真实区间的已知下界相差一个固定幂次。证明将奇平方模数的偶数位与奇数位分离，再将 Ford–Gabdullin 对一般模数的密度一结果用于没有重复因子的部分。[完整推导与例外集的量词](typical-square-radices.md) [Ford–Gabdullin，推论 1.3](https://arxiv.org/abs/2007.05774)

还可构造同一个无限无平方差集，使其中每个固定无平方差图案在所有充分大的区间内都有大量互不相交的平移拷贝。取附加损失 $g(N)=\log\log(N+3)$ 时，每种固定图案的拷贝数对数与 $\log D(N)$ 相差至多 $O(\log\log N)$。即使同时知道所有固定图案的这个性质，要判定主问题，仍须比较随尺度增长的种子。[具有全部有限图案的全尺度构造](recurrent-patterns.md)

从上界侧，平方步长数列给出第一轮容器的超饱和估计，但第二轮选什么步长实质影响所得的幂次。已有平衡分割的充分条件和固定短尺度法失败的反例。[容器递归及待证估计 (4)](multiscale-containers.md) 从紧性侧，仅靠平移、平方伸缩、全尺度幂下界和单个无限近极值集也不足以推出极限：有一个额外禁止某些非平方差的齐次模型，在这些条件同时成立时增长指数仍然振荡。[齐次反例及其适用范围](homogeneous-counterexample.md)

对 $[0,n)$ 的全部最优集合 $B$ 穷举。取 $P=\lceil\sqrt n\rceil^2$，用 $B$ 作低至高的数字建成 $k$ 位数集，在数集中统计相差正平方的无序点对数 $E_k$。下表分别对各 $k$ 取最小值。实现还输出见证集合、最大值以及 Turán 界保证可留下的无冲突点数。[标准库实验脚本](../../research/square_block_experiment.py)

| $n$ | $D(n)$ | 最优集合数 | 最小 $E_2$ | 最小 $E_3$ |
|---:|---:|---:|---:|---:|
| 9 | 4 | 5 | 4 | 59 |
| 16 | 7 | 4 | 9 | 242 |
| 25 | 10 | 5 | 0 | 0 |
| 36 | 11 | 84 | 19 | 761 |

同一基数的不同集合可能有很不同的跨尺度性质。在 $n=36$ 的 84 个极值集合中，三位拼接的边数介于 761 与 5328 之间。其中一个最优见证为 $\{0,5,7,10,12,17,22,24,27,29,34\}$。对其 1331 个三位数，独立集下界 $\lceil v^2/(v+2E_3)\rceil$ 给出至少 621 个无平方差整数。有限样本没有给出随 $n$ 增长的统一估计。

另一个实验求每个低位集的首个坏高差。取 $n=P=36$ 时，84 个大小为 11 的极值集中，有 70 个能保证的最大通用宽度为 2，其余 14 个为 3。后一类中有 $B=\{0,2,5,7,12,17,19,22,24,29,34\}$，宽度 4 首次允许 $\{0,3\}$，而 $36\cdot3+2-29=81$。相比之下，$n=P=25$ 时全部 5 个极值集都能支持任意宽度。程序还可独立暴力枚举小区间逐项核对有限宽度判据。[可复现实验](../../research/bounded_transfer.py)

## 文献工具与依赖

| 所需工具 | 对本题的具体作用 |
|---|---|
| 模平方、素数赋值、中国剩余定理 | 排除低位组合之间的平方差。Beigel–Gasarch 模 205 的 12 个字母和一般 CRT 乘积已在本地内核验证。[原文，定理 3.7](https://arxiv.org/pdf/0804.4892#page=8) |
| 有秩分块、停止词、区间矩 | 把有限模数据变为可迭代的固定块，提供命题 1 的指数。[Krachun](https://arxiv.org/abs/2608.01325) [Naslund](https://hexagonmath.org/2610.00151v1) |
| Fourier 分析、各素数上的局部估计与相关不等式 | 约束上极限。Naslund 11 月预印本给 $O(N^{0.9999873})$。其配套 Lean 形式化在列明的解析与数值假设下得到 $O(N^{0.99999})$。[预印本及形式化范围](https://hexagonmath.org/2611.00293v1) |
| 伪平方、平方陪集中的小素数、狄利克雷 $L$ 函数 GRH | 控制同时出现在哪些模数下的有向圈。命题 1 和 Fekete 判据均无此依赖。[平方陪集素数界，定理 1.4](https://arxiv.org/pdf/1309.3595#page=3) [截至 11 月 23 日的独立核验](https://math.mit.edu/~drew/grh/) |

本稿是工作记录。数值上下界的文献陈述、纸笔推论和本地内核验证在各节分别标注。
