# Overlapping square-root fibres and fractional interpolation

Write $I_n=[0,n)\cap\mathbb Z$, and let $D(n)$ be its maximum size without positive square differences. Set $D(0)=0$. The two-root collision bound for coprime roots uses the capacity of a joint fibre. Here the root moduli may overlap systematically. The pattern of overlap determines the interpolation weight, and a cycle of three pairs has an exact equality condition. [The two-root estimate](two-selected-roots-and-weighted-fibre-collision.md)

## The common-fibre estimate

Take pairwise coprime integers $p_1,\ldots,p_k\ge2$ and nonempty index sets $J_i\subseteq\{1,\ldots,k\}$ whose union is all the indices. Write
\[
Q=\prod_{j=1}^k p_j,\qquad q_i=\prod_{j\in J_i}p_j,\qquad
M_i=D(\lceil N/q_i^2\rceil),\qquad m=D(\lceil N/Q^2\rceil).
\]
Fix $\lambda_i>0$ with $\sum_{i:j\in J_i}\lambda_i=1$ for every $j$, and let $\Lambda=\sum_i\lambda_i$. For a nonempty square-difference-free $E\subseteq I_N$, put $S=|E|$ and $m_i(x)=|E\cap(x+q_i^2\mathbb Z)|$. Then
\[
 \Phi(E)=\frac1S\sum_{x\in E}\prod_i \frac{m_i(x)}{M_i}
 \ \le\ \frac{m S^{\Lambda-1}}{\prod_i M_i^{\lambda_i}}.
 \tag{1}
\]
The left side averages a single centre $x$ and allows one point in each of its indicated fibres. All these points are in the same true independent set, and their fibre incidences may be dependent. The same bound holds for nonnegative weights of total mass $S$ if every indicated $q_i^2$-fibre and every $Q^2$-fibre satisfy the corresponding capacity bounds. The proof also works with any certified fibre caps in place of $M_i,m$.

For a proof, let $u=(u_1,\ldots,u_k)$ be a tuple of residues modulo $p_j^2$, and let $n(u)$ be the mass on its complete CRT fibre. Let $f_i(u_{J_i})$ denote the corresponding marginal of $n$. A quotient along a square-ratio fibre preserves the square-difference condition. Thus $0\le n(u)\le m$ and $0\le f_i\le M_i$. Also $\sum f_i=S$. Apply the counting-measure form of generalized Hölder to get
\[
\sum_u n(u)\prod_i f_i(u_{J_i})
 \le m\sum_u\prod_i f_i(u_{J_i})
 \le m\prod_i\left(\sum f_i^{1/\lambda_i}\right)^{\lambda_i}
 \le mS^\Lambda\prod_i M_i^{1-\lambda_i}.
\]
For the middle inequality, sum over one coordinate at a time. At coordinate $j$, apply Hölder to the factors whose $J_i$ contains $j$, with exponents $1/\lambda_i$. This is admissible since their reciprocals sum to one. Replace each of these factors by its $1/\lambda_i$ norm over $u_j$. Upon eliminating another coordinate, the inner sums of powers for each factor can be combined because its exponent stays $1/\lambda_i$. Divide by $S\prod_i M_i$ to get (1). [Finner, 1992](https://projecteuclid.org/euclid.aop/1176989534)

### Fixed rational positions of the middle scale

Take all $r$-subsets, $1\le r<k$, with equal $\lambda_i=1/\binom{k-1}{r-1}$, so that $\Lambda=k/r$. Choose $p_j\asymp P$ with constants depending only on fixed $k$. Put $L=\lceil N/P^{2r}\rceil$ and $U=\lceil N/P^{2k}\rceil$, assuming $N\ge P^{2k}$. By interval subdivision, $D$ at lengths within fixed constant factors differs by at most a fixed constant factor. Equation (1) gives
\[
 D(L)^{k/r}\ \ll_{k,r}\ \frac{D(U)D(N)^{k/r-1}}{\Phi(E)}.
 \tag{2}
\]
Up to bounded rounding errors, $\log L$ divides the chord from $\log U$ to $\log N$ with weight $r/k$ on $\log U$. For the three pairs $12,23,31$ take $k=3,r=2$. Then $N\asymp LP^4,\ U\asymp L/P^2$, and the middle exponent in (2) is $3/2$. The inequality holds for every choice of the three bases and every $E$. The existence of a large moment on a peak remains open.

### Relation to an asymmetric defect criterion

For fixed rational $0<w<1$, choose a sufficiently small positive rational $c$ for which the positive rationals $a=1-(1-w)c$ and $b=1+wc$ satisfy $\log a/\log b\notin\mathbb Q$. For $w=r/k$, choose a large prime $B>k$ and $c=k/B$. Then $a=(B-k+r)/B,\ b=(B+r)/B$. Both numerators are relatively prime to $B$. If $a^s b^t=1$ for positive integers $s,t$, the $B$-adic valuations of the two sides disagree.

Write $F(z)=\log D(\lfloor e^z\rfloor)$ and $G(z)=F(z)-wF(az)-(1-w)F(bz)$. The same criterion as for a symmetric chord holds. If $\int_{z_0}^\infty [G(z)]_+\,dz/z^2<\infty$, even restricted to $F(z)/z>\limsup F(z)/z-\nu$ for any fixed $\nu>0$, then the growth exponent converges. Indeed write $g(t)=e^{-t}F(e^t)$. The normalized signed defect is $g(t)-p g(t+\log a)-q g(t+\log b)$ for $p=wa,\ q=(1-w)b,\ p+q=1$. Its boundary integral has drift $p\log a+q\log b=w a\log a+(1-w)b\log b>0$ by strict convexity. The compactness and binomial translation proof of the symmetric criterion uses only positivity of this drift and incommensurability of the shifts. The same positive-part truncation establishes the upper-band statement. [Full boundary-integral and binomial argument](a-fixed-proportional-midpoint-integral-criterion.md)

To link this criterion to (2), take $w=r/k$ and $N=\lfloor e^{bz}\rfloor$. Choose $P\asymp e^{(b-1)z/(2r)}$ and $k$ coprime bases within fixed multiples of $P$. Distinct primes can be selected by repeatedly using Bertrand's postulate on disjoint dyadic intervals, for fixed $k$. Then $L\asymp e^z,\ U\asymp e^{az}$, and (2) gives
\[
[G(z)]_+\le \frac r k\log\bigl(1/\Phi(E)\bigr)+O_{k,r}(1).
\]
Hence an integrable logarithmic loss for these overlapping-root witnesses, possibly only in a fixed upper band, suffices for the original exponent. This extends the integration route to overlapping square-root coordinates. The small-root estimates for an average over all roots do not give a lower bound for this particular structured family.

### A dense residue box from a large three-cycle moment

For the three pairs, let $u=\Phi(E)>0$ and put $d_i=uM_i/6$. Repeatedly remove any nonempty current pair fibre of mass less than $d_i$ in direction $i$. One such removal eliminates original numerator at most $d_i M_j M_k f_i$ for its original pair marginal $f_i$, where $j,k$ are the other two directions. Each pair fibre can be removed at most once, and the original pair marginals sum to $S$ in each direction. Summing over directions loses at most $(u/2)S M_1 M_2 M_3$ from the numerator calculated with original marginals. Therefore the surviving actual set $E'$ has $S'\ge uS/2$ points, and every nonempty pair fibre now has mass at least $d_i$.

Let $X_j$ be the support of the $j$-th coordinate on $E'$. A nonempty fibre for the pair $\{2,3\}$ has mass at least $d_2$ in cells of mass at most $m$, so $|X_1|\ge d_2/m$. For a fixed $i\in X_1$, pick any $k$ with the pair $(k,i)$ present. Its marginal at least $d_3$ is distributed over at least $d_3/m$ distinct $j$. Each pair $(i,j)$ so obtained contributes at least $d_1$ to the mass at coordinate $i$. Thus $|X_1|\le S'm/(d_1d_3)$. Cyclically one has all six bounds
\[
\frac{d_2}{m}\le|X_1|\le\frac{S'm}{d_1d_3},\qquad
\frac{d_3}{m}\le|X_2|\le\frac{S'm}{d_1d_2},\qquad
\frac{d_1}{m}\le|X_3|\le\frac{S'm}{d_2d_3}.
\]
The proportion of total cell capacity actually occupied in the box is therefore at least
\[
\frac{S'}{m|X_1||X_2||X_3|}
\ \ge\ \frac{(d_1d_2d_3)^2}{(S')^2m^4}
\ \ge\ (u/6)^6
\left(\frac{m\sqrt S}{\sqrt{M_1M_2M_3}}\right)^{-4}.
\tag{6}
\]
Here the bracket is the upper bound for the original moment in (1). In particular, on a sequence of middle scales $L$ attaining the upper exponent $b_*$, take $P=L^{\theta+o(1)}$ for fixed $0<\theta<1/2$. The actual capacities satisfy $M_i=L^{b_*+o(1)}$, $m\le U^{b_*+o(1)}$ and $S\le N^{b_*+o(1)}$. Since $U N^{1/2}\asymp L^{3/2}$, the bracket is at most $L^{o(1)}$. If the original moment is at least $L^{-o(1)}$, then the surviving box has cell occupancy proportion at least $L^{-o(1)}$. It also has every nonempty pair fibre within a subpower factor of its actual capacity. The result concerns the actual retained points and allows missing cells. Subpower occupancy alone need not supply a complete product of polynomial side lengths.

## Equality and a finite improvement for the three-cycle

Use $J_1=\{1,2\}, J_2=\{2,3\},J_3=\{3,1\}$. With $n_{ijk}=n(i,j,k)$ and pair marginal matrices $A_{ij},B_{jk},C_{ki}$, the numerator in the proof of (1) is $T=\sum_{ijk} n_{ijk}A_{ij}B_{jk}C_{ki}$. In this case the steps of the estimate are
\[
T\le m\operatorname{tr}(ABC)\le m\|A\|_F\|B\|_F\|C\|_F
\le mS^{3/2}(M_1M_2M_3)^{1/2}.
\tag{3}
\]
In a nonempty equality case each pair matrix has rank one. To see this, $\|BC\|_F\le\|B\|_F\|C\|_F$ follows by Cauchy–Schwarz on each row of $B$ and column of $C$. Equality and nonzero norms imply that all the nonzero rows of $B$ and all the nonzero columns of $C$ are proportional to the same vector. Thus $B,C$ are rank one, and equality in $\operatorname{tr}(ABC)\le\|A\|_F\|BC\|_F$ makes $A$ rank one as well. The last inequality in (3) is tight only when every positive entry of $A,B,C$ equals $M_1,M_2,M_3$, respectively. A nonnegative rank-one matrix has Cartesian support, and the nonzero row and column labels are exactly the coordinate projections of $n$. The first inequality is tight only when $n_{ijk}=m$ on every triple where all three marginal entries are positive. These triples form the full Cartesian product of the three one-coordinate supports. Therefore equality requires this complete product with every cell exactly full. Conversely such a product with all three marginal caps attained gives equality.

More generally, let $\rho=T/[mS^{3/2}(M_1M_2M_3)^{1/2}]$. Every nonzero pair matrix $J\in\{A,B,C\}$ satisfies
\[
\frac{\|J\|_{\rm op}}{\|J\|_F}\ge\rho,\qquad
\sum_{s,t}J_{st}(M_J-J_{st})\le(1-\rho^2)M_J S,
\tag{4}
\]
where $M_J$ is its cap. For the first inequality, use $\|BC\|_F\le\|B\|_{\rm op}\|C\|_F$ and cycle the trace. For the second, each Frobenius norm is at least $\rho\sqrt{M_J S}$ because the other two normalized norms in (3) are at most one. In particular each matrix has a rank-one approximation with Frobenius error at most $\sqrt{1-\rho^2}\|J\|_F$. The estimate gives strong rigidity as $\rho$ approaches one.

For indicator weights the estimate also retains the actual capacity of some boundary layers. Suppose $N=Q^2V$ for an integer $V\ge1$, so $m=D(V)$. For each $1\le h\le V$, put $m_0=D(V-h)$. Then
\[
T\ \le\ m_0\operatorname{tr}(ABC)+D(Q^2h) M_1M_2M_3.
\tag{5}
\]
In fact each complete CRT cell has the form $r+Q^2I_V$ with $0\le r<Q^2$. The portion of $E$ it contains outside the prefix $I_{Q^2h}$ has at most $m_0$ points on division by $Q^2$. Consequently $\sum_{ijk}(n_{ijk}-m_0)_+\le |E\cap I_{Q^2h}|\le D(Q^2h)$, and (5) follows on extracting the excess in the weighted trace. Reflection gives the same upper bound using the last $h$ layers. If $V$ is a jump $D(V)>D(V-1)$, every full CRT cell contains its least representative $r$ because omitting it leaves a shorter legitimate quotient. Thus these representatives themselves form a square-difference-free subset of $I_{Q^2}$. In the equality case of (3) this implies
\[
S/m=\frac{M_1M_2M_3}{m^3}\le D(Q^2).
\]
The same implication follows directly from (5) with $h=1$ and $D(V-1)=m-1$. The endpoint control can certify a strict gap when this necessary condition fails. At high $V$ one forced layer can account for only $1/m$ of the cell capacity. Establishing a power saving would require further input.

### Finite integer checks

Use the three bases $2,3,5$, so $Q^2=900$, and take $V=6$ with $D(V)=3$, $D(V-1)=2$. In each coordinate take residues $\{0,p_j\}\bmod p_j^2$. The eight CRT representatives have no square difference modulo $900$ because a differing coordinate gives odd valuation one. Fill each cell with the quotient template $\{0,2,5\}$. The resulting 24 true integers have three pair caps all equal to six if the caps are taken from the actual marginals. The trace equals $1728$ and $T=5184$, attaining (3) with those caps.

There is also a Cartesian table with two nonzero cells at representatives $0$ and $225$, each of weight three. The table obeys its pair caps $(3,6,3)$ and has equality in (3) as a table of weights. It cannot be realized by a square-difference-free subset of $I_{5400}$, since both representatives would be required and $225=15^2$. This exhibits a restriction from the physical boundary layer even when the tabulated cell and pair sizes agree exactly with all the equality requirements.

An independent finite check exhaustively computed $D(0),\ldots,D(8)=(0,1,1,2,2,2,3,3,4)$. It verified the real 24-point layout and evaluated (3) on 256 further actual square-difference-free integer samples, 32 for each $1\le V\le8$. For each sample it checked every $1\le h\le V$ in the sharper version of (5) using the actual prefix count instead of $D(900h)$, for a total of 1,152 checks. A further 256 true-integer samples independently verified the peeling step, the bounds on the three coordinate sets and the box density in (6). These finite checks use exact integer or rational arithmetic. The logarithmic criterion and the general inequalities above have paper proofs.
