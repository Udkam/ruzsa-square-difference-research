# Joint modular codes, their capacity, and the integer carry

Odd-cycle Shannon-capacity constructions use words whose data are chosen jointly. Two words must be distinguishable in at least one coordinate. The public search repository includes its independent sets and a standalone verifier. A separate Lean project checks explicit strong-power lower bounds, using native evaluation for its finite certificates. The linked snapshots are dated July 30 and August 10, 2026. Here we compute what an analogous product rule permits for a family of modular square-difference problems. [Itty, Rosin, Carstensen and Reichman](https://github.com/nathanielitty/lower-bounds-for-shannon-capacity/tree/fe8966079013abaac21d1c08441500100f8e3b86) · [Buys, Polak and Zuiddam](https://github.com/spectra-research/shannon-capacity-lean/tree/aa21eeb12b75b0413d3fa9fb4208b5d0bf2c4d65)

## Ten residues modulo 145 and iteration on genuine integer sets

Protti's September release gives a later AI-assisted example, with a \(C_{11}\) independent code in 213 coordinates. Its release distinguishes the verification of an individual code from results about a whole family of allowable constructions. We make the analogous distinction below by proving both existence and optimality for the modulus 145, then checking what survives embedding into integers. [Tagged release and scope of the numerical certificates](https://github.com/matthewprotti/c11-shannon-capacity-lower-bound/releases/tag/v0.5.0)

The following set is optimal among all subsets of \(\mathbb Z/145\) without nonzero square differences:
\[
 S=\{0,18,31,44,62,75,88,106,119,132\}.
\]
Its pairwise differences up to sign, represented between 1 and 72, are \(13,18,26,31,39,44,57,62,70\). None are squares modulo \(145=5\cdot29\); \(-1\) is a square at both primes. The product of the separate maximum alphabet sizes is only \(2\cdot4=8\).

For the upper bound the Paley graph modulo 5 is the five-cycle (edges are differences \(\pm1\)). The Paley graph modulo 29 has independence number four. To see this, translate and multiply by a square so that an independent pair is \(0,2\). The other permitted points are \(10,12,14,17,19,21\), and the graph formed by their *permitted* pairs is exactly the cycle \(10,12,14,17,19,21,10\). Its largest clique has size two, achieved for example by \(10,12\). In a modular code modulo 145, the two fibers above any adjacent residues of the five-cycle have disjoint projections modulo 29, whose union is independent in this second graph. Thus the sizes of each pair of adjacent fibers sum to at most four. Summing over the cycle counts every codeword twice, giving \(|S|\le10\). Both modular optima and the integer transfer below have been checked by Lean; their axiom footprints contain only the three standard Lean/mathlib axioms. [Exact modular optima and transfer theorems](../../MathlibResearch/PaleyPair.lean)

Since 145 is squarefree, this gives, for every \(M\ge1\),
\[
 D(145^2 M)\ \ge\ 1450 D(M),\qquad
 D(145^{2j}M)\ \ge\ 1450^jD(M).
\]
Indeed use low words \(s+145t\), \(s\in S,\ t\in I_{145}\), and append \(145^2 A\) for any true input \(A\subset I_M\). Different \(s\)'s are separated modulo 145. For equal \(s\), any square difference divisible by 145 would be divisible by \(145^2\) since 145 is squarefree, so the two \(t\)'s must agree. What remains is the square dilation of the true input. This gives an all-scale exponent \(\log(1450)/\log(145^2)=0.731334969\ldots\), below the known lower bound. The strict gain is for the optimal separate-coordinate method on these same primes. [Ruzsa's construction](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf) · [A larger published lower exponent](https://hexagonmath.org/pdf/2610.00151v1)

## The exact optimum in every even strong power

Let \(m=\prod_{p\mid m}p^{e_p}>1\), where every prime divisor is \(1\bmod4\), and let \(s(m)=\prod_{e_p\ {\rm odd}}p\). Let \(A_k(m)\) be the maximum size of a subset of \((\mathbb Z/m)^k\) in which every pair has some coordinate whose difference is a nonsquare modulo \(m\); zero counts as a square. Then
\[
 T(m)=\frac{m^{3/4}}{s(m)^{1/4}},\qquad
 A_k(m)\le T(m)^k,\qquad A_{2j}(m)=T(m)^{2j}.
\]
In particular the capacity \(\lim_k A_k(m)^{1/k}\) exists and equals \(T(m)\), and at \(m=145\) one has \(A_1=10,\ A_2=145\). This computation uses the standard Paley spectral bound and its paired code, as in Lovász's capacity argument. The arithmetic step locates a witness at the first different base-\(p\) digit. [Lovász, *On the Shannon Capacity of a Graph*](https://doi.org/10.1109/TIT.1979.1055985) · [Recent work on strong and lexicographic products](https://arxiv.org/abs/2608.06573)

For the upper bound index the elements of \(\mathbb Z/m\) by their CRT components and the base-\(p\) digits in each. On every even-numbered position (start at zero) take the matrix
\[
 W_p=I+\frac{2}{1+\sqrt p}B_p,\qquad
 (B_p)_{ab}=\mathbf 1_{\{a-b\ {\rm is\ a\ nonzero\ square}\}}.
\]
It is positive semidefinite, has unit diagonal and constant row sum \(\sqrt p\). Indeed the nonconstant Fourier eigenvalues of \(B_p\) are \((-1\pm\sqrt p)/2\) by the quadratic Gauss sum. On the odd-numbered positions use the identity matrix. Tensor all these factors over the digits, primes, and \(k\) coordinates to obtain \(W\), with unit diagonal and constant row sum \(w=(\prod_p p^{\lceil e_p/2\rceil/2})^k\). For any nonzero difference modulo \(p^{e_p}\), the first different digits determine its valuation and leading unit. It is a nonsquare if and only if the first differing digit is at an odd position or is at an even position with nonsquare digit difference (square units lift at odd primes). Each of these cases forces a zero matrix entry. Thus for any code \(C\), \(\mathbf1_C^\top W\mathbf1_C=|C|\). Projection to constants and positivity give \(|C|\ge w|C|^2/m^k\), which is the upper bound.

For two coordinates and each prime \(p\), fix a nonsquare \(\lambda_p\). At each even digit pair choose \((u,\lambda_p u\bmod p)\), with \(u\) arbitrary. At odd positions take both digits freely. For two different words compare the earliest digit position at which either coordinate differs within a CRT component where they differ. At an odd position a differing coordinate already supplies a nonsquare. At an even position both digits change and one of their differences is a nonsquare unit. This gives \(\prod_p p^{\lceil e_p/2\rceil+2\lfloor e_p/2\rfloor}=T(m)^2\) codewords. Independent pairs of coordinates give equality for all even \(k\). For odd \(k=2j+1\), fixing a final coordinate gives at least \(T(m)^{2j}\) points, which proves the claimed capacity limit.

There is also an exact single-alphabet corollary. For a squarefree \(q\) built from these primes and every \(k\),
\[
                      A_k(q^2)=q^k A_k(q).
\]
Fix the higher of the two digits at each prime, separately in each coordinate; this gives \(q^k\) slices. Within a slice, square confusability is exactly that of the low digits modulo \(q\): distinct low digits have a unit difference whose quadratic character decides the question, and equal low digits give equal residues in that prime component. Conversely append completely arbitrary high digits to an optimal low code. Low nonresidues stay nonresidues. For two extensions of the same low word, some different high digits give valuation one. This proves both bounds. In particular \(A_1(145^2)=1450\): the iterable alphabet in the first section is optimal even among all square-separated low alphabets of the full width 21025. The same slicing reasoning for \(k=1\) works for arbitrary odd squarefree \(q\) if both signed square differences are forbidden globally and each sign is kept consistent across the CRT components. [Lean certificate and iteration for 145](../../MathlibResearch/PaleyPair.lean)

## Reading the optimal pair as a single integer

At \(m=145\), both 2 and 12 are nonsquares at both prime factors. Thus all 145 words \((a,\lambda a\bmod145)\), \(0\le a<145\), form an optimal vector code for either choice of \(\lambda\). In ordinary base 145, read the words as integers
\[
              x_a=a+145(\lambda a\bmod145).
\]
For \(\lambda=2\), square differences form a matching of **64** edges. Hence just 81 of the 145 words can be kept in a genuinely square-difference-free subset. For \(\lambda=12\), **all 145 words** are genuinely square-difference-free in this width. Here is a finite verification for both statements. For \(a'<145\) and \(d=a'-a>0\), the difference is either \(d+145r\) or \(d+145(r-145)\), with \(r=\lambda d\bmod145\). Testing the two integers for \(1\le d\le144\), the only signed square for \(\lambda=2\) is \(-2401\) when \(d=64\) and the high digit decreases by 17. This occurs exactly when \(9\le a\le72\), so the edges are disjoint. For \(\lambda=12\) neither integer is a signed square for any \(d\). [Integer verification](../../research/check_paley_capacity.py)

Even the latter successful flattening does not allow an arbitrary genuine higher block. Its low words include \(0\) and \(1741\). Take the true high alphabet \(\{0,4044\}\). In their Cartesian concatenation the two points \(0\) and \(1741+145^2\cdot4044=9221^2\) conflict. Thus this optimum vector code, an optimum single modular alphabet, and a low block that can be iterated against arbitrary integer input give three distinct computations. The ten-residue construction has the iteration property proved above. The question for the original limit is whether there are iterable constructions approaching the upper growth exponent of the *interval* problem.

## A single genuine high alphabet detects the whole modular graph

This direction works for every sufficiently large square \(m\). Prescribe an exact extremizer \(U_0\subset I_{2m}\). There exists a genuine high alphabet \(U\subset I_{2m}\) differing from \(U_0\) in \(O(D(2m)/\log m)\) points, for which the following assertion holds *simultaneously for every low alphabet*. Set \(R=cD(2m)/(\sqrt m\log m)\) with a sufficiently small absolute \(c>0\). Over each low digit \(a\) take its own subset \(U_a\subset U\), deleting fewer than \(R/2\) points. There is an actual square difference between \(a+mU_a\) and \(b+mU_b\), for \(a\ne b\), **if and only if** \(a-b\) or \(b-a\) is a square modulo \(m\).

By the earlier central-difference perturbation lemma at width \(2m\) with deletion parameter \(1/\log m\), choose \(U\) so that every positive nonsquare at most \(m\) has at least \(R\) vertex-disjoint representations as differences in \(U\). Its density hypothesis holds by the all-scale lower bound \(D(n)\gg n^{3/4}\). For a modular edge select an orientation \(\delta\in\{a-b,b-a\}\) which is a square modulo \(m\). Choose a root \(m/2<r<m\) of \(\delta\bmod m\), replacing a root by its negative if necessary. A root of zero or the exceptional midpoint when \(m\) is even is excluded: an even square \(m\) is divisible by four and the midpoint squares to zero modulo \(m\), whereas \(0<|\delta|<m\). The integer \(h=(r^2-\delta)/m\) lies in \([1,m)\) for large \(m\). It is a nonsquare, since the distance from \(r^2\) to another integer square is at least \(2r-1\ge m\), and \(m h\) would be a square if \(h\) were. The disjoint representations of \(h\) supply \(R\) matching square conflicts between the two full fibers, all of size \(r^2\). The total number of deletions in the two fibers is less than \(R\). The reverse implication follows by reduction modulo \(m\), and an individual fiber is genuine by square dilation. [Central-difference lemma and its quantitative hypothesis](complete-nonsquare-differences.md) · [Finite width transfer criterion](finite-transfer-rigidity.md)

Consequently, given any \(B\subset I_m\) and *any* genuine subset of \(B+mU\), the low digits at which fewer than \(R/2\) high entries were removed form a signed-square-separated modular code. For \(m\) supported on primes \(1\bmod4\) there are at most \(A_1(m)\le T(m)\) such digits. More generally the number of deletions across all fibers is at least \(R(|B|-\alpha_m(B))/2\), where \(\alpha_m(B)\) is the size of the largest signed-square-separated subset of \(B\). The high width can be decreased to \(m+\lceil m/(\log m)^{1/3}\rceil\) with the same order of robustness. For the mere existence of an exact realization, width \(m+O(1)\) suffices, and width \(m+2\) can fail. [Nearly minimal width, quantified perturbation, and endpoint obstruction](universal-high-template.md)
