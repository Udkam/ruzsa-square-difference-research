# Repeated exterior roots force distinct old blockers

Let \(D(N)\) be the maximum cardinality of a square-difference-free subset of \(I_N=[0,N)\cap\mathbb Z\). Let \(A\subset I_L\) be such an extremizer, let \(J=[L,L+H)\cap\mathbb Z\), and put \(\Delta=D(L+H)-D(L)\). For every independent \(B\subseteq J\), its actual old square-neighbourhood satisfies
\[
|\Gamma_A(B)|\ge |B|-\Delta.
\tag{1}
\]
Indeed, \((A\setminus\Gamma_A(B))\cup B\) is independent in \(I_{L+H}\). The bounds below use many instances of (1) on genuine square translates of the *same* old points. A difference of squares limits the reuse of an old blocker across instances.

## A window with positive capacity slack

Suppose \(Q\ge100\), \(L\ge Q^2\), and \(16Q^2\le H\). Let \(W\subseteq[L-Q^2,L)\) be an integer interval of length at most \(U\le Q/100\), with \(X=A\cap W\). Define
\[
\mathcal Q=\{q\in[Q,2Q]\cap\mathbb Z:|3q^2-m^2|>U\text{ for every }m\in\mathbb Z_{>0}\},
\qquad G=|\mathcal Q|.
\]
Then \(G\ge Q-8U/\sqrt3>.95Q\). In fact, a bad \(q\) satisfies \(\|q\sqrt3\|\le U/(Q\sqrt3)\). For distinct \(q_1,q_2\) in the interval the circular distance of their multiples of \(\sqrt3\) is at least \(1/(4Q)\). To see this, put \(h=|q_1-q_2|\) and let \(m\) be the integer closest to \(h\sqrt3\). Then \(|3h^2-m^2|\ge1\) and \(h\sqrt3+m\le4Q\). Counting separated points in the bad arc bounds their number by \(1+8U/\sqrt3\).

For \(x\in X\), let \(C(x)\) be the set of \(z\in A\setminus\{x\}\) such that \(x+j^2q^2-z\) is a positive square for some \(j\in\{1,2\}\) and \(q\in\mathcal Q\). Every such \(z\) satisfies \(|z-x|\ge2Q-1\). Write \(T(L)=\max_{1\le d<L}\tau(d)\), where \(\tau\) is the positive divisor count. For any \(Z\subseteq A\),
\[
\boxed{
\sum_{x\in X}\left(1-\frac{2T(L)}{G}|C(x)\setminus Z|\right)_+
\le \Delta+|Z|.}
\tag{2}
\]
Here \(Z\) is a reservoir of old points to exclude when finding distinct blockers. In particular, if it lies in a union of windows of widths \(V_i\), its term on the right is at most \(\sum_iD(V_i)\).

To prove (2), fix \(q\in\mathcal Q\) and \(X'\subseteq X\). Both translates \(X'+q^2\) and \(X'+4q^2\) lie in \(J\). They are independent within each copy. Their cross differences all lie within \(U\) of \(3q^2\), so their union is independent. For a leaf \(y=x+j^2q^2\) and \(z\in W\), the only possible square \(y-z\) is \(j^2q^2\), since consecutive squares around it are at distance at least \(2Q-1>U\). Thus the old blockers in \(W\) are exactly the chosen labels \(X'\). By (1), the bipartite graph joining \(X\) to extra old blockers for this fixed \(q\) satisfies \(|\Gamma(X')|\ge |X'|-\Delta\). The deficient form of Hall's theorem gives a matching missing at most \(\Delta\) labels. Discard pairs matched to \(Z\), leaving at most \(\Delta+|Z|\) missing labels for each \(q\).

For a fixed matched pair \(x,z\), write \(r=jq\) and \(m^2=x+r^2-z\). Since \(x\ne z\),
\[
z-x=(r-m)(r+m)\ne0.
\]
The difference is at least \(2Q-1\) in absolute value, as claimed. Each positive divisor \(r+m\) of \(|z-x|\) determines the signed factor \(r-m\) and hence \(r\). Each \(r\) gives at most two \(q\), one for each \(j\). Therefore \(x,z\) is matched for at most \(2T(L)\) values of \(q\). For each \(x\), the fraction of missing matchings is at least \((1-2T(L)|C(x)\setminus Z|/G)_+\). Summing these fractions proves (2).

With \(Z=\varnothing\), for any \(0<\varepsilon<1\), all but at most \(\Delta/\varepsilon\) of the old labels in \(X\) have at least \((1-\varepsilon)G/(2T(L))\) distinct extra old blockers. For each such label, at most \(2D(R)\) of these blockers have \(|z-x|\le R\), since the two adjacent radius-\(R\) intervals have length \(R\). If \(x=L-1\), only one of the two intervals meets \(I_L\), giving a bound of \(D(R)\).

The same matchings also give a joint bound when the extra blockers are deep. For \(z\in A\), put \(K_z=|\{m\ge1:z+m^2\in J\}|\), and for \(X'\subseteq X\) put \(C(X')=\bigcup_{x\in X'}C(x)\). Then
\[
G(|X'|-\Delta)\le
\sum_{z\in C(X')}\min\{G,2T(L)|X'|,2K_z\}.
\tag{3}
\]
For each \(q\) use the matching on \(X'\), where an old blocker \(z\) occurs at most once. The pair bound accounts for at most \(2T(L)|X'|\) occurrences per \(z\). For the third bound, charge each occurrence to a witness \((j,m)\) with \(x=z+m^2-j^2q^2\). Each such witness for \(z\) allows at most one \(q\), because \(x\) must lie in a fixed interval \(W\) shorter than the spacing of the \(j^2q^2\). So a deep \(z\) can supply few occurrences even when many different labels can see it.

For example, if \(R\ge1\), define \(B_R=\sum_{z\in C(X'),,L-z<R}\min\{G,2T(L)|X'|,2K_z\}\). By counting squares in \([L-z,L-z+H-1]\), one has \(K_z\le1+(H-1)/(2\sqrt{L-z})\), so (3) shows that
\[
|\{z\in C(X'):L-z\ge R\}|\ge
\frac{\bigl(G(|X'|-\Delta)-B_R\bigr)_+}{2+H/\sqrt R}.
\tag{4}
\]
The shallow sum can be bounded solely using window capacities by partitioning its positions into intervals and multiplying each interval's \(D\)-value by its largest weight. The joint lower bound becomes of order \(Q|X'|\) when \(H=16Q^2\), \(R\ge Q^4\), and the shallow weighted sum uses at most a fixed fraction of the left side of (3).

## Removing nearby blockers using affine root fibres

Fix \(x\in X\) and an integer \(R\ge Q\). Define \(s_{j,t}\) to be the squarefree part of \(2jt\), so that \(2jt\,s_{j,t}\) is a square. The number of \(q\in\mathcal Q\) admitting any extra old blocker \(z\) with \(0<|z-x|\le R\), for either leaf, is at most
\[
E_R=2\sum_{j=1}^2\sum_{1\le t\le R/Q}
s_{j,t}\,D\left(\left\lceil\frac{Q+1}{s_{j,t}}\right\rceil\right).
\tag{5}
\]
Indeed, with \(r=jq\) and \(t=|m-r|\), one has \(t\le R/Q\) because \(r+m\ge Q\). For each choice of \(j,t\) and the sign of \(m-r\), the possible \(z\) is an affine function of \(q\) of slope either \(2jt\) or \(-2jt\). Split the allowed \(q\) into their classes modulo \(s_{j,t}\). In each class, any square difference of the class indices would produce an actual square difference of two old points. The class indices with \(z\in A\) therefore have the indicated bound by \(D\). Summing over the two signs and all \(j,t\) gives (5).

This budget can be combined with the matchings of (2). For any \(0<\varepsilon<1\), all but at most \(\Delta/\varepsilon\) labels in \(X\) have at least
\[
\frac{\bigl((1-\varepsilon)G-E_R\bigr)_+}{2T(L)}
\]
distinct extra old blockers at displacement greater than \(R\). If \(\Delta=0\), the bound holds for every label with \(\varepsilon=0\). In fact each such label has a matching partner for at least \((1-\varepsilon)G\) choices of \(q\) and cannot have a nearby partner for more than \(E_R\) of them. If \(L-x\le R\), every counted old blocker is strictly to the left of \(x-R\).

Write \(\rho(M)=\sup_{n\ge M}D(n)/n\), and put \(\lambda=R/Q\). For \(1\le\lambda\le Q/8\), the right side of (5) is \(O(\lambda Q\rho(\lfloor Q/(4\lambda)\rfloor))\). This follows from \(s_{j,t}\le4\lambda\), which makes each summand at most \(O(Q\rho(\lfloor Q/(4\lambda)\rfloor))\). By the [Furstenberg–Sárközy density theorem](https://doi.org/10.1007/BF01896079), \(\rho(M)\to0\). Hence one can choose \(\lambda\to\infty\) slowly enough that \(E_R=o(Q)\). For instance, take \(R=\lfloor Q\min(Q^{1/4},\rho(\lfloor\sqrt Q\rfloor)^{-1/2})\rfloor\). This unconditionally forces the plateau endpoint examples at growing \(Q\) to have \(\gg Q/T(L)\) extra old blockers at distances larger than a growing multiple of \(Q\). It also works with positive slack for the specified rich labels. Formula (5) remains useful when smaller input capacities are available separately from an estimate for \(D(R)\).

## A depth bound on an exact plateau

If \(D(L+H)=D(L)\), no window-density hypothesis is needed to obtain a different pointwise bound. For every \(x\in A\), put \(d=L-x\) and let
\[
K_x=\big|\{r\ge1:d\le r^2\le d+H-1\}\big|.
\]
Let \(M_x\) be the maximum number of disjoint pairs of consecutive eligible roots whose squares have nonsquare difference. There are at least \(M_x/T(L)\) distinct \(z\in A\setminus\{x\}\) sharing with \(x\) a positive-square neighbour in \(J\), all with \(|z-x|\ge2\lceil\sqrt d\rceil-1\). In particular, \(M_x\ge\lfloor K_x/3\rfloor\).

For each of the \(M_x\) pairs, use the corresponding two independent leaves as \(B\) in (1). They both see \(x\), so at least one leaf has an extra old blocker. The pairs are disjoint, so this picks at least \(M_x\) distinct root values. The factorization above bounds the number of picked roots served by one \(z\) by \(\tau(|z-x|)\). The lower bound on displacement follows from the minimum gap at the leaf root. The eligible roots form a consecutive interval. Partition it into disjoint complete triples and at most two leftover roots. In every triple \(r,r+1,r+2\), at least one adjacent difference, \(2r+1\) or \(2r+3\), is nonsquare, since two positive odd squares cannot differ by two. This proves the claimed lower bound on \(M_x\).

In particular, for fixed \(0<\eta<1\), if \(d\le H^{2-\eta}\), then \(K_x\gg H^{\eta/2}\) for large \(H\). This follows by counting integers between \(\sqrt d\) and \(\sqrt{d+H-1}\) and using their difference \((H-1)/(\sqrt{d+H-1}+\sqrt d)\). When \(d=1\), the estimate is of order \(\sqrt H\). The exponent-two depth restriction in this argument is due to the number of roots in the exterior interval. A point at depth much greater than \(H^2\) can have at most one square neighbour in \(J\), so this test cannot force a second blocker for it.

For a finite exact example, take \(L=23\), \(H=9\), and
\[
A=\{0,2,5,7,10,12,15,17,20,22\},\qquad D(23)=D(32)=10.
\]
The endpoint \(x=22\) has all three exterior roots \(1,2,3\). The complete sets of extra old blockers for the leaves \(23,26,31\) are respectively \(\{7\},\{10,17\},\{15\}\). The accompanying checker certifies the two capacities by exact branch and bound and verifies all of these old-to-exterior edges.

Shallow blockers can account for the entire witness set of an interior label. Keep the same \(A\), extend the plateau to \(H=11\) since \(D(34)=10\), and choose \(x=15\). Its only exterior leaves are \(24,31\), which are independent, and their complete extra blocker sets are \(\{20\},\{22\}\). Both old blockers are in the last three positions of \(I_{23}\), and there is no extra blocker at depth \(H\) or greater. This example concerns an interior label on a finite plateau, and leaves open larger depth assertions conditional on a right-endpoint anchor or a large joint occupancy.

## Consequence at the last lower threshold

Suppose \(0<\beta<1\), \(D(L)\ge L^\beta\), and \(D(n)<n^\beta\) immediately after \(L\), throughout an interval extending at least to \(L+\lfloor L^{1-\beta}/4\rfloor\). Set \(Q=\lfloor L^{(1-\beta)/2}/8\rfloor\) and \(H=16Q^2\). For large \(L\), concavity gives
\[
0\le\Delta<(L+H)^\beta-L^\beta\le\beta H L^{\beta-1}<1,
\]
so the actual capacity stays on a plateau. An exact host containing \(L-1\) always exists, by translating an extremizer right until its largest point is \(L-1\). For every exact host containing \(L-1\), that endpoint has \(\gg\sqrt H/T(L)=L^{(1-\beta)/2-o(1)}\) distinct extra old blockers for genuine exterior square neighbours. The divisor-count estimate follows, for example, by bounding \(e+1\le p^{\delta e}\) for each large prime \(p\) and absorbing the finitely many small primes into a constant depending on \(\delta>0\).

The conclusion for positive slack also applies beyond the forced plateau when there is a locally dense old window. Specifically, suppose \(D(U)\ge cU^\gamma\) for all large \(U\) and \(D(n)<n^\beta\) after \(L\) up to \(L+H\). Take \(H=16Q^2\asymp L^\theta\), \(U=\lfloor Q/100\rfloor\), and assume a genuine old window \(W\subseteq[L-Q^2,L)\) contains \(\gg D(U)\) points. If \(\theta<(1-\beta)/(1-\gamma/2)\), then \(\Delta=O(L^{\beta-1+\theta})=o(D(U))\), and (2) gives \(\gg L^{\theta/2-o(1)}\) distinct extra blockers for all but \(o(|X|)\) labels. This step needs the specified window occupancy. A large joint lower bound from (4) also needs a bound on the weighted shallow blockers. Neither bound follows here from the definition of the last threshold, so the limiting exponent remains open.
