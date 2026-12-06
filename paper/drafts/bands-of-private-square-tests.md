# How many small primes does a local certificate need?

Write \(a,b\) for the lower and upper exponents of \(D(N)\). For a fixed finite set \(S\) of primes let \(\tau_S\) be the exponent for avoiding positive gaps that are squares in every \(\mathbb Z_p,\ p\in S\). Write \(\tau=\sup_S\tau_S\le a\). We use the [fixed-list theorem](predecessor-compression-of-local-square-codes.md), the [uniform packing theorem](multiplicative-prefix-packing-and-positive-local-mass.md) and \(b>3/4\). Set \(u=\max(\tau,3/4)\).

Fix a finite prime set \(S_0\), possibly empty, and constants \(C,\lambda>0\). To each \(x\in A\subset[1,N]\) assign a positive integer \(m_x\le N^C\) with \(\operatorname{rad}(m_x)\le N^\lambda\). The radical is the product of the distinct prime divisors. Call \(x<y\) certified if \(y-x\) is a nonsquare in some \(\mathbb Z_p,\ p\in S_0\), or is a nonsquare modulo \(\gcd(m_x,m_y)\). Squares modulo a period include zero. A fully certified set is legal for \(D(N)\).

Put \(L=\log N\). For every fixed \(\varepsilon>0\) there exists a fixed \(\theta>0\) such that if every pair is certified and each point uses at most \(L^\theta\) distinct primes up to \(\exp(\sqrt L)\) outside \(S_0\), then for large \(N\)
\[
              |A|\le N^{\,u+\frac{\lambda}{2}(1-u/b)+\varepsilon}.       \tag{1}
\]
When \(b>\tau\) and \(\lambda<2b\), the exponent before \(\varepsilon\) is strictly less than \(b\), by \((b-u)(1-\lambda/(2b))\).

## A band of low cost

The cases \(u=b\) or \(\lambda\ge2b\) follow from legality. Otherwise choose constants \(u<s<b<t\) and \(0<\rho<1\). We will take \(s,t,\rho\) close to \(u,b,0\), respectively. Include 2 in \(S_0\), which only relaxes certification, and discard its and the other fixed primes' factors from all periods. Choose an integer \(J\ge2\), put \(\theta=1/(4J)\), and use cutoffs
\[
             Y_j=\exp(L^{2j\theta}),\qquad 0\le j\le J.
\]
At each point one band \(Y_{j-1}<p\le Y_j\) has product of the assigned **full prime powers** at most \(N^{C/J}\). Group points by such an index \(j\) and by their set of primes \(\le Y_{j-1}\). There are \(N^{o(1)}\) classes since the product of the primes in this set is at most \(\exp(L^{(2j-1)\theta})\) and determines the set. Take a largest class. Let \(S\) be its common smaller prime set together with \(S_0\), and \(P=\prod_{p\in S}p\).

Sample a common uniform residue modulo the lcm of all the band factors in the class. Keep a point if it agrees modulo its own band factor. Some outcome leaves a set \(Z\) of size \(\ge |A|N^{-C/J-o(1)}\). All its gaps are zero modulo the common band powers of the two endpoints. Thus we need only find an increasing pair square locally on \(S\) and on every common prime above \(Y_j\) to contradict certification.

## Normalization and the two size regimes

Choose a square-step progression of \(n\) positions in the host maximizing \(M/n^s\), where \(M\) counts the points of \(Z\) there. The entire host competes. In progression coordinates the selected set is still legal, so \(M\ll_t n^t\). Its uniform law gives every square-step progression of \(l\) positions in the quotient mass at most \((l/n)^s\), by composition. In particular
\[
        |Z|\le N^s M/n^s\ll_t N^s M^{1-s/t}.
\]
If \(M^{2-\rho}\le N^\lambda\) this gives exponent at most \(s+\lambda(1-s/t)/(2-\rho)\) before the band and grouping losses.

Otherwise \(n\ge M>N^{\lambda/(2-\rho)}\), so \(\log n\gg L\). Each point inherits the squarefree product \(q_x\) of its primes above \(Y_j\). Every divisor \(v\) of any such product is at most \(N^\lambda<M^{2-\rho}\). Each residue modulo \(v\) has mass \(O(v^{-1/2-\delta})\) for a fixed \(\delta>0\). Indeed for \(v\le\sqrt n\) split into \(v\) classes modulo \(v^2\) and use the progression bound to get \(O(v^{1-2s})\). For \(\sqrt n<v\le n\), count at most \(2n/v\) atoms, each of mass at most \(n^{-s}\), giving the same bound. For \(v>n\) the mass is at most \(1/M<v^{-1/(2-\rho)}\). Take \(\delta<\min(2s-3/2,1/(2-\rho)-1/2)\).

For the time coordinate use the quotient positions \(0,\ldots,n-1\) divided by \(n\), taking terminating binary expansions at dyadic rationals. A square-step box of cost \(h\le\log n\) contains at most \(\lceil ne^{-h}\rceil\) aligned positions forming a square-step progression. Thus its mass is \(\le 2e^{-sh}\). The uniform packing theorem with \(\Delta=s-\tau\) gives two ordered subsets, each of relative mass \(\ge e^{-O(H)}\), with all cross gaps local squares on \(S\), where
\[
 H=O_\Delta(\log(2P)\log(2+|S|))
      \ll_{\Delta,S_0} L^{(2j-1)\theta}\log L=o(\log Y_j).
\]
This cost is below \(\log n\). The residue bounds under the two conditioned laws now have an extra factor \(e^{O(H)}\).

## All remaining primes pass simultaneously

Take independent samples \(X,Y\) from the two conditioned laws in increasing order. The [single-edge expansion](simultaneous-near-hits-on-private-prime-lists.md) applies even when the two inherited lists depend on these points. For clarity, with \(B_p(d)=\chi_p(d)-{\bf1}_{p\mid d}\) for the Legendre character, expand
\[
            \mathbb E\prod_{p\mid\gcd(q_X,q_Y)}(1+B_p(Y-X)).
\]
The empty term is one. For a squarefree product \(v>1\) let \(\alpha_{i,v}\) be the probability under law \(i\) that \(v\) divides the list product. Each corresponding residue vector, with this divisibility required, has squared Euclidean norm at most \(e^{O(H)}v^{-1/2-\delta}\alpha_{i,v}\). The CRT convolution matrix has norm at most \(\prod_{p\mid v}(\sqrt p+1)\), by the quadratic Gauss sum bound. Using \(\sqrt{\alpha_{1,v}\alpha_{2,v}}\le(\alpha_{1,v}+\alpha_{2,v})/2\), the total absolute error is at most
\[
           e^{O(H)}\max_x\left(\prod_{p\mid q_x}(1+2p^{-\delta})-1\right)
                     \ll e^{O(H)}L Y_j^{-\delta}=o(1).
\]
Here \(q_x\le N^\lambda\) limits its number of primes to \(O(L)\). Thus some pair has unit square gap at all common large primes, hence a local square at those odd primes. Restoring the square step preserves all these and the smaller local squares. The band agreements hold in the original coordinates. This contradicts certification and eliminates the second regime.

Taking \(s,t,\rho\) sufficiently near their stated endpoints, then \(J\) large enough that \(C/J<\varepsilon/3\), proves (1).

## Implication for the original question

If \(b>\tau,\ \lambda<2b\), in every fully certified set of size \(N^{b-o(1)}\) all but \(N^{b-c}\) points must use more than \((\log N)^\theta\) different small primes, for some fixed \(c,\theta>0\). Apply (1) to the subfamily of points with short lists. This remains true with a smaller \(c\) if the graph of uncertified pairs has average degree \(N^{o(1)}\). Indeed a subfamily of size \(B\) then has an independent set of size at least \(B^2/(B+N^{b+o(1)})\).

In particular, on any sequence of legal sets of size \(N^{b-o(1)}\), periods \(\le N^{1+o(1)}\) with at most \((\log N)^{o(1)}\) distinct primes per point and uncertified average degree \(N^{o(1)}\) would give \(a=b=\tau\). There is no proof here that unrestricted peaks admit these assignments.

## Some tests may have arbitrary precision

For (1) we can add at each point up to \(c\log\log N\) private primes of **unbounded** precision, for some \(c,\theta>0\) depending on the fixed parameters and \(\varepsilon\). Keep the bound \(N^\lambda\) on the radical of the entire list outside \(S_0\). For a pair, a prime can reject only at the smaller of the two assigned precisions, with missing primes of precision zero. The count and the polynomial cost on the original list are unchanged. To make the two kinds of assignments consistent across pairs, first color all nonfixed primes independently with two colors. For each point having an additional prime also on its original list, remove it from the original list. Keep points whose two lists respect the two colors. Every point survives with probability \(N^{-o(1)}\) by the factorial bound on the radical. Take a coloring leaving this fraction. Thus the common residue filter on a charged prime cannot be circumvented by a different assignment at the other endpoint.

Here is an alternative estimate in the packing theorem. On \(d\) axes in any chosen order, of bases \(b_i\) including time, put
\[
       J'=\sum_{i=1}^d(d-i+1)\log b_i+d^3 .
\]
The positive rectangle assertion holds with \(H=K_\Delta(J'+\log(2C_0))\). In the predecessor scan select first a predecessor maximizing the valuation at axis \(d\), then one at axis \(d-1\), and so on, skipping repetitions and appending all as yet unselected predecessors. Thus axis \(i\) has at most \(d-i+1\) strict records, even if stopped early. The alternative single costly predecessor has only one. The coding estimate now uses
\[
       E'(U)=\sum_i(d-i+1)\log b_i+d^2\log(2+d+U)
\]
at packing budget \(U\), since there are at most \(d^2\) records and each needs the digit(s) and \(O(\log(2+d+U))\) auxiliary bits. All other data and rounding fit this bound. The unchanged halving argument gives (1) of the packing theorem with \(E'\). We have \(d^2\log(2+d+J')\ll J'\) since \(J'\ge d^3\), and \(E'(U)/U\) decreases. Thus at the stated \(H\) the packing error is \(\le\Delta H/4\) for sufficiently large \(K_\Delta\). The shape count, excessive-cost bound and rectangle extraction follow with this \(H\), since the same \(E'\) bounds their logarithmic overhead. In particular the conditioning loss in the one-edge estimate is at most \(\exp(C_\Delta J')\) for \(C_0=2\).

Retain \(J\) as before, but put \(\theta=1/(12J)\), \(Y_j=\exp(L^{6j\theta})\). Form the cheap band of **charged** powers. At each point start the old set with \(S_0\) and the charged primes \(\le Y_{j-1}\), together with the time axis. Its \(J'_0+\log L\) is \(O_{S_0}(L^{6(j-1)\theta+3\theta})\). Repeatedly append the smallest remaining uncharged prime \(p\) while
\[
                       \log p\le D(J'+\log L)
\]
using the current \(J'\). Here \(D\) is a sufficiently large fixed constant depending on the conditioning loss and the mixing exponent \(\delta\). Each insertion increases \(J'+\log L\) by at most a factor \(C_D\), since the extra weight on earlier axes is just \(\sum_i\log b_i\). Take \(c\log C_D<\theta\). The final \(J'\) is \(O_{S_0}(L^{6(j-1)\theta+4\theta})=o(\log Y_j)\). Every remaining prime outside the charged band and old set now has log greater than \(D(J'+\log L)\). Group by \(j\) and the old prime set, costing \(N^{o(1)}\) by its product bound. Choose an order minimizing \(J'\) in each group, which preserves both inequalities.

Apply the same residue filter and normalization. In the second regime the conditioning loss times the one-edge error is now
\[
              \ll\exp(C_\Delta J') L\exp(-\delta D(J'+\log L))=o(1).
\]
This proves the extension. In particular lists of \(o(\log\log N)\) primes per point need **no** bound on the depths to give the exponent in (1), improving the earlier [unbounded-precision arity range](growing-prime-lists-and-square-difference-exponents.md). The polynomial modulus restriction remains on the longer lists of charged primes.
