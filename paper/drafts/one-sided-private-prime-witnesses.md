# Private prime lists at the earlier endpoint

Write \(a,b\) for the lower and upper growth exponents of \(D(N)\), and \(\tau_k=\sup_{|S|\le k}\tau_S\le a\) for the best [finite-list layout exponent](finite-prime-square-difference-exponents.md) with at most \(k\) primes. Fix a positive integer \(k\). Define \(H_k(N,R)\) to be the greatest size of \(A\subset[0,N)\cap\mathbb Z\) admitting a list \(S_x\) of at most \(k\) primes at each \(x\), with product at most \(R\ge1\), such that
\[
       x<y,\quad x,y\in A
       \quad\Longrightarrow\quad
       y-x\notin(\mathbb Q_p^\times)^2\ \text{for some }p\in S_x.
       \tag{1}
\]
There is **no requirement on the later endpoint's list for this pair**. Such sets are legal for \(D\). The capacity is unchanged if the list at the later endpoint is used for every pair instead, by reflecting the interval.

For \(\max(3/4,\tau_k)<s<1,\ t>\max(b,s),\ \epsilon>0\),
\[
                    H_k(N,R)\ll_{k,s,t,\epsilon}
               N^s R^{(1+\epsilon)(1-s/t)} .                             \tag{2}
\]
In particular, if \(a<b,\ a>3/4,\ 0\le\lambda<b\), then
\[
               \limsup_N\log_N H_k(N,N^\lambda)
                        \le a+\frac{\lambda}{b}(b-a)<b.                  \tag{3}
\]
Consequently a one-sided representation on \(N^{b-o(1)}\) points along an unbounded sequence, with a fixed \(k\) and any \(\lambda<b\), would prove convergence. It suffices to partition those points into \(N^{o(1)}\) classes satisfying (1) internally. For \(R(N)\to\infty,\ \log R=o(\log N)\) and \(\tau_k\ge3/4\), the exponent of \(H_k(N,R(N))\) exists and equals \(\tau_k\). The lower bound follows by using any one fixed list eventually. If \(\tau_k=1\) use the trivial upper bound in this last assertion.

## A pair count at progression records

Let \(M=|A|\ge N^s\) and assume the square-step progression bound
\[
                       |A\cap J|\le 2M(l/N)^s
\]
for every progression \(J\) of \(l\le N\) positions and positive square step. Allow arbitrary private lists of cardinality at most \(k\), on any subset \(Z\subset A\) of size \(\ge M N^{-o(1)}\), with product \(\le M N^{-\eta}\) for a fixed \(\eta>0\). Then at least \(M^2 N^{-o(1)}\) pairs \(x<y\) in \(Z\) **pass** every test in \(S_x\). This means that for every fixed \(\gamma>0\) the count is at least \(M^2 N^{-\gamma}\) eventually, for any sequence with the indicated size bounds.

Suppose the count fails for some \(\gamma\) along a sequence. Sort the log-prime sizes divided by \(\log N\), padding with zeros on the left, and group points by the integer parts of these coordinates times \(\log N\). There are \(O_k((1+\log N)^k)\) profiles. Retain a largest class and pass to a subsequence on which the normalized profile converges. The initial portion with zero limiting sizes has product \(\exp(o(\log N))\), so it can take only \(N^{o(1)}\) possible prime lists, by unique factorization. Retain a largest subclass with the same initial list \(S\). Every remaining private prime is \(\ge N^{b_0}\) for some fixed \(b_0>0\). If the private portion is empty, choose any small positive \(b_0\).

Use the [maximal denominator estimate](maximal-square-denominator-operator-on-records.md) with this \(b_0\) reduced if necessary and upper endpoint \(M N^{-\eta}\), and retain the more populous colour in the subclass. We still have \(M N^{-o(1)}\) points. For the common list, \(J_0=\log(2\prod_{p\in S}p)\log(2+2|S|)=o(\log N)\) and \(s-\tau_S\ge s-\tau_k>0\). Choose a budget \(H=o(\log N)\) tending to infinity and dominating both \(J_0\) and the logarithm of the reciprocal relative size of the retained subset by factors tending to infinity. The geometric part of the [ordered box estimate](ordered-local-square-boxes-and-joint-rough-cancellation.md) gives two subsets \(X<Y\), each of size \(M N^{-o(1)}\), on which all cross pairs pass the common list. Indeed that proof needs only the progression bound and \(s-\tau_S\) bounded below. It works with mass \(1/(4M)\) per point to allow the factor 2 in the progression bound. Its robust subset estimate applies by the choice of \(H\). These uses of the two estimates are independent of whether \(A\) is an optimizer for \(D\).

Apply the private unit-square conclusion of the maximal estimate on \(X\times Y\), with \(n(x)=\prod_{p\in S_x\setminus S}p\). Its proportion of simultaneous passes is at least \(2^{-k}-o(1)\). This contradicts the assumed pair-count failure. The same proof with an initially given decomposition into a common list and a private portion allows an unbounded common list with \(J_0=o(\log N)\) and \(s-\tau_S\) bounded below. Only the common list is used for the layout comparison.

## Taking records with the budget held fixed

Given \(N,R\), maximize \(H_k(n,R)/n^s\) over \(1\le n\le N\). An optimizer at \(n\) of size \(M\) has \(M\ge n^s\) by the width-one test. Restriction to a square-step progression, followed by translation and division by its step, retains the very same prime labels and the local-square status of all positive differences. Thus the progression bound holds with constant 1 at width \(n\).

For any fixed \(0<\eta<s\) the pair count shows that \(R> M n^{-\eta}\) for all sufficiently large such widths, uniformly in the initial \(N,R\). Since \(n\le M^{1/s}\), this gives \(M\ll R^{1/(1-\eta/s)}\), also covering bounded widths. Choose \(\eta\) so that the power is at most \(1+\epsilon\). Finally \(M\le D(n)\ll_t n^t\), so \(M/n^s\ll_t M^{1-s/t}\). Record maximality gives (2), and sending \(s\downarrow a,\ t\downarrow b,\ \epsilon\downarrow0\) gives (3).

## What remains open

The [shared-list estimate](bounded-prime-witnesses-on-integer-square-records.md) applies with the larger range \(\lambda<2b\) if both endpoints must carry a common obstructing prime. Here different endpoints may use disjoint prime lists. A general legal set supplies a prime for each individual pair by factoring its positive nonsquare difference. There is no proof that all partners of one point can be handled with a bounded list under the required product bound. Nor does (2) treat a rule that chooses which endpoint's private list to use separately for each pair.
