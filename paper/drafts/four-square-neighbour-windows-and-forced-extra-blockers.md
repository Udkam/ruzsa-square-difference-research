# Four square neighbours force additional old blockers

Let \(D(N)\) be the largest size of a subset of \(I_N=[0,N)\cap\mathbb Z\) with no positive square difference. Set
\[
 O=\{0,840,1680\},\qquad F=\{-529,-1,1681,2209\}.
\]
Every distance from an element of \(O\) to an element of \(F\) is a positive square. The four ordered root rows are \((23,37,47)\), \((1,29,41)\), \((41,29,1)\), and \((47,37,23)\). All positive within-set differences in \(O\) or \(F\) are nonsquares.

## Windows of quadratic total width

For every integer width \(U\ge1\) one can choose \(48U\le q\le96U\) such that the windows of length \(U\) with starts \(a+q^2d\), \(d\in O\), have no square edges between distinct windows. The same holds between the four distinct windows with \(d\in F\). Between any one old and one leaf window, the only possible positive square is \(q^2|d-d'|\).

Here is the choice of \(q\). For each of the six distinct positive nonsquare differences \(d\) from the two sets, forbid \(|r^2-dq^2|\le U\) for positive integers \(r\). For \(M\le q\le2M\), a forbidden \(q\) has \(\|q\sqrt d\|\le U/(M\sqrt d)\). The points \(q\sqrt d\bmod1\) over those \(q\) are pairwise separated on the circle by \(1/(3M\sqrt d)\). Indeed, for \(1\le h\le M\) and the nearest integer \(k\) to \(h\sqrt d\), the positive integer \(|dh^2-k^2|\) is at least one, while \(h\sqrt d+k\le3M\sqrt d\). At most \(6U+1\) points can fall into the forbidden arc. Take \(M=48U\), so fewer than \(M+1\) integers are ruled out by all six differences. The positive square distance between a given old and leaf start has root at least \(q\). Its neighbouring squares are separated by at least \(2q-1>U\), proving uniqueness in the band of possible distances. For example, the seven windows fit into an integer interval of length \(2738q^2+U\).

## A matching to genuine additional old blockers

Suppose \(A\subset I_N\) is exact and those windows lie inside \(I_N\). Let \(C\subset I_U\) be the aligned old occupancy, consisting of the coordinates \(x\) for which all three sites \(a+q^2d+x\), \(d\in O\), lie in \(A\). For each \(x\in C\) put \(F_x=\{a+q^2f+x:f\in F\}\) and write \(t=|C|\). All \(4t\) candidates are distinct and together square-difference-free. Independence within one leaf window holds because \(C\) occurs inside an independent old window. The choice of \(q\) gives independence between leaf windows. Every leaf is outside \(A\) because it has its three intended old square neighbours. The uniqueness of the visible squares gives exactly those three old blockers inside the union of old windows, even if the windows contain further unmatched old points.

For every \(C'\subseteq C\), the \(4|C'|\) leaves of \(C'\) have at least \(4|C'|\) distinct old blockers. Otherwise they could replace all of their blockers and improve the exact extremizer. Exactly \(3|C'|\) of those blockers lie in the old windows. Therefore the bipartite graph from \(C\) to old sites outside the three windows, joining a coordinate to every old site blocking at least one of its four leaves, satisfies Hall's condition. There is an injection from the \(t\) coordinates of \(C\) to additional actual old blockers. Using a witnessing leaf for each matched pair gives \(t\) square edges with disjoint endpoints, one leaf from each fibre. In particular, aligned occupancy \(t\ge cD(U)\) forces at least \(cD(U)\) distinct additional blockers. Full rank three cannot hold at all four leaves of any fibre.

There is a complementary sufficient condition for repeated full-rank-three leaves. Suppose the outside blockers of all candidates are covered by windows \(J_j\) of widths \(V_j\). Let \(m_j\) be the sum over the four leaf windows of the number of signed nonzero squares visible between that leaf window and \(J_j\). For a fixed old site in \(J_j\), each such signed square provides at most one candidate neighbour. If \(E\) is the number of leaves with at least one additional blocker, then
\[
 t\le E\le\sum_j m_j D(V_j).
\]
Every fibre has at least one such leaf by the preceding matching. A fibre without two compatible full-rank-three leaves has at least three. Hence the number of fibres with at least two compatible full-rank-three leaves is at least
\[
 \frac12\left(3t-\sum_jm_jD(V_j)\right)_+.
\]
This gives a condition involving actual root visibility and true small-window capacities. Its application requires a cover of the actual outside blockers with the stated budget. Old occupancy alone supplies no such cover.

## A reflected-root rule and its arithmetic bound

A different way to guarantee compatibility within a fibre uses a fixed integer \(c\) and requires a genuine old anchor \(z\) for each candidate \(y\) at old third point \(x\), with \(z+y=2x+c\). The reflection sends leaf differences to old-anchor differences up to sign and therefore preserves compatibility. For \(y=x+\epsilon r^2\), the anchor square relation gives \(|c-2\epsilon r^2|=s^2\), with positive roots \(r,s\). There are no such sites when \(c=0\). Otherwise the indefinite and definite norm equations \(s^2-2r^2=\pm c\) and \(s^2+2r^2=|c|\) give at most \(O(\tau(|c|)\log(2N))\) solutions for all signs in an interval of length \(N\). This is the [primitive residue and norm-unit count](antipodal-short-square-matchings-and-forest-losses.md#a-bound-for-a-fixed-pair-across-the-shifts). In particular a fixed reflection supplies root options of subpolynomial order, even if the anchors and third points are all occupied.

The rule does occur on an untouched exact host. In
\[
 A=\{0,6,8,11,14,19,21,26,32,38,40,43,45\}\subset I_{46},\qquad D(46)=13,
\]
use \(c=-27\). At \(x=26\) the leaves \(17,25\) reflect to the old anchors \(8,0\). Their complete blocker triples are \(\{8,21,26\}\) and \(\{0,21,26\}\). At \(x=32\) the leaves \(23,31\) reflect to \(14,6\), with complete blockers \(\{14,19,32\}\) and \(\{6,32,40\}\). Thus a shared reflected root rule can be genuinely repeated at two old sites. The norm bound limits extending a fixed rule to polynomially many candidates per third point.
