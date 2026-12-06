# A rank-three obstruction with bounded common-neighbour counts

For an independent set \(A\) in a graph, write \(\Gamma_A(y)\) for the neighbours of a vertex \(y\) outside \(A\) that lie in \(A\). A coalition \(X\subseteq A\) releases \(y\) if \(\Gamma_A(y)\subseteq X\). The near-linear bound for two-blocker square replacements uses three paths in a graph of old pairs. When every blocker set is a triple, the analogous reasoning based only on common-neighbour bounds and the extremality of \(A\) has a polynomial obstruction.

**Proposition.** Fix \(0<\nu<1/3\). For all sufficiently large \(n\), there is a finite simple graph with a maximum independent set \(A\) of size \(n\), and \(m=(1+o(1))n^{1+\nu}\) exterior vertices, such that:

1. Every exterior vertex has exactly three neighbours in \(A\). No old pair belongs to two blocker triples.
2. The entire graph has at most \(K_\nu\) common neighbours for every pair of distinct vertices, where \(K_\nu\) is independent of \(n\).
3. Every coalition of at most \(c n^{1-\nu}\) old vertices releases at most its own size of exterior vertices, for an absolute \(c>0\).
4. Each exterior vertex can be assigned to one of its three blockers so that all but \(o(n)\) old vertices each have \((1+o(1))n^\nu\) assigned exterior neighbours. The assigned sets are disjoint.

Thus a polynomial number of distinct private leaves per centre can persist despite exact maximality, constant common-neighbour bounds, and all small-coalition tests. The construction is an abstract graph. An integer-square realization of such a blocker system is an additional condition.

For example, \(\nu=1/4\) produces about \(n^{5/4}\) exterior vertices, with no surplus for any coalition up to a fixed multiple of \(n^{3/4}\), and with a common-neighbour bound independent of \(n\). Consequently the corresponding abstract rank-three problem cannot have an \(O(n(\log n)^C)\) bound for any fixed \(C\).

## A large, locally sparse family of blocker triples

Sample \(m_0=\lfloor n^{1+\nu}\rfloor\) triples independently and uniformly from the three-element subsets of an \(n\)-element set \(A\). Initially retain their labels even for a repeated triple. For a fixed coalition of size \(t\), a sampled triple is contained in it with probability at most \((t/n)^3\). A union bound over coalitions and sets of \(t+1\) distinct sample labels gives
\[
\mathbb P\bigl(\exists X\subseteq A,\ |X|=t,\ X\text{ contains at least }t+1
\text{ sampled triples}\bigr)
\le
\left(\frac{e^2m_0t}{n^2}\right)^t\frac{e m_0 t^2}{n^3}.
\]
For \(t\le c n^{1-\nu}\) with \(c\le 1/(2e^2)\), summing the right side gives \(O(m_0/n^3)=o(1)\). The same property persists after deleting triples.

Two fixed sample labels have triples sharing an old pair with probability \(O(n^{-2})\), so the expected number of pairs of labels with this defect is \(O(n^{2\nu})\). Choose a constant \(a>0\) with \(2\nu+a<1\). With probability \(1-o(1)\) there are at most \(n^{2\nu+a}\) such pairs. Delete one label whenever two remaining triples share an old pair. At most \(n^{2\nu+a}\) labels are removed, and the set of old vertices incident to any removed triple has size \(o(n)\). The \(m=(1+o(1))m_0\) remaining triples are linear, meaning that any two distinct triples intersect in at most one vertex.

Assign each initial sampled triple to one of its three elements uniformly and independently. Before deletion, the number assigned to any fixed old vertex is binomial with mean \(m_0/n\). Chernoff bounds and a union bound show that, with probability \(1-o(1)\), all old vertices have \((1+o(1))n^\nu\) assigned triples. The same bounds give an upper bound \(4n^\nu\), for sufficiently large \(n\), on the total number incident to any fixed old vertex before deletion. Only \(o(n)\) vertices lose an assigned leaf, so these are simultaneous witnesses for the ownership clause.

## Making the old set exactly extremal

Introduce one labelled exterior vertex per surviving triple. Join it to its three blockers, and put no edges within \(A\). On the exterior vertices independently sample the random graph with edge probability \(p=m^{-1/2-\epsilon}\). Choose \(\epsilon>0\) small enough that
\[
(1+\nu)(1/2+\epsilon)<1-\nu.
\tag{1}
\]
This is possible precisely in the range \(\nu<1/3\) used above. The exterior independence number is \(O(p^{-1}\log m)\) with probability \(1-o(1)\). Indeed for \(s=\lceil 8p^{-1}\log m\rceil\), the probability of any independent \(s\)-set is at most \(\binom ms\exp(-p\binom{s}{2})=o(1)\). By (1) this independence number is \(o(n^{1-\nu})\).

Take any independent set \(I\) of the full graph and let \(J\) be its exterior part. If \(J\ne\varnothing\) and \(X=\bigcup_{y\in J}\Gamma_A(y)\) had size less than \(|J|\), then \(|X|<|J|=o(n^{1-\nu})\) and \(X\) would release more than \(|X|\) vertices, contrary to local sparsity. Hence \(|I|\le n-|X|+|J|\le n\). The old set itself is independent and has size \(n\).

For the common-neighbour bound, old pairs have at most one common exterior neighbour by linearity. For an old vertex \(x\) and an exterior vertex \(y\), at most \(4n^\nu\) exterior vertices can be a common neighbour, each independently with probability at most \(p\). Their binomial mean is \(O(n^\nu p)=n^{-(1-\nu)/2-(1+\nu)\epsilon+o(1)}\). For distinct exterior vertices, their common old neighbours number at most one, and the number of common exterior neighbours is binomial with mean at most \(mp^2=m^{-2\epsilon}\). Both means are bounded by a fixed negative power of \(n\) for fixed \(\nu,\epsilon\). A union bound over \(O((n+m)^2)\) pairs, using \(\mathbb P(Z\ge k)\le\mathbb E[(Z)_k]/k!\le(\mathbb E Z)^k/k!\) for a binomial \(Z\), shows that all counts are bounded by a sufficiently large constant \(K_\nu\). Here \((Z)_k\) denotes the falling factorial. All high-probability properties used above hold simultaneously, proving the proposition.

The growth of the coalition cutoff is essential to the contrast with short graph paths. In this example no positive-gain replacement supported on a coalition of size \(O((\log n)^C)\) can exist, for any fixed \(C\), even if one disregards all exterior conflicts when testing those coalitions. The large family retains many three-blocker leaves after the analogue of every small Hall test. The finite checker supplies an explicit smaller model using the twelve lines of the affine plane of order three, with nine old vertices and common-neighbour bound one.
