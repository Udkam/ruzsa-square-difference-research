# Nonsquare rank-span closure and its capacity limit

Let $\tau(j)=\min\{n:D(n)\ge j\}$ and $h(k)=\tau(k+1)-1$. Thus $h(k)$ is the least actual span of $k+1$ square-difference-free integer points. It is superadditive, since two consecutive portions of ranks sharing an endpoint each require their own span. Also $h(k)$ is a positive nonsquare for $k\ge1$, since a set realizing it contains both endpoints. This gives an exact integer comparison and a limit to what repeatedly applying these two rules can prove.

## One honest nonlocal capacity comparison

If at some rank $k$ one has $h(k)=d=4s$, then
$$
           h(ks)\ge s d+1,\qquad h(k(s+1))\ge (s+1)d+2.            \tag{1}
$$
Indeed $(s d)=(2s)^2$ is square. Superadditivity gives the first bound after ruling out equality, and then gives $h(k(s+1))\ge(s+1)d+1=(2s+1)^2$. One more nonsquare correction gives the second bound. Equivalently, in any real legal set a chain of $s$ successive $k$-rank spacings cannot have them all minimal. A chain of $s+1$ such spacings must have total excess at least two. This only uses actual forbidden integer distances.

The two arithmetic corrections in (1) are checked in [Lean](../../MathlibResearch/RankSpanCorrections.lean).

For instance $D(12)=5$ and $D(13)=6$, so $h(5)=12$. From (1), $h(20)\ge50$. The true further data $h(2)=5,h(4)=10$ yield a stronger comparison at the same rank: $h(10)\ge h(4)+h(4)+h(2)=25$, so $h(10)\ge26$ by the square constraint and $h(20)\ge52$. Thus $D(52)\le20$. All ordinary local capacity bounds of widths at most 13 alone allow 21 points in a width-52 support. This follows by the exact ordinary sliding-window integer cover calculation, or directly from the support $\{5j,5j+2:0\le j<10\}\cup\{50\}$. The estimate 20 illustrates the arithmetic rank test and need not equal the full capacity. [Ordinary sliding-window calculation](all-sliding-occupancies-and-nonmultiplicative-widths.md)

## Exact closure after any prefix of true rank data

Fix $K\ge1$ and define $a_K(k)=h(k)$ for $1\le k\le K$. For larger $k$, recursively take the smallest positive nonsquare at least
$$
                        \max_{1\le i<k}\big(a_K(i)+a_K(k-i)\big).     \tag{2}
$$
This is the pointwise least superadditive positive-nonsquare sequence with the given prefix. Indeed the recurrence itself satisfies every two-part lower bound, and comparison with any such sequence is by induction. In particular it contains arbitrary successive rank concatenations and nonsquare adjustments, and $a_K(k)\le h(k)$ for all $k$.

Set
$$
        \rho_K=\max_{1\le k\le K}\frac{h(k)}k,\qquad
        c_K=\max_{1\le k\le K}\frac{h(k)+2}{k}.
$$
There is a superadditive positive-nonsquare completion preserving the **exact** prefix and with linear slope $c_K$. Keep $g(k)=h(k)$ for $k\le K$. For $k>K$, take $g(k)=\lfloor c_K k\rfloor-\delta_k$ with $\delta_k\in\{1,2\}$ chosen to make $g(k)$ a nonsquare. Such a positive choice exists because two successive positive integers cannot both be squares and $c_K\ge4$. Let $g(0)=0$.

For two large inputs, the loss $\delta_k\le2$ is paid by the two losses $\delta_i,\delta_j\ge1$ on the right of the desired superadditive inequality, and the floor is superadditive. For a small input $i$, its recorded value satisfies $h(i)\le\lfloor c_K i\rfloor-2$, so the same check works for mixed sums. When both inputs are small and the sum also is small, use true superadditivity of $h$. When the sum is large, use both small-input bounds. Thus $a_K(k)\le g(k)\le c_K k$. Fekete's lemma gives
$$
                   \rho_K\le \lim_{k\to\infty}\frac{a_K(k)}k\le c_K.     \tag{3}
$$
The lower bound follows by repeating any given small rank. Moreover $c_K-\rho_K\to0$ as $K\to\infty$. The true fact $D(n)=o(n)$ gives $h(k)/k\to\infty$, so ranks maximizing $(h(k)+2)/k$ must themselves tend to infinity. The difference from $\rho_K$ is at most $2/k$ at such a maximizer. Thus unrestricted iteration of (2) has vanishing additional linear slope beyond the best already-known rank, even though individual finite improvements such as (1) are possible. An upper power saving for $D$ would require a superlinear inverse lower bound, which (2) cannot supply from any finite exact prefix.

## A real sparse-test support with too many points

This obstruction persists if a verifier also checks **all actual square differences between points separated by at most $K$ ranks**, in addition to all lower bounds (2). Let $\gamma>1/2$ be a known uniform lower amplification exponent. Since $D(n)\gg n^\gamma$, one has $h(k)\ll k^{1/\gamma}$ and $c_K\ll K^{1/\gamma-1}=o(K)$. For all sufficiently large $K$ choose a prime $K<p<2K$. The actual support
$$
                      \{0,p,2p,\ldots,\lfloor(N-1)/p\rfloor p\}
$$
has gap $p j$ at rank separation $j$. It obeys every derived inverse-span bound because $p\ge c_K$. For $1\le j\le K$ the gap has $p$-adic valuation one, so every directly inspected pair is also genuinely nonsquare. It contains $\gg N/K$ points. If $b=\limsup\log D(N)/\log N<1$ and $K=\lfloor N^\theta\rfloor$ for $0<\theta<1-b$, this exceeds the true capacity by a fixed power for all sufficiently large $N$. Indeed the pair at separation $p$ in this progression, when present, has gap $p^2$, which is excluded by the actual full graph. Thus the underlying positions here are real, and the omitted long-rank edges are essential. The examples are for this specified scalar compression and short-rank testing rule. [Uniform amplification](nested-interval-amplification.md) · [Strict power upper bound](https://hexagonmath.org/2611.00293v1)

The verifier computes genuine capacities through width 76, checks the 21-point ordinary-window support and the strengthened rank bound at width 52, and compares both superadditive constructions for 76,095 rank splits. It also checks 190 pairs at the covered local ranks in explicit prime-step supports. [Integer verifier](../../work/check_nonsquare_rank_span_closure.py)
