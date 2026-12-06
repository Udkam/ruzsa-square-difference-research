# Translating factor coordinates in the prime-product graph

Use rows \(p\in[10n,11n)\) and columns \(q\in[13n,14n)\), both primes congruent to \(3\bmod4\). Edges join distinct cells when the positive difference of their products is a square. Write \(X_n\) for the cells, \(D(L)\) for the integer interval extremum, and \(b=\limsup_{L\to\infty}\log D(L)/\log L\). The table has \(\asymp n^2/(\log n)^2\) cells. A factor box of width \(u\) and height \(v\) is specified by two intervals of consecutive integers in the row and column coordinates. [Prime-product table and comparison with \(D(n^2)\)](prime-product-square-graph.md)

## Avoiding all conflicts inside small factor boxes

For integers \(1\le u\le v\le n\), count all edges with coordinate differences at most \(u,v\), respectively. Their number satisfies
\[
                      e_{u,v}(n)\ll n^{3/2}u\sqrt v.                       \tag{1}
\]
The coordinates can be interchanged. Consequently if \(u\sqrt v\,(\log n)^2=o(\sqrt n)\), there is a subset \(X'_n\subset X_n\) with \(|X'_n|=(1-o(1))|X_n|\) whose intersection with **every translated box** of dimensions \(u,v\) is truly square-difference-free. In particular one can take both side lengths \(m=o(n^{1/3}/(\log n)^{4/3})\). Delete one endpoint for each edge counted in (1). The remaining long-range constraints are essential: by the known power saving on \(D(n^2)\), the maximum globally legal subset of \(X_n\) has size \(o(|X_n|)\).

To prove (1), an edge cannot lie in one row or column because the repeated prime has valuation exactly one in such a nonzero difference. Fix a signed displacement \((a,b')\) with both coordinates nonzero; put \(h=\max(|a|,|b'|)\) and \(g=\gcd(|a|,|b'|)\). Now allow all integer initial coordinates in the two ambient intervals. A square difference between \((p,q)\) and \((p+a,q+b')\) requires
\[
        a q+b'p+ab'=\pm r^2,\qquad 1\le r\ll\sqrt{nh}.
\]
Set \(\kappa(g)=\prod_{\ell^e\parallel g}\ell^{\lceil e/2\rceil}\) and \(s(g)=g/\kappa(g)\), the square root of the largest square dividing \(g\). Then \(\kappa(g)\mid r\). For each root and sign the integer solutions lie on one line, with coordinate steps \(|a|/g,|b'|/g\) in some order. At most \(1+ng/h\le 2ng/h\) lie in the box. This bounds the number for the displacement by \(O(n^{3/2}s(g)/\sqrt h)\).

Use \(s(g)\le\sum_{k^2\mid g}k\). Upon removing \(k^2\) from both coordinates, this factor \(k\) cancels with its contribution to \(\sqrt h\). For \(U\le V\), the elementary bound \(\sum_{i\le U,j\le V}\max(i,j)^{-1/2}\ll U\sqrt V\) then gives
\[
 \sum_{1\le |a|\le u,\;1\le |b'|\le v}\frac{s(g)}{\sqrt h}
        \ll u\sqrt v\sum_{k\ge1} k^{-3}.
\]
This proves (1).

There is also a consequence for the global extremum. Let \(\alpha_n^{\rm long}(u,v)\) use only the original edges for which at least one prescribed coordinate bound is exceeded. Every independent set for these remaining edges can be repaired in place with at most \(e_{u,v}(n)\) deletions. In particular
\[
       0\le \alpha_n^{\rm long}(u,v)-\alpha_n\ll n^{3/2}u\sqrt v .
\]
The single-scale table comparison and the known all-scale integer lower bound give \(\alpha_n\ge n^{2\gamma-o(1)}\) with \(\gamma=0.7580758318\). Thus for every fixed \(0<\theta<(4\gamma-3)/3=0.0107677757\ldots\), one may drop all constraints with both coordinate changes at most \(n^\theta\) and still have \(\alpha_n^{\rm long}/\alpha_n\to1\). The original existence question is unchanged under this removal at every scale. [All-scale lower bound and finite transfer](repacked-interval-exponent.md)

The counting estimate for square boxes has the correct order on the full integer grid, even when all four coordinates must be \(3\bmod4\). Here are details for \(m\to\infty\), \(m=o(n)\). Choose \(a=4A,b'=4B\) with \(m/8\le A,B\le m/4\), \(A\equiv1\bmod4\), \(B\equiv2\bmod4\), and \(\gcd(A,B)=1\). There are \(\gg m^2\) choices: Möbius inversion on the odd common divisors gives the positive limiting relative density \(\prod_{\ell>2,\ \ell\ {\rm prime}}(1-\ell^{-2})\), with counting error \(O(m\log m)\). Write \(p=4P+3,q=4Q+3\). The positive square equation becomes
\[
             A Q+B P=(j^2-3(A+B))/4-AB,\qquad r=2j .
\]
Every odd \(j\) makes the right hand side integral. Let \(P_0,Q_0\) be the real midpoints of the allowed coordinate intervals after making room for the displacements. Restrict the right hand side to within \(c n m\) of \(A Q_0+B P_0\) for a sufficiently small absolute \(c>0\). This gives \(\gg\sqrt{nm}\) odd \(j\)'s since the squared variable is at height \(\asymp nm\). For each, allow \(P\) to range within \(c' n\) of \(P_0\) with \(c'>0\) small. The resulting \(Q\) stays in its allowed interval because \(1/2\le B/A\le2\). The equation selects one class of \(P\bmod A\), hence \(\gg n/m\) integer pairs. Summing gives \(\gg n^{3/2}m^{3/2}\) distinct edges. This sharpness concerns the residue-compatible integer grid; an equivalent lower bound for four prime coordinates would require additional input.

## Moving an arbitrary specified set of cells

Let \(E\subset I_m^2\) with \(|E|=s\ge1\), \(1\le m\le n/4\), where \(I_m=\{0,\ldots,m-1\}\). Independently translate the two coordinates into the target row and column intervals, retaining the cells whose coordinates are primes \(3\bmod4\). If
\[
                  (\log n)^2\,m^{1/6}s^{2/3}=o(\sqrt n),                  \tag{2}
\]
there are translations with \(\gg s/(\log n)^2\) prime hits such that all but an \(o(1)\) fraction of these hits can be kept together in a genuine independent set of the new table. In particular \(E\) can be the positions of any specified independent set of a smaller prime-product table, after subtracting its two starting coordinates.

Take the offsets independently and uniformly from intervals of length \(\lfloor n/2\rfloor\) starting at \(10n,13n\). Each cell has probability \(\gg1/(\log n)^2\) to meet the two prime conditions by the prime number theorem in the progression \(3\bmod4\); all possible single-coordinate windows contain a common subinterval of length \(\gg n\). Denote the number of prime hits by \(Z\). For a pair with both coordinates different the previous line count bounds its square-conflict probability by \(C s(g)/\sqrt{nh}\), including offsets for which primality fails. Axis pairs of prime hits are safe.

For one fixed cell let \(w=s(g)/\sqrt h\), so \(0<w\le1\). At most \(C\sqrt m/t^3\) of its displacements can have \(w\ge t>0\). In fact remove \(k^2=s(g)^2\) from both displacement coordinates; the new maximum \(h'\) is at most \(t^{-2}\). There are \(O(h')\) signed pairs of maximum \(h'\) and at most \(\sqrt{m/h'}\) admissible \(k\)'s. Summing gives the claim. Integrating \(\min(s,C\sqrt m/t^3)\) over \(0<t<1\) gives \(\sum w\ll m^{1/6}s^{2/3}\), also when \(s\le\sqrt m\) by the trivial bound \(s\). Thus the expected number \(Y\) of conflicting pairs of prime hits is \(O(s m^{1/6}s^{2/3}/\sqrt n)=o(\mathbb E Z)\) under (2). If \(\mathbb E Y>0\), take \(\epsilon=\sqrt{\mathbb E Y/\mathbb E Z}\) and choose offsets with \(Z-Y/\epsilon\ge(1-\epsilon)\mathbb E Z\). These have both \(Z\gg s/(\log n)^2\) and \(Y\le\epsilon Z\). The case \(\mathbb E Y=0\) follows by maximizing \(Z\). Deleting one endpoint of each conflict proves the result.

## Failure of a uniform comparison with the small table

Partition the full \(n\)-table by disjoint coordinate intervals of lengths at most \(m\), using the usual consecutive \(m\)-blocks and the possible end blocks. Sum the actual independence numbers of the boxes and call the result \(T(n,m)\). For \(m=n^{\theta+o(1)}\) with fixed \(0<\theta<1/3\), equation (1) gives \(T(n,m)=(1-o(1))|X_n|\). Hence some translated box has independence number \(\gg m^2/(\log n)^2\). For the independence number \(\alpha_m\) of the prime-product table at its original location, the single-scale bound gives \(\alpha_m\le24D(m^2)\le m^{2b+o(1)}\). Thus the ratio for such a translated box to \(\alpha_m\) is at least \(m^{2(1-b)-o(1)}\). A uniform upper comparison of all translated small boxes with the table at its original location fails by a power. A map preserving edges in the forward direction only pulls independent sets back and does not give this upper comparison.

At the other end, each box of width \(m\) has its products inside an interval of length \(O(nm)\). For \(0<\theta\le1\) this gives
\[
              T(n,m)/|X_n|\ \le\ n^{b(1+\theta)-2\theta+o(1)} .
\]
It tends to zero if \(\theta>b/(2-b)\). The behavior between this range and the proven small-box range remains open here. Coordinate translation of a single seed in (2) supplies neither a multiplicative gain nor a comparison between all the remaining long-range edges.

Even two-cell inputs show both changes of edge status under increasing scales. In each of the following tables consider \((p+4,q)\) and \((p,q+4)\). Their product difference is \(4(q-p)\).

| \(n\) | \(p\) | \(q\) | Positive product difference |
|---:|---:|---:|---:|
| 12 | 127 | 163 | \(144=12^2\) |
| 29 | 307 | 379 | \(288\) |
| 161 | 1663 | 2239 | \(2304=48^2\) |

All four coordinates \(p,p+4,q,q+4\) are in the prescribed prime lists at each scale. For an additional finite check, use the existing exact [row reconstruction](../../research/check_prime_product_graph.py) and count an edge when the larger of its two coordinate differences is at most the given cutoff. At \(n=1000\) there are 2968 vertices and 2753 edges, of which 10, 19, 51 and 134 have cutoff at most 8, 16, 32 and 64, respectively.
