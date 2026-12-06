# Larger allowable deficits on progressions of step near the square root

Write \(a,b\) for the lower and upper growth exponents of \(D(N)\). Fix \(0<\delta<1/4\). Let \(A\subset[0,N)\cap\mathbb Z\) be any set with no positive integer square difference. Consider rows \(x=v\bmod d\) with \(N^{1/2-o(1)}\le d\le2\sqrt N\), uniformly. Count a row if in some interval inside the host of length \(\ge(1/4+\delta)d^2\) it is missing at most \(f d\) positions from \(A\). We bound the union of the **whole** counted rows, including all missing positions.

Set \(L=\log N,\ Y=L^{1+o(1)}\) and \(k=\#\{\ell\mid d:\ell\text{ prime},\ \ell>Y\}\). The positive deficit parameter \(f=f(N,k)\) may depend on \(k\). There is a constant \(c_\delta>0\) such that the union has size \(\le N^{a+o(1)}\) provided \(f<c_\delta\) and, uniformly for the counted values of \(k\),
\[
          k\log\left(2+\frac{k}{\log(c_\delta/f)}\right)=o(L).        \tag{1}
\]
In particular one can take a sufficiently small fixed \(f\) if \(k=o(L/\log L)\). For all steps simultaneously one can take
\[
                 f=\tfrac12 c_\delta\exp(-k/\log(2+k)).
\]
The [earlier window criterion](finite-residue-tests-at-growth-records.md) required a deficit of order the reciprocal of the maximal square-root multiplicity. The new bound uses correlations between *different* missing-edge tests on a single row.

## Common windows and compatible pairs

Squarefreeness of \(d\) follows for small \(c_\delta\). If \(\ell^2\mid d\), shifts by \((d/\ell)^2\) inside the window give at least \(\delta d-O(1)\) edges, and each missing point covers at most two. Group the rows by their set of prime divisors \(\le Y\) and by \(k\). This needs only \(N^{o(1)}\) groups. Indeed there are at most \(O(L/\log L)\) primes in any step by the factorial bound. Choosing up to this many out of at most \(L^{1+o(1)}\) possibilities has logarithmic cost \(o(L)\) by the binomial coefficient bound.

Further group as in the earlier window proof, with \(H\le d\le(1+\delta/10)H\), and the starts of the witnessing windows in a common bin of length \(\delta H^2/10\). This needs \(N^{o(1)}\) groups. In one group take a common interval \(I\) of length \((1/4+\delta/2)H^2+O(1)\) inside all witnessing windows. Write \(B_p\) for the indices of the missing positions of a particular row \(v\bmod p\) in \(I\), writing its positions \(v+pi\). Here and below \(p,q\) denote steps and need not be prime.

Two distinct rows \(v\bmod p,z\bmod q\) are compatible if \(z-v\) or \(v-z\) is a square modulo \(g=(p,q)\), including zero. By the earlier proof, each compatible pair has at least \(c_1 H\) actual square edges within \(I\), where \(c_1>0\) depends only on \(\delta\). For equal steps one has a matching, so compatibility is impossible at small \(c_\delta\). For unequal steps, orient the shift with the passing sign, fix a single square root modulo \(g\), and use only roots in \([1,H/2]\) in this residue. The smaller endpoint can range over the first \(\delta H^2/4\) positions of \(I\). The quoted quadratic rectangle count gives \(\gg_\delta H\) edges with these restrictions.

Since \(A\) is legal, assign each compatible edge of the **row graph** to an endpoint row responsible for at least \(c_1H/2\) missing incidences in the integer edge count. Direct the row edge from this row to the other one. For an edge out of \(v\bmod p\) write
\[
         T=\{\ell:\ell\mid q,\ \ell\nmid p,\ \ell\text{ prime}\}.
\]
This set lies above \(Y\), has at most \(k\) elements and is disjoint from the own step's support. For some sign \(\sigma\),
\[
       K_T(i)=\prod_{\ell\in T}(1+\chi_\ell(\sigma(z-v-pi))),\qquad
                  \sum_{i\in B_p}K_T(i)\ge c_1H/2.                 \tag{2}
\]
Here \(\chi_\ell\) is the Legendre character. The kernel also depends on the other row and the sign. Indeed the number of admissible roots at a given endpoint is bounded by this product by CRT, since the root modulo \(g\) was fixed and the distinct positive roots stay in a range shorter than \(q\). In particular an outgoing \(T\) cannot be empty for sufficiently small \(c_\delta\). This also explains why a direct deficit bound of order \(2^{-k}\) would work without any thinning.

## Correlation on a row

For any two outgoing edges, summing over all the row positions in \(I\) gives
\[
               \sum_i K_T(i)K_U(i)\le C H\,4^{|T\cap U|}.            \tag{3}
\]
Bound shared factors pointwise by 4, using nonnegativity. Expand the unshared factors. Every nonconstant term is, up to a sign, a translate of a primitive quadratic character modulo a squarefree integer \(m>1\), \(m\ll H^2\). Indeed the slopes are units, the translations combine by CRT, and the selected distinct prime characters are all primitive. The interval of indices has length \(O(H)\). The [Burgess bound with parameter 2](https://arxiv.org/abs/2511.17778) gives \(O_\epsilon(H^{1/2}m^{3/16+\epsilon})\) for its sum, removing complete periods first if necessary. This is \(O(H^{7/8+2\epsilon})\). There are at most \(2^{2k}=H^{o(1)}\) terms. The constant term is \(O(H)\), proving (3).

## From correlations to a common random choice

Fix a row with outgoing edges. Call a probability on those edges \(r\)-spread if for every nonempty prime subset \(w\) one has \(\Pr(w\subseteq T)\le r^{-|w|}\). For two independent draws from such a probability,
\[
                \mathbb E\,4^{|T\cap U|}\le (1+3/r)^k
\]
by conditioning on \(T\) and expanding in subsets. Average (2), apply Cauchy–Schwarz on \(B_p\), then apply (3) to the squared average kernel. This gives \(c_1^2/4\le 2Cf\exp(3k/r)\). Choose \(c_\delta\) small enough that \(2Cc_\delta<c_1^2/4\), as well as satisfying the earlier restrictions. Taking
\[
                 r=\max(2,\,3k/\log(c_\delta/f))
\]
rules out this probability.

By finite linear programming duality there are weights \(h_w\ge0\) on nonempty subsets of outgoing \(T\)'s such that
\[
                 \sum_{w\subseteq T}h_w\ge1\quad\text{for every outgoing edge},
                 \qquad\sum_w h_w r^{-|w|}<1 .
\]
Indeed maximize the total mass of nonnegative edge weights under the spread upper bounds. Its optimum is \(<1\) since a mass at least one could be scaled down to a probability. The displayed covering program is its dual. Use zero weights for rows without outgoing edges.

Independently color each prime above \(Y\) red with probability \(1/(2r)\), using the same colors throughout the group. Retain a row if every prime above \(Y\) on its own step is red and the sum of its \(h_w\) over completely red \(w\)'s is less than one. The two conditions are independent since the weights only involve primes absent from the own step. The expected sum is \(<1/2\). Each row is retained with probability at least \((2r)^{-k}/2\). Two retained rows cannot be compatible, since the target of an outgoing edge would make its entire \(T\) red.

## Amplification

For any compatible-free subfamily the integer amplification inequality (7) of the earlier note gives \(\sum_{(d,v)}d^{1-2a}\le1\). Taking expectations yields \(\sum d^{1-2a}\le2(2r)^k\) for the original group. Since the whole row has length \(\le N^{a+o(1)}d^{1-2a}\), (1) and summation over the groups prove the claim.

It would suffice for convergence that on one sequence of legal sets of size \(N^{b-o(1)}\) these rows cover \(N^{b-o(1)}\) points. We have no such coverage theorem. The assumption on the number of larger prime factors in the fixed-deficit case still allows many smaller prime factors.
