# Signed cycle constraints for exact net square repairs

Let $A\subset I_X$ be a genuine old extremizer, and let $U\subset I_Y\setminus A$, $Y\ge X$, be new candidate coordinates. Assume the actual positive-square conflict graph $H$ on $U$ is bipartite. This includes the union of two genuine independent donor sets. Let $G\subseteq A$ consist of the old points adjacent to at least one candidate. For a vertex cover $Z$ of $H$, define
$$
   r_A(Z)=\#\{a\in G:N_U(a)\subseteq Z\},\qquad L(Z)=|Z|-r_A(Z).
$$
The best legal set supported on $A\cup U$ has **exact** gain over $|A|$ equal to $|U|-|G|-\min_Z L(Z)$. For a fixed retained set $U\setminus Z$, keep all old points with no neighbour in that retained set. Conversely every independent subset of $A\cup U$ selects new points complementary to some vertex cover. The usual minimum cardinality cover leaves out the restored old points in this optimization. [Prior net repair identity](complete-window-optimizers-and-common-side-switches.md)

## When actual restoration has an exact cut representation

Choose a bipartition $U=P\sqcup Q$, with the option of flipping the two colours independently in each connected component of $H$. Call an old point compatible with this choice when every pair of opposite-coloured vertices in its candidate neighbourhood is an edge of $H$. An old point whose neighbourhood is one-sided is automatically compatible.

For $p\in P$, let $x_p=1$ mean deleted. For $q\in Q$, let $x_q=1$ mean retained. The cover conditions are the implications $x_q\le x_p$ on all edges, and the cardinality cost of deleting new points is
$$
                       |Q|+\sum_{p\in P}x_p-\sum_{q\in Q}x_q.
$$
For a compatible old point $a$, set
$$
  u_a=\min_{p\in P\cap N_U(a)}x_p,\qquad
  v_a=\max_{q\in Q\cap N_U(a)}x_q,
$$
with empty minimum one and empty maximum zero. Compatibility makes $u_a\ge v_a$ on all feasible covers. The exact restoration indicator is therefore $u_a-v_a$. When minimizing net cost, encode only $u_a\le x_p$ and $x_q\le v_a$ for the corresponding neighbours, with coefficients $-1,+1$ on $u_a,v_a$. Minimization chooses the two required extrema. These are linear costs with implications, so one minimum cut computes the exact net optimum when all old points are compatible. Source and sink arcs encode signed linear costs up to an additive constant and a large-capacity directed arc encodes each implication.

For a chosen orientation, one can omit the restoration terms of any $e$ exceptional old points to obtain a certified solution within $e$ of the actual maximum gain. Indeed, the corrected and true net costs of any cover differ by at most $e$, with the corrected cost the larger one. This also allows using the exact restoration terms of a large compatible majority when the entire graph does not admit compatible colours.

There is a matching necessity for **this cut representation**. If a nonadjacent opposite-coloured pair $p,q$ has a common old neighbour, fix all other donors deleted. The four feasible choices are to retain neither, only $p$, only $q$, or both. In the $x$ variables, the meet and join of the first and last choices are the two singleton choices. The sum of their net costs at neither and both minus the sum at the two singleton choices equals
$$
                       -|N_A(p)\cap N_A(q)|<0.
$$
This follows by the inclusion–exclusion formula for the actually retained donors’ old-neighbour cost. It violates the submodular inequality. In particular this loss does not cancel across the other old contributions. A cut objective, including one minimized over auxiliary variables, is submodular in the visible side variables. Thus none represents the exact objective in this orientation when such a pair exists. This obstruction concerns the specified cover variables, rather than arbitrary alternative formulations of the graph optimization.

## Colour flips, parity cycles and a quantitative error bound

To make an old point compatible, all nonadjacent pairs in its neighbourhood must have the same final colour. Opposite-coloured nonadjacent pairs inside the same connected donor component are intrinsically incompatible and their old witnesses can first be set aside. Between two different components, a pair gives one equation between their two colour-flip bits. Its right-hand side is the exclusive-or of the pair’s original colours. Make a multigraph on the donor components carrying these signed equations, retaining one edge for each distinct sign between a fixed pair of components. A compatible choice for all remaining old points exists precisely when the exclusive-or around every signed cycle is zero. The necessity follows by adding the equations, and the sufficiency by assigning signs along a spanning forest.

In the presence of cycles, satisfying a spanning forest leaves only nonforest edges that can be violated. For each violated edge drop the restoration terms of the old points witnessing that equation. If every donor component has at most $w$ vertices and the signed multigraph has cycle rank $r$, the number of omitted terms is at most
$$
       e_0+K_Y w^2r,\qquad K_Y=6\max_{1\le d\le Y}\tau(d),                \tag{1}
$$
where $e_0$ is the number of intrinsically incompatible old points. In fact a fixed distinct pair of donor coordinates has at most $K_Y$ common old square neighbours. Outside the two donor points this follows from a difference of two squares and divisors of their gap. Between them use the two-square representation bound. Each component-pair relation can be witnessed by at most $w^2$ distinct donor pairs. The cycle-rank bound can be sharpened directly by summing only the old witnesses of the actually violated signed edges. Equation (1) uses actual integer square edges and does not count repeated consistent equations as extra cycles. [Square-neighbour divisor bound](reverse-square-projections.md)

## A full-ambient envelope gain that needs the restoration term

At width 30 the actual optimum
$$
                    A=\{2,7,9,12,14,17,19,22,24,29\}
$$
has size $D(30)=10$. In width 38 take the two independent, disjoint donor sets
$$
 B=\{0,3,5,10,15,20,27,32,37\},\qquad C=\{4,31,34,36\}.
$$
Each alone gives a genuine gain of one. Their union contains 13 new points and touches nine old points. The unweighted minimum cover has size three, witnessed below and bounded by the disjoint edges $(3,4),(15,31),(36,37)$. Counting all repeat old neighbours but ignoring restoration then only guarantees 11 points.

The old point 9 has neighbour 34 across from three nonadjacent candidate neighbours $0,5,10$. Flip the isolated donor component $\{34\}$ into $B$’s colour. All old points are now compatible. The ambient graph is still genuinely nonbipartite because the old point 29 and candidates 4 and 20 form a triangle. Deleting $Z=\{4,31,36\}$ restores exactly old point 22. The net cost is therefore two, which yields 12 points, the exact capacity $D(38)$. It strictly clears the tilted threshold $10(38/30)^{3/4}$, whereas 11 does not. In particular the correction can be decisive even after shared old-neighbour repetitions were already credited in the unweighted calculation.

The exact verifier cross-checked the min-cut against direct cover enumeration on 64 sampled compatible subgraphs. On another 192 genuine donor graphs it checked two exact orientations, 190 cuts with an exceptional old-point budget, and 3,057 explicit failures of the two-variable submodular inequality.

[Exact min-cut and square-graph verification](../../work/check_signed_blocker_cuts.py)
