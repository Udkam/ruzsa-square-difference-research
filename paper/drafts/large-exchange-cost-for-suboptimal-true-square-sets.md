# Polynomial exchange costs for genuinely suboptimal square-difference-free sets

Let \(D(N)\) be the maximum cardinality of a square-difference-free
subset of \(I_N=[0,N)\cap\mathbb Z\). Use the known uniform
amplification \(D(XM)\gg X^\gamma D(M)\), where \(\gamma>3/4\).
The argument below constructs legal sets in the entire ambient
interval and compares them with unrestricted legal competitors in
that same interval. It does not modify the square-difference graph.
[Uniform amplification](nested-interval-amplification.md)

## Statement

For every sufficiently large prime \(p\equiv1\pmod4\), put
\(N=p^6\), \(M=p^4\), and \(T=64p^3\). There exist a set of residues
\(C\subset\mathbb Z/p\mathbb Z\) and an actual square-difference-free
set \(A\subset I_N\) supported on the physical region
\(\mathcal C=\{x\in I_N:x\bmod p\in C\}\), with the following
properties.

1. The exact capacity of the induced region \(\mathcal C\) is
   \(p|C|D(M)\), and \(|A|=p|C|D(M-T)\). In particular the gap
   within that region is \(O(p^{-\gamma}|A|)\). In contrast,
   \(D(N)/|A|\gg p^{2\gamma-3/2}\) in the full ambient interval.
2. Every point of \(I_N\setminus\mathcal C\) has at least
   \(d\gg D(M)/p^2\) genuine square neighbours in \(A\).
   Thus a legal competitor using fewer than \(d\) old deletions
   cannot use a point of the complement. Its full gain is at most
   \(O(p^{-\gamma}|A|)\).
3. To reach any actual global extremizer of \(I_N\) from \(A\),
   the number of old points not retained is at least
   \(p^{8\gamma-4-o(1)}\). The same estimate holds for a legal
   competitor of size at least a fixed positive fraction of
   \(D(N)\).

Thus polynomial suboptimality in the full interval can coexist with
polynomial resistance to changes using the complement of a fixed
modular region. This is not a strict local optimum against changes
within the region: the first conclusion quantifies the gain that
can still be made there.

## Construction and uniform control of the real square neighbours

Choose \(C\) maximal under having no nonzero square difference
modulo \(p\). Since \(-1\) is a square, for every \(b\notin C\) there
is \(c\in C\) with \(b-c\) a nonzero square modulo \(p\).
The standard quadratic-character spectral estimate gives
\(|C|\le\sqrt p\): if \(h=|C|\), then
\(\sum_{u,v\in C}\chi(v-u)=-h(h-1)\), while the nonconstant
eigenvalues of convolution by \(\chi\) have modulus \(\sqrt p\).
Subtracting the mean of \(\mathbf1_C\) bounds the absolute value
by \(\sqrt p(h-h^2/p)\), which rearranges to the claimed bound.

All \(p|C|\) lifts \(r\bmod p^2\) of \(C\) are mutually safe
in the integer problem. For lifts with different low digits, a
cross difference is a nonresidue modulo \(p\), and for lifts with
the same low digit and distinct next digits it has \(p\)-adic
valuation one. Within one lift, divide by the square \(p^2\)
to get the unaltered square-difference constraint in \(I_M\).
This proves the exact restricted capacity \(p|C|D(M)\).

Fix a genuine extremizer \(E\subset I_{M-T}\). For each allowed
lift \(r\in I_{p^2}\) choose an independent uniform integer
\(h_r\in\{0,\ldots,T\}\). Place the points
\[
                        r+p^2(E+h_r)
\]
in its fibre. The union is square-difference-free, with all its
points in \(I_N\).

Fix \(x\notin\mathcal C\), and fix any \(c\in C\) for which
\(x-c\) is a square unit modulo \(p\). For every one of the
\(p\) lifts \(r\) of \(c\), both signs of \(r-x\) are square
units modulo \(p^2\). Indeed either sign is a nonzero quadratic
residue modulo \(p\), and each root lifts by solving the
nondegenerate linear congruence in its next digit.

For a fixed \(e\in E\), as \(h\) runs from zero to \(T\) the
prospective position \(r+p^2(e+h)\) ranges through a square-step
progression spanning \(p^2 T\). The longer part on one side of
\(x\) has difference interval of length at least \(p^2 T/2\).
Its positive real roots range through an interval of length
at least \(p^2T/(4\sqrt N)=16p^2\). Any one of its two unit
root classes modulo \(p^2\) therefore hits a fixed positive
number of distinct positions. Each hit gives an actual
integer \(h\) in the sampling menu. Thus the probability,
for this \(e\) and this lift, of an actual square neighbour
is \(\gg 1/\sqrt N=p^{-3}\).

On the other hand, in a single permitted lift the total number
of possible square neighbours of \(x\) anywhere in \(I_N\)
is \(O(p)\), by counting at most two root classes modulo
\(p^2\) in each sign up to \(\sqrt N=p^3\). The mean over
the \(p\) independently shifted lifts is at least
\[
                  c_1 p\,D(M-T)/\sqrt N
                     \asymp D(M)/p^2 .
\]
For independent random variables in \([0,C_1p]\) the binomial
lower-tail estimate in bounded-variable form shows that
falling below half this mean has probability at most
\(\exp[-c_2D(M)/p^3]\). It follows directly by applying
the exponential Markov inequality to variables divided
by \(C_1p\). Since \(D(M)\gg p^{4\gamma}\), this probability
is smaller than any fixed inverse power of \(p\). A union
bound over all \(x\) and all the compatible \(c\)'s proves
the claimed degree bound for the same choice of shifts.
In fact the bound holds separately for every compatible
low digit \(c\).

Subadditivity gives \(D(M)-D(M-T)\le D(T)\), and uniform
amplification gives \(D(T)\ll p^{-\gamma}D(M)\).
Finally \(D(N)\gg p^{2\gamma}D(M)\) while
\(|A|\le p^{3/2}D(M)\). This proves the relative claims.

## Cost of approaching a true optimum

For a genuine legal competitor \(B\), put
\(t=|B\setminus\mathcal C|\) and \(Z=A\setminus B\).
For every new external point its genuine old neighbours
must lie in \(Z\). For distinct external points \(x,y\),
their common old neighbours number at most
\(\Lambda=p^{o(1)}\), uniformly in the two points.
On the two exterior sides, their two roots give a
factorization of \(y-x\) as a difference of squares.
Between \(x\) and \(y\) the roots represent \(y-x\)
as a sum of squares. The divisor bound, or its
sum-of-two-squares version, gives this estimate.

Choose \(d\) neighbours per exterior point. By the
[pair packing inequality](outer-pair-packing-for-low-degree-exchanges.md),
whose combinatorial step uses only the bound on common
neighbours, one obtains for \(t>0\)
\[
                        |Z|\ge
               \frac{d^2t}{d+\Lambda(t-1)}.
\]
When \(|B|\ge\delta D(N)\) for fixed \(\delta>0\),
the exact capacity of \(\mathcal C\) and the amplification
gap give \(t\gg_\delta D(N)\). This is much larger than
\(d\). The deletion cost is therefore
\(\gg d^2/\Lambda\ge p^{8\gamma-4-o(1)}\).
The same estimate can be applied separately within
each compatible low class used in the uniform neighbour
construction.

The construction requires \(\gamma>3/4\) both for
concentration of the sampled neighbour counts and for
strict polynomial suboptimality. It gives a limitation
for methods that compare among only a small exchange
radius in the full interval. A global comparison can
still discard many old points and change the coarse
modular representation.

## Finite integer fixture and verification

In \(I_{100}\) take \(p=5\), \(M=4\), \(C=\{0,2\}\).
For the allowed lifts in increasing order, fill the quotient
fibres by
\[
  (0,2),(0,2),(1,3),(1,3),(0,3),
  (0,2),(1,3),(1,3),(0,2),(0,2).
\]
Each pair attains \(D(4)=2\); the union has 20 points and
is exact within the modular region. Each of the 60
complement points has at least two distinct actual old
square neighbours. Thus no legal competitor with at most
one old deletion can improve this set anywhere in
\(I_{100}\). Nevertheless the following 22-point legal
competitor lies in \(I_{100}\):
\[
 \{0,2,5,7,10,17,24,31,37,44,50,52,55,58,63,65,70,76,
                                  82,84,87,89\}.
\]
The [finite checker](../../work/check_large_exchange_cost_square_sets.py)
verifies both sets and all the exterior degrees, and compares
900 root-window formulas to individual integer square tests.
The [Lean guard lemma](../../MathlibResearch/ExteriorExchange.lean)
checks the exact implication from many true neighbours to
confinement of every small-deletion competitor.
