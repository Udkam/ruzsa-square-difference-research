# Two-blocker square replacements from short random-walk bridges

Let \(I_B=[0,B)\cap\mathbb Z\) and let \(A\subset I_B\) be square-difference-free, with \(S=|A|\ge1\) and deficit \(b=D(B)-S\). For \(y\in I_B\setminus A\), let \(\Gamma_A(y)\) be the set of points of \(A\) at positive square distance from \(y\). Set \(K_B=1+6\max_{1\le d<B}\tau(d)\) for \(B\ge2\).

**Theorem.** For any \(X\subseteq A\), writing \(t=|X|\), the number of exterior sites with exactly two old neighbours, both in \(X\), is
\[
O\bigl(t K_B^2 (b+3)(\log(2+t))^6\bigr).
\tag{1}
\]
The same bound for exactly one old neighbour follows with \(O(tK_B(b+1))\) in place of (1). In particular, for an exact \(A\) in \(I_B\), the total number of exterior sites with at most two old neighbours is \(S B^{o(1)}\).

## A graph lemma with a local restriction on incompatible edges

Let \(G\) be a finite simple undirected graph on \(n\ge2\) vertices. Suppose edges have a symmetric incompatibility relation containing equality, and for each edge \(e\) and every vertex \(z\), at most \(k\ge1\) edges incident to \(z\) are incompatible with \(e\). For any integer \(r\ge3\), if the average degree of \(G\) is larger than
\[
C\, k r(\log(2+n))^6
\tag{2}
\]
for a sufficiently large absolute constant \(C\), then \(G\) has \(r\) paths between the same distinct endpoints. The paths share only these two endpoints, and all their edges are pairwise distinct and compatible.

**Extracting a moderately mixing graph.** Start with \(m\) edges and average degree \(d=2m/n\). Within each evolving component, remove vertices of degree below \(d/8\) and split across any nontrivial cut with at most \(\phi\) times the smaller volume in crossing edges, for \(\phi=c/\log(2+n)\) with small absolute \(c>0\). Volume is the sum of current degrees on the indicated side. A split is performed by deleting the crossing edges. Charge its cost to the smaller-volume side according to current degrees there. Whenever a vertex is charged, its new component has at most half of its previous component's volume. Volumes cannot grow at other steps. Thus a vertex pays at most \(O(\log(2+n))\) times while its current degree is positive, each time at most \(\phi\) times its initial degree. The sum of cut-edge losses is at most \(m/4\) if \(c\) is sufficiently small. The vertex removals delete at most \(nd/8=m/4\) further edges. Some surviving component therefore has minimum degree \(\delta\ge d/8\) and conductance at least \(\phi\) in the volume convention above.

On that component take the lazy simple random walk with transition kernel \(P\) and stationary probabilities \(\pi\). The chain conductance is at least \(\phi/2\). By [the reversible-chain Cheeger inequality](https://www.stat.berkeley.edu/~aldous/260-FMIE/Levin-Peres-Wilmer.pdf), its spectral gap is \(\gg\phi^2\). Since \(\pi(z)\ge 1/n^2\), the spectral estimate \(|P^j(x,z)/\pi(z)-1|\le(1-\mathrm{gap})^j/\sqrt{\pi(x)\pi(z)}\) gives, for every \(j\ge L\) with \(L=O((\log(2+n))^3)\) chosen sufficiently large,
\[
\tfrac12\pi(z)\le P^j(x,z)\le 2\pi(z).
\tag{3}
\]

**A conditioned walk.** Fix distinct endpoints \(u,v\) in this component. Consider a walk of \(q=3L+2\) steps from \(u\), conditioned to end at \(v\). A stay consumes a step and uses no edge. For two prescribed traversal times \(1\le i<j\le q\), the probability their edges are incompatible is \(O(k/\delta)\). Indeed at least one of the prefix of length \(i-1\), the gap of length \(j-i-1\), or the suffix of length \(q-j\) has length at least \(L\).

- For a long suffix, use (3) for its kernel and for the denominator \(P^q(u,v)\). The earlier steps then cost at most a constant factor compared with the unconditioned walk starting at \(u\). Conditional on its history before time \(j\), the walk uses an edge incompatible with the earlier edge with probability at most \(k/(2\delta)\).
- A long prefix reduces to the preceding case by reversing the bridge. Reversibility identifies its reverse with the walk from \(v\) conditioned to end at \(u\).
- For a long gap, write the two traversals as \(a\to b_1\) and \(c_1\to d_1\). Bound the gap kernel \(P^{j-i-1}(b_1,c_1)\) by \(2\pi(c_1)\). Reversibility gives
\[
\pi(c_1)P(c_1,d_1)P^{q-j}(d_1,v)
=\pi(v)P^{q-j}(v,d_1)P(d_1,c_1).
\]
For fixed \(d_1\) and fixed first edge, the sum over incompatible edges from \(d_1\) is at most \(k/(2\delta)\). After summing the other variables and dividing by \(P^q(u,v)\ge\pi(v)/2\), the bound follows.

One may also forbid a list of \(a_0\) previously chosen edges and all their incompatible edges, and a list of \(z_0\) vertices outside \(\{u,v\}\). At any one time at least one end of the bridge is separated by \(L\) or more steps, so (3) and reversal bound the edge avoidance failure probability at that time by \(O(a_0k/\delta)\). For a fixed forbidden vertex \(z\ne u\), an unconditioned walk from \(u\) has \(\mathbb P[X_i=z]\le 1/\delta\) at every time. This follows from \(P(z,z)=1/2\), \(P(x,z)\le1/(2\delta)\) for \(x\ne z\), and the initial probability zero. Applying (3) or reversal gives \(O(z_0/\delta)\) for hitting any forbidden vertex at a prescribed time of the bridge. Union bounds give total failure probability
\[
O\left(\frac{kL^2+(a_0 k+z_0)L}{\delta}\right).
\tag{4}
\]
For any successful walk, erase stays and loops to obtain a compatible simple path with the same endpoints and the required avoidance.

Choose the \(r\) paths successively. The forbidden edges and interior vertices from prior paths form lists of size \(O(rL)\). By (2), at every step (4) is smaller than one. This proves the graph lemma. This argument uses a bounded relation on pairs of edges, rather than equivalence classes of a proper edge colouring.

## Applying the lemma to actual exterior sites

For each old pair \(\{x,z\}\subset X\) realized as \(\Gamma_A(y)\) for some exterior site, keep one representative \(y\) and place an edge \(xz\) in a simple graph on \(X\). A fixed pair has at most \(K_B\) representatives by the integer common-square-neighbour bound. Declare two edges incompatible when their representatives coincide or differ by a positive square. For a fixed representative \(y\) and old vertex \(x\), the distinct incompatible representatives incident at \(x\) must be common square neighbours of the distinct points \(x,y\). There are at most \(K_B-1\) such sites, plus at most one equal representative. Thus the local parameter \(k\) is at most \(K_B\).

If (1) fails with a large enough constant, apply the graph lemma with \(r=b+3\). The union of its \(r\) paths has \(r-2=b+1\) more edges than vertices, since the interiors are disjoint. The representatives are square-difference-free, and every old neighbour of a representative is an endpoint of its edge. Removing those old vertices and inserting all the representatives increases the legal cardinality by \(b+1\), which is impossible. For exactly one blocker \(x\), the representative graph has maximum degree at most \(K_B\) by the same common-neighbour bound. An independent class of size \(b+2\) would permit deletion of \(x\) and a gain above \(b\), giving the one-blocker bound. At \(b=0\) no exterior site has zero blockers.

The [private stars](disjoint-square-stars-from-antipodal-translates.md) can be restricted to \(I_N\) by deleting at most \(2\ell D(H)\) leaves in total. This costs \(o(S\ell)\) when \(H=o(N)\), by the uniform amplification bound, and the remaining exact interval has \(b=0\). Choosing polynomial \(H\) and polynomial \(\ell\) as there, (1) then implies that all but \(o(S\ell)\) of their leaves have at least three actual old neighbours. The graph lemma does not give the corresponding bound for triples or larger blocker sets. Closing a graph surplus with paths does not account for the additional old vertices in those larger sets.

In the same setting, let \(U\) be an integer with \(K_ND(2U+1)=o(\ell)\). Each centre \(x\) has at most \(D(2U+1)-1\) other old vertices at distance at most \(U\). Each of those meets at most \(K_N-1\) leaves of \(x\) by the common-neighbour bound. Consequently all but \(o(S\ell)\) leaves have **at least two other old neighbours at distance greater than \(U\) from their assigned centre**.

The finite checker evaluates the fixed-endpoint bridge probabilities using rational transition matrices, covering the long-prefix, long-gap and long-suffix cases. It also verifies a genuine two-blocker replacement in width \(26\). For \(A=\{0,2,7,14,24\}\), the three arms from \(2\) to \(24\) through \(0,7,14\) have exterior representatives \((1,25),(3,8),(18,15)\). All six exterior sites are pairwise square-difference-free and each has precisely the indicated two old blockers. The resulting gain is one, with \(A\) a nonextremal example. The Lean lemma checks the three-segment time partition used by the bridge argument.

## Local saturation and two overlapping windows

Let \(A\subset I_N\) be legal, and let \(J\subset I_N\) be an integer interval of width \(U\ge2\). Write \(A_J=A\cap J\), \(s=|A_J|\), and \(b_J=D(U)-s\). The number of sites in \(J\setminus A\) with at most two blockers **within \(J\)** is at most
\[
F(J)=\frac{(2U-1)b_J}{D(U)}
  +C s K_U^2(b_J+3)(\log(2+s))^6
\tag{5}
\]
for one sufficiently large absolute \(C\), and \(K_U\) defined as in the theorem. To account for zero blockers, let \(Z_0\) be the set of such sites and fix a local extremizer of size \(D(U)\). Translate that template by a uniformly chosen shift in \([-(U-1),U-1]\) relative to \(J\), and intersect with \(Z_0\). Each site is hit with probability \(D(U)/(2U-1)\). The intersection is always legal and can be added to \(A_J\), so its expected size cannot exceed \(b_J\). The one- and two-blocker estimates already proved apply to the other sites in (5).

Now let two such windows \(J_1,J_2\) have a nonempty overlap of width \(R\). The number of sites in the overlap outside \(A\) with at most five **global** blockers is at most
\[
F(J_1)+F(J_2)+2D(R)\lfloor\sqrt{R-1}\rfloor.
\tag{6}
\]
Each such site either has at most two blockers in one of the windows or has a blocker in their overlap, since three blockers in each window would otherwise be six different blockers. The first two cases are counted by (5). Each of at most \(D(R)\) blockers in the overlap meets at most \(2\lfloor\sqrt{R-1}\rfloor\) sites there. This proves (6). One can sum (6) over any fixed collection of overlapping window pairs. If the two window defects and the overlap cost are small compared to the number of chosen exterior sites in their overlap, the sites of rank at least six account for almost all of those sites. A matching lower bound on the number of leaves lying in such jointly near-saturated overlaps is a separate requirement.
