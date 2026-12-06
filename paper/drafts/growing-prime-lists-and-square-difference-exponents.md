# Growing lists of primes and the integer square-difference exponent

Let \(a,b\) be the lower and upper log exponents of \(D(N)\), and use \(G_k(N,R)\), \(\tau_k\) from [the bounded-list estimate](bounded-prime-witnesses-on-integer-square-records.md). In \(G_k\), each point has a list of at most \(k\) primes of product at most \(R\). Each positive difference must be a nonsquare in \(\mathbb Q_p\) at some prime **common to both endpoint lists**. Assume \(k\ge1,\ R\ge1\).

## Uniform bound

Take \(r\ge\max(3/4,\tau_k)\), \(r<s<1,\ t>\max(s,b)\). There is an absolute \(C\) such that
\[
 G_k(N,R)\le C_t N^s R^{(1-s/t)/2}
                 \exp\big((C(k+1)/(s-r))^{C(k+1)}\big).           \tag{1}
\]
The factor \(C_t\) is independent of all lists, \(s,r,k,N,R\). In particular, if \(a<b\), \(0\le\lambda<2b\) and \(k=k(N)\) satisfies
\[
             k\log(2k)=o(\log\log N),
\]
the upper exponent for \(G_k(N,N^\lambda)\) is at most \(a+(b-a)\lambda/(2b)<b\). Here use \(r=a\), the known \(a>3/4\), and let \(s\downarrow a,\ t\downarrow b\). Thus it would suffice for convergence to obtain sets of size \(N^{b-o(1)}\) along an unbounded sequence with such lists, even after partitioning into \(N^{o(1)}\) separately labeled parts. The argument supplies no such labeling for general square-difference-free sets.

## Window for small and large primes together

Write \(d=k+1,\ g=(s-r)/(4d)\),
\[
 F=2\,000\,000(d/g)^8,\qquad B=10^6 F d/g^2 .
\]
Use the digit coordinates and lexicographic time of [the quantitative witness lemma](quantitative-local-square-witnesses.md). A list of \(j\) coordinates, \(1\le j\le d\), is drawn from time and any at most \(k\) primes. Sort log bases \(\lambda_i\) in increasing order, and put \(W_l=\sum_{i=1}^l\lambda_i\), \(W_0=0\). The prime bases are \(p^2\). We claim that a box mass cap \(e^{-(r+jg)n}\) through the window
\[
                         K_j=B^j+W_j                                \tag{2}
\]
forces two positive-mass boxes, each of cost at most \(K_j\), whose full ordered product has increasing time if present and nonzero local square differences at every prime present.

To prove this by induction on \(j\), call position \(l+1\) a gap if
\[
            \lambda_{l+1}>(1000d/g)(B^l+W_l+1/g).                  \tag{3}
\]
Before the first gap one has \(W_i\le B^i/(8F)\) for each \(i\ge1\), by induction using the reverse of (3) and the choice of \(B\). If there is no gap, each subproduct omitting one coordinate needs at most \(B^{j-1}+W_j\) at slope \(r+(j-1)g\) by induction. For \(j=1\) the omitted-coordinate condition is empty. By the reusable step (6) of the quantitative lemma, the sufficient window is at most
\[
              F(1+B^{j-1}+2W_j)\le B^j .
\]
The layout exponent on every subproduct is at most \(\tau_k\).

Otherwise let \(l+1\) be the first gap. All remaining coordinates are odd primes. For \(l>0\), by induction at slope \(r+lg\) and the mass assertion (3)–(4) of the quantitative lemma, the first \(l\) coordinates admit witnessing boxes \(X,Y\) of costs at most
\[
         H=B^l+W_l+(\log 4)/g,\qquad
         \mu(X),\mu(Y)\ge\eta=2^{-d-1}e^{-2H}.
\]
Here and below identify boxes with their inverse images in the full product. The projection has the necessary bound with slope at least \(r+(l+1)g\), even allowing prefactor 2. For \(l=0\) take the entire product for both \(X,Y\), with the same lower bound. In both cases \(H\le B^j+W_l\).

For a nonempty product \(q\) of remaining primes, the one-digit projection on its factors has cost \(2\log q\le W_j\). A single residue modulo \(q\) is a union of \(q\) such boxes. Hence its mass is at most \(q^{1-2(r+jg)}\). The residue vectors of the restrictions to \(X,Y\) each have Euclidean norm at most the square root of this bound. As in the bounded-list estimate, twice each unit-square indicator is \(1+K_p\), with \(K_p(z)=(z/p)-\mathbf1_{p\mid z}\) and operator norm at most \(\sqrt p+1\). The term indexed by \(q\) in the product expansion is bounded absolutely by
\[
                2^d q^{3/2-2(r+jg)}\le 2^d e^{-g\lambda_{l+1}}.
\]
By (3), even \(2^{2d+1}e^{-g\lambda_{l+1}}<\eta^2/4\). Thus the all-unit-square test succeeds on a positive measure of pairs between \(X,Y\). Partition the remaining coordinates by one digit and select a positive-mass pair of cells passing these tests. The cost of either refined box is at most \(H+W_j-W_l\le K_j\). Unit squares at odd primes lift at all depths. This finishes the induction. In (2) the cost of enormous prime digits is additive.

## Pair count on integer progressions

Put \(E=100 B^d,\ \sigma_*=r+2dg\). Let \(A\) have \(M>0\) points in \([0,n)\cap\mathbb Z\) and suppose every positive square-step progression of length \(1\le L\le n\) contains at most \(M(L/n)^\sigma\) points for some \(\sigma_*\le\sigma\le1\). For any common list \(T\) of at most \(k\) primes and product at most \(R\), if
\[
                    \log n\ge E/g,\qquad M\ge e^E\sqrt R,            \tag{4}
\]
at least \(e^{-E}M^2\) ordered pairs of \(A\) have positive difference locally square at every \(p\in T\).

Sort time and the primes of \(T\) as above. Take the part before the first gap, or all the coordinates if there is no gap. Its size \(l\) is positive since time comes first. We have \(W_l\le B^l/(8F)\). In the integer digit embedding with terminating time expansions, a box of cost \(m\le\log n\) has mass \(\le(\lceil n e^{-m}\rceil/n)^\sigma\le2e^{-\sigma m}\) by the progression bound. Thus (2) and the mass assertion give boxes of cost \(\le H=B^l+W_l+(\log4)/g\le2B^d\) and mass \(\ge\eta=2^{-d-1}e^{-2H}\) passing all these tests. Lexicographic time gives strict numerical order here.

For any nonempty product \(q\) of the primes after the gap, the maximal residue mass modulo \(q\) is at most \(2q^{1-2\sigma}\) when \(q\le\sqrt n\), by the same one-digit argument. When \(q>\sqrt n\) use \((n/q+1)/M\) instead. Multiplying the latter by \(\sqrt q\) gives at most \(n^{3/4-\sigma}+\sqrt R/M\le 2e^{-E}\) by (4) and \(M\ge n^\sigma\), which follows at \(L=1\). In the expansion over the primes after the gap, the total error before division by the power of 2 is now bounded by
\[
        2^{2d+1}\big(e^{-g\lambda_{l+1}}+e^{-E}\big)<\eta^2/2 .
\]
With no remaining primes the error is zero. The ordered pair fraction is at least \(2^{-d-1}\eta^2\ge e^{-E}\). This argument never pays for the high prime digits in the integer interval.

## Renewing the progression bound after each restriction

For fixed \(R,k\), choose \(n\le N\) maximizing \(G_k(n,R)/n^s\). An optimal labeled set there, of size \(M\), satisfies the progression hypothesis with \(\sigma=s\), since translation and division by a square preserve the difference tests.

We claim \(M\le\sqrt R\exp(10d E/g)\). Suppose the reverse strict inequality. Start with the empty common list. Apply the pair count on the current labeled set and its common list. Some first endpoint has at least \(e^{-E}M\) partners, where here \(M\) denotes the current size. If the common list already has \(k\) primes this is impossible. Otherwise some new prime in this endpoint's list is also in the lists of a subset \(Z\) of at least \(e^{-E}M/k\ge e^{-2E}M\) partners. Enlarge the common list by that prime.

To restore the progression hypothesis, maximize
\[
              |Z\cap J|/(L/n)^{\sigma-g}
\]
over all square-step progressions \(J\) of lengths \(L\le n\), where \(n\) is now the current interval width. The maximum exists since counts and lengths have only finitely many values. It is at least \(|Z|\) and at most \(M(L/n)^g\) at the maximizing progression. Thus \(L\ge ne^{-2E/g}\), and the new count \(|Z\cap J|\ge M e^{-2E} (L/n)^{\sigma-g}\ge M e^{-4E/g}\). Keep the points in this progression with their labels, translated and divided by its square step. They satisfy the progression bound on the length \(L\) interval with slope \(\sigma-g\) by maximality, since successive square steps multiply to a square. We allow progressions extending outside the ambient interval throughout.

After at most \(k\) such restrictions the slope is still at least \(\sigma_*\), and the current size is at least the original size times \(e^{-4kE/g}\). Thus both conditions (4) hold throughout, using that the width is at least the size. This gives the contradiction when the common list reaches size \(k\). Finally the initial count also satisfies \(M\le D(n)\le C_t n^t\). Hence \(M/n^s\le C_t^{s/t} M^{1-s/t}\), and maximizing the ratio yields (1) by the definitions of \(B,d,E,g\).

## Why unit tests alone fail even for spread projections

Let the coordinates be the odd primes \(P\le p\le 2P\), of number \(m\). Choose one coordinate uniformly to carry 0, and independently choose nonsquare residues at every other coordinate. For any fixed \(1/2<\sigma<1\) and sufficiently large \(P\), every projection to a subset \(U\) of coordinates has all atom masses \(\le\prod_{p\in U}p^{-\sigma}\). An atom with no zero obeys this since \(2/(p-1)\le p^{-\sigma}\). A specified zero costs \(1/m\le (2P)^{-\sigma}\) by the prime number theorem. Multiple zero entries have probability zero. Yet there is no ordered support pair with unit-square differences on all coordinates. At the first point's zero coordinate the difference is zero or a nonsquare. For equal zero coordinates a higher-precision comparison could still succeed. This example explains why a naive uniform unit-square mixing assertion would not suffice.
