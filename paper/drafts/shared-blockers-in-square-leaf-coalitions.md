# Shared old blockers of released square neighbours

Write \(I_N=[0,N)\cap\mathbb Z\) and let \(D(N)\) be the largest size of a subset of \(I_N\) with no positive square difference. Let \(A\subset I_N\) attain \(S=D(N)\), and let \(L\) be any set of distinct candidate leaves outside \(A\) in an interval of length \(B\ge2\) containing \(I_N\). For \(y\in L\), let \(B_y\) be the set of its square neighbours in \(A\). We assume \(B_y\ne\varnothing\). Leaves extracted from the [private stars of signed translates](disjoint-square-stars-from-antipodal-translates.md) satisfy these hypotheses. Set \(K=6\max_{1\le d<B}\tau(d)\) and \(\Delta=D(B)-S\). Two distinct physical sites have at most \(K\) common square neighbours in the ambient interval.

For a coalition \(X\subseteq A\) put \(t=|X|\) and \(F_X=\{y\in L:B_y\subseteq X\}\). An independent subset \(J\) of \(F_X\) can replace all its actual blockers, which gives
\[
 |J|\le \left|\bigcup_{y\in J}B_y\right|+\Delta\le t+\Delta.\tag{1}
\]
Edges on candidate leaves always mean positive square differences.

## A bound through the blocker sets

Assume \(F_X\ne\varnothing\). Let \(\tau^*\) be the minimum of \(\sum_{x\in X}w_x\) over nonnegative old-label weights with \(\sum_{x\in B_z}w_x\ge1\) for every \(z\in F_X\). Then
\[
 |F_X|\ll (t+\Delta)\frac{K\tau^*}{1+\log\tau^*}.\tag{2}
\]
Indeed, for \(y\in F_X\) its number of leaf neighbours satisfies
\[
 |N_{F_X}(y)|\le\sum_{z\in N_{F_X}(y)}\sum_{x\in B_z}w_x
 =\sum_{x\in X}w_x|N_{F_X}(y)\cap N(x)|\le K\tau^*.
\]
The last two sites are distinct since one is a leaf and the other an old label. The leaf graph thus has maximum degree at most \(d=\lceil K\tau^*\rceil\), and a neighbourhood spans at most \(Kd/2\) edges by the same common-neighbour bound on two leaves. For \(\tau^*\ge2\), apply the sparse-neighbourhood colouring theorem with \(f=2d/K\). For \(1\le\tau^*<2\), greedy colouring gives the same order of magnitude. A colour class has size at most \(t+\Delta\) by (1), proving (2). [Alon, Krivelevich and Sudakov, Theorem 1.1](https://people.math.ethz.ch/~sudakovb/sparse.pdf#page=2)

Taking \(w_x=1\) recovers the quadratic coalition estimate with an extra denominator of order \(1+\log t\). For a subfamily in which each leaf has at least \(b\ge1\) old neighbours, \(w_x=1/b\) yields the same estimate with \(t/b\) in place of \(\tau^*\). The actual fractional transversal may be smaller when the same old labels block many leaves.

## An elementary bound for leaves with two actual blockers

Let \(F_{X,2}=\{y\in F_X:|B_y|=2\}\). Then
\[
 |F_{X,2}|\ll K^{3/2}(\Delta+1)^{1/2}t^{3/2}.\tag{3}
\]
Here is a short proof using only wedge counts. Keep one representative leaf for each distinct old blocker pair, forming a simple graph on \(X\) with \(e\) represented pairs. Each pair has at most \(K\) leaves. An old wedge \(a,u,b\) is clean if the two representative leaves of \(au,ub\) have no square difference. At each middle vertex \(u\), the representative of an incident edge conflicts with at most \(K\) other representatives incident to \(u\). These other representatives are common square neighbours of \(u\) and the given leaf. Hence there are at most \(Ke\) wedges that are not clean.

Fix the distinct end vertices \(a,b\). Every clean wedge gives a pair of independent leaves on the three blockers \(a,u,b\). These pairs for different \(u\) are disjoint. Any leaf in a pair conflicts with at most \(2K\) leaves in the other pairs, as all these leaves neighbour \(a\) or \(b\). The graph of conflicts between pairs therefore has maximum degree at most \(4K\). If there were more than \((\Delta+2)(4K+1)\) pairs, greedy colouring would select \(r=\Delta+3\) mutually compatible ones. They would give \(2r\) independent leaves on \(r+2\) actual blockers, violating (1). Summing over end pairs proves
\[
 2e^2/t-e\le \sum_{u\in X}\binom{\deg(u)}2
 \le Ke+\binom t2(\Delta+2)(4K+1).
\]
This gives \(e\ll Kt+\sqrt{K(\Delta+1)}t^{3/2}\). When \(K\le(\Delta+1)t\) the second term absorbs the first. Otherwise the trivial bound \(e\le t^2/2\) is already at most the second term. Multiplying by the multiplicity bound \(K\) proves (3).

On a true plateau, the leaves with exactly one actual blocker are at most \((K+1)t\). Those blocked by the same old site form a clique by (1) and have maximum internal degree \(K\). Thus the linear and \(t^{3/2}\) estimates work separately for blocker counts one and two. Leaves with three or more blockers can incur extra deletions even when they are selected from clean wedges on their two chosen labels. This proof uses the entire blocker sets.

## Exact plateau obstruction to a common fractional assignment

A stronger possible argument would map each leaf to one of its old blockers and allow each old label to receive only a clique of mutually conflicting leaves. A fractional form permits each old blocker a unit total weight of cliques in its own neighbourhood and asks that every leaf be covered to weight at least one. Both versions fail even for private leaves extracted from a perfect labelled matching at a true plateau.

At \(D(27)=D(31)=10\), take the unedited exact host
\[
 A=\{0,3,6,8,11,13,18,21,23,26\}.
\]
At shift \(h=2\), a perfect labelled matching on \(A,A+2\) in old-label coordinates is
\[
(0,23),(18,0),(3,26),(8,6),(6,3),(13,11),(26,8),(11,13),(23,21),(21,18).
\]
It has seven positive edges and three collisions. Since \(A-2\) and \(A+2\) are disjoint, the positive edges give 14 distinct private leaves. Take \(X=A\setminus\{26\}\). Eleven leaves are released, and the graph on those leaves has independence number 6 by the finite check. Among them take the following ten leaves \(Q\), with all their actual blocker lists.

| Leaf | Old blockers |
| --- | --- |
| \(-2\) | \(23\) |
| \(2\) | \(3,6,11,18\) |
| \(4\) | \(0,3,8,13\) |
| \(5\) | \(6,21\) |
| \(9\) | \(0,8,13,18\) |
| \(15\) | \(6,11\) |
| \(16\) | \(0\) |
| \(20\) | \(11,21\) |
| \(24\) | \(8,23\) |
| \(28\) | \(3\) |

For each fixed blocker, its neighbours in \(Q\) form an independent set. Every clique covered by that blocker thus contributes at most one unit to \(Q\). The nine blockers together cannot cover weight ten. In contrast every independent subset of \(Q\) obeys (1) with \(\Delta=0\), so all independence-restricted Hall tests pass. For instance \(-2\) and \(2\) genuinely conflict and have disjoint blocker sets, an interaction absent from the proposed assignment.

The same data give an exact three-for-three replacement. The independent leaves \(5,15,20\) have respective blocker pairs \(\{6,21\},\{6,11\},\{11,21\}\). They replace the three old points \(6,11,21\). Every nonempty proper subset of these three leaves has more blockers than leaves, so no smaller subset of this switch is tight. This is a blocker triangle whose representatives are all independent, consistent with the surplus condition in the wedge argument.

## An abstract obstruction to a power bound from codegrees alone

Without square geometry, a graph can have an exact independent set of size \(t\), \(t^{2-o(1)}\) distinct released leaves, and all pair codegrees \(t^{o(1)}\). Take \(n\) leaves and \(t=\lceil C\sqrt n\log n\rceil\) old vertices, with \(C\) a sufficiently large constant. Give every leaf-leaf and leaf-old pair an independent edge of probability \(p=n^{-1/2}\), and give the old vertices no internal edges.

With probability tending to one, the leaf graph has independence number at most \(\lfloor t/2\rfloor\). The first-moment bound at size \(k=\lfloor t/2\rfloor\) is \(\binom nk(1-p)^{k(k-1)/2}=o(1)\). For every \(k\le t/2\), failure of any \(k\) leaves to have at least \(k\) old neighbours has probability at most \(\binom nk\binom t{k-1}(1-p)^{k(t-k+1)}\le n^{(2-C/2)k}\). Summing gives the required expansion simultaneously. Any independent set using \(k\) leaves excludes at least \(k\) old neighbours, so the whole graph has independence number exactly \(t\). All pair codegrees have a binomial upper tail of mean at most 2, so a union bound gives maximum codegree \(O(\log n/\log\log n)\).

One can assign each leaf to one old blocker to obtain disjoint stars, each of order \(n/t\). Conditional on every leaf having a blocker, choose one of its blockers uniformly. The choices for different leaves are independent and each is uniform on the old vertices by symmetry. Concentration and a union bound give the stated sizes with probability tending to one. The event is compatible with the preceding conclusions, all of which hold with probability tending to one. For the full old coalition all \(n\) leaves are released. This example has no specified integer square realization. It shows why the quadratic power cannot be improved for general blocker multiplicities using only disjoint leaf assignments, maximal independence and bounded pair codegrees.
