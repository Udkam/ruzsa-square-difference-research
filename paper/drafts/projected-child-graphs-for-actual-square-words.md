# Projected child graphs for actual square words

The [marked-prefix selector](occupied-adic-digit-cost-for-square-root-filters.md) assigns every true integer square edge to a prime and marks its first divergent prefix. It is possible to retain more than one child at a marked prefix by keeping the actual projected edges between children.

## Weighted independent child selection

For a finite set $X$ with its uniform probability, choose a prime for each actual square edge. In each selected prime's least-significant-digit tree and at each prefix $v$, let $G_v$ have the occupied children as vertices. Join two children when they contain the endpoints of some assigned actual square edge whose first divergence is $v$. Isolated children remain available. Let $w_i$ be the conditional probabilities of the children of $v$. Define
\[
 h(G_v,w)=\inf_{s\in\operatorname{STAB}(G_v)}\left(-\sum_iw_i\log s_i\right),
\]
where $\operatorname{STAB}(G_v)$ is the convex hull of the indicator vectors of independent sets, and a zero coordinate with positive weight gives cost $+\infty$. The set $X$ has an actual square-difference-free subset of size at least
\[
                 |X|\exp\left(-\sum_v\mu(X_v)h(G_v,w)\right).        \tag{1}
\]
At each node independently sample an independent child set with inclusion probabilities $s_i$. An assigned edge has its two children separated at its marked node, so both endpoints cannot survive. A point's retention probability is the product of the corresponding $s_i$ along its paths. Jensen's inequality applied over $X$ gives (1). Choosing singleton children with probabilities $w_i$ recovers the marked-prefix cost.

A direct local estimate uses independent exponential clocks of rates $w_i$. Keep any child whose clock is earlier than the clocks of all its neighbors. The selected set is independent and its marginals give
\[
 h(G_v,w)\le\sum_iw_i\log\frac{w_i+\sum_{j\sim i}w_j}{w_i}.         \tag{2}
\]
If a vertex cover carries total child mass $\rho$, one can first choose whether to retain its complement, which is independent, or to use singleton selection within the cover. With probabilities $1-\rho$ and $\rho$, respectively, the cost is at most
\[
                  H_2(\rho)+\rho\log p                              \tag{3}
\]
in a base-$p$ tree, where $H_2$ denotes the binary Shannon entropy using natural logarithms. Thus a small amount of conflict-bearing child mass can control the cost even when all the other occupied children have large entropy. For $p=5$, each $G_v$ is a subgraph of the cycle connecting residues at distance $1$ modulo 5, since any unit square is $1$ or $4$ modulo 5. A proper subgraph is a union of paths and isolated vertices. Independently in each nontrivial component one can choose a side of its bipartition, with probabilities proportional to the conditional masses of those sides. The cost is then the sum of the binary entropies weighted by component masses, and isolated vertices cost zero. In the full cycle, a uniform cyclic translate of a fixed independent pair includes each child with probability $2/5$.

## Exact rate for selectors based on the full projected graphs

Fix a prime $p$, $P=p^{2m}$, and a nonempty digit alphabet $A\subset I_P$. For the complete $j$-block word set, use all actual square edges and only the prime $p$. Within the first block, at each of its $2m$ low-to-high base-$p$ levels use the projected conflict graph from the complete $j$-block set. Let $B_j$ be the maximum number of block letters selectable in this first-block tree under the rule that at every node the selected children form an independent set in that projected graph. It is the finite recursion with count one at each letter and, at each prefix, maximum over an independent child set of the sum of its child counts.

Let $M_j$ be the largest number of full words retained by such a selector, where the projected graphs are computed on the original complete word set before any deleting. Then exactly
\[
                      M_j=\prod_{r=1}^{j}B_r.                        \tag{4}
\]
Indeed, after a fixed first block is selected, its graph and all descendant projected graphs are those of the complete $(j-1)$-block set: subtract that common block and divide by the square $P$. Its optimal continuation count $M_{j-1}$ is independent of the chosen first block. The first-block recursion therefore has leaf weights all equal to $M_{j-1}$, and gives $M_j=B_jM_{j-1}$ in both directions.

Appending a common top block preserves every witness square edge, so the finitely many first-block projected graphs only gain edges with $j$. They eventually stabilize, as does $B_j$, to $B_*$. The exact rate of this class of selectors is therefore $\log_P B_*$. This rule can depend on the current prefix and retains an arbitrary independent child set rather than a single child. It still requires the two children of each projected conflict to be separated, even when suffix choices might remove its witnesses. Those more adaptive choices can beat (4).

As in the marked-prefix criterion, if a sequence of upper-exponent peak alphabets has $|A|\ge D(P)P^{-o(1)}$ and $\log|A|-\log B_*=o(\log P)$, then the original upper and lower exponents agree. In fact, for each fixed alphabet (4) supplies a true square-difference-free set at every word length with limiting rate $\log_P B_*$. Monotonicity fills intervening scales. No such near-peak alphabet sequence is established here.

## A real gap and an arithmetic obstruction to full carry coverage

For $p=5,P=25$, take the legal alphabet $A=\{0,2,8,10,13,15,21,23\}$. Its occupied first digits have counts $(3,1,1,3,0)$. In two complete blocks there are actual square edges projecting to each of $0$–$1$, $1$–$2$, and $2$–$3$:
\[
 (396,540,12),\qquad (377,546,13),\qquad (383,527,12),
\]
where the third entry is the integer root of the positive difference. These are all possible projected edges on those occupied digits. The next prefix level has odd $5$-adic valuation and cannot be marked. Thus $B_1=8$ and $B_j=6$ for all $j\ge2$ by taking the two nonadjacent heavy children $0,3$. The raw marked-node selector can retain at most one of the occupied first-digit children for every block except the last, so its maximum is $8\cdot3^{j-1}$, compared to $8\cdot6^{j-1}$ in (4). This example uses a legal alphabet of size 8, while $D(25)=10$.

For legal alphabets the tempting assumption that all carry residues occur is already false at every $P=5^{2m}$. In fact at least $2m$ distinct residues are necessarily missing from $(A-A)\bmod P$. Let $\pi=1+2i$ and, for $0\le t<m$, take the absolute real and imaginary parts $(a_t,b_t)$ of $5^t\pi^{2(m-t)}$. They satisfy $a_t^2+b_t^2=P$. At least one of the two coordinates of $\pi^{2(m-t)}$ is not divisible by $5$, since otherwise both Gaussian primes over 5 would divide this pure power. The sum of squares is divisible by a higher power of 5 than $5^{2t}$, so both coordinates have valuation exactly $t$. Their squares are nonzero, distinct and have valuation $2t$. As an actual difference of two letters in $I_P$, the residue $a_t^2$ could only be $a_t^2$ or $-b_t^2$, both forbidden by legality. The same holds for $b_t^2$. Different $t$ give distinct residues by their valuations. This identifies an unconditional obstruction to obtaining actual triggers through full carry coverage at this radix; the projected selector itself requires no such coverage.

The [integer checker](../../work/check_projected_child_square_words.py) verifies the exact fixture and the complementary-square residues. The capacity $D(25)=10$ is checked independently by an exact clique test.
