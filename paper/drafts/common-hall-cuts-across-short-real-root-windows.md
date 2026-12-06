# Common Hall cuts across short real-root windows

Let $A\subset I_N=[0,N)$ be an exact square-difference-free set and put $S=D(N)$. Fix a nonempty menu $\mathcal H\subseteq[0,H]\cap\mathbb Z$, put $T=|\mathcal H|$, and let $\Delta=D(N+H)-D(N)$. In phase $h\in\mathcal H$ let $X_h\subseteq A$ be a left cut, with shifts on the left. Thus the shifted positions $X_h+h$ have allowed edges to old labels $y\in A$ by equality or positive square distance. Write $Y_h$ for their complete old neighbourhood. It is allowed to take different cuts at each phase.

Suppose the $X_h$ are all supported in a fixed union of intervals $I_1,\ldots,I_k$ of integer diameter at most $L$. Let $J_i=I_i+[0,H]$ be the support after extension by the phase range. For $y\in A$, write $K(y)$ for the number of distinct physical positions $z\in\bigcup_i J_i$ that equal $y$ or differ from $y$ by a positive square. Let $P=\alpha_\square(\mathcal H)$ denote the capacity of the menu itself. The following is a constraint on an arbitrary proposed common target set $Y\subseteq A$:
$$
\boxed{\qquad
\Delta+\frac1T\sum_{h\in\mathcal H}|Y_h\setminus Y|
\ \ge\ \frac1T\sum_{h\in\mathcal H}|X_h|
              -\sum_{y\in Y}\min\{1,PK(y)/T\} .\qquad}             \tag{1}
$$

For an individual phase, every $Z\subseteq X_h$ has at least $|Z|-\Delta$ old neighbours. Otherwise $(Z+h)$ can join the complement of its old neighbours to give more than $D(N+H)$ points. By Hall's theorem, with $\Delta$ dummy right vertices allowed, there is a genuine matching covering at least $|X_h|-\Delta$ of the shifted left points. This argument applies to every phase, without coupling the matchings.

For a fixed physical position $z$, those phases for which $z\in X_h+h$ obey $z-h\in A$. Any two such phases differ by the difference of two old points. They therefore form a legal subset of $\mathcal H$ and have cardinality at most $P$. For a given old target $y$, sum this maximum over its $K(y)$ physical positions. This bounds the number of phases in which $y$ can be used by any matching. Summing over $y\in Y$ and charging an edge to $Y_h\setminus Y$ at most once proves (1). One can substitute the smaller bound $\min(P,|A\cap I_i|)$ for each contribution from $J_i$ when summing root positions separately over the $J_i$.

## A fixed far fraction forces actual growth or target changes

Let $Y_{\rm far}$ be the portion of $Y$ at distance at least $R>0$ from every $J_i$, and set
$$
             \theta=\min\left(1,\frac{kP}{T}
                               \left(1+\frac{L+H}{2\sqrt R}\right)\right).
$$
For each such target and each interval, the possible distances form an interval of diameter at most $L+H$ whose initial point is at least $R$. Its square roots form an interval of length at most $(L+H)/(2\sqrt R)$. This implies
$$
 \Delta+\frac1T\sum_h|Y_h\setminus Y|+|Y|-\frac1T\sum_h|X_h|
                         \ \ge\ (1-\theta)|Y_{\rm far}| .           \tag{2}
$$
On an exact plateau, if every cut is tight and has the same target set $Y$, the left side vanishes. Thus no far target can occur when $\theta<1$, even when the cuts on the left vary but have a common interval support. More generally, when $\theta=o(1)$ each far target in the shared set costs almost one unit of actual capacity gain, average target protrusion, or slack in its proposed common cardinality. For example, if every $|X_h|=u$, $|Y|=u+o(u)$, $|Y_{\rm far}|\ge cu$ for a fixed $c>0$, and the average protrusion is $o(u)$, then $D(N+H)-D(N)\ge(c-o(1))u$. This is a growth conclusion given a structural assertion about the actual cuts, and does not assert that such cuts must occur.

The same inequality applies in a square-step fibre with phase shifts $q^2h$. If the source and proposed common targets lie in one residue mod $q^2$, measure $L,H,R$ after dividing by $q^2$, take $\Delta=D(N+q^2H)-D(N)$, and keep in $Y_h$ all genuine old neighbours, including those in other fibres. Edges ending outside the nominated fibre are counted in $|Y_h\setminus Y|$. This permits its use at the true square-quotient plateaus without assuming a matching remains in a prescribed residue class. [Metric quotient-square plateaus](metric-exact-plateaus-at-last-downcrossings.md)

## Limit of changing the common phase menu

Under the interval-length restriction alone, switching from the full menu to a specially chosen subset cannot change the scale of the phase reuse factor. If $B\subset I_{H+1}$ is an exact legitimate set, average the overlap $|\mathcal H\cap(B+t)|$ over $-H\le t\le H$. Each pair of a phase and a point of $B$ occurs at exactly one translation. At least one overlap has size $TD(H+1)/(2H+1)$ or more, and that overlap is legal. Thus
$$
           \frac{T}{P}\le \frac{2H+1}{D(H+1)},
$$
while the full interval menu has ratio $(H+1)/D(H+1)$. This places the useful condition $k(1+(L+H)/(2\sqrt R))\ll T/P$ within a fixed constant of the condition for the whole phase interval. The remaining issue for the exponent is geometric: the argument needs common target mass far from all the active source windows. It imposes no comparable cost for a cut with enough targets close to one of those windows.

In the representative range $H\le N^{1-\gamma}$ and $L\ll\sqrt N$, the source itself cannot be a fixed fraction of the old extremizer when $k\ll T/P$. Here $\gamma>3/4$ is the known uniform amplification exponent. Indeed $k\ll (H+1)^{1-\gamma}$ by the menu bound and $D(H+1)\gg (H+1)^\gamma$. Hence each source has size at most $kD(L+1)\ll D(N)N^{(1-\gamma)^2-\gamma/2}$ by uniform relative amplification, with a strictly negative exponent. Passing from this cut-level growth to exponent propagation would require aggregating many cuts with a common capacity budget, or a separate argument allowing much larger support. [Uniform relative amplification](nested-interval-amplification.md)

**Finite checks.** On exact hosts below width 61, direct enumeration confirmed 1,000 joint and geometric cut estimates for varied phase menus and source cuts, and 10,860 per-target bounds on the number of phases with a real neighbour.
