# Full box dimension with infinitely many symmetric prime tests

Fix \(0<s_0<1\). There is a compact set in
\([0,1]\times\prod_p\mathbb Z_p\) carrying a probability \(\mu\) with the following properties.

1. For **every** two distinct points of the set, some prime \(p\equiv1\bmod4\) sees a nonsquare unit difference. In particular the obstruction works in either order and uses just the first digit at that prime.
2. Time is uniform and each individual prime coordinate has Haar distribution.
3. For every interval \(I\subset[0,1]\), every positive integer \(q\) and every residue \(a\bmod q\),
   \[
                \mu(I\times\{z:z\equiv a\bmod q\})\le |I|q^{-s_0}.
   \]
   For the **same** law this upper bound holds with \(C_s|I|q^{-s}\) for every \(s<1\), where \(C_s\) may depend on \(s\).

The residue condition is interpreted in the product using the Chinese remainder theorem. The bound applies to arbitrary products of prime powers. In particular it gives a box Frostman estimate through every finite cost. For any fixed finite list of primes \(1\bmod4\), even with 2 added, the [local avoidance exponent](near-equal-coefficients-and-the-zero-tolerance-gap.md#a-strict-failure-of-continuity) is at most \(3/4\). Thus the infinite-prime version of the finite-prime dimension restriction fails. The quantifier in property 1 permits the witness to depend on the pair.

## A block transmitting a binary test

Take a binary function of the coordinates already generated, with probability \(b\le 1/4\) of value 1. Use a fresh finite block \(B\) of primes \(p\equiv1\bmod4\), as large as desired, with \(\sum_{p\in B}1/p\ge 2\). Such blocks always exist. Indeed for \(u>1\), the Euler products give
\[
   \log\zeta(u)+\log L(u,\chi_4)=2\sum_{p\equiv1\bmod4}p^{-u}+O(1)
\]
as \(u\downarrow1\). The higher powers are bounded by a convergent series and \(L(u,\chi_4)\to\pi/4\) by the alternating series test. Here \(\chi_4\) is the nonprincipal character modulo 4.

Write \(\pi_p=(1/p)/\sum_{q\in B}1/q\) and let \(V_p\) be the uniform probability on the nonsquares of \(\mathbb F_p^\times\). On test value 1 use the product of the \(V_p\)'s for the first residues. On value 0 choose a prime \(J\in B\) with probabilities \(\pi_p\), set the residue at \(J\) to zero, and independently use the following probabilities at the other primes:
\[
 R_p(a)=\frac{1/p-b V_p(a)-(1-b)\pi_p\mathbf1_{a=0}}
                   {(1-b)(1-\pi_p)}.
\]
The numerator is nonnegative since \(\pi_p\le1/(2p)\) and \(2b/(p-1)\le1/p\). These probabilities sum to one and are at most \(2/p\). Always fill the higher digits by independent Haar tails. The marginal first residue at each prime is uniform by construction. Each pair across the two test values has a nonsquare difference at a zero residue of the value-0 point, since \(-1\) is a square.

Conditionally on any past, the probability of prescribing the first residues on \(m\ge1\) of these primes is at most \(\prod_{p\ {\rm prescribed}}(4/p)\). On value 1 this follows from \(2/(p-1)\le3/p\). On value 0 the case of \(J\) outside the prescribed list costs at most \(\prod (2/p)\), and putting \(J\) at one of the prescribed primes costs at most \(\pi_J J/2\le1/4\) times that same product. Use \(1+m/4\le 2^m\). Prescribing more digits at any of these primes costs the exact extra Haar factor.

## Scheduling and the closed support

Generate time first as an infinite sequence of independent fair bits. At stage \(i\ge1\), introduce the least prime still missing with independent Haar law. Use one pending test on previously introduced coordinates and generate its fresh block as above, with all block primes satisfying \(p^{1-s_0}\ge4\). The tests comprise membership in each binary time cylinder of depth at least 2, and membership in each individual prime residue class of depth at least 2. Here depth \(j\) means reduction modulo \(p^j\). Each test has probability at most \(1/4\), since the marginal of each prime is Haar when introduced and remains so. Fix any enumeration of the tests, and always use the first unused one whose coordinate has been introduced. Every prime is introduced after finitely many stages. Each test is eventually used because only finitely many tests precede it. Blocks are chosen deterministically independent of the realized outcomes.

These successive laws define a probability on the path product. The block requirements that value 1 has all residues nonsquares and value 0 has at least one zero are closed conditions there. They hold almost surely, hence on the entire support. Any two distinct paths disagree on a scheduled test. Its block supplies their witness. Map time continuously to the real number with that binary expansion. The image is compact, and two distinct image points still have a witness by choosing any preimages in the support. Ambiguous binary expansions cause no difficulty.

For any finite list of prescribed residues, integrate the conditional bounds backwards from the last stage meeting the list. Only its specified primes cost anything at that stage. This gives the stated bound at \(s_0\) even conditionally on the entire time path, since \(4/p\le p^{-s_0}\) on block primes. For \(s\in(s_0,1)\) the product of excess factors \(\max(1,4p^{s-1})\) over all primes is finite. Each prime contributes at most once, regardless of depth. Integrating over times in \(I\) proves property 3. Exact simultaneous independence of arbitrary finite lists is impossible here. It would give full Haar support on the prime product, which contains two points with difference 1 everywhere.

## Relation to actual integers

The [joint profile realization](joint-continuum-profinite-profiles.md) already implies that \(\mu\) occurs as a weak limit of ordinary square-difference-free sets of size \(D(N)N^{-o(1)}\). A direct argument keeps symmetric witnesses for all pairs from different cells of a fixed finite partition.

Partition time into equal intervals of length \(2^{-m}\) and the prime product into residues modulo \(m!\). Choose one support point from each cell of positive mass. For every two representatives choose a witness as in property 1. Take a fixed square modulus \(Q_m\) divisible by \(m!\) and all these witness primes. For each representative use its residue modulo \(Q_m\) and its time interval. For sufficiently large \(N\), there are at least \(\lfloor N/(2^{m+1}Q_m)\rfloor\) consecutive positions on each such progression inside \(\{1,\ldots,N\}\) with the indicated normalized time. Populate it with an optimal ordinary legal set in divided coordinates. The steps are square and cross differences fail a first-digit test. The capacity of each progression is at least \(c_m D(N)\) for some \(c_m>0\), by covering the full interval with intervals of the shorter length. Thin each copy to the integer part of \(c_m D(N)\) times its cell mass. At fixed \(m\), the total mass lost to rounding is bounded and the proportions converge to the prescribed masses. Take \(m\to\infty\) sufficiently slowly with \(N\) to get the asserted size and weak convergence.

In fact every positive integer nonsquare \(d\) has a nonsquare unit witness at some \(p\equiv1\bmod4\). To see this, prescribe an odd integer \(h=u^2+v^2\), prime to \(d\), as follows. If some odd prime has odd valuation in \(d\), prescribe \(h\) to be a nonsquare modulo one such prime, 1 modulo all other odd primes of \(d\), and 1 modulo 8. Otherwise prescribe 1 at all odd primes of \(d\) and 5 modulo 8. These prescriptions are possible by CRT on \(u,v\). Every residue modulo an odd prime is a sum of two squares by the pigeonhole principle. Quadratic reciprocity gives the Jacobi symbol \((d/h)=-1\). Every prime \(3\bmod4\) in \(h\) has even valuation by the sum-of-squares representation, so some prime \(1\bmod4\) witnesses the claim.

Consequently ordinary legal sets already have symmetric witnesses if their lists are unrestricted. The finite partition construction offers no bound at a given scale on the total witness cost inside a cell. Weak convergence also does not give the integer measures a uniform Frostman constant for boxes whose cost grows with \(N\). At upper peaks the usual progression cap with an \(N^{o(1)}\) loss follows from the size and ordinary legality. The gap between fixed-list avoidance and unrestricted avoidance persists in the limiting model even with constant-one bounds at a prescribed exponent. The construction gives no supermultiplicative estimate for \(D\) and does not settle convergence.
