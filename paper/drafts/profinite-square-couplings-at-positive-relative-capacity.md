# Profinite square couplings at positive relative capacity

Write \(D(N)\) for the largest square-difference-free cardinality on \([0,N)\cap\mathbb Z\). The [profiles of sets with subpower loss](joint-continuum-profinite-profiles.md) may converge to an arbitrary probability on \([0,1]\times\widehat{\mathbb Z}\), where \(\widehat{\mathbb Z}=\prod_p\mathbb Z_p\). Relative size bounded below by a constant has a different consequence.

Let \(A_N\) be legal, with \(M_N=|A_N|\ge\theta D(N)\) for fixed \(\theta>0\). Pass to any subsequence on which the uniform laws of \((x/N,x)\) converge weakly to \(\mu\). Write \(S=\{w^2:w\in\widehat{\mathbb Z}\}\), a compact set including zero. Two points \((t,z),(u,v)\) are called compatible here if \(v-z\in S\cup(-S)\), **with one common sign at all primes**. This does not impose agreement between the sign and the order of \(t,u\).

There is a symmetric coupling of \(\mu\) with itself, supported on compatible pairs and assigning zero mass to \(t=u\). More precisely, for any uniform amplification exponent \(\alpha>0\), it can satisfy
\[
              \Pr(|t-u|<\eta)\ll_\alpha \theta^{-1}\eta^\alpha
                           \qquad(0<\eta\le1).                          \tag{1}
\]
The implicit constant can depend on the amplification constant. The same result holds separately within any Borel subset of mass \(\lambda>0\), replacing \(\theta\) by \(\theta\lambda\) and normalizing. Consequently no positive-mass Borel subset can avoid compatible pairs at distinct times. Even countably many such avoiding sets cannot carry the law. For an elementary exponent take \(\alpha=\log_{25}10\). The [uniform amplification estimates](square-parts-and-dilations.md) also allow \(\alpha>3/4\).

## A finite matching by compression

Use \(D(l)\le C (l/N)^\alpha D(N)\) for \(1\le l\le N\). Given positive integers \(m\le h\le N\), partition the interval into consecutive bins of \(h\) positions, truncating the last. On any subset \(B\subseteq A_N\), join distinct points at distance at least \(h\) whenever
\[
                    y-x\equiv \pm r^2\pmod m,\quad 0\le r^2<2h .
\]
Any independent set has size at most \(2D(2h)\). Indeed for bins of even index translate each bin whose start is \(a\) by \(-m\lfloor a/m\rfloor\). All images lie in \([0,2h)\), and different bins have original separation at least \(h\). Any overlap or positive square difference between images would give a graph edge. Inside a bin, translation preserves legality. Do the same for odd indices. This proves the bound, including when \(m\) is a substantial fraction of \(h\). In particular any maximal matching leaves at most \(2D(2h)\) unmatched vertices. The same proof permits a separately prescribed translation residue in each bin, by aligning its shifted start in \([0,m)\) and testing the adjusted gaps.

Choose \(m=m_N\to\infty\) with \(m_N=o(N)\) and eventually divisible by every fixed integer, for instance the largest factorial at most \(\sqrt N\). On the remaining unmatched vertices successively take maximal matchings for lengths \(h_j=\lfloor N/2^j\rfloor\), \(j=1,2,\ldots\) until \(h_j<m_N\). After stage \(j\) at most \(O(D(N)2^{-j\alpha})\) vertices remain, regardless of earlier choices. Make the union of the matchings a permutation by swapping endpoints and fixing leftover vertices. Its joint law on original and permuted points is a symmetric self-coupling.

Take a further weak limit. At each fixed level \(j\) all pairs matched through that stage have time separation at least \(2^{-j}-1/N\). Hence the limit mass with separation \(<2^{-j}\) is \(O(\theta^{-1}2^{-j\alpha})\), by the closed-set inequality applied to separations \(\ge2^{-j}-\delta\) and then taking \(\delta\downarrow0\). This gives (1). At every fixed modulus the difference lies in the square residues or their negatives, also for leftover vertices. Taking the inverse limit through factorial moduli gives membership in \(S\cup(-S)\) by compactness of the sign and root spaces. This step does not require choosing roots consistently in advance.

For a positive-mass Borel subset, select subsets of the finite sets with counting measures divided by \(M_N\) converging weakly to the restriction of \(\mu\). For example use successively finer finite partitions into continuity cells of shrinking diameters, retaining in each the fraction prescribed by the restriction and diagonalizing slowly to absorb rounding. The same proof applies. This argument works also for any nonzero subprobability dominated by \(\mu\).

## Full-size sets and profinite translations

If \(M_N/D(N)\to1\), then for **each** \(w\in\widehat{\mathbb Z}\) there is another self-coupling, this time satisfying the oriented condition
\[
      u>t\ \Longrightarrow\ v-z-w\in S,\qquad
      u<t\ \Longrightarrow\ z+w-v\in S.
\]
When \(u=t\) require \(v-z-w\in S\cup(-S)\). This coupling need not have a separation estimate or symmetry. Choose \(0\le c_N<m_N\) representing \(w\bmod m_N\). Keep the points of \(A_N+c_N\) still in the interval, losing at most \(D(m_N)=o(D(N))\). Join this translated copy to \(A_N\) by overlap and actual square differences. In the bipartite graph every independent set has size at most \(D(N)\), by injection into the interval. König's theorem therefore gives a matching of size at least \(2M_N-o(D(N))-D(N)=(1-o(1))M_N\). Return the first labels to their original positions, complete the matching arbitrarily to a permutation and take a weak limit. The stated signed relation, with both signs allowed on ties, is closed. For the matched portion it follows by passing to the limit in the translated time coordinate and in the residues.

For example, choose \(w=2\) in the 2-adic component and zero elsewhere. The two coupled residues differ modulo 4, since \(\pm2\) is not a square modulo 4. All odd-prime comparisons pass with a common sign or have zero difference. The assertion for \(w=0\) alone would allow the identity permutation.

## Ordered pairs and the residual time density

Call a pair ordered-compatible if it has distinct times and the residue of the later point minus the residue of the earlier point belongs to \(S\). For any \(\xi\le\mu\) there is a symmetric partial coupling on such pairs with both marginals \(\xi-\nu\), where \(0\le\nu\le\xi\) is carried by a Borel set with **no** such pairs. Moreover for every Borel \(E\subset[0,1]\), integer square \(q\ge1\) and class \(c\bmod q\),
\[
           \nu(E\times(c+q\widehat{\mathbb Z}))
                  \ll_\alpha \theta^{-1} (|E|/q)^\alpha.                \tag{2}
\]
Here \(|E|\) is Lebesgue measure. Hence any submeasure with singular time marginal admits a full ordered-compatible self-coupling. The bound does not force the residual to vanish on the absolutely continuous part.

First we give a general matching argument on the compact profile space. The ordered-compatible relation is the increasing union of the symmetric compact graphs \(G_j\) requiring \(|t-u|\ge2^{-j}\). Starting with \(\xi\), take a maximum-mass symmetric subcoupling on \(G_j\) with marginals dominated by the remaining law, and subtract its common marginal, for successive \(j\ge1\). Compactness gives each maximum. The residual limit \(\nu\) admits no positive subcoupling on any \(G_j\) by maximality at that stage. Sum the chosen measures to get the claimed partial coupling.

For fixed \(j\), partition the space into finitely many Borel cells of diameter \(\le1/k\). Join left and right copies of the cells whenever their product meets \(G_j\), with vertex capacities given by their \(\nu\)-mass. The maximum fractional matching mass tends to zero as \(k\to\infty\). Otherwise lift each flow to the product of the conditional laws of the two cells, scaled by the edge flow. Symmetrize and pass to a limit. It would be nonzero with marginals dominated by \(\nu\), supported on \(G_j\) since its distance from the graph tends to zero. Thus by finite max-flow/min-cut, taking the union of left and right cover cells, the graph has vertex covers of arbitrarily small \(\nu\)-mass. The limsup of covers of summable mass is a null cover since at least one of the two endpoints of each edge occurs infinitely often. Unite the null covers over \(j\). Their complement is the required Borel set.

To prove (2), take a compact subset \(L\) of this avoiding set with times in \(E\) and residues \(c\bmod q\). Cover its time projection by finitely many open intervals of total length \(\le |E|+\epsilon\) with separated closures, merging overlaps or contacts. Use relative intervals at the two endpoints. The corresponding pieces \(L_i\) are compact. For \(i<j\) their residue differences in the forward direction avoid the closed set \(S\). Hence there is a **fixed** common modulus \(m\) divisible by \(q\) for which every such difference fails the modular square test. This follows from nested compactness along factorial moduli. Enlarge each residue projection to the union of its classes modulo \(m\).

In the finite sets take the points in these open time intervals and clopen residue sets. Their lower limiting relative mass is at least \(\mu(L)\) by weak convergence. Translate the pieces by multiples of \(m\) to adjacent intervals, keeping their order and allowing buffers of at most \(m+2\) positions per piece. Within pieces legality is unchanged, and between them a square fails the modular test. All points are still in the same class modulo \(q\). Divide the translated progression by its square step \(q\). The number of positions now needed is at most \((|E|+\epsilon)N/q+O_{m,L}(1)\). Apply amplification, or the trivial interval covering bound for a length slightly exceeding \(N\). Send \(\epsilon\) to zero and use inner regularity for \(\nu\). This proves (2).

## A strong density estimate in a homogeneous model

For the [homogeneous capacity functional](homogeneous-prices-and-ordered-supports.md), let \(\mu\) satisfy the rectangle bound of that note with \(0<s<1\), and let \(V\) be its residue capacity. The abstract matching argument still applies. For any compact residue set \(C\), the residual time law \(\nu_C(E)=\nu(E\times C)\) has a density \(f_C\) with
\[
                       \|f_C\|_{1/(1-s)}\le V(C).                       \tag{3}
\]
To see this, first work with a compact subset of the avoiding set inside \([0,1]\times C\). Partition time into intervals \(I_i\) of positive lengths \(l_i\) and trim them slightly to disjoint closed intervals. Apply the schedule inequality to their compact residue projections, allocating consecutive slots of lengths \(l_i b_i\) summing to 1. The right hand side can be taken to be \(V(C)\), by restricting the whole schedule to arbitrary clopen neighborhoods of \(C\). On the original intervals the rectangle bound gives price at least the retained mass divided by \(l_i^s\). Remove trimming, then exhaust the Borel set by compact subsets in measure. This gives
\[
         \sum_i b_i^s \nu_C(I_i)\le V(C)\qquad
                         (b_i\ge0,\ \sum_i l_i b_i=1).
\]
Time endpoints are atomless by the rectangle bound. Taking \(b_i^s\) as test values bounds the functional of integration against \(\nu_C\) on interval step functions in \(L^{1/s}\). Duality proves (3). In particular if the residual is the entire probability, (3) for the whole residue group forces the time density to equal 1 almost everywhere. This argument does not require the full topological support to be avoiding.

## What is and is not transferred

The [infinite symmetric-prime counterexample](infinite-symmetric-prime-avoidance-with-full-box-dimension.md), including its [finite-order Haar version](finite-order-haar-independence-with-symmetric-prime-witnesses.md), is excluded by (1). In fact every realization of those laws by ordinary legal sets must have \(M_N/D(N)\to0\). Otherwise apply the theorem along a subsequence. A symmetric prime witnessing a nonsquare unit prevents both signs of compatibility. This uses no upper bound on witness depths or prime costs.

There are two distinct losses of information. The separated coupling may use a reversed sign, because compression can reverse the order of two points. Even with the correct sign a profinite limit of varying integer differences does not enforce that an individual difference is a square. A fixed positive integer that is a local square everywhere is an integer square, but the finite construction only tests a modulus \(m_N\le h_j\), with root range \(r^2<2h_j\). The original difference can exceed \(h_j\) by a large factor. The limiting coupling may be singular with respect to \(\mu\times\mu\). These statements about true maxima therefore give no assertion yet that the lower and upper exponents of \(D\) agree.
