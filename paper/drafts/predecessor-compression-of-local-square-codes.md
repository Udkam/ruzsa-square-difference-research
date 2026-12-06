# Compressing simultaneous local square tests by predecessor comparisons

Use \(F_S(N)\) and the finite layout supremum \(\tau_S\) of the [fixed-prime theorem](finite-prime-square-difference-exponents.md). Thus every positive difference in a set counted by \(F_S(N)\) fails to be a square in \(\mathbb Q_p\) for some \(p\in S\). Write \(P=\prod_{p\in S}p,\ d=1+|S|,\ L=\log N\), and
\[
       E=\log(2d)\big(\log(2P)+d\log(2+d+L)\big).
\]
There is an absolute constant \(C\) such that, uniformly for \(N\ge2\) and all lists \(S\),
\[
 \boxed{\displaystyle
     \log F_S(N)\le\tau_S L+C E\log(2+L/E).}                       \tag{1}
\]
In particular \(\log(2P)\log(2d)=o(\log N)\) suffices for \(\log_N F_S(N)\le\tau_S+o(1)\). To see that this condition gives \(E=o(L)\), use \(P\ge d!\). If \(d\le\sqrt L\), the added term is \(O(\sqrt L\log^2(2+L))\). Otherwise \(\log(2+d+L)=O(\log(2d))\) and \(d\log(2d)=O(\log(2P))\). This proof uses no Fourier estimate, no threshold at \(3/4\), and no induction on the number of primes.

## Oriented comparisons

Fix a legal local set \(A\subset[0,n)\cap\mathbb Z\) with \(2\le n\le N\). Use the ordinary base-\(p\) digits of \(x\in A\), starting at the units place, and the binary digits of \(x/n\) after the point starting at the first bit. Use terminating expansions where applicable. Index positions starting at 0 for every axis. Denote the base by \(b_i\), either \(p\) or 2 for time. The time axis and the prime 2 are separate.

For distinct \(x,y\) let \(v_i(x,y)\) be the first differing digit position. For a prime this is \(v_p(y-x)\). In the directed comparison \(x\to y\) an axis **rejects** if time decreases, or, on a prime axis \(p\), if \(y-x\notin(\mathbb Q_p^\times)^2\). The test at a prime uses the signed difference even when time decreases. Every directed comparison is rejected somewhere. The cost
\[
                      C(x,y)=\sum_i v_i(x,y)\log b_i
                           \le \log n                                      \tag{2}
\]
since the shared time prefix gives \(2^{v_{\rm time}}|y-x|\le n\) and the product of the prime powers divides \(|y-x|\).

Along \(y\to x\to z\), if the two first-difference positions are unequal on an axis, the position for \(y\to z\) is the smaller one. The directed time comparison, or the odd-prime square status, is inherited from the edge with that smaller position. For odd primes this follows by addition of the differences, which preserves the valuation and the unit modulo the prime. At 2 the same assertion holds if the two positions differ by at least 3, by the unit test modulo 8.

## Choosing predecessors at each point

Assume \(|A|\ge2\). For each \(x\), take a coordinatewise minimal vector of thresholds \(T_i(x)\in\{-1,0,\ldots,\lfloor\log n/\log b_i\rfloor\}\) such that **every** incoming edge \(y\to x\) is rejected at some axis \(i\) with \(v_i(y,x)\le T_i(x)\). Such a vector exists by the full tests. Minimality means decreasing any one nonnegative entry by 1 breaks the covering property. For each such entry \(i\) choose a predecessor \(y_i(x)\to x\) unprotected at the decreased thresholds \(T(x)-\mathbf e_i\), minimizing \(C(y_i(x),x)\) over this nonempty class. Call the corresponding valuation vector \(v^{(i)}\). It has \(v_i^{(i)}=T_i(x)\), since the original thresholds cover the edge. The predecessor can be chronologically later than \(x\). Using both directions is essential for encoding time as an axis.

Choose an order on these at most \(d\) predecessors. If any has cost \(\ge(\log n)/2\), take just one such predecessor. Otherwise scan the chosen order, keeping the coordinatewise maxima \(a_j\) of all valuations scanned. Start at \(-1\) on every axis. Stop as soon as \(\sum_j a_j\log b_j\ge(\log n)/2\), or when all predecessors have been scanned. After any nonempty scan every maximum is nonnegative. In all cases the final cost \(H=\sum_j a_j\log b_j\) is \(\le\log n\). This follows from (2) for a single costly predecessor, and from the bound on each increment by the cost of the newly scanned predecessor otherwise. If \(H<(\log n)/2\), then \(a_j\ge T_j(x)\) on every axis.

## The data used to group points

Record \(T(x)\), the indices of the scanned predecessors in order, and \(\lfloor C(y_i(x),x)/\log 2\rfloor\) for each one. Each time a strict new maximum is reached in a coordinate, record its step, the coordinate, the new position \(v\) and the digit of **\(x\)** there. At the prime 2 record the digits from \(v-2\) through \(v+2\) instead, omitting negative positions. Finally record the necessary rounding digits described below. Points with identical data constitute a class.

There is a choice of order giving at most \(\exp(C E)\) possible classes. Indeed in a random ordering of the full list, the probability of a strict new maximum on any fixed axis in slot \(j\) is at most \(1/j\), even with ties. Each strict record on axis \(i\) can be encoded with \(O(\log(2+d+L)+\log b_i)\) bits, using fixed-width fields for the step, axis and position, and then the indicated digit(s). The expected sum of these costs is \(O(E)\), and early stopping only decreases it. A single costly predecessor has the same bound. Choose an order meeting that bound point by point. The thresholds, ordered indices, number of recorded entries, cost floors, and \(O(1)\) final digits per axis fit within another \(O(E)\) bits. The decoder knows \(n,S\). In particular the complete valuation vectors of later predecessors need not be recorded.

## Why each class gives a layout

In a class, prescribe a time prefix of length \(a_{\rm time}+1\), and on each odd prime prescribe the smallest even prefix length at least \(a_p+1\). At the prime 2 take the smallest even length at least \(a_2+3\). Whenever the rounding to even adds one digit, include that last digit in the class data. Let \(B\) be the number of time intervals, \(Q\) the resulting CRT modulus and \(V=BQ\). The modulus is a square, and
\[
                        H\le\log V\le H+O(\log(2P)).
\]
We claim the occupied boxes \((r\bmod Q,l)\) in this class satisfy the layout rule of the fixed-prime theorem. For distinct boxes, if \(r'-r\) is square modulo \(Q\), their time indices must satisfy \(l'<l\).

Take distinct points \(x,z\) in this class with \(r_z-r_x\) square modulo \(Q\) and \(l_z\ge l_x\). Write \(f_j=v_j(x,z)\). The comparison \(x\to z\) cannot be rejected on any axis \(j\) with \(f_j\le a_j\), by the number of digits prescribed. We show inductively that \(f_j\) exceeds every maximum reached in the scan so far, by at least 3 at the prime 2.

At step \(i\) (indexed by the predecessor's threshold coordinate), set \(y=y_i(x)\), \(e_j=v_j(y,x)\). If \(e_j\) is a strict new maximum, \(x,z\) have equal recorded digits at that position, so \(f_j\ne e_j\), with separation at least 3 at prime 2. Otherwise the inductive assertion gives \(f_j>e_j\), again with the required separation. The first step consists entirely of new maxima. In particular \(y\ne z\).

On every axis, the comparison \(y\to z\) therefore inherits the status of the edge with smaller valuation. If this is \(x\to z\), then \(f_j<e_j\le a_j\), so it is not rejecting. Otherwise any rejection comes from \(y\to x\), at exactly the same position. Hence \(y\to z\) is unprotected at \(T(x)-\mathbf e_i=T(z)-\mathbf e_i\). If any \(f_j<e_j\), its total cost is at least \(\log 2\) **less** than \(C(y,x)\), since all positions are the coordinatewise minima. This contradicts the identical cost floors of the minimum-cost predecessors at \(x\) and \(z\) for threshold index \(i\). Thus \(f_j>e_j\) on all axes, with the stated separation at 2. This proves the induction.

The resulting agreement through the final maxima, the two extra bits at 2 and the rounding digits gives the very same box at \(x,z\). This proves the layout rule. If \(H<(\log n)/2\), there is at most one point per box since \(a_j\ge T_j(z)\) and the incoming comparison \(x\to z\) has no rejection up to \(a_j\). These properties use the actual order and residues of all retained points.

## Summing and iterating

The class contains at most \(V^{\tau_S}\) occupied boxes, by definition of \(\tau_S\). Each contains at most \(F_S(\lceil n/V\rceil)\) points by division along a square-step progression. If \(H<(\log n)/2\) or \(V\ge n\), the class contains at most \(V^{\tau_S}\le n^{\tau_S}\exp(O(E))\) points. Otherwise \(V\ge\sqrt n\), and
\[
 V^{\tau_S} F_S(\lceil n/V\rceil)
 \le (2n)^{\tau_S}\max_{m\le\lceil\sqrt n\rceil}F_S(m)/m^{\tau_S}.
\]
Sum over classes and take the largest surviving ratio, allowing the value 1 for the terminating cases. At each step the multiplicative loss is at most \(\exp(O(E))\) with \(E\) fixed at the initial \(N\). Stop when the log width is \(\le 4E+4\) and use \(F_S(m)\le m\). Since log width is at most halved plus \(\log2\) per continuing step, there are \(O(\log(2+L/E))\) steps. This proves (1).

## Application and limitation

For \(y(N)\to\infty,\ y(N)\log(2+y(N))=o(\log N)\) take \(S_N=\{p\le y(N)\}\). By the elementary Chebyshev bound \(\sum_{p\le y}\log p=O(y)\), (1) and the lower bound from each fixed finite list give
\[
             \lim_N\log_N F_{S_N}(N)=\sup_{S\text{ finite}}\tau_S .
\]
Even permitting separate lists at the points is possible: partition by lists, which number at most \(R\) if their products are \(\le R\). Within a common list it suffices that either endpoint could supply a prime. For \(R\to\infty\) with \(\log(2R)\log(2+\log R)=o(\log N)\), this enlarged capacity has the same exponent by (1) and the inclusion of all fixed lists eventually. The pointwise lists can have unbounded lengths.

For integer squares the formal choice \(S=\{p\le N\}\) incurs a prohibitive coding cost. Nothing here shows that integer extremizers or large subsets of them admit an economical list. This is the remaining gap for the original growth exponent.
