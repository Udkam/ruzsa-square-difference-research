# Arbitrarily long private lists with small total weight of failed tests

Write \(a,b\) for the lower and upper exponents of \(D\), and \(\tau_*=\sup_{S\ {\rm finite}}\tau_S\le a\). Assume
\[
                           b>\max(3/4,\tau_*).
\]
This holds in particular if \(a<b\), by the [known lower bound](https://arxiv.org/abs/2608.01325). Take any unbounded sequence of integer square-difference-free sets \(A\subset[0,N)\) of size \(M=N^{b-o(1)}\), and put \(L=\log N\). Define a failed test for \(x<y\) at \(p\) by \(y-x\notin(\mathbb Q_p^\times)^2\).

Fix \(0\le\lambda<b,\ 0<\alpha<1\). At each \(x\) one may specify

* a list \(S_x\) of mandatory primes, with \(\sum_{p\in S_x}\log p\le L^\alpha\),
* a list \(P_x\) of arbitrary length with \(\prod_{p\in P_x}p\le N^\lambda\), and any weights \(w_{xp}\ge0\) with \(\sum_{p\in P_x}w_{xp}\le1\).

There are constants \(C<\infty,\ 0<\beta<1\), independent of \(\varepsilon>0\), such that for every fixed \(\varepsilon>0\) the following holds at all but \(O(MN^{-c_\varepsilon})\) points \(x\) for some \(c_\varepsilon>0\). **For every allowed choice**, at least \(M N^{-\varepsilon}\) later partners \(y\) pass all mandatory tests, and the set \(F\subseteq P_x\) of failed tests satisfies
\[
              \sum_{p\in F}\log p\le L^\beta,\qquad
              \sum_{p\in F}w_{xp}\le C\frac{\log\log L}{\log L}.            \tag{1}
\]
For a common list \(P\) fixed across the whole set, the result also holds for \(0\le\lambda<2b\), with constants adjusted. In that extension the exceptional points may depend on \(P\), though the bounds are uniform over sequences of such common lists.

## High-order character moments without a roughness constraint

First work on a host of size \(M\ge N^s\), \(3/4<s<1\), with square-step progression cap \(2M(l/N)^s\) and uniform probability \(\mu\). Fix \(\eta>0\). We use the two-colour partition of the [private rough product bound](private-rough-products-by-growing-character-moments.md). On one colour, for odd squarefree \(q\) set
\[
 V_q(t)=\prod_{p\mid q}(\chi_p(t)-\mathbf1_{p\mid t}),\qquad
 U_qg(x)=\int V_q(y-x)g(y)d\mu(y).
\]
The inputs and outputs are restricted to the colour. For some fixed \(0<\gamma<1,\ c>0\),
\[
 \left\|\max_{Q/2<q\le Q}|U_qg|\right\|_2\ll Q^{-c}\|g\|_2,\qquad
               \exp(L^\gamma)\le Q\le M N^{-\eta}.                         \tag{2}
\]
Only odd squarefree \(q\) enter the maximum, including those with small prime factors.

Here are the changes to the growing moment proof. For the pure character take \(\gamma_0<1\) sufficiently close to one. In the growing moment range \(Q\ge\exp(L^{\gamma_0})\), the number of prime factors of each modulus satisfies
\[
              w\le(1+o(1))\log Q/\log\log Q
\]
by \((w+1)!\le Q\). With \(k=\lceil\rho L/\log Q\rceil\) as in that proof, the only loss requiring roughness is now
\[
             (2k)^{2w}\le Q^{\,2(1-\gamma_0)/\gamma_0+o(1)} .
\]
Choose \(\gamma_0\) so the exponent fits inside the strict margin \(\sigma-u-2\lambda_0-\delta/\rho>0\) in the large-row mass estimate there, writing \(\lambda_0\) for the response threshold parameter. The polynomial range already allowed every odd squarefree modulus. Finally increase the lower exponent to \(\gamma>\gamma_0\) when removing zero residues as in that proof, so \(Q^{1-\xi}\ge\exp(L^{\gamma_0})\) for every fixed \(0<\xi<1\) and sufficiently large \(N\). This proves (2).

For a common squarefree product \(n\le M^2 N^{-\eta}\), an alternative to (2) is the uncoloured bound
\[
                          \|U_q\|_{2\to2}\ll q^{-c}\qquad
                        (q\mid n,\ q>1\text{ odd}) .                       \tag{3}
\]
Use the tensor convolution bound \(\prod_{p\mid q}(\sqrt p+1)\le q^{1/2+o(1)}\) from the [weighted exceptions proof](weighted-exceptions-for-simultaneous-unit-square-tests.md), multiplied by the maximum residue mass modulo \(q\). For \(q\le N\) this latter mass is \(\ll q^{-(2s-1)}\) by the progression cap and ambient length. For \(q>N\) it is at most \(1/M\), and \(\sqrt q/M\le N^{-\eta/2}\le q^{-\eta/4}\). Thus (3) holds with a possibly smaller \(c>0\).

## A signed expansion bounds the product of missed primes

Let \(n_x\) be odd squarefree with \(n_x\le M N^{-\eta}\) on one colour. In the common-list version take \(n_x\mid n\) for one fixed odd squarefree \(n\le M^2 N^{-\eta}\) and use the whole host. In either case, for a fixed \(\gamma_1<1\) sufficiently close to 1, \(\log R\ge L^{\gamma_1}\) gives
\[
 \left\|\sum_{\substack{q\mid n_x\\q>R}}2^{\omega(q)} |U_q g(x)|\right\|_2
                         \ll R^{-c_1}\|g\|_2                               \tag{4}
\]
for a fixed \(c_1>0\). Indeed reduce \(c\) in (2)–(3) if necessary to \(0<c<1\). At each point
\[
         \sum_{q\mid n_x} 2^{\omega(q)} q^{-c/2}
           \le\prod_{p\mid n_x}(1+2p^{-c/2})
           \le\exp(O(L^{1-c/2})).
\]
The last bound uses at most \(O(L)\) distinct primes, with the \(j\)-th smallest at least \(j+1\). On a dyadic band multiply its maximal estimate by \(Q^{c/2}\) and this product bound. Sum geometrically, using \(\gamma_1>\max(\gamma,1-c/2)\). In the common-list version apply (3) and the triangle inequality over all \(q\mid n\), with the same product bound for \(n\).

Suppose \(X<Y\) in the relevant colour or common-list host have \(\mu(X),\mu(Y)\ge e^{-h}\) with \(h=o(\log R)\). For the list at each source write \(P'_x=\{p:p\mid n_x\}\) and \(v_p=\chi_p(y-x)-\mathbf1_{p\mid y-x}\in\{-1,1\}\). Use the exact pointwise identity
\[
 1=\sum_{J\subseteq P'_x}(-1)^{|J|}
                 \prod_{p\in J}v_p\prod_{p\in P'_x\setminus J}(1+v_p).
 \tag{5}
\]
Terms with \(\prod_{p\in J}p>R\), after expansion of the second product, contain only mixed terms \(V_q\) with \(q>R\), with combined coefficients of magnitude at most \(2^{\omega(q)}\). By (4) with \(g=\mathbf1_Y\), the absolute value of their combined average on \(X\times Y\) is \(\ll e^h R^{-c_1}=o(1)\). The other terms vanish unless the product of the primes failing the unit-square test is \(\le R\), since every failure must be inside \(J\). The sum of their absolute values is at most \(3^{|P'_x|}\le N^{o(1)}\), by the bound on the total product. Hence at least \(N^{-o(1)}\) of the pairs have failed unit-test product \(\le R\). Positive local nonsquare tests form a subset of these failures.

## Choosing the cut according to weights

Assume \(\tau_*<s\) and use the host just described. Allow mandatory cost \(\le C_0L^\alpha\) for any fixed \(C_0\), and use product budgets \(M N^{-\eta}\) or \(M^2 N^{-\eta}\) in the respective versions. Make 2 mandatory whenever present. Ignore primes made mandatory when forming the remaining list. Choose fixed exponents
\[
             \max(\alpha,\gamma_1)<\gamma_2<\gamma_3<\beta<1.
\]
Use consecutive scales \(B_j=L^{\gamma_2}(\log L)^{3j}\) for integers \(j\ge0\), keeping intervals \([B_j,B_{j+1})\) with upper end \(\le L^{\gamma_3}\). There are \(\gg\log L/\log\log L\) such intervals. Put \(d_{xp}=\log p/w_{xp}\), infinite for weight zero. At each point some interval carries weight \(O(\log\log L/\log L)\) from the primes with \(d_{xp}\) in it.

Retain a largest colour when needed and then a most populous interval choice, writing \(B\) for its lower end. All primes with \(d_{xp}<B\) have total log size \(\le B\) at each point. Add them to the mandatory list and group by this enlarged list. It has product at most \(\exp(B+C_0L^\alpha+\log 2)\), so some class has relative size \(\ge\exp(-O(B))\). The normalized class measure satisfies the square-step box cap of the [positive mass estimate](multiplicative-prefix-packing-and-positive-local-mass.md) with log constant \(O(B)\). The enlarged common list has log product \(O(B)\) and dimension \(O(B)\). Its packing cost \(J\) there is \(O(B\log L)\). The uniform gap \(s-\tau_*\) therefore yields \(X<Y\) in the class with all common tests passing on their cross product and
\[
                         \mu(X),\mu(Y)\ge \exp(-O(B\log L)).
\]
The box budget used is \(o(L)\), so upward rounding of the progression length costs only a constant.

Use the remaining lists as \(P'_x\) in (5) with \(\log R=B(\log L)^2\). They can vary, including as sublists of the fixed original list in the common version. We have \(h=o(\log R)\) and \(\log R\le L^\beta\). Among the resulting \(M^2 N^{-o(1)}\) pairs, failures in the selected interval of \(d_{xp}\) cost \(O(\log\log L/\log L)\) in weight. All other failures have \(d_{xp}\ge B(\log L)^3\), hence total weight at most \(\log R/(B(\log L)^3)=1/\log L\). This proves (1) on these pairs.

## From a pair count to a universal statement at most points

If the assertion fails with exceptional relative mass \(N^{-o(1)}\) along a subsequence, choose a witnessing list and weights at each exceptional point. Choose a fixed \(s\) strictly between \(\max(3/4,\tau_*)\) and \(b\). As in the [growing list theorem](growing-private-prime-lists-on-peak-sets.md), maximize the size from these points on a square-step progression divided by the \(s\)-th power of its length. Its length \(N'=N^{1-o(1)}\) and occupancy \(M'=N^{b-o(1)}\) follow from the global upper exponent bound on \(D\). The divided record has the required progression cap, with product budget fitting \(M'(N')^{-\eta}\) for a fixed \(\eta>0\), or \((M')^2(N')^{-\eta}\) for the common list. Mandatory cost is \(\le2(\log N')^\alpha\) eventually. On return to the original coordinates local square status is unchanged. The right side of the weight bound at \(N'\) is at most twice that at \(N\) with the same constant for large \(N\). Fix the claimed \(C\) to allow this factor. The count \(M^2 N^{-o(1)}\) contradicts the chosen lists, which permit at most \(M^2 N^{-\varepsilon}\) pairs. This also proves the power saving on the exceptional fraction, since failure of any power saving would yield such a subsequence.

## Consequence and gap

When comparing an inclusive upper bound \(M N^{-\varepsilon}\) on missed partners to the lower bound, invoke the latter with \(\varepsilon/2\).

For every allowed pair of lists at a nonexceptional point, there exists a single probability on its later partners, supported on those passing the mandatory tests and obeying the failed-product bound, with atoms at most \(1/\lceil M N^{-\varepsilon}\rceil\), such that **each individual prime** in the second list fails with probability \(O(\log\log L/\log L)\). Indeed for each probability vector of prime weights use a uniform distribution on sufficiently many good partners, then apply finite minimax with the convex hull of these partner distributions. The exceptional set works for every weight vector at once.

Thus convergence would follow if, on some upper peaks at \(M N^{-o(1)}\) points, allowable lists with some weights could exclude all but \(M N^{-\varepsilon}\) later partners by either a mandatory failure or failed weight bounded below by a fixed positive constant. This conclusion does not require a bound on list length. A partner can still fail one prime of vanishing weight. Even a probability giving each prime a small failure probability can be supported entirely on partners with some failure. Nothing here forces an actual integer square.
