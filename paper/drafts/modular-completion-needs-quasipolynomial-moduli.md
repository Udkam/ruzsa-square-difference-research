# Common modular completion needs quasipolynomial moduli

A modularly square-difference-free pattern modulo \(M\) is a set \(C\subseteq\mathbb Z/M\mathbb Z\) such that \(c-c'\) is never a square for distinct ordered elements \(c,c'\in C\). Any lift is a subset of the integers whose residues belong to \(C\). We consider covering nonsquare gaps using the union of the **internal** positive difference sets of a list of such lifts, one modulo each of \(M_1,\ldots,M_k\). The individual lifts may otherwise be chosen freely.

## Many nonsquare gaps are squares modulo every modulus on the list

Let \(P=\operatorname{lcm}(M_1,\ldots,M_k)\), let \(r\) count the distinct odd prime divisors of \(P\), and let \(s\) count the odd primes \(\ell\nmid P\) in \([\sqrt W/2,\sqrt W]\). At least
\[
\max\left\{0,\frac12\left(\frac{s^2}{4\cdot2^r}-s\right)\right\}
\]
different integers \(e\in[W/4,W]\) are nonsquares in \(\mathbb Z\), are coprime to \(P\), and are squares modulo \(P\). Every such \(e\) is missing from every internal positive difference set described above.

To see this, color the primes \(\ell\) by \(\ell\bmod 8\) and the signs \((\ell/p)\) for each odd \(p\mid P\). Two distinct primes of the same color yield \(e=\ell_1\ell_2\). Unique factorization makes \(e\) nonsquare and makes the map from unordered pairs to \(e\) injective. The Legendre sign of the product is \(+1\) at every odd \(p\mid P\), and \(e\equiv1\bmod8\). At an odd prime the unit square root lifts to every prime power by Hensel's lemma. At 2, every integer congruent to 1 modulo 8 is a square modulo every power of 2. For the latter assertion, start at modulus \(2^3\). Given an odd root modulo \(2^j\), for \(j\ge3\), adding \(2^{j-1}\) to the root toggles bit \(j\) of its square while preserving the lower bits. The Chinese remainder theorem now gives the assertion modulo \(P\). If a lift contained points at distance \(e\), their residues modulo its \(M_i\) would be distinct since \(e\) is a unit. Their ordered difference would be square, contrary to the pattern condition. Finally, if the color sizes are \(s_j\), the number of pairs is \(\sum_j\binom{s_j}{2}\), and Cauchy–Schwarz bounds \(\sum_j s_j^2\) below by \(s^2/(4\cdot2^r)\).

## Size required for complete coverage

If \(\log P=o(\log W\log\log W)\), the bound \(P\ge(r+1)!\) gives \(r=o(\log W)\). At most \(\log P/\log(\sqrt W/2)\) primes in the target interval can divide \(P\). The [prime number theorem](https://dlmf.nist.gov/27.12.E5) therefore gives \(s\gg\sqrt W/\log W\). The number of unrepresented gaps in \([W/4,W]\) is at least \(W^{1-o(1)}\). This includes any family with polynomial least common multiple.

For complete coverage, every color class must have size at most one. Hence \(s\le4\cdot2^r\). To lower-bound \(\log P\) it suffices to consider \(\log P=O(\log W\log\log W)\), since larger products already satisfy the claimed bound. The same estimate for \(s\) applies, so
\[
r\ \ge\ \frac{\log W}{2\log2}-O(\log\log W).
\]
Combining this with \(P\ge(r+1)!\) and Stirling's estimate yields
\[
\log P\ \ge\ \left(\frac1{2\log2}-o(1)\right)\log W\log\log W.
\]
If all the \(M_i\) are squares, then \(P\ge((r+1)!)^2\), making the leading constant \(1/\log 2\). In particular, with \(M_i\le W^C\) for a fixed \(C>0\), covering all nonsquare gaps by such square moduli requires at least \((1/(C\log 2)-o(1))\log\log W\) moduli.

## Implication for adaptive affine products

A strategy that tries to supply *every* nonsquare high gap through internal differences of fixed modular patterns has this least-common-multiple lower bound. A row pair can use any compatible square root, which gives a weaker coverage condition and admits the following construction.

**Row-wise root selection.** Let \(m=q^2\), let \(0<|d|<m\) be square modulo \(m\), and take a prime \(p\equiv1\bmod4\) with \(p\nmid d\). If \(V\ge 256mp^2\), an admissible root \(r\) can be selected so that
\[
    e=(r^2-d)/m\in[1,V/2],\qquad (e/p)=-1.
\]
Consequently the two high points \(0,e\) are in a modularly separated two-residue pattern modulo \(p\), or modulo \(p^2\) by using their own residues there.

Indeed choose one root \(r_0\bmod m\) and write \(r=r_0+km\). Then
\[
    e(k)=(r_0^2-d)/m+2r_0k+mk^2.
\]
The interval \([\sqrt{mV}/8,\sqrt{mV}/4]\) for \(r\) gives at least \(p\) consecutive choices of \(k\) and puts \(e(k)\) in the claimed range. If \(p\mid m\), the polynomial in \(k\) modulo \(p\) is a bijective affine map, since \(p\nmid d\) implies \(p\nmid r_0\). If \(p\nmid m\), then \(r_0+km\) runs through every residue and \(m\) is a nonzero square modulo \(p\). The character sum \(\sum_{x\bmod p}( (x^2-d)/p )=-1\) gives at least one nonresidue. The sum follows by counting solutions to \(y^2=x^2-d\): the factorization \((x-y)(x+y)=d\) gives exactly \(p-1\) ordered pairs, while summing over \(x\) gives \(p+\sum_x((x^2-d)/p)\). Since \(-1\) is square modulo \(p\), both \(e\) and \(-e\) are nonresidues.

For sufficiently large \(m\), the [prime number theorem in arithmetic progressions](https://dlmf.nist.gov/27.12.E8) gives a prime \(p\equiv1\bmod4\) with \(p\le C\log m\) and \(p\nmid d\), for any fixed \(C>2\). Indeed partial summation gives \(\sum_{p\le x,\,p\equiv1\bmod4}\log p\sim x/2\), so the product of those primes at \(x=C\log m\) exceeds \(m>|d|\). Therefore \(V\ge256C^2m(\log m)^2\) suffices for every such \(d\). Using all square moduli \(p^2\) on this menu has least common multiple \(m^{O(1)}\). This constructs a row-specific pair of high points, with the prime, the residue pattern, and the root allowed to depend on \(d\). A common near-extremal high set providing these pairs simultaneously is a separate problem.

## Verification

The [Lean lemmas](../../MathlibResearch/ModularCompletionPseudoresidue.lean) verify the local signs at odd primes and the product congruence modulo eight. Separate finite checks enumerated the squares modulo each individual modulus and checked all 33 equal-color prime pairs across the lists \((16,81,125)\) at \(W=10^4\), \((441,841,42025)\) at \(W=5\cdot10^4\), and \((32,121,289)\) at \(W=2\cdot10^5\). The root-selection check ran over \(2\le q\le34\), all signed eligible \(d\), and \(p\in\{5,13,17,29\}\) coprime to \(d\). It checked \(r^2=me+d\), the integer bound on \(e\), and both directed nonresidues modulo \(p^2\) in 2,976 cases with \(p\mid m\) and 24,132 with \(p\nmid m\). The asymptotic results use the preceding analytic arguments.
