# Cross-prime root signatures for expanded reflection matchings

Suppose that the [expanded-reflection argument](expanded-reflection-matching-at-slow-growth-scales.md) supplies one unchanged exact extremizer $A\subset[0,N)$ of size $S=D(N)$, a real phase interval $T$ of length $\asymp N$, and for every $t\in T$ a matching $M_t$ of $\gg S$ disjoint pairs of distinct old labels. Its edges satisfy
\[
 x+y=N-1+t-r^2,\qquad r\asymp\sqrt N.
\]
Fix these matchings before choosing any residue classes. The following joint count uses the same host and the same initial matchings for all primes.

## Simultaneous choice of a phase class for many primes

Fix a sufficiently large constant $C$, and take any growing collection of primes from $[C N^{1/4},2C N^{1/4}]$. For each prime $p$ discard the edges whose root is divisible by $p$. Each edge is discarded for at most one prime, since distinct primes in this range have product larger than all the roots. Consequently all but $O(\sqrt k)$ primes in a collection of size $k$ discard at most a $k^{-1/2}$ fraction of the $\asymp NS$ edge instances. Keep the remaining primes. The choice of $C$ also guarantees $r+r'<p^2$ for all roots and $p^2q^2>N$ for any pair of retained primes.

For each $p$ independently choose a uniform residue $a_p$ modulo $p^2$, and let $G_p$ consist of the retained edges of phases $t\equiv a_p\pmod {p^2}$. Put $m_p=N/p^2$. Every $G_p$ is simple: a pair of shared endpoints would force $r^2\equiv (r')^2\pmod{p^2}$, and the unit-root and short-root conditions force $r=r'$ and then $t=t'$. Its maximum degree is $O(m_p)$, as the phases are matchings and at most $O(m_p)$ have the chosen residue.

Write $d_v$ for the number of original edge instances at $v$ over $T$ and $d^{(p)}_v$ for that number after the deletion for prime $p$. Since $d_v=O(N)$ and $\sum_vd_v\gg SN$, for each pair of retained primes
\[
 \sum_v d^{(p)}_v d^{(q)}_v\gg SN^2.
\]
Indeed, $\sum_vd_v^2\gg SN^2$ by Cauchy--Schwarz and the total deficit in either degree vector costs $o(SN^2)$ in the product. Independence of the phase residues then gives
\[
 \mathbb E\sum_v d_{G_p}(v)d_{G_q}(v)
   ={1\over p^2q^2}\sum_vd^{(p)}_v d^{(q)}_v
   \gg S m_p m_q.
\]
Discard mixed wedges whose two outer endpoints agree. For every residue choice there are only $O(S\min(m_p,m_q))$ such wedges, because both graphs are simple. For every prime pair the number of remaining mixed wedges is $O(Sm_pm_q)$ for every residue choice. Thus a single simultaneous choice of all residues makes a positive fraction of the pairs have $\gg Sm_pm_q$ mixed wedges. Indeed the expected count of pairs above a sufficiently small constant times this threshold is a positive fraction of all pairs.

## Joint separation of actual roots

Fix a prime pair with the indicated wedge count. For distinct old labels $x,x'$, consider $Y_{x,x'}=N_{G_p}(x)\cap N_{G_q}(x')$. Each $y\in Y_{x,x'}$ has a unique pair of roots $(r_p(y),r_q(y))$ from the two edges. **The ordered pair of roots determines $y$ uniquely** once $x,x'$ and the selected residues are fixed. In fact
\[
 y\equiv N-1+a_p-x-r_p(y)^2\pmod{p^2},\qquad
 y\equiv N-1+a_q-x'-r_q(y)^2\pmod{q^2}.
\]
The product modulus exceeds the diameter of the host. More generally, without that size condition, each signature has at most $D(\lceil N/(pq)^2\rceil)$ partners by the actual capacity in the joint square-step fibre. [Lean proof of the uniqueness in the product period](../../MathlibResearch/SquareFibreWindowIndices.lean#L37)

The sum of the mixed codegrees $|Y_{x,x'}|$ over ordered pairs of distinct endpoints is $\gg Sm_pm_q$. As $m_pm_q/S\asymp N/S\to\infty$, convexity gives $\gg m_p^2m_q^2$ choices of $x,x'$ with a pair of distinct common neighbours $y,y'$. Edges at $x$ come from the $p$ grid, and those at $x'$ come from the $q$ grid. The uniform upper bound for those choices with
\[
 |r_p(y)-r_p(y')|\le K,\qquad |r_q(y)-r_q(y')|\le J
\]
is $O(Sm_pm_q(K+1)(J+1))$. In fact, for each initial mixed wedge there are at most $(2K+1)(2J+1)$ eligible signatures for its partner. Hence as long as $(K+1)(J+1)=o(m_pm_q/S)$, there are still $\gg m_p^2m_q^2$ four-cycles outside that pair of root-gap bounds. In particular, when one opposite pair repeats its root, the second must change, and the change in the second is greater than any $J=o(N/S)$ for all but $o(m_p^2m_q^2)$ cycles with that first-root repetition. This upper bound does not claim that many cycles repeat a root.

For any collection of distinct primes and distinct vertices $x_p$, two different common neighbours of all the $x_p$ can share a root coordinate at at most one prime. This follows by applying the same two-prime injectivity to any repeated pair of coordinates. The square-step capacity now concerns the product of two moduli, whereas bounding each coordinate alone concerns separate fibres of width $\asymp\sqrt N$.

## Where the counting route stops

For $k$ fixed distinct primes, the same independent-residue argument with products of the $k$ degrees yields order $S\prod_p m_p$ mixed wedges with one middle and $k$ distinct outer vertices on a positive fraction of the prime tuples. Before residue selection, $\sum_v d_v^k\gg SN^k$ and the lost edges cost $o(SN^k)$, as above. Repeated outer vertices in a selected tuple account for $O(S(\sqrt N)^{k-1})$ wedges, since the colour graphs are simple. The resulting guaranteed average common-neighbour count over ordered outer tuples is only of order $\prod_p m_p/S^{k-1}$. For $k=3$ this is $N^{3/2}/S^2=o(1)$ by the [certified full-scale lower exponent above $3/4$](nested-interval-amplification.md). Thus this estimate alone cannot force the third prime to occur on the same pair of common neighbours. Actual two-prime codegree concentration or another arithmetic constraint would be needed to make that inference. There is no exponent comparison from the joint signature count alone.

## Finite checks on a true exact host

At $N=95$, use the exact host of size 23 from the [signed-square reflection check](signed-square-sums-and-diagonals-in-reflection-cycles.md). For primes $5,7$, the distinct vertices $x=57,x'=5$ have the common neighbours $2,7$ in $p$-phases $1,51$ with roots $6,9$ and $q$-phases $13,62$ with roots $10,12$. There is also a cycle with one root repeated: $x=15,x'=42$ have the common neighbours $5,55$ in $p$-phases $7,57$ with roots $9,9$ and $q$-phases $53,4$ with roots $10,1$. In both cases the four specified edges can each be included in a maximum matching between the original host and its corresponding expanded reflection. [Exact integer checker](../../work/check_cross_prime_reflection_codegrees.py)
