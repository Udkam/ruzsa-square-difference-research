# Joint release budgets on two square-fibre partitions

Let $D(n)$ be the square-difference-free capacity of $I_n=[0,n)$. Suppose $A\subseteq I_n$ has size $D(n)$ and that $D(n+h)=D(n)$ for some $h\ge0$. Use the common host $I_T$ with $T=n+h$. For coprime roots $q,r$, let its rows, columns and cells be the residue fibres modulo $q^2,r^2$ and $q^2r^2$, respectively. Two such blocks are square-separated if every pair of points from the two blocks has nonzero nonsquare absolute difference. For a pair of distinct cells, a sufficient condition is that neither sign of their label difference is a square modulo $q^2r^2$. For two rows or two columns use the corresponding modulus.

## The conditional gain of a cell and its two parent fibres

Fix any $R\subseteq A$. For a row, column or cell $F$, set
$$
V_F(R)=\{x\in F:x\text{ has no square difference with any point of }A\setminus(F\cup R)\},
\qquad g_F(R)=\alpha_\square(V_F(R))-|F\cap(A\setminus R)|,
$$
where $\alpha_\square$ denotes the capacity of a specified subset of the integer line. These gains are nonnegative. They measure the exact gain from reopening $F$ while keeping all undeleted old points outside $F$.

**Joint inequality.** For every collection $\mathcal F$ of pairwise square-separated blocks, of any of these types,
$$
                        \sum_{F\in\mathcal F}g_F(R)\le |R|.       \tag{1}
$$
Indeed, in each block use a subset attaining its conditional capacity. Together with $A\setminus(R\cup\bigcup\mathcal F)$ these subsets form a true legal set in $I_T$, of size $|A|-|R|+\sum_{F\in\mathcal F}g_F(R)$. Square separation of blocks gives disjointness and excludes all cross-block square edges. Extremality in $I_T$ bounds this size by $|A|$.

**Two projections.** For any row $P$ and pairwise square-separated cells $\mathcal C$ in that row,
$$
                         \sum_{C\in\mathcal C}g_C(R)\le g_P(R).  \tag{2}
$$
The same holds for any column. The same substitutions, keeping the other surviving points of $P$, produce a valid set in $V_P(R)$ with precisely the indicated gain. Equations (1) and (2) show that if one opens fibres hierarchically in either order, the cell gains selected in that order have sum at most $|R|$. The joint cell test in (1) also accepts collections for which neither set of parent fibres is pairwise square-separated.

At the generic exact crossings of the [quotient-square plateau theorem](metric-exact-plateaus-at-last-downcrossings.md), one may choose $q,r$ adaptively subject to $qr\le X^\tau$ on $[X,2X)$. If $0\le h\le W_X/2$, all rows have the same unconditioned capacity, all columns have the same unconditioned capacity, and all cells have the same unconditioned capacity. For a modulus $s^2$ with $s=q,r,qr$, the two possible fibre lengths in $I_T$ are $\lfloor T/s^2\rfloor$ and $\lceil T/s^2\rceil$. Each is within $h/s^2+2$ of $\lfloor n/s^2\rfloor$, so the exact grid plateau applies. The conditional gains in (1) still depend on the actual occupied points.

**Single-point consequence.** If $R=\{y\}$, each positive gain is one, and any two cells with positive gain must be compatible with a square difference modulo $q^2r^2$. Suppose $q=p^e,r=\ell^f$ with distinct primes $p,\ell\equiv1\pmod4$. The two projected label sets are cliques in the local square graphs. At a prime $p$, a clique modulo $p^{2e}$ projects to a Paley clique on the lowest digit. For each chosen lowest digit, the next digit must be fixed since an odd valuation rules out a square. Divide differences by $p^2$ to continue inductively. The number of positively gaining cells is consequently at most $\omega(P_p)^e\omega(P_\ell)^f$, where $P_p$ is the Paley graph modulo $p$. Both projected cliques include the label of $y$, since $y$ itself can be restored in its old cell. This controls single deletions and gives no additivity for a coalition.

## A polynomial gap between joint tests and the two nested orders

For $k\ge1$ take $q=5^k,r=13^k$. In one base-5 even digit, use the three row labels $(0,1,3)$, assigned to symbols $1,2,3$. Among these, the only signed square conflict modulo 5 is the pair of symbols $1,2$. In one base-13 even digit, use the three column labels $(6,0,1)$. Their only signed square conflict modulo 13 is the pair $2,3$. Set all odd digits to zero. A word in $\{1,2,3\}^k$ specifies one row, one column and their joint cell. All specified rows are distinct and all specified columns are distinct.

For any two distinct words, let $j$ be their first differing digit, starting with the least significant one. Their row difference has 5-adic valuation $2j$, and their column difference has 13-adic valuation $2j$. At each prime the square condition is decided by the corresponding unit modulo that prime. The two conflicting symbol pairs above are disjoint, so at least one coordinate rules out a square in either direction. Thus all $3^k$ specified cells are mutually square-separated.

In the row projection, the first different symbol decides adjacency by the graph $K_2\sqcup K_1$. The projected graph is the $k$-fold lexicographic product of this graph. An independent set may use at most two first-digit classes, and within each class must choose an independent set of the same type at depth $k-1$. This gives exactly $2^k$ by induction. The column projection gives the same value. Therefore, for a unit weight on each of the specified cells and zero elsewhere, the joint test has weight $3^k$, while either nested order has optimum $2^k$. Within an outer fibre there is only one cell of positive weight, so choosing inner fibres adaptively does not remove this gap.

These are statements about sufficiency of the tests on prescribed gain vectors. In particular, for $2^k\le |R|<3^k$, both nested budgets accept this vector while (1) forbids it as the gain vector of any true exact host. Choose $k=\lfloor\tau\log X/\log65\rfloor$ to ensure $qr\le X^\tau$ on the generic grid. The missed factor is then $(3/2)^k\asymp X^{\tau\log(3/2)/\log65}$. The separation persists when all three unconditioned fibre capacities are exact, with no endpoint slack.

## Two literal conditional gains at an exact interval plateau

An example with nonadditive conditional gains has $n=56,T=57,q=2,r=3$. Exact clique enumeration gives $D(56)=D(57)=15$ and an exact host
$$
A=\{0,8,13,18,21,23,28,35,40,42,45,47,50,52,55\}.
$$
Delete $R=\{28,52\}$. The cells at residues 3 and 17 modulo 36 are initially empty, and their positions in $I_{57}$ and corresponding old square neighbours are

| Cell | Position | Old square neighbours |
| --- | ---: | --- |
| 3 | 3 | $28,52$ |
| 3 | 39 | $23,35,40,55$ |
| 17 | 17 | $8,13,18,21,42$ |
| 17 | 53 | $28,52$ |

Both cells have gain one after removing both points, and neither cell has positive gain after removing either point alone. The positions $3$ and $53$ can be inserted together. The cells are square-separated because their label difference is $14$ modulo 36 and neither $14$ nor $-14$ is square modulo 4. The cells differ in both row and column labels. Thus (1) is an equality in an actual two-cell exchange, and summing the single-deletion gains would miss it. This finite example is separate from the polynomial separation of the tests.

Exact enumeration also gives common unconditioned capacities 6, 3 and 1 for the rows, columns and cells in this example. Direct valuation checks at depths $1$ through $4$ verified 3,630 pairs of diagonal cells in the polynomial-gap construction.

The new necessary inequality therefore uses the full CRT cell collection even when both one-axis conditional profiles are known. The outstanding step for the exponent problem is to force enough gain on a jointly square-separated pattern from the true extrema at two scales. The gap example identifies a family such a step can use; it does not show that true downcrossings produce that family.
