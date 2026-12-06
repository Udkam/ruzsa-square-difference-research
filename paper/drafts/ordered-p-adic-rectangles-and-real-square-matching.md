# Complete ordered rectangles of locally square differences in an interval maximizer

Let \(D(N)\) be the maximum size of a subset of \(I_N=\{0,\dots,N-1\}\) with no positive square difference. Fix a prime \(p\equiv3\pmod4\). Write \(t_p\) for the greatest size of a sequence of distinct residues mod \(p\) in which each later residue minus each earlier one is a nonsquare. Put \(\alpha_p=\log(pt_p)/\log(p^2t_p)\le2/3\). The exact exponent for sets avoiding every positive \(p\)-adic square difference is [already known in this project](signed-prime-difference-covers.md). The question here is whether a true interval maximizer contains two large, separated pieces for which **every** positive cross difference passes the local square test, and how the real square edges change under translations preserving local congruences.

## A finite rectangle theorem

Suppose \(M=D(N)\) and for some \(0<\sigma\le1\) and \(C\ge1\),

\[
 D(L)\le C M(L/N)^\sigma \qquad(1\le L\le N). \tag{1}
\]

Let \(A\subseteq I_N\) be any true square-difference-free set with \(|A|\ge\rho M\), \(0<\rho\le1\). Define

\[
 \lambda=p^{1-2\sigma}t_p^{1-\sigma},\qquad Z_e=p\sum_{j=0}^{e-1}p^{2j}.
\]

Choose \(e\ge1\) with \(C\lambda^e\le\rho/4\) and assume \(Cp^{2e}N^{-\sigma}\le\rho/4\), \(k=\lfloor\rho M/(8Z_e)\rfloor\ge4\). Then there exist subsets \(X,Y\subset A\), an integer \(0\le j<e\), and two residue classes modulo \(p^{2j+1}\), one containing \(X\) and one containing \(Y\), such that

\[
 |X|=|Y|=\lfloor k/2\rfloor,\qquad
 \min Y-\max X\ge N\bigl(k/(2CM)\bigr)^{1/\sigma}-1. \tag{2}
\]

For every \((x,y)\in X\times Y\), \(y>x\), \(v_p(y-x)=2j\), and the common residue of \((y-x)/p^{2j}\) modulo \(p\) is a nonzero square. In particular every one of these positive differences is a square in \(\mathbb Q_p\) and has a square root modulo every power of \(p\). The integer square graph has zero edges between the two original pieces.

To prove this, begin with one node, the entire integer interval and the full set \(A\). At level \(j\) each node contains surviving points in one residue class mod \(p^{2j}\), inside an integer interval \(J\). Split by the next base-\(p\) digit. In each nonempty child remove its \(k\) smallest and \(k\) largest points, removing the whole child if it has at most \(2k\) points. If two retained points \(x_0<y_0\) from distinct children have a square directed digit difference, take the first \(\lfloor k/2\rfloor\) original points of the child of \(x_0\) and the last \(\lfloor k/2\rfloor\) original points of the child of \(y_0\) within this node. They form \(X,Y\) as claimed. The integer interval between \(\max X\) and \(\min Y\), including its endpoints, contains at least \(k/2\) points of \(A\) from the trimming operation. Applying (1) to its length proves (2). The elementary odd-prime square criterion follows by removing the even valuation and lifting a nonzero root mod \(p\) one digit at a time: its derivative \(2r\) is a unit.

Otherwise, at every pair of distinct surviving children one of the two real orders is forbidden, since \(-1\) is a quadratic nonresidue. All points of one child therefore precede all points of the other. The integer hulls of these children are disjoint. In their real order the low digits form one of the sequences defining \(t_p\). Split each child by its next base-\(p\) digit into up to \(p\) descendants, each of them using the child's hull as its ambient interval. This completes the passage from \(j\) to \(j+1\).

Assign each node at level \(j\) the weight \((|J|/(Np^{2j}))^\sigma\), where \(|J|\) counts integer positions. If the disjoint child hulls have lengths \(n_i\), then \(\sum_i n_i\le |J|\) and \(\sum_i n_i^\sigma\le t_p^{1-\sigma}|J|^\sigma\). The sum of descendant weights is at most \(\lambda\) times the parent weight. After \(e\) steps the total weight is at most \(\lambda^e\). Any level-\(e\) node contains at most \(D(\lceil |J|/p^{2e}\rceil)\) points: divide its residue class by the square step after subtracting its first element. By (1) this is at most \(CM[(|J|/(Np^{2e}))^\sigma+N^{-\sigma}]\). There are at most \(p^{2e}\) nodes. The surviving mass would therefore be at most \(\rho M/2\). At most \(2kZ_e\le\rho M/4\) points were trimmed at all preceding levels. This contradicts the starting size and proves the theorem.

## All-scale consequences and near-record subsets

At a left \(\sigma\)-record (1) holds with \(C=1\). More strongly, one can use fixed absolute \(C\) and \(\sigma>2/3\) at **every** \(N\). The ten residues \(\{0,2\}+5\{0,1,2,3,4\}\) mod 25 have both directed differences nonsquare mod 25 for every pair of distinct residues. Using them below an arbitrary seed gives \(D(25L)\ge10D(L)\). Iteration up to the largest power of 25 not exceeding \(N/L\) gives (1) with \(C=10\), \(\sigma=\log 10/\log25>2/3\). The [larger all-scale exponent](monotone-time-changes-for-joint-prime-alphabets.md) is available but unnecessary for (2).

* For any fixed \(p\equiv3\pmod4\) and fixed \(\rho>0\), (2) gives two blocks of \(\gg_{p,\rho}M\) points at real separation \(\gg_{p,\rho}N\), at every sufficiently large width. Their entire cross product consists of locally square differences. Thus a positive fraction of all ordered pairs in each individual maximizer is involved.
* More generally, at a record one only needs \(\sigma>\alpha_p\), which is exactly \(\lambda<1\). With fixed \(C,\rho,\sigma>2/3\) in (1), all large \(p\) have \(C\lambda\le\rho/4\), since \(\lambda\le p^{2-3\sigma}\). When \(p^2\le \rho N^\sigma/(4C)\) and \(\rho M\ge32p\), one can take \(e=1\): both sets have \(\gg_\rho M/p\) points, are separated by \(\gg_{C,\rho,\sigma}N p^{-1/\sigma}-1\), and every cross difference belongs to the same nonzero square residue mod \(p\).
* If \(p=N^{o(1)}\) and \(\rho=N^{-o(1)}\), choose \(e=\max(1,\lceil\log(4C/\rho)/((3\sigma-2)\log p)\rceil)\). Then \(p^{2e}=N^{o(1)}\), so all hypotheses hold eventually and (2) gives sets of sizes \(MN^{-o(1)}\) at distance \(N^{1-o(1)}\). Thus one may preselect an exponent-size subset of a maximizer and a changing subpolynomial prime before applying the theorem.

For a finite sequence of fixed primes congruent to three mod four, the first conclusion can be iterated in each selected piece, using its new, fixed lower mass proportion. At each node the two children form a complete ordered rectangle for the prime assigned to that node. Different prime conditions then hold at different splits. This gives no assertion that individual differences pass every prime test simultaneously.

## Real square edges after a congruence-preserving displacement

Let \(K=|X|=|Y|\) in (2), and suppose \(K\ge\sqrt N\). Let \(P=p^a\), \(a\ge0\), and let \([s,s+H]\subseteq[0,N]\) be a real interval with \(H\ge16P\sqrt N\). Some integer \(h\) in this interval divisible by \(P\) creates a matching of real positive square differences between \(X\) and \(Y+h\) of size

\[
  \gg \max\!\left(\frac{K^2}{N},\ \frac{KH}{NP\,\tau_N}\right),\qquad
  \tau_N=\max_{1\le d\le N}\tau(d). \tag{3}
\]

For any \(d=y-x>0\), choose a root \(r_0\bmod P\) of \(d\). The interval of nonnegative roots satisfying \(d+s\le r^2\le d+s+H\) has length at least \(H/(2\sqrt{2N})\). It contains \(\gg H/(P\sqrt N)\) positive roots in the designated class. Each gives a distinct allowed phase \(h=r^2-d\). If \(e_h\) denotes the number of edges, \(T=\sum_h e_h\gg K^2 H/(P\sqrt N)\). There are \(O(H/P)\) phases, hence one has \(e_h\gg K^2/\sqrt N\). Its maximum degree is at most \(\sqrt{2N}\). Greedy matching gives the first lower bound in (3).

For the second bound, sum squared degrees over vertices on both sides and all allowed phases. The diagonal terms total \(2T\). For a fixed left vertex and two distinct right labels \(y,y'\), contributing phases require \(r^2-r'^2=y-y'\). There are at most \(\tau_N\) positive root pairs by factorization, and the roots determine the phase. The same argument with the roles exchanged bounds the total squared degree sum by \(2T+2K^3\tau_N\). At each phase assign independent continuous priorities to edges and keep those with least priority among all edges sharing either endpoint. These edges form a matching. For an edge with endpoint degrees \(d_1,d_2\), its retention probability is \(1/(d_1+d_2-1)\). Cauchy–Schwarz over phases and edges bounds the sum of maximum matching sizes below by \(T^2/(2T+2K^3\tau_N)\). Substituting the lower bound for \(T\) into this increasing function and dividing by \(O(H/P)\) gives \(\gg\min\{K^2/\sqrt N,KH/(NP\tau_N)\}\). The hypothesis \(K\ge\sqrt N\) and \(H\le N\) make the second term the smaller. Taking whichever of the two phase bounds is larger proves the maximum statement with one phase. Any matching certifies a lower bound on the number of points that must be removed to restore independence.

For fixed \(p,\rho\), the project lower bound \(D(N)\gg N^{0.7580764250805}\) gives \(K^2/N\gg D(N)N^{-1/4}N^{0.0080764250805}\). In particular a locally invisible displacement can cost more than this reference repair budget even in each allowed phase window of length \(O(P\sqrt N)\). Both \(P\to\infty\) and \(H=o(N)\) are possible. If \(P=N^{o(1)}\), \(\rho=N^{-o(1)}\), and \(H=N^{1-o(1)}\), formula (3) produces \(D(N)N^{-o(1)}\) disjoint true edges. In the original placement there are none. Consequently a proof of exponent transfer based on choosing a *good* displacement still needs an argument that singles it out; local congruence preservation does not control all of the alternatives.

## Consequence for a single prime in the square spectrum

At a strict upper \(\sigma\)-record with \(\sigma>3/4\), (2) also supplies the previously missing local input for the [Gaussian square-frequency estimate](record-square-spectrum.md) when its fixed smooth-prime set is \(\{p\}\) with \(p\equiv3\pmod4\). Specifically, the positive rectangle has fixed mass, real differences in \([\eta N,N]\), and a common bounded even valuation with square unit. These are exactly the hypotheses used to bound expression (8) in that note below by a positive constant, uniformly in larger fixed powers of \(p\). Its estimates (4)–(7) for rational quadratic sums, their real-frequency tails and square denominators apply to this odd prime without a sign change. Thus its negative major-arc integral and fourth-moment lower bound persist after excluding all pure powers of this prescribed prime. This application is restricted to one such prime at a time.

## Exact finite illustration

Use the twenty-point exact maximizer \(A=\{0,2\}+5\{0,1,2,3,4\}+\{0,50\}\) in \(I_{73}\) from the [full finite enumeration](ranked-type-homogenization.md). For \(p=3\) take \(X=\{2,5,17,20,50\}\), \(Y=\{57,60,72\}\). All fifteen cross differences are \(1\bmod3\); the smallest is 7 and none is a square. After moving \(Y\) by 9, six differences are integer squares. A matching saturates the smaller side. For \(p=7\), take \(X=\{15,22,50,57\}\), \(Y=\{65,72\}\). All eight differences are \(1\bmod7\), and none is an integer square. Moving \(Y\) by 49 creates two square edges with disjoint endpoints. Direct integer enumeration verifies both edge lists. These examples illustrate the change in the actual graph; the asymptotic phase-window hypothesis is unnecessary for checking these particular shifts.
