# Disjoint square stars from a sparse menu of antipodal translates

Let \(D(N)\) be the maximum cardinality of a subset of \([0,N)\cap\mathbb Z\) with no positive square difference. Let \(A\) be any exact extremizer there, \(S=D(N)\), and let \(H\ge8\). Set
\[
\mathcal T=\{2s^2:1\le s\le\sqrt{H/2}\},\quad
\Delta=D(N+H)-S,\quad K_H=\max_{1\le d\le2H}\tau(d).
\]
For a finite \(\mathcal H\subseteq\mathcal T\), call a point private if it belongs to exactly one of the signed translates \(A+h,A-h\), \(h\in\mathcal H\). Privacy here refers to its representation by these translates.

**Proposition.** For each \(1\le\ell\le|\mathcal T|\) there is a menu \(\mathcal H\) of size \(\ell\) with the following property. Independently choose any maximum labelled conflict matching between \(A\) and \(A+h\) for every \(h\in\mathcal H\), where a conflict is a positive square difference or equality. From these matchings one obtains disjoint sets \(L_x\), \(x\in A\), of private sites outside \(A\), each at positive square distance from \(x\), such that
\[
\sum_{x\in A}(2\ell-|L_x|)
\ll S\ell\left(
\frac{\Delta}{S}
+\sqrt{\frac{D(H+1)K_H}{H}}
+\frac{\ell D(2H+1)K_H}{H}
\right).
\tag{1}
\]
In particular, if the bracket tends to zero, all but \(o(S)\) old vertices have \((2-o(1))\ell\) mutually distinct square neighbours, and the stars at different old vertices are disjoint. The neighbours of each individual centre can also be thinned to an independent set of size at least \(|L_x|/(1+C\max_{d<N+2H}\tau(d))\) for an absolute \(C\).

## Overlap of the signed translates

Write \(r_A(d)=|\{a\in A:a+d\in A\}|\) for \(d>0\). For every integer \(X\ge1\), \(\sum_{1\le d\le X}r_A(d)\le S(D(X+1)-1)\), since a fixed \(a\in A\) and all its successors at distance at most \(X\) lie in a legal window of length \(X+1\).

For an ordered pair of distinct signed shifts with positive difference \(d\le2H\), their difference is twice a sum or a difference of two nonnegative squares. For a fixed \(d\), the number of such pairs is \(O(\tau(d))\). The difference case follows by factoring \((s-t)(s+t)\). The sum case follows from the two-square representation formula. Since the signed translates at opposite shifts of the same phase are disjoint (their difference \(2h=(2s)^2\) is a square), every nonzero overlap comes from two different phases. Thus the total pairwise overlap over the full signed menu is
\[
\sum_{\lambda<\mu,\ \lambda,\mu\in\pm\mathcal T}
|(A+\lambda)\cap(A+\mu)|
\ll S D(2H+1)K_H.
\tag{2}
\]
For a uniform size-\(\ell\) subset \(\mathcal H\) of \(\mathcal T\), two given distinct phases are both selected with probability \(\ell(\ell-1)/(|\mathcal T|(|\mathcal T|-1))\ll\ell^2/H\). Denote the pairwise overlap in the chosen signed menu by \(C(\mathcal H)\). Equation (2) gives \(\mathbb E C(\mathcal H)\ll S\ell^2 D(2H+1)K_H/H\).

## Overlap with the original host

For \(a\in A\), put \(d_a=|\{h\in\mathcal T:a+h\in A\}|\). Two distinct targets of the same \(a\) have difference \(2(s^2-t^2)\) for distinct positive \(s,t\) in the allowed range. Fixing their two positions, each factorization gives at most one source. It follows that
\[
\sum_{a\in A}\binom{d_a}{2}
\ll K_H\sum_{1\le d\le H}r_A(d)
\ll K_H S D(H+1).
\]
By Cauchy–Schwarz, \(\sum_a d_a\ll S\sqrt{K_H D(H+1)}\). This sum is also the total intersection of \(A\) with its positive translates in the full menu. Writing \(R(\mathcal H)=\sum_{h\in\mathcal H}|A\cap(A+h)|\), the uniform sample above has \(\mathbb E R(\mathcal H)\ll S\ell\sqrt{K_HD(H+1)/H}\). Some menu therefore has \(C(\mathcal H)+R(\mathcal H)\) at most the sum of their two upper bounds.

## Extracting the distinct exterior neighbours

In the labelled bipartite graph for \(h\), an independent set projects injectively to a square-difference-free subset of \([0,N+h)\cap\mathbb Z\). Kőnig's theorem gives a matching of size at least \(2S-D(N+h)\ge S-\Delta\). Write its edges as \(x\to y\), for \(x,y\in A\) representing the original left and right labels. At the old label \(x\), a positive edge contributes the physical neighbour \(y+h\). At the old label \(y\), it contributes the physical neighbour \(x-h\). Neither of these neighbours lies in \(A\).

Every label has two possible incidences for each phase. There are at most \(2\ell\Delta\) missing incidences. Coincidences contribute at most \(2R(\mathcal H)\) further discarded incidences. For a physical site covered \(j\ge2\) times by the signed translates, at most \(j\) incidence slots use it, and \(j\le2\binom j2\). Hence removing all nonprivate incidences costs at most \(2C(\mathcal H)\). The remaining neighbours are distinct globally since each private site is used at most once by its own matching and sign. This proves (1) for every choice of maximum matchings. The independent thinning assertion holds because two distinct integer sites have at most \(6\tau(d)\) common square neighbours, where \(d\) is their separation. In the neighbourhood of \(x\) each vertex therefore has degree at most \(6\max_{d<N+2H}\tau(d)\), and greedy colouring supplies an independent subset there.

For example take \(H=\lfloor N^\eta\rfloor\), \(0<\eta<1\), and use the [strict power bound](https://hexagonmath.org/pdf/2611.00293v1) \(D(t)\ll t^{b_0}\) with \(1/2<b_0<1\). Choose \(\ell=\lfloor H^{1-b_0-\varepsilon}\rfloor\) with \(0<\varepsilon<1-b_0\). The divisor bound gives \(K_H=H^{o(1)}\). Subadditivity and [uniform amplification](nested-interval-amplification.md) give \(\Delta\le D(H)=o(S)\). Thus the right side of (1) is \(o(S\ell)\) while \(\ell\) grows as a fixed positive power of \(N\).

## Actual blockers for an arbitrary coalition of old vertices

Put \(B=N+2H\), \(K=6\max_{1\le d<B}\tau(d)\), and \(\Delta'=D(B)-S\). For \(X\subseteq A\), write \(L(X)\) for the leaves assigned to centres in \(X\) whose **entire** square neighbourhood in \(A\) is contained in \(X\). Then
\[
|L(X)|\le (|X|+\Delta')(1+K|X|).
\tag{3}
\]
To see this, fix a leaf \(y\in L(X)\) and a centre \(x\in X\). They are distinct physical sites. The neighbours of \(y\) in \(L_x\) are common square neighbours of \(x,y\), so there are at most \(K\). Summing over \(x\in X\), the graph on \(L(X)\) has maximum degree at most \(K|X|\). A greedy colour class is an independent subset of size at least \(|L(X)|/(1+K|X|)\). Its union with \(A\setminus X\) is square-difference-free in \([-H,N+H)\), which proves (3).

At an exact plateau \(D(B)=D(N)\), at most \(1+K\) leaves of any star can have their centre as their only old neighbour. Fix a centre with \((2-o(1))\ell\) leaves and \(\ell/K\to\infty\). Each second old neighbour can meet at most \(K\) leaves at that centre, again by the common-neighbour bound. Therefore that centre has at least \(\gg\ell/K\) distinct other old vertices that block its leaves. This gives many two-edge paths through the real exterior positions, with disjoint leaf sets for the different centres. More generally if \(X\) comprises \(t=o(\ell/K)\) of the centres with at least \(\ell\) leaves, (3) shows that all but \(o(t\ell)\) of their leaves have an old blocker outside \(X\).

Such plateaus exist at arbitrarily large \(N\) with polynomially growing \(H\). For a large \(Y\), fix \(0<\eta<1-b_0\) and \(H=\lfloor Y^\eta\rfloor\). Partition a portion of \([Y,2Y]\) into \(\asymp Y/H\) intervals with endpoint difference \(2H\). An interval with unequal endpoint capacities consumes at least one unit increase of \(D\). The total available increase is \(O(Y^{b_0})=o(Y/H)\), so some interval is an exact plateau. On such a sequence the proposed \(\ell\) is a power of \(N\), while \(K=N^{o(1)}\). Hence the two-edge blocking conclusion is nonvacuous at actual finite extremizers.

To obtain a net replacement one needs control of coalitions large enough to include the additional blockers. Estimate (3) loses its force once \(|X|\) reaches the order of \(\ell/K\). The selected shifts depend on \(A\), but the certified leaf property is uniform over all maximum matchings after the menu is chosen.
