# Exact capacity plateaus at almost every downcrossing level

Let $D(n)$ be the square-difference-free capacity of $I_n=[0,n)$ and put $g(n)=\log D(n)/\log n$ for $n\ge2$. Write $a=\liminf g(n)$ and $b=\limsup g(n)$. An adjacent downcrossing of a level $\beta$ occurs at $n$ when $g(n)\ge\beta>g(n+1)$. In particular, if $H<V$, $g(H)\ge\beta>g(V)$, and $n$ is the last index in $[H,V)$ with $g(n)\ge\beta$, then $n$ is an adjacent downcrossing. The results here apply at that exact $n$.

## Level measure and true jump counts

**Lemma.** If $E\subseteq\mathbb N$ satisfies $\sum_{n\in E,\ n\ge2}1/(n\log n)<\infty$, then for Lebesgue-almost every $\beta$ only finitely many adjacent downcrossings of $\beta$ occur at positions in $E$.

Indeed, $D(n+1)-D(n)\in\{0,1\}$ and $1\le D(n)\le n$. If $D(n+1)=D(n)+1$, its logarithmic increment is at least $\log(1+1/n)$, so $g(n+1)\ge g(n)$. Otherwise the measure of the levels downcrossed at $n$ is
$$
\frac{\log D(n)\log(1+1/n)}{\log n\log(n+1)}\le\frac1{n\log(n+1)}.
$$
Apply the first Borel–Cantelli lemma. For a quantitative finite version, suppose $g(H)\ge\beta_+>\beta_->g(V)$. Each level in $[\beta_-,\beta_+]$ has a last downcrossing in $[H,V)$. The last-crossing level sets partition this interval and each is contained in the adjacent-crossing interval at its position. Thus the sum of $1/(n\log(n+1))$ over the positions that serve as last crossings is at least $\beta_+-\beta_-$.

**Grid criterion.** On each dyadic shell $[X,2X)$ prescribe a finite set of positive ratios $\mathcal M_X$ and an integer $W_X\ge1$. Assume $MX\ge2W_X+2$ for all ratios in the grid. Let $J_X(M)$ count the true jumps of $D$ at integers in $[\lfloor MX\rfloor-W_X+1,\lfloor2MX\rfloor+W_X]$. If
$$
\sum_{X\,\mathrm{dyadic}}\frac{1}{X\log X}
\sum_{M\in\mathcal M_X}(1+W_X/M)J_X(M)<\infty,
$$
then for almost every $\beta$, every sufficiently late adjacent downcrossing $n$ of $\beta$ satisfies, for all $M\in\mathcal M_X$ on its shell,
$$
D(\lfloor Mn\rfloor-W_X)=D(\lfloor Mn\rfloor+W_X).
$$
For a given jump position $j$, failure of this equality can occur only when $\lfloor Mn\rfloor$ falls between $j-W_X$ and $j+W_X-1$. The number of base integers $n$ in that preimage is at most $1+2W_X/M$. Sum over jumps and ratios, and use the lemma. The grid must be fixed independently of the level. A ratio may subsequently be selected from it based on the particular crossing or extremizer.

## Simultaneous short square ratios and exact factorization

If both the grid cardinality and the maximum of $M$ and $1/M$ over its entries are $X^{o(1)}$, the criterion holds with $W_X=\lfloor X^\delta\rfloor$ for $0<\delta<1-b$. The total possible exceptional count on a shell is $X^{b+\delta+o(1)}$. This follows by bounding $J_X(M)$ by $D(\lfloor2MX\rfloor+W_X)$ and using the definition of $b$.

Assume $1/2<b<1$, as in the known fixed-power bounds for this capacity. For the full quotient-square grid
$$
\mathcal M_X=\{q^2/r^2:1\le q,r\le Q\},\qquad Q=\lfloor X^\tau\rfloor,
$$
the criterion holds when $b+(2b+1)\tau<1$ and $b+\delta+2\tau<1$. In fact $MX\gg W_X$ uniformly. Summing over $(q,r)$ gives a bound on the exceptional count of
$$
X^{b+o(1)}\sum_{q,r\le Q}\big((q/r)^{2b}+W_X(q/r)^{2b-2}\big)
\ll X^{b+o(1)}(Q^{2b+1}+W_XQ^2).
$$
Here the first sum is $O(Q^{2b+1})$ because $2b>1$, and the second unweighted sum is $O(Q^2)$ because $-1<2b-2<0$. The use of $D(Y)\le Y^{b+o(1)}$ is uniform over the polynomial image range $Y\asymp Xq^2/r^2$. [Lower bound](https://hexagonmath.org/2610.00151v1) · [Upper bound](https://hexagonmath.org/2611.00293v1)

If moreover $2\tau<\delta$, we obtain the simultaneous identities
$$
D(q^2\lfloor n/r^2\rfloor)
=D(\lfloor nq^2/r^2\rfloor)
=D(\lceil nq^2/r^2\rceil)
=D(q^2\lceil n/r^2\rceil).
$$
All displayed arguments lie within $q^2$ of $\lfloor nq^2/r^2\rfloor$, and $q^2\le W_X$ for large $X$. For example, one can take $0<\tau<(1-b)/4$ and $2\tau<\delta<1-b-2\tau$. Thus both possible lengths of the residue fibres of $I_{nq^2}$ stepped by $r^2$ have the same capacity, and the capacity also agrees with the quoted rounded widths obtained in the reverse order of the two operations.

The metric condition also forbids some proposed exact normalizations. For any fixed $\rho>0$, the number of positions in $[X,2X)$ within $\sqrt n/(\log n)^\rho$ of an integer square is $O(X/ (\log X)^\rho)$. The corresponding dyadic metric sum converges. Hence almost every level has all sufficiently late adjacent downcrossings outside this neighbourhood of the squares. If $a<b$, one may take countably many fixed grids and bands of parameters and still choose levels in any nonempty open subinterval of $(a,b)$ that meet every resulting almost-everywhere condition.

## Two short square progressions force many distinct square interactions

**Proposition.** Suppose $D(n+W)=D(n)$ with $W\le n$, and let $A\subseteq I_n$ have size $S=D(n)$. For $1\le t\le\lfloor\sqrt W/9\rfloor$, compare the translates $A+49t^2$ and $A+81t^2$. At each $t$ there is a perfect matching of these translates using equality or square differences, with at least $S/2$ edges of positive square difference. Over all $t$ the matchings exhibit at least
$$
S\lfloor\sqrt W/9\rfloor\, n^{-o(1)}
$$
distinct ordered pairs of original labels, with an absolute constant understood. For late generic downcrossings the main plateau provides $W=\lfloor X^\delta\rfloor$ for every fixed $0<\delta<1-b$.

Both translates lie in $I_{n+W}$ and are legal. In the bipartite graph of equality or square conflicts they satisfy Hall's condition. Otherwise a left subset with a smaller right neighbourhood can be joined to its right nonneighbours to form a legal set larger than $S$. At a shared physical point, equality is the only possible edge because both translates are legal, so every shared point is forced to be an equality edge in any matching. Such points are counted by the ordered consecutive pairs of $A$ at step $32t^2$. The runs of $A$ at this step have length at most two since twice the step is the square $(8t)^2$. Thus at most $S/2$ matched edges are equality edges.

Write $d=y-x$ for an ordered pair of original labels of a proper square edge. Its condition is $|d+32t^2|=u^2$ with $u>0$. The case $d=0$ is impossible. In the positive-sign case, $u+4t\sqrt2$ has norm $d$ in $\mathbb Q(\sqrt2)$. Both real embeddings have absolute value $O(\sqrt n)$ and the first consequently has absolute value $\gg n^{-1/2}$. The number of ideals of norm $|d|$ is at most the divisor count $\tau(|d|)$ by ideal factorization and the quadratic splitting possibilities. Each principal ideal has $O(\log n)$ generators in the first-embedding range, using the unit group $\{\pm(1+\sqrt2)^k:k\in\mathbb Z\}$. In the negative-sign case the same ideal count applies to $u+4t\sqrt{-2}$, whose norm is $-d$, and the unit group is finite. The bound is uniform because $0<|d|<n$, so any fixed ordered pair contributes at most $n^{o(1)}$ times. Summing the $S/2$ proper edges per $t$ proves the claim. [Quadratic ideals and units](https://www.maths.dur.ac.uk/users/jack.g.shotton/Teaching/number-theory/notes.html)

The exact capacity identities remove endpoint slack for simultaneous short square coordinate operations. The matching count gives a further constraint on the occupied labels at the actual crossing. The count can be spread across many different labels for different $t$, so it does not yet force a common improvement across fibres or contradict a last downcrossing.

**Finite checks.** Exact clique enumeration through width 76 found 55 adjacent crossing positions and confirmed the measure bound at each. It also confirmed the jump-count bound in 41 rational-ratio shells. As a small analogue of the two-translate matching, $D(23)=D(34)=10$. The unique extremizer in $I_{23}$, translated by the square starts 1 and 9, gives three forced equality edges and seven proper square edges in a perfect matching. The gap 8 of these starts also has squarefree part 2.
