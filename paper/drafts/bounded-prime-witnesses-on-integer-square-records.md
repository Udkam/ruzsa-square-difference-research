# Bounded prime lists on integer square-difference records

Research note, 2026-12-06. Use \(\tau_S\) and the compact product lemma of [the fixed-prime exponent theorem](finite-prime-square-difference-exponents.md). Set
\[
 a=\liminf\log_N D(N),\qquad b=\limsup\log_N D(N),\qquad
 \tau_k=\sup_{|S|\le k}\tau_S\le a.
\]

## Simultaneous local squares with moving primes

Let \(k\) be fixed and \(\max(3/4,\tau_k)<s\le1\). Suppose \(A\subset[0,N)\cap\mathbb Z\) has size \(M>0\) and every progression of \(1\le L\le N\) positions with positive square step contains at most \(CM(L/N)^s\) members. Fix \(C\ge1\) and \(0<\rho\le1\). There are \(c>0,\ N_0\) depending only on these parameters and \(k,s\), such that for \(N\ge N_0\), each \(Z\subset A\) of size at least \(\rho M\) and each list \(S\) of at most \(k\) primes with \(\prod_{p\in S}p\le cM^2\) have at least \(cM^2\) ordered pairs \(x,y\in Z\) satisfying
\[
                  y-x\ge cN,\qquad
                  y-x\in(\mathbb Q_p^\times)^2\quad(p\in S).
\]

Suppose no such constants exist. Take counterexamples with \(c=1/j,\ N\ge j\), and pass to a subsequence. The list has fixed size and, after sorting, consists of a fixed set \(S_0\) and \(r\) primes all tending to infinity. Embed uniform probabilities on \(Z\) into time and the coordinates of \(S_0\). As in the fixed-prime theorem, pass to a weak limit with box bound \((C/\rho)v^s\). By the compact product lemma it has a forbidden support pair. Choose disjoint clopen boxes around the pair separated by a positive time gap, on which all \(S_0\) comparisons hold. The corresponding sets \(X,Y\subset Z\) both have size \(\gg M\) along the subsequence. This includes \(S_0=\varnothing\).

For any nonempty subproduct \(q\) of the \(r\) moving primes, the maximum number of points of \(A\) in a class modulo \(q\), divided by \(M\), is at most
\[
 c_q=\begin{cases}2^s C q^{1-2s},&q\le\sqrt N,\\
                    (N/q+1)/M,&q>\sqrt N .
       \end{cases}
\]
For the first line partition into \(q\) classes modulo \(q^2\). Then \(\sqrt q\, c_q=o(1)\). Indeed \(q\to\infty,\ s>3/4\) suffice in the first line. In the second use \(M\ge N^s/C\) from the one-point progression, and \(q\le M^2/j\).

For each moving prime \(p\), now odd, twice the nonzero square indicator modulo \(p\) is \(1+K_p\), where \(K_p(d)=(d/p)-\mathbf1_{p\mid d}\) and \((d/p)\) is the Legendre symbol including value 0. Its circulant convolution matrix has norm at most \(\sqrt p+1\) by the quadratic Gauss sum formula. By CRT the analogous matrix for \(\prod_{p\mid q}K_p\) has norm at most \(2^k\sqrt q\). The two vectors of counts of \(X,Y\) in residues modulo \(q\) each have Euclidean norm \(\le M\sqrt{c_q}\). Thus the bilinear form of every nonempty product is \(o(M^2)\). Expanding the product of the indicators gives \(2^{-r}|X||Y|+o(M^2)\) pairs passing all moving tests as units. These are local squares, giving the contradiction.

## Prime lists chosen separately at each point

For a real \(R\ge1\), let \(G_k(N,R)\) be the maximum number of points in the interval, each with its own list \(S_x\) of at most \(k\) primes of product at most \(R\), such that for any \(x<y\) at least one prime belonging to **both** lists certifies that \(y-x\) is a local nonsquare. The union of the lists has no bound on its size. Common lists give \(F_S(N)\le G_k(N,R)\) when \(|S|\le k,\ \prod_{p\in S}p\le R\). Always \(G_k(N,R)\le D(N)\).

**Inequality.** For \(\max(3/4,\tau_k)<s<t\) and \(t>b\), one has
\[
                   G_k(N,R)\ll_{k,s,t} N^s R^{(t-s)/(2t)}.       \tag{2}
\]
For \(s>1\) this is trivial. Otherwise keep \(R\) fixed during the argument. Choose \(n\le N\) maximizing \(G_k(n,R)/n^s\) and take a maximizing labeled set of size \(M=G_k(n,R)\). Square-step restriction preserves all labels since division by a square preserves local nonsquareness. Hence this set satisfies the progression hypothesis at \(n\) with \(C=1\).

We claim \(M\ll_{k,s}\sqrt R\). If this fails take a sequence with \(M/\sqrt R\to\infty\), hence \(n\to\infty\). Begin with the entire set and the empty common list \(T\). Given a subset of size \(\ge\rho M\) with labels all containing \(T\), the previous result produces \(\gg_{\rho,k,s} M^2\) pairs in that subset locally square everywhere on \(T\), because \(\prod_{p\in T}p\le R=o(M^2)\). If \(|T|=k\) this is impossible. Otherwise some first point has \(\gg_{\rho,k,s} M\) partners. Every such pair needs a shared prime from this first point's list outside \(T\). One such prime therefore occurs in \(\gg_{\rho,k,s} M/k\) partners' lists. Restrict to these partners and enlarge \(T\) by the prime. At most \(k\) repetitions reach the contradiction, with constants independent of the sequence. This proves the claim.

As \(M\le D(n)\ll_t n^t\), we have \(M/n^s\ll_t M^{1-s/t}\ll_{k,s,t}R^{(1-s/t)/2}\). Maximality of the chosen ratio proves (2).

## Effect on the original question

If \(b>\max(a,3/4)\), then for any \(0\le\lambda<2b\) and fixed \(k\),
\[
   \limsup_{N\to\infty}\log_N G_k(N,N^\lambda)
       \le a_*+\frac{\lambda}{2b}(b-a_*)< b,\qquad a_*=\max(a,3/4).
\]
Take \(s\downarrow a_*\) and \(t\downarrow b\) in (2). The known lower bound gives \(a>3/4\). Thus a representation by such shared certificates at size \(N^{b-o(1)}\) along *any* unbounded sequence would prove convergence. This also applies if a peak set can be partitioned into \(N^{o(1)}\) such sets. There is no proof that peak sets admit either representation. Integer nonsquareness permits a different witness for every pair.

For \(R(N)\to\infty,\ \log R(N)=o(\log N)\), the upper exponent of \(G_k(N,R(N))\) is at most \(\max(3/4,\tau_k)\) by (2). Its lower exponent is at least \(\tau_k\) by using any fixed list eventually. Hence for \(\tau_k\ge3/4\) the growth exponent exists and equals \(\tau_k\) even with point-dependent lists.

## Attainment of the best local exponent with bounded list size

Suppose a sequence \(S_j\) of bounded cardinality decomposes into a fixed \(S_0\) and at most \(k\) further primes, all tending to infinity. Then
\[
          \limsup_j\tau_{S_j}\le\max(3/4,\tau_{S_0}).
\]
Otherwise pass to a subsequence with \(\tau_{S_j}>s>\max(3/4,\tau_{S_0})\). For each \(j\) choose an arbitrarily large record of \(F_{S_j}(N)/N^s\), possible by the fixed-prime limit, and in particular take \(N\ge j\) large enough that \(\prod_{p\in S_j}p\le F_{S_j}(N)^2/j\). The maximizing set satisfies the progression hypothesis with \(C=1\). The contradiction argument in the first section uses only \(s>\tau_{S_0}\) and \(s>3/4\) along this already decomposed sequence. It produces a pair forbidden for \(F_{S_j}\).

Consequently if \(\tau_k>3/4\), there is an actual set \(S\) of at most \(k\) primes with \(\tau_S=\tau_k\). Take a maximizing sequence, sort its primes, and extract the fixed and escaping parts. The fixed part must already attain the supremum. If \(\tau_k>\max(3/4,\tau_{k-1})\), for each \(s\) strictly between that maximum and \(\tau_k\) only finitely many lists of size at most \(k\) have \(\tau_S>s\). An infinite sequence of distinct lists would have a subsequence with at least one escaping prime.
