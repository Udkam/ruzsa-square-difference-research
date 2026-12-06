# Growth exponents for simultaneous local square differences

Research note, 2026-12-06. The last section explains the remaining gap for integer squares.

Let \(S\) be a finite set of primes. Write \(F_S(N)\) for the largest subset of \(\{0,\ldots,N-1\}\), measured by cardinality, such that for every positive difference \(d\) some \(p\in S\) has \(d\notin(\mathbb Q_p^\times)^2\). Thus \(F_\varnothing(N)=1\) for \(N\ge1\), and \(F_S(N)\le D(N)\). Local square tests here have **unbounded precision**.

## Theorem

For every fixed \(S\),
\[
 \lim_{N\to\infty}\frac{\log F_S(N)}{\log N}=\tau_S .
\]
Here \(\tau_S\) is the supremum of the following explicit finite-layout exponents, with 0 included. Choose \(Q=\prod_{p\in S}p^{2h_p}\) and \(B=2^j\), with all depths nonnegative integers and \(BQ>1\). Choose \(K\ge1\) distinct pairs \((r_i,l_i)\) modulo \(Q\) and in \(\{0,\ldots,B-1\}\), respectively. For every ordered pair \(i\ne k\), require
\[
 r_k-r_i\text{ square modulo }Q\quad\Longrightarrow\quad l_k<l_i .
 \tag{1}
\]
Zero counts as a square. The exponent is \(\log K/\log(BQ)\). In particular residues cannot repeat.

For the lower bound, place an optimal \(F_S(\lfloor N/(BQ)\rfloor)\) set along the positions congruent to \(r_i\) in the half-open real interval \([Nl_i/B,N(l_i+1)/B)\). There are at least that many available consecutive quotient positions in each class. Within one row, multiplying by \(Q\) preserves the local tests. Between rows, if the later point minus the earlier point is a square in every \(\mathbb Q_p\), it is a square modulo \(Q\) by integrality of each root and the Chinese remainder theorem. This contradicts (1). Iteration at powers of \(BQ\) followed by monotonicity gives the claimed lower bound.

## A compact product lemma

Use any nonempty subset of the coordinates consisting of real time and the primes in \(S\). Time is an infinite binary sequence with value in \([0,1]\) read after the binary point. Each prime coordinate is a sequence of base \(p^2\) digits read from the units place upwards in \(\mathbb Z_p\). Use the product topology of digit sequences. A box specifies arbitrary finite prefix lengths in each coordinate, called its shape. Its volume is \(v=1/(BQ)\), using factors 1 for missing coordinates. Its cost is \(n=-\log v\). In a single box, erasing the specified prefixes preserves strict time order and every nonzero local square test, since the removed prime scales are squares.

Call an ordered pair forbidden when its time values are strictly increasing if time is present, and its second minus first prime coordinate is a **nonzero** square in \(\mathbb Q_p\) for each prime present. This is an open relation. At odd \(p\) membership of a nonzero difference is decided by even valuation and a square unit modulo \(p\). At 2 the unit must be 1 modulo 8, again with even valuation. An avoiding probability has no forbidden pair anywhere in its support. Equivalently its product with itself gives the open forbidden set measure zero.

**Lemma.** If a probability \(\mu\) is avoiding and satisfies
\[
                   \mu(R)\le C v(R)^t\quad\text{for all boxes }R,
                   \tag{2}
\]
then \(t\le\tau_S\). The same bound applies even with coordinates omitted.

**Proof.** Induct on the number of present coordinates, keeping \(\tau_S\) fixed. For the current product let \(T\) be the supremum of the exponents in (2) for avoiding probabilities and finite constants. It is at most 1 by summing over a partition of one fixed shape. Suppose \(T>\tau_S\). Fix
\[
                     \tau_S<u<t_0<T.
\]
The following fact for every nonempty proper subproduct follows from induction. For a probability with box bound \(C'v^t\), \(C'\ge1,\ t\ge t_0\), there are two positive-mass boxes whose entire ordered product is forbidden, each of cost at most
\[
                    L+\frac{\log C'}{t_0-u}.                            \tag{3}
\]
Indeed first take the family with box bound \(v^u\). It is compact for weak convergence, since cylinders are clopen. Each member has a forbidden support pair by induction. Openness gives two cylinder boxes witnessing it. Positivity of both masses persists on a neighborhood of that probability. A finite subcover gives a common cost bound \(L\), maximized also over the finitely many subproducts. For the general bound, maximize \(\mu'(R)/v(R)^u\) over all boxes. The maximum is at least 1 and attained within cost \((\log C')/(t_0-u)\) since the ratio is bounded by \(C'e^{-(t_0-u)n}\). Conditioning there and erasing prefixes gives bound \(v^u\) on every box of the rescaled product. Restoring prefixes gives (3). For one present coordinate no subproduct witnesses are required.

Choose an avoiding \(\mu\) satisfying (2) with \(t_0<t<T\) as close to \(T\) as needed below. For a small \(\epsilon>0\), in each shape of cost \(n>0\) call a box heavy if its mass is at least \(e^{-(t+\epsilon)n}\). Conditioning on a heavy box and erasing prefixes gives the bound \(C e^{\epsilon n}v^t\), also on every projected subproduct by leaving all other coordinates unrestricted.

For each heavy box record a pair as in (3) in the rescaled coordinates of each nonempty proper subproduct. Also record the two most significant bits of the specified 2-adic prefix if it is nonempty. Use these records as colors. There are at most \(C_1\exp(A\epsilon n)\) colors for a shape. Indeed at cost at most \(H\) there are \(O((1+H)^{|S|+1})\) shapes, and at most \(e^H\) boxes per shape. Use (3) with \(C'=C e^{\epsilon n}\) and absorb the polynomial in an exponential. Here \(A\) depends only on \(S,u,t_0\), and \(C_1\) can also depend on \(C\). In particular \(A\) is independent of the eventual choice of \(t,\mu,\epsilon\).

**Compatibility.** The heavy boxes of any one color give a layout (1). Combine the prime prefixes by CRT, and use the time index, taking \(B=1\) if time is absent. Suppose distinct boxes \(i,k\) have \(r_k-r_i\) a square modulo \(Q\) and \(l_k\ge l_i\). On every differing odd prime prefix the difference of any lifts is already a nonzero local square. At 2 with prefix length \(2h\) bits, agreeing in the two most significant bits ensures that if the prefixes differ the valuation is at most \(2h-3\). Thus the square condition also determines the unit modulo 8. Differing time prefixes give strict increase except possibly at a dyadic endpoint, which has mass zero by (2) with \(t>0\).

The coordinates with equal prefixes form a proper subproduct. If nonempty, take a point of box \(i\) whose rescaled projection lies in the first recorded witness, and a point of box \(k\) whose rescaled projection lies in the second. The colors agree and both choices have positive mass in their respective boxes. Restoring the shared prefixes preserves the forbidden comparisons. If there are no equal prefixes any support points away from time endpoints suffice. In both cases we obtain a forbidden pair in the full support. This proves compatibility, including when some depths vanish.

Each color therefore has at most \(e^{\tau_S n}\) boxes. By (2) the total mass of heavy boxes of this shape is at most
\[
                C C_1\exp[-(t-\tau_S-A\epsilon)n].
\]
First choose \(\epsilon>0\) so \(A\epsilon<t_0-\tau_S\), then choose \(t\) as above with \(t+\epsilon>T\). The displayed bound is summable over all shapes since the number of shapes up to cost \(H\) grows polynomially. Remove the union of heavy boxes at all sufficiently large costs. Positive mass remains. Its normalized restriction satisfies (2) with exponent \(t+\epsilon\), increasing the constant to cover finitely many smaller shapes. Its support is still avoiding, contradicting \(T\). This completes the induction.

## From integer records to the lemma

If \(\limsup \log_N F_S(N)>t>\tau_S\), there are arbitrarily large left records of \(F_S(N)/N^t\). Map uniform probability on a maximizing set into the full digit product by \(x\mapsto(x/N,(x)_{p\in S})\), taking terminating binary expansions when possible. The probabilities are avoiding. For a fixed box, its integer positions form a progression of square step \(Q\) and length at most \(\lceil N/(BQ)\rceil\). Subtracting the initial term and dividing by \(Q\) preserves local avoidance, so by the record the mass is at most \((\lceil N/(BQ)\rceil/N)^t\). Any weak limit along a subsequence gives (2) with \(C=1\) on every box. It remains avoiding by openness, contradicting the lemma.

The exponent is computable for fixed \(S\) in the sense of approximation to arbitrary accuracy, without an efficiency estimate. Lower bounds come by enumerating layouts. For a rational test exponent \(t>\tau_S\), no avoiding probability with bound \(v^t\) exists. At common digit depth \(h\) impose the bounds for every shape of depths at most \(h\), total mass 1 and nonnegative masses on depth-\(h\) atoms. Disallow simultaneous positive masses on two atoms whenever their full product is certified forbidden by separated closed time intervals and the finite valuation and unit tests. These tests exhaust the open relation as depth increases. Feasibility at arbitrarily large depths would give a weak limit with all bounds and no forbidden support pair, by extending the atom masses arbitrarily. Hence some finite test fails. Test feasibility by enumerating admissible supports and linear inequalities with real algebraic right sides. Infeasibility implies \(\limsup\log_N F_S(N)\le t\) by the record argument. Dovetail the rational tests and layout search, using 1 as a trivial upper bound.

## Two explicit examples

For \(S=\{5\}\), take \(B=1,Q=25\) and all ten residues reducing to 0 or 2 modulo 5. Distinct residues have nonsquare difference in both directions. Conversely, the occupied classes modulo 5 in a locally avoiding integer set are independent in the 5-cycle, since a difference \(\pm1\bmod5\) is a local square. At most two classes occur. Splitting each into five classes modulo 25 gives \(F_{\{5\}}(25^h)\le10^h\) by induction. Thus \(\tau_{\{5\}}=\log_{25}10\).

For \(S=\{3\}\), use \(Q=9,B=2\), taking the three lifts of \(1\bmod3\) on the left and the three lifts of \(0\bmod3\) on the right. This gives \(\tau_{\{3\}}\ge\log_{18}6\). Conversely, two occupied residues modulo 3 must occur in disjoint ordered intervals since the direction of difference \(1\bmod3\) is prohibited. Three occupied residues would force a strict cycle of intervals. Write \(U_1,U_2\) for the numbers of consecutive integer positions in the two hulls, with a missing hull counted as 0. Then \(U_1+U_2\le N\), and splitting each hull's class into three lifts modulo 9 gives the upper bound \(3\sum_i F_{\{3\}}(\lceil U_i/9\rceil)\), taking zero at length 0. For \(\log_{18}6<s<1\), the sum of the corresponding powers with coefficient 3 is at most \(6(N/18+1)^s<N^s\) for large \(N\), by concavity. Strong induction with a constant factor for bounded lengths gives \(F_{\{3\}}(N)\ll_s N^s\), proving equality.

## The remaining issue for integer squares

Write \(a=\liminf\log_N D(N)\), \(b=\limsup\log_N D(N)\), and \(\tau=\sup_{S\ {\rm finite}}\tau_S\). An integer nonsquare has a prime of odd valuation. Consequently
\[
 D(N)=F_{\{p\le N\}}(N),\qquad \tau\le a\le b .
\]
The proof gives no bound uniform in the number of primes. It uses all proper coordinate subsets and compactness of a fixed product to choose witness lengths. The simultaneous square relation on the infinite product is not open. Exchanging the supremum over finite \(S\) with the upper limit in \(N\) would give the stronger conclusion \(b=\tau\). That exchange has not been justified here.
