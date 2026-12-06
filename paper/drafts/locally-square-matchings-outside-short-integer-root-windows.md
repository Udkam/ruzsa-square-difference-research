# Locally square matchings outside short integer-root windows

Let \(A,B\subset I_N=[0,N)\cap\mathbb Z\) each be square-difference-free. Fix a nonnegative integer \(H\) and an integer \(1\le W\le N\). Say a pair is reachable if there is an integer correction \(|h|\le H\) such that \(a-b+h\) is zero or is a signed nonzero square. This allows a different correction for **every** pair, so it tests any common phase or any collection of independently shifted rows with relative shifts bounded by \(H\).

For an odd squarefree \(P>1\), \(P^2\le N\), use \(\rho(P)\) and \(K_N(P)\) from [ordered modular mixing](ordered-modular-mixing-for-interleaved-fibre-families.md). Consider the bipartite graph \(G\) whose edges are pairs with all three properties:

- The positive difference \(|a-b|\) is a nonzero square modulo every prime \(p\mid P\).
- The difference is at least \(W\).
- The pair is not reachable with the allowed corrections.

An edge of \(G\) gives a short-window obstruction for an individual pair that passes the modular tests. It has no integer square witness even if its correction is chosen in isolation.

## Bounding every rectangle of bad pairs

Put
\[
       J= D(2W+1)+2(1+\lfloor\sqrt{N+H}\rfloor)D(2H+1).
\]
For any \(A'\subseteq A,B'\subseteq B\) of masses \(s,t\), there are at most \(J\min(s,t)\) pairs that are reachable or whose distance is less than \(W\). For a fixed point on one shore, the close partners lie in an interval of length at most \(2W+1\). For reachability, the other point must lie in one of the length-\((2H+1)\) intervals centered at the fixed point plus or minus a square \(r^2\), for \(0\le r\le\sqrt{N+H}\). Each interval contains at most \(D(2H+1)\) points of the other actual family. Count from either shore. The same bound includes coincident positions.

If there is no edge of \(G\) in a rectangle, every locally square pair in it is among these bad pairs. Ordered modular mixing in that rectangle, with the coincident positions bounded by \(\min(s,t)\), gives
\[
           st\ \le\ C_\gamma K_N(P)\sqrt{st}
                       +\left(1+\frac{J}{\rho(P)}\right)\min(s,t).   \tag{1}
\]
In a rectangle with the larger side sufficiently large, the last term can be absorbed into the left side. Write \(S=|A|,\ T=|B|\) and assume \(0<S\le T\). If \(1+J/\rho(P)\le T/4\), then \(G\) has a matching of size
\[
                        S-O_\gamma(K_N(P)^2/T).                    \tag{2}
\]
Indeed a vertex cover of size \(c<S\), with \(x\) vertices on the first shore and \(y\) on the second, leaves a rectangle with sides \(S-x,T-y\). Their sum is \(S+T-c>T\), so the larger side is at least \(T/2\). Since \(1+J/\rho(P)\le T/4\), the last term in (1) is at most half of their product. Hence \((S-x)(T-y)\ll_\gamma K_N(P)^2\). On the other hand, \((S-x)(T-y)\ge T(S-x-y)=T(S-c)\). This bounds a minimum cover, and Kőnig's theorem gives (2).

## Application at the physical scale of an exact plateau

Let \(a,b\) be the true lower and upper log exponents, so \(3/4<a\le b\le1\) by the uniform amplifier. Let both families have cardinality \(D(N)N^{-o(1)}\). Take any fixed \(\varepsilon>0\) with \(W=\lceil N^{1-\varepsilon}\rceil\le N\) for large \(N\). If \(H\le N^\delta\) with
\[
                       \delta<(a-1/2)/b,                           \tag{3}
\]
then \(J/\rho(P)=o(\max(S,T))\), uniformly for \(P^2\le N\). For the close term use \(D(2W+1)\ll_\gamma D(N)(W/N)^\gamma\). For the root term use \(D(2H+1)\le N^{\delta b+o(1)}\) and \(D(N)\ge N^{a-o(1)}\). Finally \(\rho(P)\ge3^{-\omega(P)}=N^{-o(1)}\), from \(P^2\le N\) and the elementary factorial lower bound on a product of distinct primes. Condition (3) holds in particular throughout the \(H\le N^\delta,\ \delta<1-b\) window of the [metric exact-plateau theorem](metric-exact-plateaus-at-last-downcrossings.md), since \(b(1-b)\le1/4<a-1/2\).

There is also a bound using just the uniform amplifier. For \(1\le H\le N^{1-\gamma}\), the root term divided by \(D(N)\) is \(\ll_\gamma N^{1/2-\gamma^2}\) by \(D(2H+1)/D(N)\ll_\gamma(H/N)^\gamma\). More generally this comparison is a power saving for \(H\le N^\delta\) with \(\delta<1-1/(2\gamma)\). These ranges likewise give the hypothesis of (2) after the subpower density losses.

When the primes dividing \(P\) are all at least \(N^\eta\) for a fixed \(\eta>0\), ordered modular mixing also gives \(K_N(P)=o(\min(S,T))\). Thus (2) matches all but an \(o(1)\) fraction of the smaller family using far-away pairs that **pass the entire prime menu but cannot become an actual square under any shift in the plateau window**. In the same range, (1) and the bound on \(J\) also show that almost all locally square pairs have these two extra properties. This applies to prime powers with the same prime support by Hensel lifting of unit roots. Allowed short corrections divisible by those prime powers preserve the local-square test as well as the absence of an integer square.

The result separates dense transfer of a prescribed local graph from sparse transfer. A different matching made entirely of reachable pairs can coexist with (2). To apply a local-square certificate to a true capacity comparison, one needs a way to select and combine those sparse integer-root pairs.

The [integer checker](../../work/check_locally_square_short_root_windows.py) checked 32,500 pairs across four genuine fixtures. Explicit tests of every allowed correction agreed with the signed root-window union, and each fixture had a matching of 50 locally square but far and unreachable pairs. [Lean](../../MathlibResearch/ExteriorSquareBands.lean) checks the cardinality bound \(2(R+1)D(2H+1)\) for the union of signed windows for roots at most \(R\).
