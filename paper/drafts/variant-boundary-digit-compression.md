# Thinning local square codes using alternative predecessors and targets

This note gives a conditional reduction for lists \(S\) with
\(\log\prod_{p\in S}p=o(\log N)\). It relaxes the requirement in
[predecessor compression](predecessor-compression-of-local-square-codes.md)
that two points have identical digits at every strict coordinate record.
Recording all those digits can have
[positive exponent cost](cost-of-recording-predecessor-digits.md).
Here we charge only for excluding shifts at which a predecessor
comparison cannot be transferred. The charges can depend on the point
and can cover tuples of shifts. Their asserted smallness in the final
corollary is a hypothesis.

## Initial grouping

Write \(L=\log n,\ P=\prod_{p\in S}p,\ d=1+|S|\), and take a locally
legal set \(A\subset[0,n)\cap\mathbb Z\) of at least two points. Use
the axes, all signed incoming comparisons, thresholds \(T_i(x)\) and
cost \(C(y,x)\) of predecessor compression. At each active threshold
\(i\), choose the valuation profile \(e=v(y,x)\) of a minimum-cost
predecessor unprotected at \(T(x)-\mathbf e_i\). In this notation
\(\mathbf e_i\) is the standard basis vector. Write \(Y_i(x)\) for
**all** such predecessors with the chosen profile. The profile may
vary with \(x\), and its full list of entries need not be encoded.

Scan as in predecessor compression, using the same stopping rule and
single expensive predecessor exception. Write \(a_j\) for the final
coordinate maxima. Group points by the following data.

1. Record \(T\), the ordered indices scanned, the corresponding minima
   \(\lfloor C(y,x)/\log 2\rfloor\), and \(a\).
2. On time and primes at most 7, use all the original strict-record
   guards, with two bits on either side of a record at the prime 2.
3. At each prime above 7 record the digit of \(x\) at the **final**
   maximum. Include the original rounding digits on all prime axes.

One may choose orders for which the total number of these classes is
at most \(\exp(O(D))\), where
\[
 D=\log(2P)+(d+\log(2d))\log(2+d+L).
\]
Indeed a random full order has \(O(\log(2d))\) expected strict records
on the bounded number of small axes, counting also time. Stopping
early only reduces the count. Each such record needs
\(O(\log(2+d+L))\) bits. The other fields have the indicated total
bound by direct encoding. In particular \(D=o(L)\) if \(\log(2P)=o(L)\),
by \(P\ge d!\) and splitting into \(d\le\sqrt L\) and \(d>\sqrt L\).
Below, take any one class \(X\) for orders meeting this bound.

As before, use time length \(a_{\rm time}+1\), even prime lengths
rounded up from \(a_p+1\) at odd primes and \(a_2+3\) at 2. Write \(B\)
for the number of time intervals, \(Q\) for the resulting square CRT
modulus, \(V=BQ\), and \(H=\sum_j a_j\log b_j\), where \(b_j\) is
the digit base. Thus \(H\le L,\ \log V=H+O(\log(2P))\). Call an ordered
comparison \(x\to z\) weakly allowed when the CRT difference is a
square modulo \(Q\) and the time interval index does not decrease.
Take \(x,z\) distinct and write \(f=v(x,z)\).

## The transfer test

At a scanned step \(i\) of \(x\), put \(U=T-\mathbf e_i\) and use the
chosen profile \(e\). Suppose \(x\to z\) is weakly allowed and
\(f_j<e_j\) on at least one coordinate. Suppose also that
\(f_j\ne e_j\) on all small axes, with separation at least 3 at the
prime 2. The following sufficient test rules out this comparison.

Find \(y\in Y_i(x)\) and a target \(z'\in X\) with the following properties.

* On time and the small primes, \(z'\) agrees with \(z\) through
  index \(e_j\), inclusive, and through \(e_2+2\) at 2.
* On every prime \(p>7\), \(z'\) agrees with \(z\) at indices strictly
  below \(e_p\).
* At each \(p>7\) with \(f_p\ge e_p\), require that
  \((z'-y)/p^{e_p}\) be nonzero modulo \(p\). If \(e_p\le U_p\),
  also require that it be a square unit modulo \(p\) and \(e_p\) even.

In fact \(v_j(y,z')=\min(e_j,f_j)\) everywhere. At a smaller \(f_j\)
the inherited comparison passes the local test by weak allowance.
On small axes with smaller \(e_j\) the predecessor's comparison is
inherited, using the two further bits when the axis is 2. The other
axes obey the explicit unit test. Thus \(y\to z'\) is unprotected at
\(U\), and \(C(y,z')\le C(y,x)-\log 2\). This contradicts the common
minimum-cost floor for step \(i\) at \(x,z'\). All tests use the
original \(A\) and \(X\). A witness or alternative target discarded
in subsequent thinning still gives this contradiction.

One can always try \(z'=z\). Then only ties \(f_p=e_p\) at large primes
need to be checked. Each such \(e_p\) is even and
\(u_p=(z-x)/p^{e_p}\bmod p\) is a nonzero square by weak allowance.
If \(\alpha_p=(x-y)/p^{e_p}\bmod p\), it suffices simultaneously that
\[
 \alpha_p+u_p\ne0,\qquad
 \alpha_p+u_p\text{ is a square unit whenever }e_p\le U_p.       \tag{1}
\]
For a tie this shift is exactly the digit of \(z\) minus the digit of
\(x\) at position \(e_p\), modulo \(p\).

## A deletion lemma with point-dependent lists

For \(x\) in any subset \(X_0\subset X\), assign a finite list
\(\mathcal B_x\) of partial digit tuples. A tuple \(b\) specifies
alternative digits on a nonempty set \(J(b)\) of positions
\((p,h)\), \(p>7,\ 0\le h\le a_p\). Each specified digit differs from
the digit of \(x\) there. Require the list to cover all failures of
the transfer test. More precisely, for each scanned step and each
\(z\in X_0\) satisfying the hypotheses of the test but admitting no
such \(y,z'\), \(z\) must match at least one listed tuple. A stronger
condition depending only on \(Y_i(x)\) is to cover every tuple of
square shifts for which (1) fails for all \(y\in Y_i(x)\).
For this condition the alternative digits are obtained by adding
the shifts to the corresponding digits of \(x\), modulo \(p\).

Give the positions nonnegative integer weights \(r_j(x)\), where \(j\)
now indexes digit positions. Let the price at \(x\) be
\[
 \mathcal E(x)=\sum_j r_j(x)
 +\sum_{b\in\mathcal B_x}
    -\log\!\left(1-\exp\!\left[-\sum_{j\in J(b)}r_j(x)\right]\right).
                                                               \tag{2}
\]
A tuple of total weight zero has infinite price. If
\(\mathcal E(x)\le E\) on \(X_0\), put
\(m=\sum_{p>7}(a_p+1)\le d+L/\log2\) and \(t=\lfloor E\rfloor\).
There is a subset \(Z\subset X_0\) with
\[
 |Z|\ \ge\ |X_0|\exp(-E)\binom{m+t}{t}^{-1}                     \tag{3}
\]
whose occupied boxes form a layout, and which has at most one point
per box if \(H<L/2\).

**Proof.** Restrict to a common weight array, losing at most the
binomial factor by counting integer arrays of sum at most \(t\).
The lists themselves need not agree. At every position \(j\) sample
an allowed alphabet, including each digit with probability \(e^{-r_j}\)
independently over all positions and all digits. Keep \(x\) if all
its digits are allowed and no tuple in its list consists entirely
of allowed digits. Conditional on the first requirement, the tests
on listed alternatives still use independent Bernoulli variables,
because the specified digits differ from \(x\)'s. The events that
individual tuples are blocked are decreasing in these variables.
By positive association their intersection has probability at least
the product of their probabilities. For completeness, the product
bound follows by induction on the number of variables for a pair of
decreasing indicator functions. Condition on the last variable and
apply induction to the others. The two resulting conditional means
are decreasing functions of the same Bernoulli variable and have
nonnegative covariance. Intersect decreasing events one at a time
to obtain the finite family version.
Thus retention has probability at least \(\exp(-\mathcal E(x))\),
and some outcome achieves (3).

For retained \(x,z\) weakly allowed in the direction \(x\to z\),
scan the predecessors at \(x\). After each step, on the small axes
\(f_j\) exceeds the running maximum, by at least 3 at the prime 2.
On the large axes it is at least the running maximum. Indeed, on
small axes the guards at a strict record or the previous induction
claim at a nonrecord exclude equality and ensure the required
separation. A strict decrease \(f_j<e_j\) anywhere would invoke the
transfer test. Failure is excluded because \(z\)'s digits are allowed
and every listed tuple of \(x\) is blocked. Success contradicts
the common minimum-cost floor. Thus no such decrease occurs, proving
the induction, including the first step. At termination the single
recorded digit at each large-prime maximum makes the inequality
strict there as well. With the rounding digits the two boxes coincide.
This proves the layout rule. For \(H<L/2\) all active thresholds
have been scanned, so even a distinct point in the same box would
give an unprotected incoming edge at the original thresholds.

## Two ways to use the price

At a position with a blacklist of \(b\ge1\) single digits, choose
\(r=\lceil\log(2b)\rceil\). Its total price in (2) for this list
is at most \(\log(2b)+2\), using \(-\log(1-w)\le2w\) for \(w\le1/2\).
Listing all alternatives recovers exact equality at that position.
For a single large prime with \(r_0\) distinct available predecessor
units \(\alpha\), there are \(O(p/r_0)\) bad shifts. Indeed, for
the set \(G\) of these units and the Legendre character \(\chi\),
\[
 \sum_{u\bmod p}\left|\sum_{\alpha\in G}\chi(u+\alpha)\right|^2
 =p r_0-r_0^2.
\]
This follows by the substitution
\((u+\alpha)/(u+\beta)\) for two distinct units in the expansion.
If no shifted unit is a nonzero square, the inner sum is at most
\(-r_0+1\). The case \(r_0=1\) uses the trivial bound \(p\).
Avoiding zero alone is easier. This estimate applies simultaneously
when the corresponding choices of units can be made independently
inside \(Y_i(x)\). Without that additional condition, separate
one-axis counts do not imply (1).

Alternatively, for a single profile consider independent uniforms
on the admissible nonzero units at its large primes of even
valuation. Use square units where \(e_p\le U_p\), nonsquare units
at the exposed threshold if it is such a prime, and all units
elsewhere. For each required nonzero square shift, the chance that
(1) holds at the prime is at least \(1/4\). In the square-unit case
the number of possible \(\alpha\) with both units square is at least
\((p-5)/4\), by expanding the two Legendre indicators and excluding
\(\alpha=0,-u_p\). In the other cases at most one unit cancels.
There are at most \(P\) choices of all shifts including 0 to denote
an absent tie. Hence \(\lceil 4^{|S|}\log(2P)\rceil\) independent
draws of whole vectors give, with probability at least \(1/2\), a
family meeting all the shift tests at this profile. An empty blacklist
suffices if every chosen profile has such a family of actual units.
The calculation bounds the required size of a model family. It does
not assert any randomness or independence of the integer predecessors.

## Consequence at records

Suppose \(A\) has size \(M\) and every square-step progression of
\(1\le m'\le n\) positions meets \(A\) in at most
\(C M (m'/n)^s\) points, \(C\ge1,\ 0<s\le1\). This holds with
\(C=1\) at upper records of \(F_S(n)/n^s\) for the same \(S\).
Write \(\tau=\tau_S\). If \(s>\tau\), the layout from (3) has
\[
 |Z|/M\ \le\ C\exp\!\left(-(s-\tau)L/2+O(\log(2P))\right).
\]
For \(H\ge L/2,\ V<n\), use at most \(V^\tau\) boxes and the progression
bound with \(m'=\lceil n/V\rceil\). For \(H<L/2\) or \(V\ge n\)
there is at most one point per box, and \(M\ge n^s/C\) by the
one-position bound. Also \(\log V\le L+O(\log(2P))\).

In particular suppose \(n\to\infty,\ \log(2P)=o(L),\ \log C=o(L)\).
If points admitting price \(E=o(L)\) carry at least
\(M\exp(-o(L))\) mass in total across the initial classes, then
\(s\le\tau_S+o(1)\). In fact some class carries at least this much
up to a further \(\exp(-o(L))\) factor, and
\(\log\binom{m+\lfloor E\rfloor}{\lfloor E\rfloor}=o(L)\).
One may initially thin \(A\) by a subpower factor and **recompute**
the predecessors on the thinned set, since the progression bound
then costs only a subpower increase in \(C\).

It remains unproved that such a thinning or small price exists for
arbitrary legal sets at records. Even this would address only a
restricted size range for the prime product in the integer problem.
