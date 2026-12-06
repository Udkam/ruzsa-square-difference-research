# Endpoint dispersion for short translates by twice a square

Let \(I_N=[0,N)\cap\mathbb Z\) and write \(D(N)\) for the largest size of a subset of \(I_N\) with no positive square differences. Fix any exact extremizer \(A\subset I_N\), with \(S=|A|=D(N)\). For a positive shift \(h\), use a bipartite graph on two copies of \(A\) in which \(x\to y\) means the physical points \(x,y+h\) coincide or have a positive square difference. The arrow records the copies, so it can also be regarded as a directed edge on the original labels \(A\). An edge is positive when it is a square conflict and not a coincidence.

Let \(H\ge 2\), \(T=\{2s^2:1\le s\le\sqrt{H/2}\}\), \(k=|T|\), and \(\Delta=D(N+H)-D(N)\). For each \(h\in T\), choose any largest labelled matching \(M_h\). Every independent set of labels projects injectively into a square-difference-free subset of \(I_{N+h}\). Kőnig's theorem therefore gives \(|M_h|\ge S-\Delta\). A label \(x\) is incident to at most one collision edge on the original labels at a fixed \(h\). Otherwise all of \(x-h,x,x+h\) would belong to \(A\) and their extreme points would be at the positive square distance \(2h=(2s)^2\).

## A bound for a fixed pair across the shifts

For distinct labels \(x,y\) at distance \(d=|x-y|>0\), the number of shifts in \(T\) giving a positive edge \(x\to y\) is
\[
  O\bigl(\tau(d)\log(2H+2d)\bigr).\tag{1}
\]
The implied constant is absolute. In fact, the equations for \(r=|y+h-x|^{1/2}>0\) are \(r^2-2s^2=d\) when \(y>x\), and \(r^2-2s^2=-d\) or \(r^2+2s^2=d\) when \(y<x\). There are no positive edges with \(x=y\).

To count these solutions, put \(g=\gcd(r,s)\), so \(g^2\mid d\), and divide both variables by \(g\). For the resulting primitive pair \((u,v)\), put \(m=d/g^2\). For \(c=2\) or \(-2\), we have \(u^2-cv^2=\pm m\) with the sign fixed within an equation, and \(v\) is coprime to \(m\). Thus \(t=u/v\pmod m\) is a root of \(t^2=c\pmod m\), using the unique residue when \(m=1\). There are at most \(2^{\omega(m)}\) such roots. An odd prime admits at most two roots and the nonzero derivative modulo the prime gives at most one lift through each higher power. At 2 there is one root modulo 2 and none modulo 4. Multiplicativity gives
\[
  \sum_{g^2\mid d}2^{\omega(d/g^2)}=\tau(d),
\]
since the contribution at a prime of exponent \(a\) is \(a+1\).

For two solutions of the same sign in one such residue class, the quotient of their numbers \(u+v\sqrt c\) belongs to \(\mathbb Z[\sqrt c]\) and has norm 1. To see integrality, multiply by the denominator's conjugate and use \(u\equiv tv\pmod m\) for both pairs and \(t^2\equiv c\pmod m\) to see that both coefficients are divisible by \(m\). For \(c=-2\), the only norm-one integers of this form are \(\pm1\), so there is at most one solution with both entries positive. For \(c=2\), any such quotient greater than 1 is at least \(3+2\sqrt2\). Indeed its positive integer coefficients \(a,b\) satisfy \(a^2-2b^2=1\), which rules out \(b=1\). The real numbers \(u+v\sqrt2\) of a single class therefore increase by a factor greater than 2 and all lie in \([1,2\sqrt{H+d}]\). This proves (1).

## Quantitative scarcity in short windows

For each \(x\in A\), let \(F_x\) be any forbidden list of original labels and let \(q(x)\) count all incidences at \(x\), incoming and outgoing, of positive edges in the chosen matchings whose other endpoint is outside \(F_x\). Define \(L_x\) to be the sum of \(C\tau(|x-y|)\log(2H+2|x-y|)\) over \(y\in F_x\setminus\{x\}\), with an absolute \(C\) large enough to cover both orientations in (1). Then
\[
  \sum_{x\in A}\bigl(k-L_x-q(x)\bigr)_+\le 2k\Delta.\tag{2}
\]
For each colour and endpoint, there are two possible matched incidences and at most one can be a collision. The number of missing incidences over all endpoints is at most \(2\Delta\) per colour. Formula (1) bounds the number of forbidden positive incidences at \(x\) by \(L_x\) independently of how the matchings and lists were selected. Summing the remaining deficit gives (2).

For \(F_x=A\cap[x-R,x+R]\), the cap on each \(L_x\) is
\[
  L(R,H)=C D(2R+1)\max_{1\le d\le R}\tau(d)\log(2H+2R)
\]
for integer \(R\ge1\). In particular the total number of positive matched edges of original endpoint distance greater than \(R\) is at least \(\tfrac12S(k-L(R,H))-k\Delta\). For any \(\eta>0\), at most \(2\Delta/\eta\) original labels have fewer than \((1-\eta)k-L(R,H)\) such incidences. Whenever \(\Delta=o(S)\), \(R\) is polynomially bounded in \(H\to\infty\), and \(D(2R+1)\le H^{1/2-\epsilon}\) for fixed \(\epsilon>0\), the long positive matched mass is at least \((1/2-o(1))Sk\). The last step uses \(\max_{d\le R}\tau(d)=H^{o(1)}\). For every \(H=o(N)\), the required size bound \(\Delta=o(S)\) follows from subadditivity and uniform amplification, which give \(\Delta\le D(H)\ll (H/N)^\gamma D(N)\) for an absolute \(\gamma>0\). [Uniform amplification](nested-interval-amplification.md)

There is a block-count version. If \(N\) is polynomially bounded in \(H\) and \(D(U)\le H^{1/2-\epsilon}\), one old label has at most \(D(U)H^{o(1)}\) positive incidences in any one length-\(U\) block, even across all shifts. Apply (1) to its possible partners there. When \(\Delta=o(S)\), all but \(o(S)\) old labels therefore have endpoints in at least \(H^{\epsilon-o(1)}\) distinct blocks of any fixed partition into length-\(U\) intervals. The per-vertex estimate also applies to adaptive lists of intervals through (2).

## A forest of distant block pairs cannot support an entire matching

Fix \(h=2s^2\) and partition the original labels into disjoint integer intervals. Consider two ordered blocks \(B<B'\) with closest-point distance greater than \(h\). The **visible squares** for the pair are the squares in
\[
 [\min B'-\max B-h,\ \max B'-\min B+h].
\]
Call a return to \(B\) guarded if either there is at most one visible square or the least gap between distinct visible squares exceeds \(\operatorname{diam}(B)+2h\). Define a guarded return to \(B'\) with the corresponding width.

The composition of a positive edge from \(B\) to \(B'\) and a positive edge back to \(B\) moves the original endpoint by \(r^2-t^2-2h\), where \(r^2,t^2\) are visible. If the squares coincide, the movement is the forbidden old-label difference \(-2h\). If they differ and the return is guarded, its magnitude exceeds \(\operatorname{diam}(B)\). The statement for a return to \(B'\) follows in the same way. This uses the actual square values and permits any number of visible squares. With shifts \(h,h'\) from a menu, the same argument works when \(h+h'\) is square and replaces \(2h\) in the width guard, using the larger shift in the visible range.

Take any forest of block pairs for which both returns are guarded. This forest can depend on \(A\) and the chosen matching. For a component \(C\) let \(a_C=|A\cap\bigcup_{B\in C}B|\) and \(d_C\) be the diameter of the component in edges, with \(d_C=0\) for a singleton. Keep only the positive matching arcs whose block pairs lie in the forest. Each original label has indegree and outdegree at most 1. Consecutive edges cannot backtrack between blocks, so the induced walk in the forest never repeats a block. Every component of these arcs is a path with at most \(d_C+1\) vertices, counting isolated labels. Thus the number of positive arcs retained in the forest is at most
\[
  \sum_C a_C\left(1-\frac{1}{d_C+1}\right).\tag{3}
\]
For a largest labelled matching at shift \(h\), at least \(\sum_C a_C/(d_C+1)-\Delta\) edges lie outside the forest, counting collisions. The positive count outside is at least the same quantity minus \(|A\cap(A+h)|\).

A one-sided version uses a rooted forest. If the return to the parent is guarded for every edge, a walk can move toward the root and then away from it, with at most one change of direction. Thus the same bound holds with \(d_C+1\) replaced by \(2b_C+1\), where \(b_C\) is the maximum depth of the component. There are no closed walks obeying this restriction.

The guard has a real boundary on an unedited exact host. We have \(D(48)=D(50)=14\) and may take
\[
A=\{0,5,10,13,15,20,27,32,34,37,39,42,44,47\}.
\]
At \(h=2\) there is the cycle \(20\to27\to0\to47\to20\), alternating between \([0,21)\) and \([27,48)\), with roots \(3,5,7,5\) in order. It lies in a maximum positive-edge matching of size 10, and adding the four collision edges extends this matching to a perfect labelled matching. So the composed old-label arcs of a genuine Hall matching may repeatedly traverse the same unguarded block pair, even on an exact plateau.

The endpoint estimate forces many distinct windows to participate in the aggregate Hall constraints on two scales. It leaves the edges among those windows available for the matching, potentially in a graph far from a forest. No comparison of the form needed to identify the upper growth exponent with the lower exponent follows from these estimates alone. The missing step is a bound on the genuine inter-window edges in the dispersive range, taking into account constraints across several different old endpoint pairs.
