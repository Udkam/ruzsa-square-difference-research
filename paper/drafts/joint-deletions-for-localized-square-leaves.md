# Joint deletion costs for localized square neighbours

Let \(A\subset I_N\) be square-difference-free, with deficit \(b=D(N)-|A|\). Let the pairwise disjoint windows \(J_i=a_i+I_{W_i}\) contain proposed exterior sites \(F_i\subset J_i\setminus A\). Let \(e_{ij}\) count actual positive-square edges between \(F_i\) and \(F_j\). For an old site \(x\in A\), write \(N_A^+(x)\) for all sites of \(I_N\setminus A\) with positive square difference from \(x\).

Choose an exact \(E_i\subset I_{W_i}\) and put
\[
p_i=\frac{D(W_i)}{2W_i-1},\qquad
\sigma_i(x)=\frac{|((F_i\cap N_A^+(x))-a_i)-E_i|}{2W_i-1}.
\]
Here subtraction of two sets takes all differences, and the expression is zero when \(F_i\cap N_A^+(x)\) is empty. Then
\[
 \sum_i p_i|F_i|-\sum_{i<j}p_ip_j e_{ij}
 \le b+\sum_{x\in A}\left[1-\prod_i(1-\sigma_i(x))\right].\tag{1}
\]

To prove it, independently choose \(t_i\) uniformly among the \(2W_i-1\) translations from \(1-W_i\) through \(W_i-1\), and keep the points of \(F_i\) in \(a_i+t_i+E_i\). Each retained row is independent, and each available site has marginal \(p_i\). The probability an old site is blocked by at least one retained point in row \(i\) is exactly \(\sigma_i(x)\), by counting the translations that produce at least one hit. The union over rows has the indicated product formula by independence. Across two distinct rows each actual candidate edge survives with probability \(p_ip_j\). Remove at most one endpoint per surviving cross edge, remove the old sites hit even before this repair, and insert the remaining candidates. The resulting set lies in \(I_N\) and is legal. Taking expectations proves (1).

Suppose the complete blockers of all listed candidates lie in the same old coalition \(X\). For each pair \(i,j\) let \(M_{ij}\) be the number of positive squares in the interval of possible distances between their two windows. Then \(e_{ij}\le M_{ij}\min(|F_i|,|F_j|)\). Consequently
\[
 \sum_i p_i|F_i|\left(1-\frac12\sum_{j\ne i}p_jM_{ij}\right)\le |X|+b.\tag{2}
\]
This pools the separate capacity weights from several localized leaf regions before allocating one old deletion budget. For example, for \(k\) equal widths \(W\), closest-point distances greater than \(W^2\) imply \(M_{ij}\le1\). If \(kD(W)/(2W-1)=o(1)\), formula (2) gives \((1-o(1))p\sum_i |F_i|\le|X|+b\). The same conclusion may hold with more windows when few window pairs have any visible squares. The regions may be supplied by [separate geometric localization bounds](three-window-square-blocker-localization.md) as long as the actual blockers are inside the stated coalition.

There is a limitation in the most separated configuration. If every old site can neighbour at most one candidate per region and each candidate has three old blockers, then \(3|F_i|\le |X|\) for every region by incidence counting. When \(kp=o(1)\), this estimate alone is stronger than (2). To gain in that regime one needs several candidates per old site in some region, or sufficiently many regions with sufficiently sparse cross visibility that the weighted row sums stay small even when \(kp\) is large.

## Exact cross deletion in a three-window star

Suppose three windows have no visible square connecting windows 1 and 3, and at most one visible square connecting each to window 2. Write \(c\) for the number of middle candidates having one actual candidate neighbour in each peripheral window. For the same independent row sampling, the exact expected minimum number of cross endpoints that must be deleted is
\[
 p_2(p_1 e_{12}+p_3 e_{23})-p_1p_2p_3c.\tag{3}
\]
Indeed, a peripheral candidate has at most one middle neighbour, so the realized cross graph is a disjoint union of stars of size one or two edges. A minimum deletion set consists of the middle vertices with at least one realized edge. A middle vertex incident with two candidate edges has both peripheral neighbours present with probability \(p_1p_3\) conditional on the middle choice. Counting that case only once gives (3). We may use (3) instead of the pairwise sum in (1). If the old hits are counted after this middle-vertex repair, they can only decrease further.

For an exact instance use the unedited \(I_{61}\) host
\[
 A=\{0,3,5,8,10,13,15,27,32,45,47,50,53,55,58,60\},\qquad D(61)=16.
\]
Take the three length-2 windows starting at \(7,16,52\), with one candidate at each start. Their complete blocker sets are \(\{3,8,32\},\{0,15,32\},\{3,27,53\}\). The two cross edges have differences \(9\) and \(36\), and there is no outer edge. With \(p_i=1/3\), the pairwise edge cost \(2/9\) becomes \(5/27\) in (3). The sum of separate expected old costs is 3, the joint pre-repair cost is \(25/9\), and the joint old deletion cost after removing the active middle vertex is \(7/3\). The exact repaired candidate expectation is \(22/27\). Thus both savings are genuine on the same exact host, although in this instance they leave a negative expected net count.

The estimates account for simultaneous use of several localized regions and for repeated old and new deletions. An exponent comparison still requires information on the number and sizes of the regions a large coalition can release, and on their cross visibility on the same host.
