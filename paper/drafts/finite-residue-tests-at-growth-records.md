# Finite residue tests at growth records

Let \(a,b\) denote the lower and upper limits of \(\log D(n)/\log n\). Write \(A\subset[0,N)\cap\mathbb Z\) for any set without positive square distances. Choose pairwise coprime integers \(m>1\) with product \(M\le N\). As in the [fixed-limit argument](square-dilations-and-moving-residue-tests.md), put
\[
 S_m=\{v^2\bmod m\},\quad L_m=\prod_{p^k\parallel m}p^{\lceil k/2\rceil},
 \qquad u_m(s)=L_m^{2-2s}/m,\qquad U_s=\sum_m u_m(s).
\]
Choose centres \(a_m\) and signs \(\epsilon_m\) arbitrarily. Write \(K(x)\) for the number of tests \(x-a_m\in\epsilon_m S_m\bmod m\) that succeed. Let \(Z(x)\) count just the equalities \(x=a_m\bmod m\). In particular \(K\ge Z\).

## One-sided finite estimate

Suppose \(1/2<t\le s\le1\) and
\[
             D(kN)\le k^t D(N)
 \quad(1\le k\le 8(2\omega(M)+1)M^2,\ k\text{ integral}).
\]
Here \(\omega\) counts distinct prime divisors. Then
\[
  \frac{|\{x\in A:K(x)=0\}|}{D(N)}
  \ \ll\ H\,\frac{(1+U_s)^{t/2}}{\prod_m(1+u_m(s))},\qquad
  H=\sum_{0\le j\le\log_2 M} 2^{-2j(s-t)} .                         \tag{1}
\]
The implicit constant is absolute. For \(s>t\), \(H\ll1+1/(s-t)\) independently of the moduli. For \(s=t\), \(H\le1+\log_2 M\). All parameters, including the test centres and signs, may depend on \(N\).

Let \(B\) denote the numerator set. For every subset \(J\) of the tests write \(L_J=\prod_{m\in J}L_m\), \(m_J=\prod_{m\in J}m\), \(r_J=\sum_{m\in J}\epsilon_m\). Make \(L_J^2/m_J\) copies of \(L_J^2 B\). Translate them so that modulo \(L_m^2\) for \(m\in J\) the output runs through all joint choices of rows divisible by \(m\), one per copy. For \(m\notin J\), require the output to be \(L_J^2(x-a_m)\bmod m\) on input \(x\). The latter is outside \(\epsilon_m S_m\), since the multiplier is a unit square. The period for translating a copy is \(ML_J^2/m_J\le NL_J^2\). Hence in any prescribed integer slot of length \(2NL_J^2\) the copy fits, by taking the first admissible translation at or after the start of the slot.

Copies in one subset cannot meet or differ by a square across rows. A square divisible by \(m\) is divisible by \(L_m^2\). For distinct subsets \(J,J'\) overlap is impossible at a modulus in the symmetric difference. A positive square from \(J\) to \(J'\) requires negative signs throughout \(J\setminus J'\) and positive signs throughout \(J'\setminus J\), hence \(r_J<r_{J'}\).

Normalize the weights \(u_J=L_J^{2-2s}/m_J\) by their sum \(\prod_m(1+u_m(s))\). The rank then has variance at most \(U_s\) by independence. Choose \(R\ll \sqrt{1+U_s}\) consecutive feasible integer ranks carrying at least half the mass, with \(R\le 2\omega(M)+1\). For each shell \(W=2^j\le L_J<2W\), use a fresh interval of length \(8RW^2 N\) and put the retained ranks in decreasing order, giving each rank a slot of length \(8W^2N\). All subsets of equal rank use the same slot. This gives
\[
 |B|W^{2s}\sum_{J\text{ retained in shell}}u_J
 \le D(8RW^2N)\le (8RW^2)^tD(N).
\]
Sum after division by \(W^{2s}\). This proves (1). Symmetric moduli with \(S_m=-S_m\) may instead be assigned zero rank contribution. In particular the power of \(1+U_s\) can be dropped if all tests are symmetric.

## Number of successes and of coincidences

Keep each test with probability \(\rho\in(0,1)\), independently. Apply (1) to the retained family and take expectations, bounding \(H\) and \(1+U_s\) by their original values. This gives
\[
 \frac{1}{D(N)}\sum_{x\in A}(1-\rho)^{K(x)}
 \ll H(1+U_s)^{t/2}\exp\left(-\rho\sum_m\frac{u_m(s)}{1+u_m(s)}\right). \tag{2}
\]
Consequently if \(U_s\to\infty,\ \log H=o(U_s)\), and \(\max_m u_m(s)\to0\), for any fixed \(0<\delta<1\) the number of points with \(K<(1-\delta)U_s\) is at most \(D(N)\exp(-c_\delta U_s)\) for large enough \(N\). Use a sufficiently small fixed \(\rho\) depending on \(\delta\), since \(-\log(1-\rho)=\rho+O(\rho^2)\).

If instead we have the backward bound \(D(n)\le (n/N)^sD(N)\) for \(\lceil N/M^2\rceil\le n\le N\) and \(M^2\le N\), then for each subset \(J\) the number of simultaneous coincidences is at most
\[
 \frac{L_J^2}{m_J} D(\lceil N/L_J^2\rceil)\le 2D(N)u_J.
\]
Indeed split the class modulo \(m_J\) into rows modulo \(L_J^2\) and divide differences by \(L_J^2\). Expanding \((1+\rho)^{Z(x)}\) gives
\[
      \sum_{x\in A}(1+\rho)^{Z(x)}\le 2D(N)\exp(\rho U_s).
\]
Hence the number of points with \(Z>(1+\delta)U_s\) is at most \(2D(N)\exp(-c'_\delta U_s)\). Both estimates are relative to the full integer capacity, even if \(A\) is small.

## Where the estimates apply

For \(b<t<s<1\), the forward estimate applies on a sequence of upper peaks, with no restriction beyond \(M\le N\). Take \(X\to\infty\) with \(D(X)=X^{b-o(1)}\), maximize \(D(n)/n^t\) over integers \(n\ge X\), and take a maximizer \(N\). One exists since the ratio tends to zero. Comparison with \(X\) gives \((t-b-o(1))\log N\le(t-b+o(1))\log X\), so \(N=X^{1+o(1)}\) and \(\log D(N)/\log N\to b\). The [published problem survey](https://teorth.github.io/optimizationproblems/constants/4b.html) lists a power saving \(b<1\). The next conclusion does not require that input.

If \(a<s<b\), \(s>1/2\), both estimates hold with \(t=s\) on arbitrarily large scales \(N\) for **all** \(M\le N^\kappa\), for some \(\kappa>0\) independent of \(N\). Choose \(X<Y\) tending to infinity with \(D(X)>X^s\) and \(D(Y)<Y^{s-\eta}\) for a fixed \(\eta>0\), taking \(D(X)/X^s\to\infty\). Maximize \(D(n)/n^s\) on \(1\le n\le Y\). A maximizer \(N\) tends to infinity, and \(N^s<D(N)\le D(Y)<Y^{s-\eta}\). Thus \(Y>N^{s/(s-\eta)}\). Choose \(2\kappa<\min(1,\eta/(s-\eta))\), so the required forward range fits below \(Y\) and the entire backward range is available.

For instance take all primes in \([W,2W]\) for \(W=c\log N\), \(c>0\) sufficiently small. By the prime number theorem \(M\le N^\kappa\) and \(U_s\asymp W^{2-2s}/\log W\gg\log\log N\). For any prescribed tests, outside at most \(D(N)\exp(-c_\delta''U_s)\) exceptional points,
\[
            K(x)\ge(1-\delta)U_s,\qquad Z(x)\le(1+\delta)U_s .
\]
In particular any positive relative fraction on which nonzero successes number \(o(U_s)\) must exhibit \(Z/U_s\to1\) in probability. These inequalities hold for each choice of centres separately. They do not give a simultaneous exceptional set for all choices.

## The full coincidence pattern

Assume the two-sided record conditions with \(t=s\) in the construction using \(Y\). Restrict to \(B=\{x\in A:K(x)=Z(x)\}\). In particular all nonzero tests have failed. For any subset \(J\) write \(B_J\) for points in \(B\) whose set of coincidences is exactly \(J\). Then
\[
       |B_J|\ll D(N)(1+\log M)(1+U_s)^{s/2}
                  \prod_{m\in J}u_m(s)\prod_{m\notin J}(1+u_m(s))^{-1}.       \tag{3}
\]
Split \(B_J\) into the \(L_J^2/m_J\) joint rows and divide each by the square \(L_J^2\) after subtracting its least nonnegative residue. The remaining tests become strict failures with changed centres, since \(L_J\) is a unit off \(J\). Their product \(M/m_J\) is at most \(n=\lceil N/L_J^2\rceil\), using \(M^2\le N\). Run the shell construction at length \(n\) in each row. No record property at \(n\) is needed. At every output length \(k n\) use \(D(kn)\le (kn/N)^sD(N)\) directly, since \(kn\le Y\). The factor \((n/N)^s\le 2L_J^{-2s}\) and the number of rows give (3).

For \(s>3/4\), (3) dominates the distribution on patterns, in units of \(D(N)\), by an independent Bernoulli law with parameters \(u_m(s)\), times \(C_s(1+\log M)(1+U_s)^{s/2}\). Indeed the only extra product is bounded by \(\prod_m(1-u_m(s)^2)^{-1}\), uniformly bounded since \(u_m(s)\le m^{1-2s}\). Consequently on any subset of \(B\) with size at least \(\theta D(N)\), the relative entropy of the pattern law with respect to that product law is \(O_{s,\theta}(1+\log\log(3M)+\log(1+U_s))\). This does not assert independence at finite \(N\).

## Exact domination for symmetric homogeneous tests

Here use the [homogeneous functional](homogeneous-prices-and-ordered-supports.md) and write \(V\) for its capacity at \(1/2<s\le1\). Restrict to symmetric test moduli \(S_m=-S_m\). In this section \(m\) is fixed when taking the homogeneous average, with no budget constraint. A strict failure means \(x-a_m\notin S_m\). For a finite family \(T\) of pairwise coprime tests let \(F_T\) impose strict failures everywhere in \(T\).

For \(m\) coprime to all moduli in \(T\), the part of \(F_T\) in **one** given row modulo \(L_m^2\) has price \(L_m^{-2s}V(F_T)\). Indeed divide by the square after subtracting the row residue. This only changes the test centres, which can be reset by a common translation via CRT. Fixed bounded endpoint changes vanish in the average. The rows with \(x=a_m\bmod m\) unite additively since they cannot differ by a square. Thus their total price is \(u_m(s)V(F_T)\). They can also unite without conflicts with \(F_{T\cup\{m\}}\), by symmetry of the square residues. As both sets are inside \(F_T\),
\[
                   V(F_{T\cup\{m\}})\le(1-u_m(s))V(F_T).
\]
Iteration and the same square division for joint rows give the exact bound
\[
 V(\text{coincidences on }J,\ \text{strict failures on }T\setminus J)
       \le\prod_{m\in J}u_m(s)\prod_{m\in T\setminus J}(1-u_m(s)).
\]
If the precise row at each coincidence is specified, divide the right side by \(L_J^2/m_J\).

Take any nonzero submeasure \(\xi\) of a law whose masses on clopen residue sets are bounded by \(V\). Suppose \(\xi\) sees no nonzero successes along a countable sequence of these symmetric coprime tests. Record the precise row at each coincidence, and a single symbol for each strict failure. The resulting law of \(\xi/\|\xi\|\) has density at most \(1/\|\xi\|\) relative to a product law. In that law coincidences are independent with probabilities \(u_m(s)\), and conditional on them each row is independently uniform. This follows first on finite cylinders, then by the measure extension theorem.

On deleting the first \(j\) coordinates, the total variation distance between the two laws of the **entire remaining sequence** tends to zero. Approximate the density in \(L^1\) by its conditional expectation on finitely many initial coordinates. This approximation has integral one and is independent of the remaining coordinates under the product law. The total variation error on any later tail is at most half the \(L^1\) error. The convergence still holds if nonzero successes occur only finitely often almost surely, by restricting to no successes of that type after a fixed index, normalizing and finally sending that index to infinity. In this extension the product law gives the additional symbol for a nonzero success probability zero. No claim of mutual absolute continuity at a fixed index is made.

## Nonzero successes for integer optimizers at every scale

There is an elementary estimate independent of the record hypotheses. It applies to symmetric primes and uses an **additive** deficiency \(E=D(N)-|A|\). For \(p\equiv1\bmod4\), set
\[
      h_p(a)=|\{x\in A:x-a\in S_p\setminus\{0\}\bmod p\}|.
\]
Suppose \(5\le W\) and \(4W^2\le\sqrt N\). Let \(\mathcal P\) be all such primes \(p\le W\) having \(\min_a h_p(a)\le T\). If
\[
            E+(2+\log_2\sqrt N)\,T<\frac{\sqrt N}{4W},                \tag{4}
\]
then, unless \(\mathcal P\) is empty,
\[
                \prod_{p\in\mathcal P}p<\sqrt N\min_{p\in\mathcal P}p. \tag{5}
\]
In particular for every exact optimizer, outside this exceptional set **every** centre has \(>\sqrt N/[8W(2+\log_2\sqrt N)]\) nonzero successes. The exceptional primes have total log weight \(<\tfrac12\log N+\log W\).

To prove this, choose a minimizing centre at each exceptional prime, and reserve the smallest prime \(q\). If (5) fails, multiply other primes until their product \(m\) first reaches \(\sqrt N\). Thus \(\sqrt N\le m<W\sqrt N\) and at most \(1+\log_2\sqrt N\) primes were used. Let \(C\) be the progression in \([0,N)\) with the prescribed centres at all divisors \(p\mid m\). This entire progression is legal since any square divisible by the squarefree \(m\) is divisible by \(m^2\ge N\). Keep the points \(C'\) of the progression passing the nonzero test at \(q\). There are at least
\[
       \left\lfloor\frac{N}{mq}\right\rfloor\frac{q-1}{2}
                   \ \ge\ \frac{N}{4m}\ >\ \frac{\sqrt N}{4W}
\]
such points. Indeed \(N/(mq)\ge4\), \(q\ge5\), and each full block of \(mq\) integer positions contributes \((q-1)/2\) by CRT.

From \(A\) remove all points passing a nonzero test at any divisor \(p\mid m\) or at \(q\). Insert all of \(C'\). No overlap remains by the \(q\) test. A conflicting old point would have to coincide modulo each \(p\mid m\) with the inserted point, since a square in either direction is a square modulo \(p\) and nonzero hits were removed. This would put both points in \(C\), impossible. The number removed is at most \((2+\log_2\sqrt N)T\), so (4) would give more than \(D(N)\) points.

For example at \(W=(\log N)^2\), on the primes in \([W/2,W]\) the exception count is \(O(\log N/\log\log N)\), while the prime number theorem in progressions gives order \((\log N)^2/\log\log N\) eligible primes. At each nonexceptional prime every centre has at least order \(\sqrt N/(\log N)^3\) nonzero successes in an exact optimizer. This bound concerns one prime at a time. It permits a vanishing proportion of successful points at each.

### A whole polynomial range with at most one exceptional prime

In any exact optimizer, for each fixed \(0<\eta<1/6\) and sufficiently large \(N\), **at most one** prime
\[
              p\equiv1\bmod4,\qquad \sqrt N\le p\le N^{2/3-\eta}
\]
can have a centre with \(h_p(a)< N/(5p)\). Neither a growth hypothesis nor a bound for the exponent is needed.

Indeed, let \(p<q\) be two such primes with centres \(a,b\). Use \(m=p\) above, so \(C\) has \(n=N/p+O(1)\) points. As its points run through a progression of step \(p\), the number in \(C'\) with \(x-b\) a nonzero square modulo \(q\) is
\[
             n/2+O(\sqrt q\log q+n/q+1)=(1/2+o(1))N/p .
\]
Here \(N/p\ge N^{1/3+\eta}\) and \(\sqrt q\le N^{1/3-\eta/2}\). For completeness, with \(\chi_q(0)=0\) the nonzero square indicator is \((1+\chi_q-{\bf1}_0)/2\). The character sum on the progression, up to the unit factor \(\chi_q(p)\), is a sum over consecutive integers. Discard full periods and expand in Fourier characters modulo \(q\). The constant coefficient vanishes, all other normalized coefficients have absolute value \(q^{-1/2}\) by Parseval and permutation of nonzero frequencies under unit scaling. The geometric sum at frequency \(j\) is \(O(q/\min(j,q-j))\). This proves the error estimate.

Deleting the two sets of successful points costs less than \(N/(5p)+N/(5q)\le 2N/(5p)\). Inserting \(C'\) gives a strict gain. As before, a conflict forces both points into the same legal progression modulo \(p\). The argument also works with \(E=o(N^{1/3+\eta})\). More generally the constant \(1/5\) can be any fixed constant below \(1/4\).

For smaller primes and any fixed integer \(k\ge2\), the same argument gives at most \(k\) exceptional primes in \([N^{1/(2k)},2N^{1/(2k)}]\), where exceptional means \(p=1\bmod4\) and \(h_p(a)<c_k\sqrt N\) somewhere. Use \(k\) such primes for \(m\in[\sqrt N,2^k\sqrt N]\) and one for \(q\). Here \(N/(mq)\to\infty\) so complete periods suffice. For example \(c_k=1/(2^{k+2}(k+1))\) works for exact optimizers and sufficiently large \(N\).

Using the [Burgess bound for prime moduli](https://arxiv.org/abs/1711.10582), the at-most-one assertion extends to the entire interval \([\sqrt N,N^{4/5-\eta}]\) for each fixed \(0<\eta<3/10\), with deficiency \(E=o(N^{1/5+\eta})\). In fact \(n\gg N^{1/5+\eta}\ge q^{1/4+\gamma}\) for a fixed sufficiently small \(\gamma>0\). The relative character sum error is \(O_r(n^{-1/r}q^{(r+1)/(4r^2)}\log q)=o(1)\) for a fixed integer \(r>1/(4\gamma)\), \(r\ge2\). This only uses the bound for intervals with arbitrary starting point.

## Many actual integer square edges

There is also an estimate for both types of odd primes, with actual square gaps. Fix \(0<\eta<1/10\) and take \(\sqrt N\le W\le N^{3/5-\eta}\). For any legal \(A\) and large enough \(N\), with at most one exceptional prime \(p\in[\sqrt N,W]\), **every** progression \(C=\{0\le x<N:x=a\bmod p\}\) is missing at least
\[
                         T_p=\frac{N^{3/2}}{32pW}
\]
of its points from \(A\). For an exact optimizer, at least \(T_p\) points of \(C\setminus A\) can be matched to distinct points of \(A\setminus C\) at nonzero integer square distances. For deficiency \(E\) subtract \(E\) from the matching bound. Each progression is considered separately.

For distinct \(p,q\) in the range take arbitrary progressions \(C_p,C_q\), with centres \(0\le a<p,0\le b<q\). Count edges from \(x=a+pi<N/2\), \(i\ge0\), to \(y=x+r^2\in C_q\), \(1\le r\le\sqrt N/2\). The upper bound on \(y\) is automatic. The index \(i\) runs through an interval of length \(n=N/(2p)+O(1)<q\), and must satisfy \(i=p^{-1}(b-a-r^2)\bmod q\). The edge count is
\[
             \frac{n\lfloor\sqrt N/2\rfloor}{q}
                +O(\sqrt q\log^2 q)
              =(1/4+o(1))\,\frac{N^{3/2}}{pq}.                         \tag{6}
\]
To see this, expand the index interval indicator modulo \(q\) in additive characters. Its normalized Fourier coefficients have sum of absolute values \(O(\log q)\) by the geometric sum bound. At every nonzero index frequency the remaining sum over \(r\) is a quadratic phase with nonzero leading coefficient. Complete by expanding the root interval indicator in the same way. Each complete quadratic sum with arbitrary linear term has modulus \(\sqrt q\). Squaring its modulus and substituting the difference between the two roots kills every nonzero difference by linear character orthogonality. This gives the stated error. It is uniform since \(W^{5/2}\log^2 W=o(N^{3/2})\).

Each endpoint has degree at most two, by reducing the square relation modulo the opposite prime and using \(r<\min(p,q)\). All edges must touch a missing endpoint. Therefore
\[
           |C_p\setminus A|+|C_q\setminus A|
                        \ \ge\ (1/8-o(1))\,N^{3/2}/(pq).
\]
But \(T_p+T_q\le N^{3/2}/(16pq)\). This proves the exception bound, with no optimality assumption.

For any \(X\subset C\setminus A\), let \(Y\) be its set of square-distance neighbours in \(A\). Then \(Y\subset A\setminus C\) since \(C\) is legal. Replacing \(Y\) by \(X\) is legal. Hence \(|Y|\ge |X|-E\), and Hall's theorem with \(E\) dummy neighbours proves the matching assertion. In (6) the edges counted are between two progressions. The final matching is between a single progression and \(A\), and need not use the roots counted in (6).

The numerical constant can be improved. Keep \(r\le\sqrt N/2\) and allow all \(0\le x<N-r^2\). The edge count in one direction is
\[
       \left(\int_0^{1/2}(1-v^2)\,dv+o(1)\right)\frac{N^{3/2}}{pq}
               =(11/24+o(1))\,\frac{N^{3/2}}{pq}.
\]
To justify this, split the root range into a fixed number of equal bins and bound the \(x\) range using the two endpoints of each bin. The same Fourier estimate applies to these rectangles (an index interval of length \(q\) or more can be split into full periods and a remainder). Let the number of bins tend to infinity after \(N\). These edges are themselves a matching in the bipartite graph. Two distinct roots in the given range have sum less than either prime, and cannot have identical squares modulo either. Thus the constant \(1/32\) in \(T_p\) may be replaced by any fixed \(c<11/48\). If both primes are \(3\bmod4\), the edges of the reverse direction with the same root bound can be added to the matching. At either vertex the possible sign is unique by nonsquareness of \(-1\) and nonvanishing of the roots. For a family restricted to those primes, one may take any fixed \(c<11/24\).

For example with \(W=(1+o(1))\sqrt N\), except possibly at one prime \(3\bmod4\) in the indicated range, every progression there has at least \(45\%\) of its points missing for sufficiently large \(N\). With an exact optimizer that same proportion of the progression is matched to old points outside the progression at integer square distances.

### Overlapping squarefree moduli

There is a version for all squarefree steps \(d\in[\sqrt N,W]\), with the same upper bound on \(W\) as in (6). Call such a step bad if at least one progression modulo it has fewer than
\[
             \frac{N^{3/2}}{16dW B_W}
        \quad\text{missing points},\qquad B_W=\max_{d\le W}2^{\omega(d)}=W^{o(1)}.
\]
Then any two bad steps have a common prime factor. If any exist, the prime divisors of a single bad step meet every bad step. The size of this covering set of primes is \(O(\log W/\log\log W)\), by the factorial lower bound for a product of distinct primes. Every good progression again has the matching guarantee with additive loss at most \(E\).

Indeed use (6) with coprime squarefree steps \(p,q\) in place of the two primes. Write \(j\ne0\bmod q\) for the index frequency. Squaring the complete phase sum as before bounds its squared modulus by \(q\gcd(2j,q)\), since at most \(\gcd(2j,q)\) differences survive. The index Fourier coefficients have magnitude \(O(1/\min(j,q-j))\). Their sum weighted by \(\sqrt{\gcd(2j,q)}\) is \(O(\log q \sum_{d\mid q}d^{-1/2})\), by bounding the weight by \(\sqrt2\sum_{d\mid q,\ d\mid j}\sqrt d\). The root Fourier expansion still costs \(O(\log q)\). Thus the error in (6) is \(O(B_W\sqrt W\log^2 W)\), negligible in the specified range. By CRT the degree of either endpoint is at most \(B_W\), including for nonunit residues. If both steps were bad the two sets of missing points would cover fewer than \(N^{3/2}/(8pq)\) edges, contradicting (6). Squarefreeness also guarantees legality of each progression. The assertion allows arbitrarily many bad steps sharing a factor.

## An unconditional cross-scale bound for nearly full rows

Take \(W=11\sqrt N/10\), \(N\) sufficiently large. For any legal \(A\) let \(\mathcal C\) consist of **all** pairs of a squarefree step \(d\in[\sqrt N,W]\) and a residue \(v\bmod d\) for which the progression \(C_{d,v}\) in the integer interval is missing fewer than \(\sqrt N/(100 B_W)\) points from \(A\). Then
\[
           \sum_{(d,v)\in\mathcal C}d^{1-2a}\le1,\qquad
           \left|\bigcup_{(d,v)\in\mathcal C} C_{d,v}\right|
                         \le (1+O(N^{-1/2}))\,N^a .                   \tag{7}
\]
Here \(a\) is the **ordinary lower exponent**, even if the original \(N\) is near the ordinary upper exponent. No optimality assumption is made.

First, any two different pairs \((p,v),(q,z)\) in the family satisfy
\[
                   z-v\notin S_g\cup(-S_g)\pmod g,\quad g=\gcd(p,q),
\]
where \(S_1\) includes zero. Otherwise swap the pairs if necessary to have \(z-v\) a square modulo \(g\). When \(p=q\), the residues differ. Choose a positive root \(r\le p/2\) modulo \(p\) by changing its sign, and use all \(x\in C_{p,v}\) with \(x<N/2\). The edges to \(x+r^2\in C_{p,z}\) form a matching of size \(N/(2p)+O(1)\), larger than the two deficits combined.

When \(p\ne q\), \(g\le|p-q|\le\sqrt N/10\). Fix one root \(t\bmod g\). Use \(r=t+gk\) in \([1,\sqrt N/2]\) and \(x=v+pi\) in \([0,N/2)\), taking \(v\) least nonnegative. There are at least \(2\sqrt N/(5g)\) choices of \(k\). For \(x+r^2\in C_{q,z}\) the index must satisfy
\[
 i=(p/g)^{-1}\left((z-v-t^2)/g-2tk-gk^2\right)\pmod{q/g}.
\]
The leading coefficient is a unit since \(q\) is squarefree. The same rectangle estimate as for overlapping moduli, now modulo \(q/g\), counts these edges with main term
\[
             (N/(2p)+O(1))\,\#\{k\}/(q/g)
                  \ge(1/5-o(1))N^{3/2}/(pq)
\]
and error \(O(B_W\sqrt W\log^2 W)=o(\sqrt N)\). Complete periods in the index interval give their exact main term. The root-index interval has length at most \(q/g\). The degree is at most \(B_W\) since the original roots are distinct modulo both original steps. The two deficits together can cover fewer than \(\sqrt N/50\) edges, a contradiction.

It follows that these classes are disjoint and mutually free of square differences **on the whole integer line**. Keep the original finite family fixed and work in any interval of integer length \(X\). Within each class place \(d\) independent legal sets in its respective rows modulo \(d^2\), by translating and multiplying their elements by \(d^2\). We get
\[
              D(X)\ge\sum_{(d,v)\in\mathcal C}d\,D(\lfloor X/d^2\rfloor)
\]
for all large \(X\). If the first sum of (7) exceeded one, it would still exceed one with \(a\) replaced by some \(s>a\). For all sufficiently large \(X\), the sum of \(d\lfloor X/d^2\rfloor^s\) would then exceed \(X^s\). Strong induction, starting with a sufficiently small positive constant on the finitely many initial lengths, would give \(D(X)\gg X^s\) for all lengths, contradicting the definition of \(a\). Finally \(N/d\le N^a d^{1-2a}\) since \(d^2\ge N\) and \(a\le1\). Rounding the progression lengths up costs a relative \(O(N^{-1/2})\). This proves (7).

Consequently a separation \(a<b\) forces, on every sequence of upper peaks, all but a proportion \(N^{a-b+o(1)}\) or less of an optimizer to lie outside these nearly full progressions. Establishing a covering of even a proportion \(N^{-o(1)}\) by such progressions on one upper-peak sequence would suffice for convergence. There is no such covering proved here. The condition on the deficits is strong.

This also works for short **pieces** of rows and a range of steps. Fix \(0<\delta<1/4\), and take \(N^{1/2-o(1)}\le d\le 2\sqrt N\) squarefree. Count a row whenever there is some subinterval of length at least \((1/4+\delta)d^2\) in which it is missing at most \(c_\delta d/B_{2\sqrt N}\) points, with \(c_\delta>0\) sufficiently small. The union of the **whole** counted rows in \([0,N)\) has size \(\le N^{a+o(1)}\).

Indeed group steps into geometric bins \([H,(1+\epsilon)H]\), \(\epsilon=\delta/10\). Group starting positions of the witnessing intervals into bins of length \(\epsilon H^2\). Use one interval per counted row. The number of groups is \(N^{o(1)}\). In each group all windows contain a common interval of length at least \((1/4+\delta-\epsilon)H^2-O(1)\). In the compatibility argument take \(x\) in its first \(\delta H^2/4\) positions. For equal steps the chosen root is \(\le (1+\epsilon)H/2\), so both endpoints stay in the common interval. For unequal steps \(g\le\epsilon H\), use the roots \(\le H/2\). There are \(\gg H/g\) roots in the selected class, giving \(\gg_\delta H\) edges after the \(O(B_{2\sqrt N}\sqrt H\log^2 H)=o(H)\) error. The two deficits cannot cover them. The first inequality of (7) now applies group by group. For each whole row, \((N/d+1)/d^{1-2a}\le N^{a+o(1)}\) uniformly. Summing proves the claim.

Squarefreeness of a counted step is automatic here. If a prime \(\ell\) satisfies \(\ell^2\mid d\), the progression contains edges of square length \((d/\ell)^2\le d^2/4\). There are at least \(\delta d-O(1)\) such edges in the witnessing interval, and each missing point covers at most two of them. This exceeds the allowed deficit for all large \(N\).

The required coverage cannot hold for **all** nearly optimal sets even at relative error \(o(1)\). For example, retain the points of an optimizer independently with probability \(1-B_{2\sqrt N}^{-1/2}\). With high probability the loss is \(o(D(N))\), by Markov's inequality. In every candidate window the number of missing positions stochastically dominates a binomial variable with at least \(d/5\) trials and success probability \(B_{2\sqrt N}^{-1/2}\), since initially absent points are always missing. By the elementary binomial lower-tail bound and a union bound over polynomially many steps, centres and integer intervals, with high probability no row qualifies. Here \(B_{2\sqrt N}\to\infty\). This does not exclude a covering of some specially chosen optimizing or nearly optimizing set.

There is a further restriction on a possible covering. For any fixed \(\lambda>0\), keep only counted rows whose step has at most \(\lambda\log N/\log\log N\) distinct prime factors congruent to \(3\bmod4\). Their union has size at most \(N^{3/4+\lambda+o(1)}\). In fact each compatible-free group already satisfies the hypotheses of the [Fourier estimate for varying moduli](fourier-bounds-for-private-square-periods.md), equation (2). Take angle zero at 2 and \(1/K\) at every odd directional prime, with \(K=\max(2,\lceil\lambda\log N/\log\log N\rceil)\). Each such prime contributes \(R_p\gg\sqrt p/K\), the nondirectional odd primes contribute \(\sqrt p\), and 2 contributes 1 if present. Hence the weights in (2) are at least \(d^{-1/2}N^{-\lambda-o(1)}\), since \(K\log K=(\lambda+o(1))\log N\). Each length \(N/d+O(1)\) is \(\le N^{3/4+o(1)}d^{-1/2}\). Sum over the \(N^{o(1)}\) groups. Thus any covering of size \(N^{b-o(1)}\) would have to rely on steps with \(\gg\log N/\log\log N\) distinct directional primes when \(b>3/4\).

## The gap

The two thresholds agree. Coincidences can in principle account for the entire lower bound. Even many nonzero successes give no integer square. The exponents above describe local restrictions at the selected records. They give no transfer of \(D(N)\) across the whole interval to the next minimum.
