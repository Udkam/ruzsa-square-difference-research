# Joint phase occupancy across square tangent moduli

Write $D(N)$ for the square-difference-free capacity of $I_N$. The tangent model uses a square modulus near twice the macroscopic root. Here the same actual old labels are tested across the entire range of such moduli. The estimates also apply to fixed subsets in short physical boxes and allow every circular phase to be tested after the box is chosen.

## A moment estimate uniform in the old subsets

Let $Q\asymp N^{1/4}$ and take $q$ uniformly over the integers in $[Q,2Q)$, or over just its even integers. Fix $k$ and nonempty sets $B_i\subset I_N$, each square-difference-free, with $s_i=|B_i|$. Let $0<\eta<1/8$, take smooth compactly supported real functions $\psi_i$ on $\mathbb R$, and write
\[
 g_{i,\eta}(t)=\sum_{a\in\mathbb Z}\psi_i((t-a)/\eta),\qquad
 Z_i(q)=\sum_{y\in B_i} g_{i,\eta}((y-x_i)/q^2-t_i),
\]
where $x_i\in I_N$ and $t_i\in\mathbb R/\mathbb Z$ are arbitrary fixed centers. The sets and all centers can be chosen with knowledge of the entire old host. Then
\[
 \frac{\mathbb E_q\prod_i Z_i(q)}{\prod_i s_i}
 =\eta^k\prod_i\int\psi_i
  +O_{k,\psi_i}\left(Q^{-1/6}\eta^{-1/6}
                    +\frac{D(\lceil 3Q^{7/3}\rceil)}{\min_i s_i}\right).   \tag{1}
\]

Indeed, expand in the original Fourier coefficients $\eta\widehat\psi_i(\eta h_i)e(-h_it_i)$. For a nonzero integer tuple $(h_1,\ldots,h_k)$ put $u=\sum_i h_i(y_i-x_i)$. The tuples with $|u|\le Q^{7/3}$ can be counted by fixing all but one coordinate with $h_i\ne0$. The remaining old label then lies in a genuine integer interval of at most $\lceil3Q^{7/3}\rceil$ positions. Their relative number is at most the second error term in (1).

For the other tuples, the mean exponential sum in $q$ is
\[
   \left|\mathbb E_q e(u/q^2)\right|
               \ll Q^{-1/6}(1+\max_i |h_i|)^{1/6}.                   \tag{2}
\]
For $Q^{7/3}<|u|\le Q^{7/2}$ the second derivative on the summation interval has size $\lambda\asymp |u|/Q^4$. The normalized second derivative estimate gives $O(\sqrt\lambda+1/(Q\sqrt\lambda))=O(Q^{-1/6})$. For $|u|>Q^{7/2}$ the third derivative has size $\mu\asymp |u|/Q^5$. The corresponding normalized estimate is $O(\mu^{1/6}+Q^{-1/2}\mu^{-1/6})$. Since $|u|\ll_k Q^4\max_i |h_i|$, this implies (2), with the trivial estimate available for $\mu$ bounded below by a constant. Even $q$ use the same bounds after substituting $q=2j$.

For completeness, the second derivative estimate follows by splitting according to whether the first derivative is within $\sqrt\lambda$ of an integer. Its monotonicity makes $O(1+Q\lambda)$ pieces. The near-integer pieces have total integer length $O((1+Q\lambda)\lambda^{-1/2})$. On each remaining piece, the first derivative estimate gives $O(\lambda^{-1/2})$. This last estimate follows by discrete summation by parts with $(e(f(n+1)-f(n))-1)^{-1}$, whose supremum and variation on a single branch outside distance $\sqrt\lambda$ of an integer have that order. For the third derivative estimate, difference over shifts up to $J\asymp\mu^{-1/3}$ and use the second derivative estimate with parameter $j\mu$ on the $j$-th difference. The squared sum is bounded by a constant times $Q^2/J+Q^2(J\mu)^{1/2}+Q/(J\mu)^{1/2}$, giving the claimed bound. Here $J=O(Q^{1/2})$ whenever it is used.

Finally the Fourier coefficients have $\ell^1$ norm $O_{\psi_i}(1)$, and their $1/6$ moment is $O_{\psi_i}(\eta^{-1/6})$. Thus the nonzero terms sum to the error in (1). The zero term gives its main term.

## Uniform phase occupancy in most moduli for every fixed large box

For a fixed actual subset $B$ of size $s$, the first two moments show that the normalized smooth phase count has mean $\eta\int\psi$ up to error $\mathcal R$ and variance $O_\psi(\mathcal R)$ around that main term, where
\[
 \mathcal R=Q^{-1/6}\eta^{-1/6}+D(\lceil3Q^{7/3}\rceil)/s.
\]
For any fixed relative tolerance, a net of $O(1/\eta)$ circular centers and smooth majorants/minorants of the interval indicator show that all intervals of radius $\eta$ contain $(2+o(1))\eta s$ labels for all but $o(Q)$ moduli, provided $\mathcal R=o(\eta^3)$. More precisely, outside a proportion $O_\delta(\mathcal R/\eta^3)$ of moduli, every circular interval of radius $\eta$ contains between $(2-\delta)\eta s$ and $(2+\delta)\eta s$ labels for any fixed $\delta>0$. To see this, use a net of spacing $c_\delta\eta$ and apply Chebyshev at every net center to smooth upper and lower bounds for the slightly expanded and contracted intervals. The same statement holds uniformly for radii between fixed positive multiples of $\eta$ by also taking a bounded net of radii.

Take now any upper-exponent peak with $S=D(N)=N^{b+o(1)}$ and $b>3/4$. Use $H=N^{49/100}$, $\eta=H/\sqrt N=N^{-1/100}$, and any fixed actual local subset with $s\ge N^{b-13/50-o(1)}$. For every fixed tolerance the exceptional proportion of tangent moduli in the preceding statement is $O(N^{-1/100+o(1)})$. In fact, the first error divided by $\eta^3$ is of order $N^{-1/100}$, and the second is at most $N^{29/100-(5/12)b+o(1)}=O(N^{-0.0225+o(1)})$. The bound is uniform in the choice of the physical box and its old labels.

In a tangent chart centered at $R=q^2/2$ for even $q$, the square model gives $y-x-R^2=q^2k+k^2+e_{xy}$. When the root band has width $K$ with $K^2=o(H)$, the possible neighbors of each old $x$ lie in a circular interval of radius $(1+o(1))H/q^2$ in the target phases. If the target box is phase-balanced for that modulus as above, actual incidence is at most $(2+o(1))H mn/q^2$ for the box. The same upper bound follows if the origin box is phase-balanced. This local upper bound uses the global changes of square modulus on the same old subset, and it continues to hold regardless of which common phase cut the chart uses.

## The missing control of the physically selected modulus

For a fixed pair of physical boxes, the root center is dictated by their separation. The bound for a uniform modulus therefore does not imply that the physically selected modulus is good for those boxes. For example, partition into boxes of width $L=N^\ell$ with $\ell\le3/4$, and give each long root the nearest tangent modulus from the chosen progression. For one target box and one $q$, at most $O(N^{3/4}/L+1)$ origin boxes can meet that root range, because the associated distances range over a physical interval of width $O(N^{3/4})$. If all large target boxes have exceptional proportion at most $f$, the unconditional estimate obtained by summing capacities for bad charts is $O(N^{1-\ell}D(L)S f)$, excluding smaller boxes. Its ratio to the full-window supply $(H/\sqrt N)S^2$ at peaks is at most the parameter bound $N^{(1-\ell)(1-b)+\varepsilon+o(1)}f$, where $H=N^{1/2-\varepsilon}$.

For boxes of size at least $N^{b+\ell-1-o(1)}$, (1) and the phase net give
\[
 f\ll_\delta N^{-1/24+(19/6)\varepsilon}
       +N^{1-\ell-(5/12)b+3\varepsilon+o(1)}.
\]
Thus this argument makes the large exceptional-target contribution negligible relative to the full-window supply if both
\[
 (1-\ell)(1-b)<1/24-(25/6)\varepsilon,\qquad
 (1-\ell)(2-b)<(5/12)b-4\varepsilon.
\]
At $\ell=0.74$, the first condition requires $b>131/156=0.83974\ldots$ even as $\varepsilon\to0$. It fails near the known lower exponent, where $(1-\ell)(1-b)$ is about $0.063$. A gain at those exponents would have to use the simultaneous physical positions of large exceptional boxes or a sharper averaged exponential estimate. Even where both displayed conditions hold, smaller boxes and the incidence in good charts still need control for an exponent comparison.

The [finite checker](../../work/check_phase_occupancy_tangent_moduli.py) verifies the averaged two-set expansion and conditional near-resonance counting on actual unedited old labels. This checks the discrete normalizations. The asymptotic bounds come from (1)–(2).
