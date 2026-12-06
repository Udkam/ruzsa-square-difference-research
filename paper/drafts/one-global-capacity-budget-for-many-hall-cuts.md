# One global capacity budget for many short-window Hall cuts

Let $A\subset I_N$ be an exact square-difference-free set, $S=D(N)$, $\mathcal H\subseteq[0,H]\cap\mathbb Z$ a nonempty phase menu, $T=|\mathcal H|$, $P=\alpha_\square(\mathcal H)$ and $\Delta=D(N+H)-S$. An edge between a shifted source and an old point is an equality or a true positive square difference. In each phase $h$, take disjoint source subsets $X_{1,h},\ldots,X_{k,h}$ of the *same* old extremizer $A$. Sources in group $i$ lie in a fixed union of integer intervals $I_{ij}$. Each group also has a proposed target set $Y_i\subseteq A$, fixed across phases. The target sets need not be disjoint.

Write $N_h(X_{i,h})$ for the complete old neighbourhood of $X_{i,h}+h$, and distinguish the physically distinct exceptional old positions from the possibly repeated charges across groups:
$$
E_h=\bigcup_i\left(N_h(X_{i,h})\setminus Y_i\right),\qquad
s_h=\sum_i|X_{i,h}|.
$$
For an old label $y$, let $K_i(y)$ count the distinct positions $z\in\bigcup_j(I_{ij}+[0,H])$ that equal $y$ or differ from it by a true positive square. Then
$$
\boxed{\quad
 \Delta+\frac1T\sum_h |E_h|
 \ \ge\ \frac1T\sum_h s_h
        -\sum_{y\in A}\min\left\{1,\frac PT\sum_{i:y\in Y_i}K_i(y)\right\}.
 \quad}                                                          \tag{1}
$$

For a given phase, the union of all shifted sources is legal because they are disjoint subsets of a common translate of $A$. In *one* bipartite graph on this union and the old host, Hall then gives a matching of size at least $s_h-\Delta$. In fact, if any subset of sources has $d$ fewer old neighbours than its size, its union with all old nonneighbours gives $S+d$ legal points in $I_{N+H}$. Only $\Delta$ dummy old targets are needed, regardless of the number of groups. Each matched pair ending outside its group's proposed targets uses a distinct label of $E_h$.

At a preferred matched target $y$, for any fixed group $i$ and physical root position $z$, the phases that could use $z$ are legal as a subset of $\mathcal H$, since $z-h\in A$ for every such phase. There are at most $P$ of them. Thus only the phase slots in the right-hand side of (1) can be preferred slots. The minimum by one follows because only one matched source can use $y$ in a phase, even across different groups. This permits a bound on the union of exceptional targets, without counting a repeated old label as a new budget for each group.

## Macroscopic consequence with compact far preferences

Let every group occupy at most $k_0$ source intervals of diameter at most $L$, and suppose every $y\in Y_i$ is at distance at least $R>0$ from every translated source interval for group $i$. Then $K_i(y)\le k_0(1+(L+H)/(2\sqrt R))$ by taking square roots of the possible positive-distance interval. Hence
$$
 \Delta+\frac1T\sum_h |E_h|
   \ \ge\ \frac1T\sum_h s_h
      -\frac{k_0 P}{T}\left(1+\frac{L+H}{2\sqrt R}\right)\sum_i |Y_i| .    \tag{2}
$$
This applies to an arbitrarily large number of groups. For example, on a true plateau take the full phase menu, $H=\lfloor N^\delta\rfloor$ for fixed $0<\delta\le1/2$, $L=O(\sqrt N)$, $R\ge cN$ for some fixed $c>0$, and bounded $k_0$. Then $P/T=D(H+1)/(H+1)=o(1)$ by the strict power upper bound. If the sources in total cover $S-o(S)$ points per phase and $\sum_i|Y_i|=O(S)$, (2) forces $|E_h|=S-o(S)$ on a proportion $1-o(1)$ of phases. Such an exceptional set of targets cannot stay concentrated in a fixed smaller old pool, regardless of how much the windows' individual charges overlap. Conversely if one can force a common smaller exceptional pool along with these preferences, (2) gives a genuine capacity gain of order $S$ even though each group by itself may have very few source points. [Strict power upper bound](https://hexagonmath.org/2611.00293v1) · [Metric plateaus](metric-exact-plateaus-at-last-downcrossings.md)

## Uniform obstruction to routing within short windows

On the full phase menu, there is also an estimate with no assumptions on the target sets or the physical support. Fix $L\ge0$. For each old $x$, at most $D(2L+1)$ old labels $y$ obey $|x-y|\le L$. A fixed ordered pair of such labels is permitted in at most $2\sqrt H+O(1)$ phases, since each sign restricts a square to an interval of length $H$. This includes the possible equality at one phase. Thus the mean over phases of the total number of permitted edges with old-label displacement at most $L$ is $O(SD(2L+1)/\sqrt{H+1})$.

If $D(2L+1)\le c\varepsilon^2\sqrt H$ with $c$ a small absolute constant, on at least a proportion $1-\varepsilon$ of the phases there are at most $\varepsilon S$ such edges in the complete bipartite graph. On these phases every matching of size at least $S-\Delta$ contains at least $S-\Delta-\varepsilon S$ long-displacement edges. This excludes routing internally within any partition into windows of diameter $L$, even if the partitions depend on the phase and on the old host. Since $b=\limsup\log D(L)/\log L<1$, the conclusion holds with a vanishing exceptional proportion for $L=H^{1/(2b)-\zeta}$ with any sufficiently small fixed $\zeta>0$. This is beyond the square-root spacing scale of the shifts.

The pair-incidence estimate is sharp in order before matching selection when $L=o(H)$. Restrict to phases in $[H/2,H]$. For any fixed $|x-y|\le L$, the shifted physical difference has a fixed sign for all phases, and the relevant interval contains $\asymp\sqrt H$ positive squares uniformly in the pair. Summing therefore gives $\asymp\sqrt H$ times the actual number of ordered old pairs at distance at most $L$. Improving the displacement threshold needs a matching argument or a stronger local occupancy estimate, beyond bounding every short candidate edge.

## A strict finite comparison on a genuine plateau

For the exact host $A=\{0,2,5,7,10,12,15,17,20,22\}$ one has $D(23)=D(34)=10$. Take the five consecutive two-point groups in the displayed order. Let the proposed targets of group $i$ be group $6-i$. At phase $h=1$, the numbers of exceptional old labels counted separately are $7,6,6,7,6$. Their sum is 32, whereas their union is exactly the ten old labels. At phase $h=2$, the separate sum is 16 and their union has size nine. These are differences of actual integer-root neighbourhoods on the same exact host. The finite example distinguishes the two budgets; it does not provide the cross-scale gain condition in (2).

Direct enumeration on exact hosts through width 46 corroborated 936 aggregated budget inequalities with varying phase menus, source subsets and overlapping proposed targets. It also checked 156 all-phase short-edge bounds.
