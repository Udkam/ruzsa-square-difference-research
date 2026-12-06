# Square-tangent linearization of actual near-square tables

Let $D(N)$ be the square-difference-free capacity of $I_N$. A near-square edge $x<y$ in an old square-difference-free host $A\subset I_N$ has a specified positive root $r$ and residual $e_{xy}=y-x-r^2$ with $|e_{xy}|\le H$. The following linearization is simultaneous for all kept edges in a physical box. It uses an actual square as the quotient modulus.

## One common phase cut per box

Suppose all roots in a specified bipartite edge set have the form $r=R+k$, $|k|\le K$. Let $M$ be the perfect square closest to $2R$, and let $v=2R-M$. Then $|v|=O(\sqrt R)$. For each edge,
\[
 y-R^2-x=Mk+\delta_{xy},\qquad
 \delta_{xy}=e_{xy}+vk+k^2,
 \quad |\delta_{xy}|\le\Lambda:=H+|v|K+K^2.
\]
Assume $\Lambda<M$. Choose one real $s$ uniformly in $[0,M)$ and write
\[
 a_x=\left\lfloor\frac{x-s}{M}\right\rfloor,\qquad
 b_y=\left\lfloor\frac{y-R^2-s}{M}\right\rfloor.
\]
For a particular edge, the chance that $b_y-a_x\ne k$ is exactly $|\delta_{xy}|/M$. This is the chance that the common phase cut separates two phases a circular signed distance $\delta_{xy}$ apart. By averaging, one cut retains at least a $1-\Lambda/M$ fraction of the edges with $k=b_y-a_x$ simultaneously. The averaging argument also applies to nonnegative edge weights.

Write
\[
 C_y=y-R^2-2Rb_y-b_y^2,\qquad C_x=x-2Ra_x+a_x^2.
\]
Every retained edge now satisfies the exact integer identity
\[
                         e_{xy}=C_y-C_x+2a_x b_y.                    \tag{1}
\]
This is a single consistent model across the retained graph. Its constraints on complete tables come from taking differences on actual shared edges. In any complete table,
\[
 e_{ij}-e_{i0}-e_{0j}+e_{00}=2(a_i-a_0)(b_j-b_0).                  \tag{2}
\]
In particular, for three points on each side the $2\times2$ double-centered residual matrix has determinant zero. If both pairs of coordinate differences are nonzero, that matrix has rank exactly one. Also, the genuine old labels in any fixed residue class modulo $M$ compress to a square-difference-free set because $M$ is itself a square. In a box of width $L$, every such residue class therefore has at most $D(\lceil L/M\rceil)$ labels.

Given one vertex and a fixed opposite **quotient coordinate** $a$ or $b$, the retained root is fixed by $r=R+b-a$. Its partners lie in a true interval of at most $2H+1$ positions. Consequently each opposing quotient coordinate contributes at most $D(\lfloor2H\rfloor+1)$ neighbours, regardless of local residue occupancy.

## A curved complete table occurs in an unchanged exact peak host

Let $3/4<b=\limsup\log D(N)/\log N<1$ and take any peak sequence with $S=D(N)=N^{b+o(1)}$. At each sufficiently large width on the sequence, keep any unmodified exact extremizer $A$. The [long near-square transport estimate](near-square-pair-transport-across-square-quotients.md) for $q=1$, with $H=N^{12/25}$ and a sufficiently small fixed linear root cutoff, supplies $\gg pS^2$ distinct edges with $r\asymp\sqrt N$, where $p=H/\sqrt N=N^{-1/50}$. Its error condition holds since $H^{3/2}/D(H)\ge N^{(12/25)(3/2-b)-o(1)}\gg N/S$. The root cutoff can be chosen a sufficiently small fixed multiple of $N$ in the squared-root variable, by the uniform relative capacity bound in that result.

Partition both copies of the host into consecutive boxes of width $L=\lceil N^{37/50}\rceil$. Within any box pair that has long edges choose $R$ to be one of its roots. All roots there differ by $K=O(L/\sqrt N+1)=O(N^{6/25})$, by subtracting their squares and using $|e|\le H$. The square-tangent cut of the preceding section has $\Lambda/M=O(N^{-1/100})$. Apply it separately in each box pair before counting. The remaining edge count is still $\gg pS^2$.

There are $O(N/L)$ boxes on either side. The boxes with fewer than $c pSL/N$ labels contain altogether at most $O(c pS)$ labels. All edges incident with those boxes, even counted against the entire opposite host, therefore number at most $O(c pS^2)$. Choose $c$ sufficiently small and discard those boxes. The total of the products of the two side sizes over all box pairs is at most $S^2$. Some remaining box pair thus has edge density $\gg p$ and side sizes $n_x,n_y\gg pSL/N=N^{b-7/25+o(1)}$.

Put $U=\lfloor N^{9/100}\rfloor$ and $V=\lfloor N^{1/20}\rfloor$. Among the neighbours of any fixed right vertex, a given left quotient coordinate excludes at most $(2U+1)D(\lfloor2H\rfloor+1)$ other neighbours at quotient distance at most $U$. Here
\[
 (U+1)D(\lfloor2H\rfloor+1)=o(p n_x),\qquad
 (V+1)D(\lfloor2H\rfloor+1)=o(p^3 n_y).
\]
Indeed the two exponent gaps are each at least $13b/25-39/100>0$. Restrict to right vertices with degree at least a sufficiently small constant times $p n_x$. They contain a fixed fraction of all edges, and the sum of cubes of their degrees is $\gg n_y p^3 n_x^3$. For each such vertex, ordered triples with a forbidden left separation account for at most a vanishing fraction of its degree cubed. Grouping the remaining ordered triples by the left labels yields one triple of left quotient separation greater than $U$ that has $\gg p^3n_y$ common neighbours on the right. Greedily choose three right neighbours of quotient separation greater than $V$ using the second inequality.

We obtain a genuine $K_{3,3}$ of long near-square edges on six distinct old points in $A$. If the row and column labels are ordered by their quotient coordinates, all four mixed residual entries in (2) are positive and each is $\gg N^{7/50}$. They form a rank-one table. There is also a physical rigidity bound. Applying (2) to the extreme left and right labels gives
\[
             (\max x_i-\min x_i)(\max y_j-\min y_j)\ll NH.
\]
Indeed $2(a_2-a_0)(b_2-b_0)\le4H$, and the actual spans are at most $M(a_2-a_0+1)$ and $M(b_2-b_0+1)$. The quotient spacings above absorb the added ones and $M^2\asymp N$. The same upper bound applies to any rectangle in the retained graph whose two quotient coordinates differ on each side.

This reduces further restrictions on long near-square configurations in short physical boxes to incidence between actual discretized points and strips around the lines in (1), with the true short-scale capacity in both residue and quotient coordinates. The present estimates do not force spans whose product exceeds $NH$. A stronger occupied-strip incidence upper bound would be needed for an exponent comparison by this route.

## Exact finite fixture

In the [exact host of width 95 and size 23](signed-square-sums-and-diagonals-in-reflection-cycles.md), take $x=(2,12,22)$, $y=(29,36,49)$, $R=4$, $M=9$, and $s=0$. The genuine nearest-square root table is
\[
 \begin{pmatrix}5&6&7\\4&5&6\\3&4&5\end{pmatrix},
 \qquad
 (e_{ij})=\begin{pmatrix} 2&-2&-2\\1&-1&1\\-2&-2&2\end{pmatrix}.
\]
The four mixed entries are $(2,4;4,8)$. All nine residuals are nonzero. The [integer checker](../../work/check_square_tangent_near_square_tables.py) verifies the true host capacity and the common phase-cut probability on exact integer configurations.
