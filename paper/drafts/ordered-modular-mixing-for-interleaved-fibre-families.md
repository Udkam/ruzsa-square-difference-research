# Ordered modular mixing for interleaved square-fibre families

Let \(A,B\subset I_N=[0,N)\cap\mathbb Z\) each be square-difference-free. The two families may interleave in the original integer order and may even share some positions. Let \(P>1\) be odd and squarefree with \(P^2\le N\). Call a labelled pair \((a,b)\) a local square edge when \(a\ne b\) and the positive integer \(|a-b|\) is a nonzero square modulo every prime \(p\mid P\). Denote the number of such pairs by \(C_P(A,B)\), and put
\[
 \rho(P)=\prod_{p\mid P}\frac{p-1}{2p},\qquad
 K_N(P)=\sum_{\substack{d\mid P\\d>1}}
       d^2D(\lceil N/d^2\rceil)\prod_{p\mid d}\frac1{\sqrt p-1}.
\]
The absolute value is significant for primes \(3\bmod4\). The usual fixed-orientation rectangle estimate does not directly apply to an interleaved pair of global sets.

## A dyadic count without an extra logarithmic loss

If \(S=|A|\), \(T=|B|\), the interleaved count satisfies
\[
 \left|C_P(A,B)-\rho(P)(ST-|A\cap B|)\right|
                  \ll_\gamma \rho(P)K_N(P)\sqrt{ST}.              \tag{1}
\]
Here \(\gamma>3/4\) is any exponent from the [uniform relative amplification](nested-interval-amplification.md), with \(D(Y)\gg_\gamma (Y/X)^\gamma D(X)\) for \(1\le X\le Y\).

The [fixed-orientation Fourier estimate](shifted-square-guards-with-a-small-core.md) is obtained by grouping frequencies by reduced denominator \(d\mid P\). In a rectangle with sizes \(s,t\), where each set occupies an interval of length at most \(W\), its nonzero-denominator contribution is bounded by
\[
  \rho(P)\sqrt{st}\sum_{\substack{d\mid P\\d>1}}
     d\,M_d(W)\prod_{p\mid d}\frac1{\sqrt p-1},
     \qquad
     M_d(W)=\min\!\big(\lceil W/d\rceil,\ dD(\lceil W/d^2\rceil)\big).
\]
Indeed each class modulo \(d\) has at most \(\lceil W/d\rceil\) possible points, or can be divided into \(d\) classes modulo \(d^2\), each bounded by the actual quotient capacity. Parseval bounds the sum of squared coefficients over a full denominator by \(d\,M_d(W)\) times the set size. The normalized nonconstant square indicator coefficients cost at most \((\sqrt p-1)^{-1}\) at each prime. The same bound holds if the orientation is reversed.

Pad the interval to a dyadic length smaller than \(2N\). At each node of its binary subdivision use the two sibling rectangles, with \(A\) left and \(B\) right, or \(B\) left and \(A\) right. In each rectangle the sign of the physical difference is fixed. Every pair of distinct positions belongs to one such rectangle, determined by the first separation of the positions. At each level, over both orientations, the sum of the \(\sqrt{st}\) factors is at most \(\sqrt{ST}\). This follows by applying Cauchy–Schwarz to the masses in the children, with the \(B\) children permuted by the sibling map.

For each denominator \(d\) sum \(d M_d(W)\) over the dyadic widths \(W\). When \(W\ge d^2\), relative amplification gives
\[
       \sum_{W\ge d^2}d^2D(\lceil W/d^2\rceil)
                           \ll_\gamma d^2D(\lceil N/d^2\rceil).
\]
The possible width above \(N\) costs at most a constant by interval splitting. When \(W<d^2\) use \(d\lceil W/d\rceil\le W+d\); summation gives \(O(d^2+d\log d)=O(d^2)\). Thus no logarithm of the ambient width is lost. Summing the rectangle estimates and subtracting the coinciding pairs yields (1).

## A common large-prime guard forces a large matching

Let \(\nu\) be the maximum matching in the bipartite graph of these local square edges, with the two copies of the families regarded as separate shores. If \(S,T>0\), (1) implies
\[
                    \nu\ \ge\ \min(S,T)
                              -\frac{O_\gamma((1+K_N(P))^2)}
                                     {\max(S,T)}.                  \tag{2}
\]
To see this, two nonempty subsets of sizes \(s,t\) with no local square edge satisfy \(st\le (1+O_\gamma(K_N(P)))\sqrt{st}\), since coincident pairs number at most \(\sqrt{st}\). Take a minimum cover of the local square graph, with \(x,y\) vertices from the two sides and \(x+y=\nu\) by Kőnig's theorem. If \(S\le T\), the uncovered sets have size product
\[
                     (S-x)(T-y)\ge T(S-x-y).
\]
This yields (2), including an empty uncovered shore by the trivial case \(\nu=S\).

If \(P\) has a bounded number of prime factors all at least \(N^\epsilon\), then the relative amplification bound gives
\[
       K_N(P)\ll_\gamma D(N)
           \left(\prod_{p\mid P}(1+3p^{-(2\gamma-3/2)})-1\right)
                    \ll D(N)N^{-\epsilon(2\gamma-3/2)}.
\]
Thus two genuine near-extremal families each of size \(D(N)N^{-o(1)}\) have a local square matching covering a \(1-o(1)\) fraction of the smaller family. In fact if both retain subfamilies with no such edge, the product of their retained cardinalities is at most \(O_\gamma((1+K_N(P))^2)\). At a matched pair the positive difference is a unit square modulo every prime in the menu, and so lifts to all powers at those primes. No certificate based on a modulus supported on this menu can exclude that pair, even with a modulus selected after the two endpoints are known.

The menu may also grow. For example, if \(\min(S,T)\ge D(N)/(\log N)^u\) and every prime in the menu is at least \((\log N)^C\) for fixed \(C>(1+u)/(2\gamma-3/2)\), the product bound above gives \(K_N(P)=o(\min(S,T))\). Indeed there are at most \(O(\log N)\) factors and their total error is \(O((\log N)^{1-C(2\gamma-3/2)})\). The same near-perfect matching conclusion follows without fixing the number of available primes.

The result concerns local certificates for internally genuine interleaved families. It complements the [small-prime residue reserve construction](one-sided-residue-reserves-for-exact-interleaved-fibres.md). Local square edges need separate integer-root analysis before they can be used as actual square-conflict edges.

The [integer checker](../../work/check_ordered_modular_mixing.py) compares direct positive-difference counts with the signed sibling-rectangle decomposition on 22,083 distinct-position pairs from four genuine fixtures, including primes congruent to three modulo four and pairs with shared positions. The decomposition agrees with the direct count in every fixture. The [Lean lemma](../../MathlibResearch/MixedModularOccupancy.lean) verifies the uncovered product lower bound used in the matching argument.
