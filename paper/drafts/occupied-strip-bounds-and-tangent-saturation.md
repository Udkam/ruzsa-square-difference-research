# Occupied strip bounds and complete tangent tables near exact extrema

After a [common phase cut](square-tangent-linearization-of-near-square-tables.md), fix a tangent box where each retained long near-square edge satisfies
\[
 e_{xy}=C_y-C_x+2a_xb_y,\qquad |e_{xy}|\le H,
\]
and $M$ is the square modulus defining the integer quotient coordinates $a_x,b_y$. Write $m,n$ for the numbers of old labels on the two sides, $E$ for the number of retained edges, and for $T\ge0$ put
\[
 F(T)=\min\bigl((2\lceil T\rceil+1)D(\lfloor2H\rfloor+1),\
                D(M(2\lceil T\rceil+1))\bigr).
\]
Both terms are actual square-difference-free capacities within shorter windows of the same host.

## A bound using short windows on both sides of the incidence count

For any $T\ge1$,
\[
           E\ll m F(T)+n\sqrt{m F(1+H/T)},                         \tag{1}
\]
and the transposed bound also holds. For a given edge $xy$, the number of neighbours $y'$ of $x$ with $|b_{y'}-b_y|\le T$ is at most $F(T)$. Indeed, fixing the quotient coordinate fixes the root, hence restricts $y'$ to at most $\lfloor2H\rfloor+1$ consecutive positions. Alternatively the permitted quotient coordinates occupy one consecutive physical window of width $M(2\lceil T\rceil+1)$.

For a pair of targets $y,y'$ at quotient separation $d=|b_{y'}-b_y|>T$, each common origin satisfies
\[
              |C_{y'}-C_y+2a_x(b_{y'}-b_y)|\le 2H.
\]
Its possible quotient coordinates lie in an interval of length $2H/d$. Each such coordinate contributes at most $D(\lfloor2H\rfloor+1)$ origins by fixing the target $y$. The physical window containing all those coordinates gives the second bound in $F(1+H/T)$. Thus the ordered wedges satisfy $\sum_x\deg(x)^2\le E F(T)+n^2F(1+H/T)$, and Cauchy--Schwarz proves (1). Keeping the actual quotient-gap distribution gives the more precise estimate
\[
 \frac{E^2}{m}\le E F(T)+\sum_{\substack{y,y'\\|b_y-b_{y'}|>T}}F\left(1+\frac{H}{|b_y-b_{y'}|}\right).
\]

For comparison at the tangent-box parameters $H=N^{12/25}$, $M\asymp N^{1/2}$ and $m,n=N^{b-13/50+o(1)}$, the global near-square lower bound suggests scale $N^{-1/50}mn$ in a box of these occupancies. Inserting only $D(N^u)\le N^{bu+o(1)}$ into (1) cannot improve on that scale for any choice of $T$. The two costs would have to have exponents strictly less than $b-7/25$ and $b-3/10$, respectively. One of $T$ and $H/T$ is at least $N^{6/25}$, and at this argument the exponent in the peak-envelope estimate for $F$ is already
\[
 \min\{6/25+(12/25)b,(37/50)b\}>b-7/25\quad(b<1).
\]
This comparison identifies the needed improvement on the occupancy of compatible-origin strips. It concerns the use of the peak-envelope bound and makes no assertion that every real box attains either of the two estimates in (1).

## Complete thick incidence near any prescribed extremizer

Fix $0<\theta<1/2$ and set $H=N^\theta$. Put $\Pi=42025$ and $\sigma=\log_\Pi(2460)=0.7334117970\ldots$. The [Lean-verified separated alphabet](../../MathlibResearch/Transfer205.lean) has 2460 digits in $I_\Pi$ whose distinct differences are never squares modulo $\Pi$. Its $j$-letter words form a separated set modulo $\Pi^j$. To see this, use the first differing digit. Any square congruence must first have its root divisible by $205$ to the depth of the common initial digits. After dividing out the common square power, the first unequal digit violates the original separation.

Let $G$ be the largest product of an initial segment of the odd primes excluding 3 that is at most $\log N$. Then $G\to\infty$ and $\omega(G)\to\infty$. Take the largest
\[
 M=36G^2\Pi^j\le\sqrt N/2,
 \qquad R=M/2,
\]
with $j\ge0$. This is a square and $M\asymp\sqrt N$. Take the largest $k$ such that $9G^2\Pi^k\le H/20$. For large $N$ we have $0\le k\le j$. Let $F$ be the separated $k$-letter alphabet multiplied by $9G^2$. Then
\[
           F\subset [0,H/20),\qquad |F|=2460^k=N^{\theta\sigma-o(1)}.
\]
Its distinct differences are nonsquares modulo $M$. In fact, a square congruent to a fine difference must have its root divisible by $3G$. Divide the congruence by $9G^2$ and reduce modulo $\Pi^k$ to contradict separation.

Let $V=\lfloor M/20\rfloor$ and let $B$ be any exact square-difference-free set in $I_V$. Choose $\vartheta\in[H/2,H/2+3G^2]$ satisfying $\vartheta\equiv0\pmod{G^2}$ and $\vartheta\equiv2\pmod3$. For a common translate $z\in I_G$ plant the two sets
\[
 X=z+MB+F,\qquad Y=z+R^2+MB+\vartheta+F.                        \tag{2}
\]
Their physical locations are disjoint and contained in $I_N$: the low set is below $M^2/20+o(M^2)$, while the high set begins at $R^2=M^2/4$ up to $o(M^2)$ and ends below $M^2/3$. Within either role, distinct fine digits exclude a square modulo $M$. For equal fine digits, square dilation reduces legality to the coarse extremizer. Every positive cross-role difference is $2\bmod3$, so the union is legal even between nonadjacent coarse blocks. The two roles all share the residue $z$ modulo $G$.

Put $K=\lfloor\sqrt H/4\rfloor$. Whenever $a,b\in B$ belong to the same consecutive coarse block of width $K$, every pair of points with these labels in (2) has the genuine positive root $R+b-a$ as its unique near-square witness. Its signed residual is
\[
                 \vartheta+f'-f-(b-a)^2\in[H/3,3H/4]
\]
for sufficiently large $N$. Since $H=o(M)$, there is only one possible long square within $H$ of that distance. Taking the common phase cut $s=z$ yields precisely the intended quotient labels; the complete table requires no rejected edges. The total number of these actual near-square edges across disjoint matched coarse blocks is at least
\[
                |F|^2\sum_J |B\cap J|^2
                \ge \frac{|F|^2D(V)^2}{\lceil V/K\rceil}.          \tag{3}
\]
Alternatively take $B$ to be an exact extremizer in $I_K$ in (2). This gives one complete balanced local table with $D(K)|F|$ old labels on each side, both in boxes of width $O(M\sqrt H)$. At $H=N^{12/25}$, its side size is at least $N^{0.53395-o(1)}$ by the [whole-scale amplification exponent](nested-interval-amplification.md) $\gamma>0.758$. The table is complete at a side size larger than the averaged physical-box occupancy of peaks with $b<0.79395$ at this same box width.

For planting near any prescribed exact $A_0\subset I_N$, flag every $x\in A_0$ whose difference $x-z$ is a signed square residue modulo $G$, including zero. For a uniform $z$, the flag probability is at most $2\prod_{p\mid G}(p+1)/(2p)=o(1)$. Choose a translate minimizing the flagged count, remove the flagged old points, and adjoin (2). All actual conflicts and equalities between old and planted points would have been flagged, so the combined host is legitimate. The relative amplification inequality gives $D(V)\ll N^{-\gamma/2}D(N)$ uniformly, hence $D(V)|F|=o(D(N))$ because $\theta\sigma<\gamma/2$. Thus both the single-box and multiple-box constructions use $o(D(N))$ edits for every sufficiently large $N$ and every prescribed exact $A_0$.

These tables attain full incidence density at the stated cardinalities with actual integer differences, exact coarse templates, and the square tangent quotient from (1). They rule out a power-saving upper bound based only on ordinary local side masses in this regime, if that upper bound is supposed to hold for all hosts arbitrarily close to a prescribed extremizer. The complete tables occupy chosen boxes and do not saturate the global near-square edge supply on an unedited exact host.

The [integer fixture](../../work/check_occupied_strip_tangent_saturation.py) verifies (2) using a smaller separated alphabet and an exact coarse host. It checks every actual positive difference, the distinct witnesses in the coarse blocks, the pairwise strip intersections, and the signed-square protector count.
