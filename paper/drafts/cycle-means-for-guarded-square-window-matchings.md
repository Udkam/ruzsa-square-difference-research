# Cycle means in square conflict matchings between windows

Write \(I_N=[0,N)\cap\mathbb Z\) and let \(D(N)\) be the largest size of a subset of \(I_N\) with no positive square differences. Given such a set \(A\) and a positive shift \(h\), an arrow \(x\to y\) represents a conflict between the physical points \(x\) and \(y+h\), with both original labels in \(A\). In a matching, each original label has at most one outgoing and at most one incoming arrow. A positive arrow has a nonzero square conflict. The earlier [forest bound](antipodal-short-square-matchings-and-forest-losses.md) uses a width condition forbidding an immediate return over a block pair.

Partition the original labels into integer windows with respective left endpoints \(b_i\), each of length at most \(W\). On a positive arrow from window \(i\) to window \(j\), write \(y+h-x=e r^2\), with \(e=\pm1\) and \(r\ge1\). Its signed deviation from the window displacement is
\[
 c(x,y)=e r^2-(b_j-b_i)=h+(y-b_j)-(x-b_i).\tag{1}
\]
The second equality also defines \(c\) for a collision, by putting \(r=0\).

## When a cycle-rich support has a matching loss

Fix a graph of permitted pairs of distinct windows. For each permitted pair \(i,j\), take a nonempty menu of square values visible between the translated windows, and use the signed values for each of the two orientations. Assume the windows are farther apart than \(h\), so that their order determines the sign. The menu may use the same choices in both directions or it may use actual compatible square values and extra choices to give a nonempty menu in each direction. Let \(c_{ij}^*\) be the largest signed deviation among the values for orientation \(i\to j\). A matching supported on this graph may use only its admitted choices. The geometry of any admitted values gives \(|c_{ij}^*|\le W-1+h\).

For a component \(C\), let \(\rho_C\) be the largest mean value of \(c_{ij}^*\) around a directed simple cycle, allowing a return on a single pair as a cycle of length 2, and let \(d_C\) be its diameter in edges. Suppose \(\rho_C\le h-\lambda\), where \(\lambda>0\). For a singleton the permitted matching is empty. In every other component there exist real numbers \(v_i\) such that
\[
 c_{ij}^*+v_i-v_j\le h-\lambda,
 \qquad \max_{i\in C}v_i-\min_{i\in C}v_i\le d_C(W-1+2h-\lambda).\tag{2}
\]
To obtain them, give each pair orientation weight \(c_{ij}^*-(h-\lambda)\) and use for \(v_j\) the maximum weight of a walk from a specified root of \(C\) to \(j\). All directed cycles have nonpositive weight. Deleting repeated segments gives a maximum over finitely many simple paths. Appending an edge gives the first inequality. For any pair of vertices, a path of length at most \(d_C\) in each direction has weight at least \(-d_C(W-1+2h-\lambda)\). Adding such a path establishes the second inequality. Conversely, summing the first inequality around a directed cycle implies the stated mean bound.

The adjusted local coordinate \(x-b_i-v_i\) now drops by at least \(\lambda\) on every retained arrow by (1). A matching on \(a_C=|A\cap\bigcup_{i\in C} I_i|\) original labels in \(C\) retains at most
\[
 a_C\left(1-\frac1{1+\lfloor (W-1+\operatorname{osc}_C v)/\lambda\rfloor}\right)\tag{3}
\]
arrows. Each component of the matched arrows is a path on at most \(1+\lfloor (W-1+\operatorname{osc}_C v)/\lambda\rfloor\) labels, including singleton paths. The loss is a fixed fraction if the block-graph diameters are bounded and \(h,\lambda\) are comparable to \(W\). When explicit offsets are available, (3) can use their actual oscillation, independently of graph diameter.

For a concrete class, take \(W=q^2\) with \(q\) a positive multiple of 5, set \(h=(18/25)W=2(3q/5)^2\), and partition the integers into windows of length \(W\) with left endpoints \(t+iW\). Include all pairs whose index differences are \(u^2\), where \(2q\le u\le\sqrt{B/8}\) and \(B=\lfloor N/W\rfloor-1\) is a lower bound for the number of complete windows inside \(I_N\). Assume \(B/W\to\infty\). The only visible positive square for such a pair is \((qu)^2\). Indeed the total deviation from the start difference is at most \(W-1+h<2W\), while the closest square gap is \(2qu-1\ge4W-1\). Consequently \(c_{ij}^*=0\) in both directions and \(v_i=0\) works. There are \(\gg B^{3/2}\) pairs and \(\gg B^2\) distinct undirected four-cycles. For the cycles choose distinct \(u,v\) in \([\sqrt{B/16},\sqrt{B/8}]\) and use index offsets \(0,u^2,u^2+v^2,v^2\) from any of the first \(\lfloor B/2\rfloor\) complete windows. Each cycle has at most a fixed number of such descriptions.

In this example more than half the coordinate range lies below \(h\), and an admitted arrow must originate at a label with \((x-t)\bmod W\ge h\). Average over the \(W\) integer origins \(t\pmod W\). For some origin every matching has at most \((1-h/W)|A|=7|A|/25\) arcs in this entire family of pairs. If \(A\) is exact, put \(\Delta_h=D(N+h)-D(N)\). Kőnig's theorem gives a labelled matching of size at least \(|A|-\Delta_h\), and at most \(|A|/2\) possible collision arrows, since \(2h\) is square. Thus for that origin every largest labelled matching has at least \(11|A|/50-\Delta_h\) positive arcs outside the displayed family. The family is specified by only the square steps on this particular grid.

## A necessary condition for a general block graph

Let \(M\) be any labelled matching of size \(m=|A|-\delta\), allowing collisions. Its lower and upper sums of local coordinates telescope:
\[
 \left|\sum_{(x,y)\in M}\bigl(c(x,y)-h\bigr)\right|\le\delta(W-1).\tag{4}
\]
The sum over matched targets minus matched sources also equals the sum over unmatched sources minus unmatched targets. Both unmatched sets have \(\delta\) labels, whose local coordinates are in \([0,W-1]\).

Project \(M\) to a directed multigraph on the \(J\) windows and retain the individual edge deviations. Decompose its edges into directed simple cycles, allowing loops, and directed simple paths. There is a decomposition with at most \(\delta\) nonempty paths. To see this, delete cycles until the directed graph is acyclic, then remove paths from surplus to deficit vertices. Total surplus is at most \(\delta\), since matched sources and targets come from the same old labels with only \(\delta\) omissions on each side. Each path has at most \(J-1\) edges.

Fix \(\lambda>0\). In any such decomposition, let \(Q\) be the number of edges in cycles whose mean deviation is at least \(h-\lambda\), together with the edges in paths. By (1) the excess of any edge over \(h\) is at most \(W-1\), and the other cycles have excess at most \(-\lambda\) per edge. Equation (4) gives
\[
 Q\ge\frac{\lambda m-\delta(W-1)}{W-1+\lambda}.\tag{5}
\]
At most \(\delta(J-1)\) of these edges can be in paths. In particular a perfect labelled matching requires a positive fraction of its edges in cycles with mean deviation at least \(h-\lambda\) when \(\lambda\) is comparable to \(W\). This statement concerns each cycle decomposition. The bound can include cycles using collisions or edges within a window, and the term \(\delta(J-1)\) can be large away from a plateau.

## Exact boundary with single-square block pairs

Take the unedited exact host
\[
 A=\{0,5,10,13,15,20,27,32,34,37,39,42,44,47\},\qquad D(48)=D(50)=14.
\]
At shift 2, use the windows of length 3 with left endpoints divisible by 3. A positive directed cycle is
\[
0\longrightarrow47\longrightarrow20\longrightarrow27\longrightarrow0.
\]
These are the sole old labels in their four windows, with starts \(0,45,18,27\), respectively. Each traversed pair has exactly one visible square, with roots \(7,5,3,5\) in order. In particular each pair forbids immediate backtracking by the earlier guard. The deviations in (1) are \(4,2,0,2\), so the cycle has mean exactly \(h=2\). The maximum positive matching has size 10 and can contain all four arrows. Including four collision arrows extends it to a perfect labelled matching. Thus a cycle through several fully guarded pairs can use every old label in those windows, even in a real Hall matching at a true plateau.

Equations (2)–(5) distinguish a class controlled by a coordinate decrease from the general case in which the signed square deviations can add up around cycles. A growth-exponent argument would need an upper estimate on the matching mass that can use cycles of mean deviation near \(h\) across many windows and shifts. This remains open here, as does controlling the path term uniformly when \(D(N+h)>D(N)\).
