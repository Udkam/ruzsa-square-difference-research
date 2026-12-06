# A simultaneous negative-frequency test on almost every extremal point

Assume \(a=\liminf\log_N D(N)<b=\limsup\log_N D(N)\). Fix \(a<s<b\) and \(2(1-s)<\nu<1/2\). We use \(a>3/4\), known from the lower constructions. Let \(N\to\infty\) through left records of \(D(N)/N^s\), and choose any maximizing set \(A\subset[0,N)\cap\mathbb Z\) of size \(M\).

We first state a version for weights and then a consequence for individual points. Let \(0<\xi<1\), \(V=(\log N)^\xi\), \(\kappa=\exp V\), and let \(\mathcal M\) consist of all probabilities \(\mu\) on \(A\) with \(\max_x\mu(x)\le\kappa/M\). Define
\[
 c_q(\mu)=\sum_{x<y}\mu(x)\mu(y)((y-x)/N)^4 R_q(y-x),
\]
using the Möbius differences of root counts in the [signed denominator estimate](negative-denominators-outside-growing-prime-sets.md).

Choose any \(S\) of \(k\) or fewer primes, with \(k\log(2k)=o(\log\log N)\), \(k\ge1\). Among \(q\le N^\nu\) retain those with a prime factor outside \(S\). The following additional deletions are permitted.

1. Delete the interval (2) of the signed denominator estimate, with admissible \(\gamma>\xi\).
2. On each dyadic band \(Q/2<q\le Q,\ Q\ge N^{\epsilon_0}\) with fixed \(\epsilon_0>0\), delete any \(Q^\lambda\) or fewer denominators for fixed \(\lambda<(3s-2)/(1+s)\). One can also take any \(\lambda\) for which the exponent in (1) of the [determinant estimate](determinant-overlap-for-two-farey-labels.md) is strictly below \(1/2\). In particular \(\lambda=0.16\) is valid when \(s\ge0.758\), since the record is then also a record for the smaller slope \(0.758\). Bands may be taken downwards from \(N^\nu\).
3. In the same polynomial bands one may also delete the negligible prime-list families described in (4)–(5) of [the sparse family estimate](sparse-denominator-family-restriction.md), with fixed parameters strictly within its stated saving range.

Denote the remaining family by \(\mathcal Q\). Uniformly for all such choices and \(\mu\in\mathcal M\),
\[
                         \sum_{q\in\mathcal Q} c_q(\mu)
                                \le -\exp(-C V) .                     \tag{1}
\]
Here \(C\) is a fixed constant depending on the slopes. The threshold for large \(N\) can depend on the fixed parameters and growth rate of \(k\).

## Uniformity over probabilities

The total sum through \(N^\nu\) is \(O(\kappa N^{-c})\) for a fixed \(c>0\). The proof of the signed estimate uses the large sieve with input squared norm \(\sum\mu(x)^2\le\kappa/M\), and the square kernel still vanishes exactly. The same norm replacement also costs at most \(\kappa\) in the absolute error bounds for the three deletions, by the [ordinary progression estimate](ordinary-progression-descent-for-farey-moments.md) and the cited notes. The losses on polynomial bands are power savings, summable over \(O(\log N)\) bands. The first deletion costs \(O(\kappa\exp(-c'(\log N)^\gamma))\). These losses are \(o(\exp(-C V))\) for every fixed \(C\).

It remains to bound the signed sum supported on \(S\) from below. Fix \(a<s'<s\). The parameters \(E\) and \(g\) of the [growing-list pair count](growing-prime-lists-and-square-difference-exponents.md) with \(r=a,\ s=s'\) satisfy \(E/g=(\log N)^{o(1)}=o(V)\). For a fixed constant \(D>0\) to be chosen, let
\[
 S'=\{p\in S:p\le e^{DV}\},\qquad m=\prod_{p\in S'}p^{\lfloor DV/\log p\rfloor}.
\]
Then \(m\le e^{kDV}=N^{o(1)}\).

Take \(Z=\{x:\mu(x)\ge1/(2M)\}\), which contains at least \(M/(2\kappa)\) points. Maximize \(|Z\cap J|/(L/N)^{s'}\) over positive square-step progressions of length \(L\le N\). The record bounds \(|A\cap J|\le M(L/N)^s\), so at a maximizer
\[
 L\ge N(2\kappa)^{-1/(s-s')},\qquad
 M'=|Z\cap J|\ge M(2\kappa)^{-s/(s-s')}.
\]
The quotient coordinates on \(J\) satisfy the progression bound at slope \(s'\) by maximality. The hypotheses for the growing-list pair count hold since \(L\ge N^{1-o(1)}\), \(M'\ge N^{s-o(1)}\), \(m=N^{o(1)}\). It gives at least \(e^{-E}(M')^2\) pairs passing all \(S'\) tests. Multiplying back by the square step preserves these tests. Their weight \(\sum\mu(x)\mu(y)\) is at least \(e^{-C_1V}\), independently of \(D\). The threshold in \(N\) may depend on \(D\).

For a fixed large \(C_2\), pairs with \(0<y-x<Ne^{-C_2V}\) have total weight at most \(\kappa(2e^{-C_2V})^s\) by the original record and the cap on \(\mu\). Taking \(C_2\) sufficiently large leaves at least half the preceding lower bound. As all remaining differences have roots modulo \(m\), summing over \(q\mid m\) gives \(\sum_{q\mid m}c_q(\mu)\ge e^{-C_3V}\), still independently of \(D\).

For \(q\le\sqrt N\), the bound (3) of the signed estimate now reads \(|c_q(\mu)|\ll\kappa q^{-(2s-3/2)}\) by the same Parseval argument. Summing this over denominators supported on \(S\) but not dividing \(m\) costs \(O(\kappa e^{-(2s-3/2)DV/2+O_s(k)})\). Choose \(D\) sufficiently large compared with \(C_3\). Subtracting the resulting positive sum on \(S\) from the small total sum proves (1).

## A single test valid for almost every point

Use a compactly supported real function \(W\) equal to \((z_+)^4\) on \([-1,1]\) as in the signed estimate. For \(e(z)=\exp(2\pi iz)\) let \(\widehat W(u)=\int W(z)e(-uz)\,dz\). Write \(\theta=h/q\) for reduced fractions with \(q\in\mathcal Q\), and
\[
   G(\theta)=q^{-1}\sum_{r\bmod q}e(\theta r^2),\qquad
   d\omega(\theta,u)=[-\Re(G(\theta)\widehat W(u))]_+\,du
\]
with counting measure on \(\theta\). Fourier inversion gives
\[
  \sum_{q\in\mathcal Q}c_q(\mu)=\sum_\theta\int
    \Re(G(\theta)\widehat W(u))
      \left|\sum_x\mu(x)e((\theta-u/N)x)\right|^2\,du.
\]
Thus the norm of the mean of \(\Phi_x(\theta,u)=e((\theta-u/N)x)\) in \(L^2(\omega)\) is at least \(\exp(-CV/2)\) for **every** \(\mu\in\mathcal M\).

The set of all these means is compact convex in the underlying real Hilbert space, as the image of a compact polytope. Take the mean \(z_0\) of minimum norm and \(f=z_0/\|z_0\|\). The derivative of squared distance to 0 along each segment starting at \(z_0\) shows that every mean has real inner product with \(f\) at least \(\|z_0\|\). Consequently
\[
     \Re\sum_\theta\int \overline{f(\theta,u)} e((\theta-u/N)x)
                     \,d\omega(\theta,u) \ \ge\ e^{-CV/2}             \tag{2}
\]
on all but fewer than \(\lceil M/\kappa\rceil\) points of \(A\). Otherwise the uniform probability on that many failing points would give a contradicting mean. This \(f\) has norm 1 and is independent of the point. The family \(\mathcal Q\) must be fixed before choosing \(f\). For up to \(e^{V/2}\) choices of families the corresponding tests hold simultaneously on a \(1-o(1)\) fraction of \(A\), by a union bound.

The estimate concerns the full collection of remaining bands. It does not require the same particular band to supply a large value on different points, or to remain active when the family changes. A contradiction would require additional control on this possibility or on the small denominators.

## Different denominator scales at the same point

There is also a joint restriction on the bands supplying (2). Split any of the tests in (2) into \(N^{o(1)}\) pieces by denominator bands or subfamilies in a band. Write \(G_i(x)\) for the complex sum before taking the real part on piece \(i\), supported on \(Q_i/2<q\le Q_i\). Allow \(N^{o(1)}\) such pieces in total across all tests. At each point passing a test at least one of its pieces has modulus \(\ge N^{-o(1)}\). Fix a common threshold \(h_N=N^{-o(1)}\) no larger than \(e^{-CV/2}\) divided by the largest number of pieces in a test. Say a piece is active at \(x\) if \(|G_i(x)|\ge h_N\).

Fix \(\epsilon>0,\ J\ge1\). Except on \(o(M)\) points, the following holds for **all** ordered tuples of at most \(J\) active pieces, allowing repetitions. Put \(P=\prod_i Q_i\) over a given tuple. If
\[
                   N^{2(1-s)+\epsilon}\le P\le N^{2s/3-\epsilon},    \tag{3}
\]
there must be large-gcd terms as specified below. In particular the tuple is impossible if either

* all its pieces consist of prime denominators, with \(Q_i\ge N^{\epsilon_0}\) for fixed \(\epsilon_0>0\), or
* every pair of different slots uses families whose cross gcds are \(\le N^\eta\), with \(\eta>0\) sufficiently small depending only on \(J,\epsilon\).

For example at any \(s\ge0.758\) with the hypotheses of this note, prime bands with log sizes \(0.29+o(1)\) and \(0.21+o(1)\) cannot both be active on a positive fraction of the points. The individual log sizes at \(s=0.758\) have no positive integer multiples in \((2(1-s),2s/3)\). Their **sum** does lie in this interval.

To prove the assertion, take the finite measure \(d\zeta(u)=|\widehat W(u)|\,du\). Each sum can be written
\[
 G_i(x)=\int\sum_{\theta} b_{i,\theta}(u)e((\theta-u/N)x)\,d\zeta(u),
 \qquad \int\sum_\theta|b_{i,\theta}(u)|^2\,d\zeta(u)\ll Q_i^{-1/2}.
\]
Indeed use \(\overline f\) times the density of \(\omega\) relative to counting measure times \(\zeta\), bounded by \(O(Q_i^{-1/2})\) by the Gauss bound. Write \(G_{i,t}\) for the restriction of the sum to \(t\mid q\), and define
\[
                   Y_i(x)=\sum_{t>N^\eta}\tau(t)^{2J}|G_{i,t}(x)|^2 ,
\]
where \(\tau(t)\) counts divisors. The precise necessary condition under (3), outside the exceptional points, is that the tuple has possible cross gcds \(>N^\eta\) and that some slot has \(Y_i(x)\ge c_J |G_i(x)|^2\) for a fixed \(c_J>0\).

In the product \(\prod_i G_i(x)\), retain tuples of frequencies whose denominator gcds in every two slots are at most \(N^\eta\). Call the resulting function \(P_0(x)\). At fixed offsets the sum frequencies have denominator at most \(P\), and the multiplicity of any one frequency is \(\le N^{o(1)+O(J^3)\eta}\) by the gcd-list and CRT argument of [the high moment estimate](higher-moments-on-farey-bands.md). The sum of the offsets is a common modulation. Using the large sieve, Cauchy–Schwarz for merged coefficients, and Cauchy–Schwarz for the integrals in the independent offsets,
\[
                \sum_{x<N,\ x\ge0}|P_0(x)|^2
                \ll_J N^{o(1)+O(J^3)\eta}(N+P^2)P^{-1/2}.
\]
Under (3) the last two factors together are \(\le2N^{s-\epsilon/2}\). Choose \(\eta\) small. By Markov and \(M\ge N^s\), outside a power-saving fraction of the points each such tuple has \(|P_0(x)|< h_N^J/2\), taking \(h_N\le1\). The number of tuples of bounded length costs only \(N^{o(1)}\).

The graph-expansion proof of (4) in the high moment estimate applies also to different slots, since it is a pointwise identity and bound for arbitrary coefficients indexed by the denominators. In each nonempty graph the absolute error contribution is at most the product of \(|G_i(x)|\) on isolated slots and \(Y_i(x)^{1/2}\) on all other slots. If no cross gcds exceed the cutoff there is no error. Otherwise if all \(Y_i<c_J|G_i|^2\) with \(c_J\) sufficiently small, the sum of these errors is less than half the product of the moduli. This gives the required contradiction on active tuples.

For a prime band the only possible large divisor \(t\) is the prime denominator itself. Parseval over one prime and the record cap on residues modulo that prime give
\[
                 \frac1M\sum_{x\in A}Y_i(x)\ll_J Q_i^{\,3/2-2s}.
\]
Indeed the maximal residue mass is at most \(2p^{1-2s}\) as in the signed estimate, so at fixed offset the squared synthesis norm on the probability space \(A\) is at most \(2p^{2-2s}\) times the squared coefficient norm for that prime. Integrate using Cauchy–Schwarz, sum over primes, and use the above coefficient bound. For polynomial bands the saving is a negative power of \(N\). Markov and a union bound now exclude all active prime tuples obeying (3).

This joint constraint uses a common location \(x\). Two separate high Fourier energies need not give two active pieces at the same locations. Even joint activity in a single prime band can avoid (3) if no integer multiple of its log size belongs to the indicated interval. For composite families the large-gcd alternative remains.
