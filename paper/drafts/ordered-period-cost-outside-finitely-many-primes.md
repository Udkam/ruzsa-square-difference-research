# Ordered period costs outside finitely many primes

Write \(a,b\) for the lower and upper integer exponents. Let \(\tau=\sup_S\tau_S\le a\) over fixed finite prime sets, with \(\tau_S\) as in the [fixed-prime theorem](finite-prime-square-difference-exponents.md). A finite list of integers \(v_i\) and moduli \(m_i\ge1\) in a prescribed order is admissible here when
\[
       i<j \quad\Longrightarrow\quad
       v_j-v_i\text{ is not a square modulo }\gcd(m_i,m_j).
                                                               \tag{1}
\]
Zero is a square. There is no constraint on the sizes of the integers or agreement of their order with the prescribed order. Put
\[
            w_s(m)=\operatorname{sf}(m)(m\operatorname{sf}(m))^{-s},
\]
where \(\operatorname{sf}(m)\) is the squarefree part. A square modulus has weight \(m^{-s}\).

## Finite exceptional set

For every \(s>\tau\) there is a finite prime set \(S=S(s)\) such that every list satisfying (1) and using no prime of \(S\) satisfies
\[
                         \sum_i w_s(m_i)\le1.                 \tag{2}
\]
Thus beyond a fixed finite prime set the **one-direction** condition suffices for the weight bound. All sizes, prime powers and support overlaps within a list are unrestricted. For general lists put \(m_i=u_i t_i\), with \(u_i\) the entire part supported on \(S\). Then
\[
                          \sum_i u_i^{-1} w_s(t_i)\le1.        \tag{3}
\]
If a modulus equals one in (1), the list has only one member. The same observation applies in conditioned lists below.

### Repeating a list while keeping its order

Suppose the left side of (2) exceeds one. Replace letter \(i\) by the \(\operatorname{sf}(m_i)\) lifts of its residue to the square \(Q_i=m_i\operatorname{sf}(m_i)\), ordered consecutively. Differences between distinct lifts are impossible as squares in either direction. Across letters (1) persists. Write \(j\) for the new individual letters and \(Q_j\) for their square moduli. They are all greater than one. We have \(\sum_j Q_j^{-s}>1\).

Use words of length \(n\) and one fixed type, meaning the number of occurrences of each letter is prescribed. Reading from the units end, encode the digits in their own successive radices \(Q_j\) with representatives in \([0,Q_j)\). All words of the type have the same square period \(P\), the product of their radices. Order them lexicographically from the units end. The first different letters exclude a square from an earlier word to a later one modulo \(P\). Indeed the common prefix contributes a square factor to the difference and to \(P\), and can be divided out of a putative modular square relation. The remaining modulus is divisible by the gcd of the next radices. All subsequent places contribute zero modulo that gcd. This also proves injectivity.

There is a type with word count \(K>P^s\) for some sufficiently large \(n\). The sum of \(K P^{-s}\) over the types is \((\sum_j Q_j^{-s})^n\), whereas the number of types grows only polynomially in \(n\) for a fixed list. This is the [type construction](ranked-type-homogenization.md) with unrestricted order height. The word code can itself be iterated \(r\) times, giving \(K^r\) ordered letters of square period \(P^r\).

### Combining disjoint prime supports

Suppose no finite exceptional set works. Choose \(k\) violating lists with pairwise disjoint supports, successively excluding all primes used before. Construct \(P_i,K_i\) as above for \(i=1,\dots,k\). Take \(R\to\infty\) and \(r_i=\lfloor\log R/\log P_i\rfloor\). Combine the iterated codes by CRT at the square period \(P_*=\prod_i P_i^{r_i}\). On any nontrivial directed modular square edge the local order indices can only decrease or stay fixed, and one decreases strictly. Thus the sum of the indices decreases. It takes at most \(kR+1\) values since \(K_i\le P_i\). Some level has size at least
\[
                    \frac{\prod_i K_i^{r_i}}{kR+1}
                            \ \ge\ \frac{P_*^s}{kR+1}.
\]
This level excludes both directions. Repeating it in square base \(P_*\) places its log size divided by \(\log P_*\) below \(\tau\), since the finite union of supports suffices for every repetition. As \(\log P_*=k\log R+O(1)\), we obtain \(\tau\ge s-1/k\). Taking \(k>1/(s-\tau)\) is a contradiction. This also bounds the maximum number of disjoint violating lists. Taking a maximal disjoint collection and its union of supports supplies \(S\), without an effective size bound.

For (3) take a uniform simultaneous residue modulo the lcm of the \(u_i\) and retain each letter matching it modulo \(u_i\). Every old part of a pair comparison is now zero modulo its gcd. By CRT the retained list satisfies (1) on moduli \(t_i\). Apply (2) and average.

## Consequences at integer scales

Suppose \(|A|\) labels in an integer interval of length \(N\) have certificates (1) for their natural order, with all \(m_i\le N^{1+o(1)}\). The bounds also apply to any externally prescribed order. If the largest part of any \(m_i\) supported on each fixed finite prime set is \(N^{o(1)}\), then
\[
                             |A|\le N^{\tau+o(1)}.              \tag{4}
\]
Indeed for \(\tau<s<1\), the summands in (3) are at least \(N^{-s-o(1)}\), since \(w_s(t_i)\ge t_i^{-s}\). Let \(s\downarrow\tau\). The case \(\tau=1\) is trivial for integer sets. In particular **squares of squarefree roots** are covered, without any requirement that a single progression is dense. Even the point-dependent case and arbitrary bounded multiplicities work. With all \(m_i\) squarefree, the sharper exponent \(2\tau-1\) follows by the same argument for \(\tau>1/2\).

Quantitatively, if \(b>\tau\), then for each fixed \(\tau<s<b\) and \(0\le\gamma<(b-s)/(1-s)\), there is a fixed \(S\) such that any such certified peak of size \(N^{b-o(1)}\) has all but \(o(|A|)\) of its \(u_i\) greater than \(N^\gamma\). In fact the count below the threshold is at most \(N^{s+(1-s)\gamma+o(1)}\). If the order, moduli and certificate are available only separately on \(N^{o(1)}\) pieces, the same conclusions apply by summation.

For one **common** modulus \(m=u t\le N^{1+o(1)}\) and natural integer order an additional bound comes from fixing the residue modulo \(t\). Choose a bounded positive \(z\) such that \(tz\) is a square unit in every \(\mathbb Q_p\) with \(p\in S\). Prescribe \(z\) equal to \(t^{-1}\) at each odd prime in \(S\) and modulo 8 if \(2\in S\). On each progression modulo \(tz\), the quotient indices avoid simultaneous local squares at \(S\), since such a difference would pass the entire modulus \(m\). Therefore for each fixed \(\tau<s<1\)
\[
       |A|\le \min\{u\,t^s,\ O_s(t\,\lceil N/t\rceil^s)\}
                  \le N^{(1+s)/2+o(1)} .
\]
Use \(u\le N^{1+o(1)}/t\) in the first term and the fixed-prime exponent theorem in the second. For \(t>N\) the first term alone suffices. This gives exponent at most \((1+\tau)/2\) for common certificates. If \(b>\tau\) and a common certificate covers a peak, both \(u\) and \(t\) must exceed \(N^\gamma\) for the same \(\gamma\) as above.

## Shared order budget at the critical exponent

An improvement uses the real interval in the fixed-prime layout as well. Consider a list with a positive-width interval \(J_i\subset[0,1]\) per residue. For distinct \(i,j\), whenever \(v_j-v_i\) is a square modulo the gcd, require \(J_j\) to lie to the left of \(J_i\), with endpoint contact allowed. Suppose \(k\) such finite lists on disjoint prime supports each have
\[
                          \sum_i w_\tau(m_i)|J_i|^{f_l}>1
\]
for \(f_l\ge0\) in list \(l\). Then \(\sum_{l=1}^k f_l<\tau\).

Indeed split into square lifts, taking the same intervals on all lifts. The fixed-type construction now uses the original intervals as nested affine subintervals, also with the units-end letter outermost. All words of the type have common width \(d\), period \(P\), and count \(K>P^\tau d^{-f_l}\) for a suitably chosen type, by the polynomial type count. The first differing digit forces the same reversed interval rule. If \(d=1\), all words are already two-sided separated, contradicting the strict inequality. Repeat each resulting block \(r_l=\lfloor\log R/\log(1/d_l)\rfloor\) times. A rank may be taken as the floor of the left endpoint divided by the final width \(d_l^{r_l}\). Adjacent ranks differ strictly along every directed square edge, in the decreasing direction. They are at most \(R\). The CRT product again uses the sum of ranks, but keep **all** words and use a time grid of dyadic size \(B\in(kR,2(kR+1)]\). By the fixed-prime theorem
\[
                   \sum_l r_l(\log K_l-\tau\log P_l)\le\tau\log B.
\]
After division by \(\log R\), its left side has limit strictly greater than \(\sum_l f_l\). This proves the assertion. In particular for every \(\eta>0\) there is a finite prime set off which every such interval layout satisfies \(\sum_i w_\tau(m_i)|J_i|^\eta\le1\).

For disjoint ordered lists violating (2) at possibly different \(s_l>\tau\), one obtains
\[
                          \sum_l (1-\tau/s_l)<\tau .
\]
Use the ordered \(K_l>P_l^{s_l}\) codes and consecutive time slots of width \(1/K_l\). At \(f_l=1-\tau/s_l\) the corresponding sums strictly exceed one. Thus a maximal disjoint family at common \(s\) has fewer than \(\tau s/(s-\tau)\) members.

## Missing comparisons and private periods

Include an edge \(ij\) for each violation of (1). Write \(d_i\) for degree. For \(s>\tau\), (3) generalizes to
\[
     \sum_i \frac{u_i^{-1}w_s(t_i)}{1+\Delta_i}\le1,\qquad
     \Delta_i=\sum_{\substack{j\sim i\\v_i=v_j\bmod (u_i,u_j)}}
                              \frac{(u_i,u_j)}{u_j}\le d_i .
\]
After the old-residue filter for (3), use independent continuous random priorities and retain local minima in the induced conflict graph. The retained list satisfies (1) on the outside moduli. Conditional on \(i\) passing the filter, its expected induced degree is \(\Delta_i\) by CRT, and its conditional retention probability is at least \((1+\Delta_i)^{-1}\) by Jensen's inequality. Thus (4) applies even if the maximum or average degree is \(N^{o(1)}\), by keeping at least half of the list with at most twice the average degree.

For natural integer order, no missing comparisons and private moduli, random filtering modulo the lcm of the \(t_i\) instead gives \(\sum_i1/t_i\le F_S(N)\ll_s N^s\). All surviving pair differences must fail at an old prime. If \(m_i\le N^{1+o(1)}\), (3) gives \(\sum_i t_i^{1-s}\le N^{1+o(1)}\) for \(\tau<s<1\). Hölder's inequality gives
\[
                 |A|\le N^{(1+s(1-s))/(2-s)+o(1)}.
\]
Taking \(s\downarrow\tau\) bounds the upper exponent even when every point has a different large period supported partly on the fixed exceptional primes. A similar bound with \(N^{o(1)}\) average degree follows by extracting a conflict-free sublist of size \(|A|N^{-o(1)}\).

## Missing implication

An integer nonsquare has a local nonsquare witness, even outside any fixed set of primes, but the costs of combining all witnesses required at an endpoint can be enormous. No inequality here bounds those costs in terms of \(N\) for arbitrary integer optimizers. The weighted statement gives a route through affordable certificates on any upper-peak sequence. The integer problem does not impose such certificates.
