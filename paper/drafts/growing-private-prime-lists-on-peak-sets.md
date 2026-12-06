# Growing private prime lists on upper peaks

Let \(a,b\) be the lower and upper growth exponents of \(D\), and \(\tau_*=\sup_{S\ {\rm finite}}\tau_S\le a\) using the [finite prime layout exponents](finite-prime-square-difference-exponents.md). Fix \(0<\alpha<\beta<1\). Put \(L=\log N\). Allow a prime list of product \(\le N^\lambda\) at each individual point, subject to the following size condition.

* Among primes below \(\exp(L^\beta)\), discard at most \(k(N)=o(\log L)\) primes from the size accounting. The others have total \(\sum\log p\le L^\alpha\).
* The discarded primes are still tested, and the product budget includes them. There is no length restriction on primes at or above the threshold.

This includes all lists of size \(o(\log\log N)\), and also much longer lists. Counts and decompositions may vary by point. Let \(H(N)\) be the largest size of an integer set in \([0,N)\) where, for every \(x<y\), the positive difference fails the nonzero square test in at least one \(\mathbb Q_p\) on the list at \(x\). Such sets always avoid integer square differences.

Put \(a_0=\max(\tau_*,3/4)\). If \(a_0<b\) and \(0\le\lambda<b\), then
\[
                   \limsup_N\log_N H(N)
                       \le a_0+\frac{\lambda}{b}(b-a_0)<b.               \tag{1}
\]
One can replace \(k(N)=o(\log L)\) by \(k(N)\le c\log L\) for some fixed \(c>0\) depending on the parameters and the gap, if the conclusion required is just a strict upper bound below \(b\).

A robust formulation applies to **every** sequence of legal sets \(A\) of size \(M=N^{b-o(1)}\) under the same assumptions. For any \(\varepsilon>0\), apart from \(O(M N^{-c_\varepsilon})\) points \(x\), **every allowed list at \(x\)** has at least \(M N^{-\varepsilon}\) later partners \(y\in A\) passing all its tests. Here \(c_\varepsilon>0\) can be taken fixed along the sequence. The earlier-partner version follows by reflection. This gives a sufficient criterion for convergence since \(a>3/4\) by [Krachun's construction](https://arxiv.org/abs/2608.01325). A representation on a sequence of upper peaks that can miss at most \(M N^{-\varepsilon}\) later partners at each of \(M N^{-o(1)}\) points, for some fixed \(\varepsilon>0\), would give \(a_0=b\). The criterion can be applied internally to a large part of a partition.

For the criterion with an inclusive upper bound on missed partners, apply the robust formulation at \(\varepsilon/2\) to get a strict contradiction.

## Prioritizing expensive axes in the packing argument

For the [prefix packing bound](multiplicative-prefix-packing-and-positive-local-mass.md) of a common list \(S\), split the axes into a basic prime list of product \(P_0\) together with time, and \(m\) additional primes \(p_1<\cdots<p_m\). Write \(d=1+|S|\),
\[
 W=\sum_{j=1}^m (m-j+1)\log p_j,\qquad
 E_*=W+(m+\log(2d))(\log(2P_0)+d\log(2+d+L)).
\]
For every \(0\le l\le L\) the independent packing size satisfies
\[
        \log H_S(l)\le\tau_S l+C E_*\log(2+l/E_*).                       \tag{2}
\]
Here \(H_S\) denotes packing size, distinct from the integer capacity \(H(N)\).

Change only the order of the [predecessor scan](predecessor-compression-of-local-square-codes.md). Before the random part of the ordering, visit the additional axes from largest prime down, choosing a predecessor realizing the maximum position on that axis among **all** the chosen predecessors. Skip it if already visited. Then order the remaining predecessors randomly. A single costly predecessor still takes precedence. Axis \(p_j\) has at most \(m-j+1\) strict new maxima since it has reached its global maximum by that many slots of the initial ordering. Thus the cost of storing all its digit values is \(O((m-j+1)\log p_j)\). On every basic axis the expected number of strict records is at most \(m+1+\log d\). The same bound suffices on all axes for storing positions, step labels and axis labels of cost \(O(\log(2+d+L))\) per record. Cost floors, thresholds, ordered indices and rounding digits fit in this same budget. This gives \(\exp(O(E_*))\) classes using an order meeting the expectation bound at each point, with the same layout and stopping rules. Halving the remaining packing budget until it is \(O(E_*)\) proves (2).

In particular for a probability on the digit space with square-step box bound \(C_0 e^{-s l}\) up to cost \(h=K_\Delta(E_*+\log(2C_0))\le L\), if \(s-\tau_S\ge\Delta>0\), there are two ordered boxes of mass at least \(\exp(-C_\Delta h)\) each with entire cross product passing the common tests. Indeed repeat the [positive mass proof](multiplicative-prefix-packing-and-positive-local-mass.md) with (2). The costs of counting shapes and rounding, \(O(d\log(2+d+L)+\log(2P_0)+\sum_j\log p_j)\), are \(O(E_*)\). For large \(K_\Delta\) the packing log bound at \(h\) is \(\le(\tau_S+\Delta/4)h\), and the high-cost pair mass is \(\le\exp(-(s-\Delta/4)h)\). Turán's theorem and partition into resolving box pairs now give the assertion.

## Separating the lists at a gap

Fix \(a_0<s<1\) and \(\eta>0\). Assume a host of size \(M\ge N^s\) with square-step progression cap \(2M(l/N)^s\) on lengths \(1\le l\le N\). Suppose its lists have product \(\le M N^{-\eta}\), satisfy the size condition allowing any fixed multiple of \(L^\alpha\), and have \(k\le c_0\log L\) for sufficiently small \(c_0>0\) depending only on the fixed parameters. We prove there are \(M^2 N^{-o(1)}\) pairs passing the earlier list.

Choose the partition in the [private rough product estimate](private-rough-products-by-growing-character-moments.md), retaining its larger colour. The progression cap implies the required residue cap, with a fixed enlarged constant. Put \(B=L^{(\alpha+\beta)/2}\). At each point start with the basic list of primes below the threshold after the allowed discards. Order the discarded primes increasingly. For the first \(m\) such primes let \(W_m\) be the preceding value of \(W\), and \(T_m=B+W_m\). Start at \(m=0\). If the next discarded prime has \(\log p\ge K T_m\), stop. Otherwise include it in the initial part and continue. Stop also upon exhaustion. The large constant \(K\) will be fixed below. At each extension
\[
                T_{m+1}=T_m+\sum_{j\le m}\log p_j+\log p_{m+1}
                              \le (2+K)T_m .
\]
Choose \(c_0\) so small that \((\alpha+\beta)/2+c_0\log(2+K)<\beta\). Then all stopping budgets satisfy \(T_m=o(L^\beta)\), uniformly. Every remaining prime, including the unrestricted ones, has log size at least \(K T_m\) for sufficiently large \(N\).

Group stopping budgets in dyadic intervals \([T,2T)\) starting at \(B\). There are \(O(\log L)\) intervals. In a most populous interval, group by the basic list and the included discarded list. Each is determined by its product. Their total log product is at most \(O(L^\alpha)+2T\), so some class has size at least \(M\exp(-C_1 T)\), with absolute \(C_1\) independent of \(K\). The common list \(S\) in this class satisfies
\[
 E_*\le 2T+O\big((L^\alpha+\log L)(\log L)^2\big)\le3T
\]
for large \(N\), using \(d=O(L^\alpha+\log L)\), \(m\le\log L\), and \(c_0\le1\). Its normalized class probability has square-step box cap \(C_0 e^{-s l}\) through \(l\le L\), with \(\log(2C_0)=O(T)\), by the progression bound and upward rounding. The improved packing argument with \(\Delta=s-\tau_*\) therefore gives subsets \(X<Y\) in the class, each of size \(\ge M e^{-C_2T}\), with all cross pairs passing the common list. The constant \(C_2\) can be fixed independently of \(K\).

The remaining primes at \(x\) have size at least \(e^{KT}\) and product \(\le M N^{-\eta}\). Use (1) of the private rough product estimate on \(X\times Y\) with all signs positive. After normalization by \(|X||Y|\), the average of \(2^{|P_x|}\) times the all-unit-square indicator is
\[
                    1+O\big(\exp((C_2-cK)T)\big).
\]
Choose \(K\) large enough, then \(c_0\) as above. Since \(|P_x|\le L/(KT)=o(L)\), the number of passing pairs is \(M^2 N^{-o(1)}\), as asserted. Every unit-square difference at these odd primes is a local square.

## Capacity and upper-peak consequences

For (1) freeze the original size and product constraints, and maximize the corresponding capacity divided by \(n^s\) over \(1\le n\le N\), using \(a_0<s<b\). Denote the maximizing capacity by \(M\). As in the [bounded private-list argument](one-sided-private-prime-witnesses.md), it is \(\ge n^s\) and gives the progression cap with constant 1. Along any sequence with \(n=N^{o(1)}\) the upper bound for \(H(N)\) is \(N^{s+o(1)}\). Otherwise pass to subsequences with \(\log n/\log N\) bounded below. The basic list's allowed size then changes by at most a constant factor, and the unrestricted primes of size \(\ge\exp(L^\beta)\) still exceed the analogous threshold at \(n\). We may reclassify primes above that smaller threshold as unrestricted. Also \(k=o(\log\log n)\).

The pair count rules out \(N^\lambda\le M n^{-\eta}\) for any fixed \(0<\eta<s\) along these latter subsequences. As \(n\le M^{1/s}\), we have \(M\le N^{\lambda/(1-\eta/s)}\) eventually. For fixed \(t>b\), \(M\le D(n)\ll_t n^t\), hence
\[
                H(N)\ll_t N^s M^{1-s/t}.
\]
Send \(\eta\downarrow0,\ s\downarrow a_0,\ t\downarrow b\). This proves (1) by applying the subsequence alternatives to any upper peak. For the fixed small constant version of the length bound, keep \(s,t,\eta\) fixed giving strict inequality below \(b\) and choose \(c<c_0/2\).

Finally suppose a sequence of legal upper peaks has \(M N^{-o(1)}\) exceptional points in the robust statement. Choose a failing list at each such point. On these points alone maximize \(|J\cap Z|/n^s\) over square-step progressions \(J\) of length \(n\le N\), with \(Z\) the exceptional set and fixed \(a_0<s<b\). The ratio is at least \(N^{b-s-o(1)}\). Since the numerator is \(\le D(n)\le n^{b+o(1)}\) as \(n\to\infty\), necessarily \(n=N^{1-o(1)}\), and \(M'=|J\cap Z|=N^{b-o(1)}\). Divide by the square step after translation. Maximality gives the progression cap on the new set, and \(M'\ge n^s\). The product bound \(N^\lambda\le M'n^{-\eta}\) holds for some fixed \(\eta>0\). The pair count supplies \(M^2 N^{-o(1)}\) passing pairs on returning to the original coordinates, since multiplication by a square preserves nonzero local square status. The chosen lists allow at most \(M^2 N^{-\varepsilon}\) such pairs. This contradiction rules out every subsequence with exceptional relative mass \(N^{-o(1)}\), proving the claimed power saving.

The argument gives no representation of general peak sets satisfying these conditions. Lists densely occupying many intermediate prime sizes, and unrestricted pair-dependent witnesses, remain outside the conclusion.
