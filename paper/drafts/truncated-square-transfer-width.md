# How many boundary states do truncated square distances require?

Let \(I_N=\{0,\ldots,N-1\}\), let \(A\) be any maximum square-difference-free subset, and fix a cut after the indices \(0,\ldots,c-1\). An occupancy word records one bit per integer in increasing order. The finite-range test at root cutoff \(H\) excludes distances \(1^2,\ldots,H^2\). Put
\[
 \gamma=\frac{\log 2460}{\log 42025}=0.733411797\ldots,\qquad
 W=\min\{H^2,c,N-c\}.
\]
For every \(W\) tending to infinity there are \(t=W^{\gamma-o(1)}\) disjoint pairs \(x_i<c\le y_i\) and a subset \(A_0\subset A\) with the following properties.

* The only edges at positive square distance among the \(2t\) endpoints are the \(t\) matching edges. They have one common square length at most \(H^2\).
* The endpoints are disjoint from \(A_0\) and have no square-distance neighbors in it, even at roots exceeding \(H\). Moreover \(|A\setminus A_0|\le D(N)/\log W\).

The previous [boundary matching near every extremizer](local-square-marginals.md) treats arbitrary partitions and gives order \(\sqrt N/\log N\) edges for a balanced cut. The improvement here uses the order of a consecutive cut. It works inside a region of length \(O(W)\), including when the whole interval is much longer than the square cutoff.

## Constructing the two copies

More generally use any fixed square radix \(P>1\) with \(s>1\) digits whose differences between distinct digits in either direction are nonsquares modulo \(P\). For \(Q=P^j\), the \(j\)-digit alphabet \(C\subset I_Q\) has \(s^j\) elements and the same separation modulo \(Q\). Indeed, if a square is congruent to a difference with first differing position \(i\), its root is divisible by \((\sqrt P)^i\) since \(P^i\) is a square. Divide by \(P^i\) and reduce modulo \(P\). The case \(P=205^2\), \(s=12\cdot205\) comes from the [verified modulus-205 alphabet](../../MathlibResearch/Transfer205.lean). The same conclusion holds with \(\gamma=\log_P s\).

Take \(m\) to be the product of the first \(k\) odd primes, with \(k\) the least positive integer such that \(2(2/3)^k\le1/\log W\). By Bertrand's postulate the \(k\)-th odd prime is at most \(2^{k+1}\), so \(\log m=O((\log\log W)^2)\). Take \(Q\) to be the largest power of \(P\) not exceeding \(W/(8m^2)\). Then \(m^2Q\le W/8\) and \(Q=W^{1-o(1)}\).

For uniform \(0\le r<m\) put \(a=c-2m^2Q+r\), and for every \(u\in C\) place the two points
\[
                 a+m^2u,\qquad a+m^2(4Q+u).
\]
For large \(W\) the left endpoints belong to \(I_c\) and the right endpoints to \([c,N)\), by the factor 8 in the choice of \(Q\). Equal labels give the square distance \(4m^2Q\le H^2\). Any other pair has a nonsquare difference modulo \(Q\) after subtracting \(a\) from each endpoint and dividing by \(m^2\). An integer whose product with \(m^2\) is square is itself square, so modular separation excludes all such edges.

Every endpoint is congruent to \(a\bmod m\). Discard from \(A\) all points in the classes \(a\pm\{v^2\bmod m:v\in\mathbb Z\}\), including residue \(a\). This removes all possible neighbors as well as the endpoints themselves. Each fixed input point is removed with probability at most \(2\prod_{p\mid m}(p+1)/(2p)\le2(2/3)^k\). Fix one \(r\) attaining the mean deletion bound. This gives both claims with \(t=s^j\).

## Exact recognition and a gap in the number of deletions

Let \(I,J\subseteq\{1,\ldots,t\}\) have size \(\lfloor t/2\rfloor\). To \(A_0\) add the left endpoints indexed by \(I\) and the right endpoints indexed by the complement of \(J\). Every resulting word has the same number \(|A_0|+t\) of occupied positions and the same two side counts. Its exact minimum number of occupied positions to delete to repair all square conflicts is \(|I\setminus J|\). The cutoff-\(H\) repair number is identical. Indeed the offending edges are precisely the disjoint matched pairs with indices in \(I\setminus J\).

In particular all diagonal words are truly square-difference-free. Their symmetric difference from the prescribed \(A\) has size at most \(2D(N)/\log W\), since \(|A_0|+t\le D(N)\) implies \(t\le |A\setminus A_0|\). Restricting to \(|I|=|J|=\lfloor t/2\rfloor\) produces an identity submatrix of order \(\binom{t}{\lfloor t/2\rfloor}\) in the exact compatibility relation.

There is also a robust version. Greedily choose equal-weight binary vectors at pairwise Hamming distance at least \(t/4\). A Hamming ball of radius \(\lfloor t/4\rfloor\) contains at most \(2^{h_2(1/4)t}\) binary vectors, where \(h_2\) is binary entropy, while the middle layer contains at least \(2^t/(t+1)\). This gives \(2^{\Omega(t)}\) vectors. Each mixed word from distinct vectors needs at least \(t/8\) deletions.

Suppose a deterministic or nondeterministic scan, with position-dependent transitions allowed, accepts all these diagonal words and rejects all these mixed words. Every state at the cut defines a rectangle of prefix/suffix combinations by concatenating a prefix path reaching that state with a suffix path from it to acceptance. Such a rectangle contains at most one selected diagonal. Hence the scan needs at least \(2^{\Omega(t)}\) distinct states there. This applies to exact recognition of legal finite-range occupancy words and to the promise test distinguishing the specified true near-extremal words from inputs that require at least \(t/8\) deletions. For \(N\asymp H^2\) and a central cut the bound is \(\exp(H^{1.46682359\ldots-o(1)})\). An algorithm computing only \(D(N)\), or preserving one selected witness per scale, can discard many diagonal inputs. The boundary-state conclusion therefore leaves the existence of the growth exponent open.

A randomized one-pass scan has a related memory lower bound. Fix an integer \(1\le g\le t/2\) and put \(k=\lfloor t/(2g)\rfloor\). Split \(2gk\) matched indices into \(k\) pairs of groups of size \(g\). On the left, one group per pair is used, according to a bit string \(X\) of length \(k\). For a query \(j\) on the right, occupy just the right endpoints of the first group of pair \(j\). Include \(A_0\) as before. The input is either truly legal or requires exactly \(g\) deletions, according to bit \(X_j\). Both side counts are fixed. All legal words are within \(2D(N)/\log W\) of the prescribed maximizer.

If the worst-case error is at most \(1/3\), the scan must remember \(\Omega(t/g)\) bits at the cut. Indeed, give its full random tape \(R\) to both sides and take \(X\) uniform. From the state \(Z\), tape \(R\), and choice of suffix \(j\), one can predict \(X_j\) with error at most \(1/3\). The predicted bit and the error indicator determine \(X_j\), hence \(H(X_j\mid Z,R)\le h_2(1/3)\). Subadditivity and independence give
\[
 H(Z\mid R)\ \ge\ I(X;Z\mid R)
     \ \ge\ k\bigl(1-h_2(1/3)\bigr).
\]
In particular even a bounded-error one-pass exact legality test needs \(W^{\gamma-o(1)}\) bits. Here a public random tape can equivalently assign independent random bits to transitions by input position, so that the suffix simulation starts with the recorded state.
