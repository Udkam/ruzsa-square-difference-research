# A three-square obstruction to simultaneous affine row phases

Write $I_U=\{0,\ldots,U-1\}$ and let $D(U)$ be its square-difference-free capacity. For every sufficiently large multiple $L$ of $376$, put $U=8L$ and $m=47L$. There is a square-difference-free three-point high template in $I_U$ with the following properties.

- For each of its three pairs, a relative translation of size $O(\sqrt U)$ separates two complete copies of **any** square-difference-free low set $A\subseteq I_U$.
- If $A-A$ contains every positive nonsquare at most $U/2$, then every simultaneous choice of the three row phases with span at most $U/32$ gives an actual square difference. The phases may be chosen from arbitrary menus, with full knowledge of $A$.
- The isolated triangle can be separated with phase span $O(U)$ for every legal $A$. Thus the minimum simultaneous span for the stated marked low sets has order $U$.

## The arithmetic cycle

Set
\[
h_1=81L/47+15,\qquad h_2=144L/47-1,\qquad h_3=h_1+h_2,
\]
and take the high template $\{0,h_1,h_3\}$. The three differences $h_1,h_2,h_3$ are $3,3,2$ modulo $4$, respectively, and all lie between $L/2$ and $5L$ for sufficiently large $L$. Set
\[
(r_1,r_2,r_3)=(9L+39,12L-2,15L+22),\qquad e_i=mh_i-r_i^2.
\]
Directly,
\[
(e_1,e_2,e_3)=(3L-1521,L-4,-2L-484),\qquad e_1+e_2-e_3=6L-1041\equiv7\pmod8.
\]
For $|\delta_i|\le L/4$, the corrected residuals $E_i=e_i+\delta_i$ have signs $+,+,-$ and absolute values in $[1,4L]$. The only possible positive square within $U-1$ of $mh_i+\delta_i$ is $r_i^2$. Indeed, the distance to any other positive square is at least $2r_i-1-|E_i|>U-1$. For an individual pair, choose $\delta_i$ so that $E_i$ is its signed nearest nonzero square. This costs $O(\sqrt U)$ and eventually stays within $[-L/4,L/4]$. An actual conflict would then require the low difference $-E_i$, which is excluded by the legality of $A$.

For three simultaneously phased rows, the phase differences along $0\to h_1$, $h_1\to h_3$, and $0\to h_3$ satisfy $\delta_3=\delta_1+\delta_2$. Consequently
\[
 E_1+E_2+|E_3|=6L-1041.
\]
The sum of three integer squares cannot be $7$ modulo $8$, since square residues are $0,1,4$. At least one $|E_i|$ is therefore a nonsquare in $[1,U/2]$. If the marked low set realizes it, order the corresponding two low points with difference $-E_i$. The resulting positive difference between the two indicated physical rows is exactly $r_i^2$.

For the linear upper bound on an isolated triangle, use the actual row centres
\[
 0,\qquad (9L)^2+9,\qquad (15L)^2+25.
\]
Their pairwise gaps are $(9L)^2+9$, $(12L)^2+16$, and $(15L)^2+25$, by the two Pythagorean identities $9^2+12^2=15^2$ and $3^2+4^2=5^2$. In each gap the displayed main square is the only positive square within $U-1$ of the centre. Its required low difference is a nonzero square up to sign. Relative to the original centres $0,mh_1,mh_3$, these phases are $0,9-705L,25-658L$. Their span is $O(U)$, and the three physical rows remain disjoint.

## Many cycles near any two prescribed exact inputs

Let $A_0,B_0\subseteq I_U$ be arbitrary exact extremizers, and let $H(U)\to\infty$ be any function. There exist legal $A,B\subseteq I_U$ with
\[
 |A\triangle A_0|+|B\triangle B_0|=o(D(U))
\]
such that, for **every** integer phase function $s:B\to \mathbb Z$ of span at most $U/32$, the set of points $mb+s(b)+a$ with $a\in A$, $b\in B$ has a matching of actual positive square differences of size
\[
 \gg \frac{D(U)^2}{\sqrt U H(U)}.
\]

Replace $H$ by $\min(H,\log U)$ for the construction and set $\eta=H^{-1/2}$ after this replacement. For the low set, use the [middle-range multiplicity lemma](complete-nonsquare-differences.md#真实的平方进位冲突) with edit parameter $\eta$. Its density and parameter hypotheses follow from $D(U)\gg U^{3/4}$ and $\eta\ge(\log U)^{-1/2}$ for sufficiently large $U$. Every positive nonsquare at most $U/2$ then has $\gg\eta D(U)/\sqrt U$ representations with pairwise disjoint endpoints in $A$.

For the high set let $P$ be the largest product of an initial segment of the odd primes at most $H^{1/4}$, where the bound applies to the product. Both $P$ and its number of prime factors tend to infinity. Put $M=\lfloor L/(8P^2)\rfloor$. The partition inequality $D(U)\le\lceil U/M\rceil D(M)$ ensures that $I_M$ has a legal subset $F$ of size $\lfloor D(U)/(200P^2)\rfloor$, since $\lceil U/M\rceil\le 130P^2$ for large $U$. For a translate $z\in I_P$, plant
\[
 Q_z=z+\{0,h_1,h_3\}+4P^2 F.
\]
Its three roles each lie in a separate interval and belong to one residue class modulo $P$. Within a role, multiplication by the square $(2P)^2$ preserves legality. The offsets $4P^2F$ have span below $L/2$. Differences between distinct roles therefore retain their order and are $2$ or $3$ modulo $4$, so the whole planted set is legal. It is contained in $I_U$.

For any background point in $B_0$, a collision or a positive square difference with a point of a given role requires its difference from that role's residue to be a square or negative square modulo $P$, with zero included. For uniform $z$, the probability of meeting the test for any role is at most $6\prod_{p\mid P}(p+1)/(2p)=o(1)$. Choose a translate with $o(D(U))$ background points flagged, remove those points, and adjoin $Q_z$. The added set has size at most $3|F|=o(D(U))$. This gives the claimed legal $B$ and closeness.

For each $f\in F$, the three high rows with shift $z+4P^2f$ form a copy of the obstructing triangle. The triangle chooses an edge with nonsquare residual, and the marked low set supplies the stated number of endpoint-disjoint conflicts on its two rows. Distinct triangles use disjoint high indices. Under the phase span bound, any two row intervals are disjoint because $m-U/32>U-1$. The conflicts therefore combine to a matching in the actual integer layout of size $\gg\eta D(U)^2/(P^2\sqrt U)$. Now $P^2/\eta\le H$. Every deletion repair of this layout must remove at least one vertex per matching edge.

The result concerns the specified sequence of coefficients $m=47L$ and small-span phases, with edited inputs near the prescribed exact ones. The estimated deletion fraction of the whole near-product goes to zero. No conclusion about near-multiplicativity or the exponent limit follows from this obstruction alone.
