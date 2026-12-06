# Simultaneous Pythagorean triangles in three prescribed extremal windows

Let $I_n=\{0,\ldots,n-1\}$, let $D(n)$ be its square-difference-free capacity, and take any three full-interval maximum sets $A,B,C$. They are specified independently and are kept unchanged. Put $M=D(n)$ and $\tau_*=\max_{1\le t\le 10n}\tau(t)$. We give a choice of starts in a common interval of length $O(n)$ for which at least
\[
                        c\,M^2/(n\tau_*)                            \tag{1}
\]
pairwise vertex-disjoint Pythagorean triangles occur. Each uses one point of each window, in the order $x,x+9r^2,x+25r^2$, with all three edge lengths $(3r)^2,(4r)^2,(5r)^2$. Hence a repair of this placement must delete at least twice (1). The bound holds for some placement of each separately specified triple of maxima, with an absolute constant. It also holds in mean for the placement box below.

This exceeds the quantity $M n^{-1/4}$, the order of the natural budget $M\lfloor n^{3/4}\rfloor/n$ in the prefix-extension problem, by a factor $n^{0.0080764-o(1)}$ or more. This numerical comparison uses the project’s uniform lower estimate $D(n)\gg n^{0.758076425}$ and the elementary maximal-order bound $\tau_*=n^{o(1)}$. The three windows occupy a span $O(n)$, whereas the prefix budget refers to a separate extension experiment. [Uniform lower estimate](nested-interval-amplification.md)

### Three compatible square edges in one layout

For sufficiently large $n$ set $R=[2\sqrt n,2.1\sqrt n]\cap\mathbb Z$. For each $(a,b,c,r)\in A\times B\times C\times R$, use the unique layout
\[
                    h=9r^2+a-b,\qquad g=25r^2+a-c.
\]
The three windows have starts $0,h,g$. All generated layouts lie in the fixed integer box $34n\le h\le42n$, $98n\le g\le112n$. The three windows are disjoint for every pair of starts in this box. At the assigned starts, the three labeled points $(a,h+b,g+c)$ form the desired triangle. Different label/root tuples generating the same triangle in the same layout must agree because the first two coordinates determine the positive root.

Write $e_\ell$ for the number of these triangles in layout $\ell=(h,g)$ and $d_\ell(v)$ for the degree of one vertex in the three-partite hypergraph of these triangles. Then
\[
 \sum_\ell e_\ell=M^3|R|,\qquad
 \sum_{\ell,v} d_\ell(v)^2\ll M^3\sqrt n+\tau_* M^4.                \tag{2}
\]
The diagonal contributes $3M^3|R|$. For two distinct triangles at a common fixed vertex their positive parameters $r,r'$ differ. Given $t=r'^2-r^2\ne0$, there are at most $\tau(|t|)$ ordered positive-root pairs, by factoring the difference of squares. At the common first vertex the other label differences are $9t$ and $25t$. For each of its $M$ choices, sum over ordered pairs from $B$; that pair fixes $t$, leaving at most $M$ ordered pairs from $C$ of the prescribed difference. This bounds the contribution by $\tau_*M^4$. At the second or third vertex the other two coefficients are signed members of $\{9,16,25\}$ and are again nonzero. The same bound applies. Here $|t|\le 10n$ throughout.

A hypergraph has a matching of size at least $e_\ell^2/\sum_v d_\ell(v)^2$ when $e_\ell>0$. In a uniform random ordering of its hyperedges keep those earlier than every intersecting hyperedge. Each edge survives with probability at least $1/\sum_{v\in e}d_\ell(v)$, and Cauchy–Schwarz yields the claim. Empty layouts contribute zero. Another Cauchy–Schwarz inequality, now over all layouts, gives
\[
 \sum_\ell \nu_\ell\ \ge\ 
 \frac{(\sum_\ell e_\ell)^2}{\sum_{\ell,v}d_\ell(v)^2}
 \gg nM^2/\tau_* \qquad (M\ge\sqrt n).
\]
The box has $O(n^2)$ layouts, proving (1) for its uniform mean. Since $\nu_\ell\le M$, at least $c'M/(n\tau_*)$ of the box attains at least half the stated mean lower bound, after choosing a suitable absolute $c'>0$.

### Prescribing the two gaps to much less than the window width

Fix $C_0>1$. For each successive pair of windows specify an integer lower bound $n\le H_i\le C_0 n$ on its start difference, and a common integer menu length $L\le n$. Write $\epsilon=L/n$ and $\tau_{C_0,n}=\max_{1\le t\le O_{C_0}(n)}\tau(t)$, with the constant large enough for the construction below. If $\epsilon^3\sqrt n$ is sufficiently large in terms of $C_0$, the uniform average over the two menus $[H_i,H_i+L]$ of the maximum disjoint triangle count is at least
\[
                  c_{C_0}\frac{\epsilon^6 M^2}{n\tau_{C_0,n}}.       \tag{3}
\]
One fixed Pythagorean triple of coefficients suffices for this entire average. Its coefficients may depend on the input sets and the menus. For $H_1=H_2=n$ both gaps of empty positions range from 0 to $L$; the total containing interval has length at most $3n+2L$. In particular $L=\lceil n^{0.999}\rceil$ yields a placement in which the disjoint triangle count exceeds $M n^{-1/4}$ by a factor at least $n^{0.0020764-o(1)}$. Empty positions of a particular layout could still support other legal sets.

To prove (3), first discard the outer $\lfloor n/25\rfloor$ positions at both ends *for the count only*. The ten safe base-25 digits give $10D(\lfloor n/25\rfloor)\le M$, so each of the three specified full maxima retains at least $4M/5$ of its labels in the interior. Partition this interior into bins of at most $\lfloor L/100\rfloor$ consecutive positions. In each shore choose a densest bin and trim its label count to a common $m\gg\epsilon M$. Take its first position to be $a_0,b_0,c_0$, respectively. These labels belong to the original maxima and the physical layout uses all original points.

Put $S_1=H_1+L/2+b_0-a_0$, $S_2=H_2+L/2+c_0-b_0$. Both are in $[c n,(C_0+2)n]$ for an absolute $c>0$, including when $L/n\to0$. The required ratio $t=\sqrt{S_2/S_1}$ consequently belongs to a fixed compact subinterval of $(0,\infty)$. Its rational-circle parameter $x=t/(1+\sqrt{1+t^2})$ lies in a compact subinterval of $(0,1)$. Choose an integer $Q=\lceil C_1/\epsilon\rceil$ and let $k$ be the nearest integer to $Qx$. With $C_1$ sufficiently large in terms of $C_0$, the positive integers
\[
             u=Q^2-k^2,\quad v=2Qk,\quad w=Q^2+k^2
\]
satisfy $u^2+v^2=w^2$, $u,v\asymp_{C_0}\epsilon^{-2}$ and $|(v/u)^2S_1-S_2|\le L/100$. This follows by the bounded derivative of $(2x/(1-x^2))^2$ on the stated compact interval.

Take integer multipliers $r$ in $[r_0,(1+c_1\epsilon)r_0]$, with $r_0=\sqrt{S_1}/u$ and $c_1>0$ small enough in terms of $C_0$. Then $|u^2r^2-S_1|, |v^2r^2-S_2|\le L/20$. There are $\asymp_{C_0}\epsilon^3\sqrt n$ choices. If necessary retain a fixed lower-proportion subset so its size $R_0$ satisfies $R_0\le m$; this is possible since $M\ge\sqrt n$. For every triple of retained labels and every such root the two **consecutive** start differences
\[
                      u^2r^2+a-b,\qquad v^2r^2+b-c
\]
belong to their two prescribed menus. The coefficient for the first-to-third distance is $w^2$. Since all three are nonzero, the same divisor counting gives total squared degrees at most $O(\tau_{C_0,n}m^4+m^3R_0)=O(\tau_{C_0,n}m^4)$. The root differences have absolute value $O_{C_0}(n)$ uniformly as $\epsilon$ varies. There are $m^3R_0$ triangles summed over at most $(L+1)^2$ layouts. Taking the mean as in (2) gives $\gg m^2R_0^2/(\tau_{C_0,n}L^2)$, which is (3).

### Adding prescribed windows to a tree

The same order of magnitude on the exponent scale survives the addition of any fixed tree branches to the triangle. More precisely, let a fixed graph be built from this triangle by repeatedly attaching one leaf. For every vertex specify a full-interval maximum in $I_n$. One can place all its windows disjointly within a span $O_K(n)$ and obtain $M^2 n^{-1-o(1)}$ vertex-disjoint copies of this graph, with the entire distinguished triangle Pythagorean and every additional edge an actual square. Extra square edges between copies or within a copy do not affect the statement. When starting from a single vertex with no triangle, the same argument packs $Mn^{-o(1)}$ vertex-disjoint copies of any fixed tree.

For the induction let $P$ be the $p$ distinct labels at the chosen existing parent among the disjoint copies still retained, and let $B$ be the $M$ labels in the new window. For $x\in P,y\in B$ and $\sqrt{Ln}\le r\le\sqrt{(L+1)n}$ assign the relative start $u=r^2+x-y$. Choose the fixed $L$ large enough for this child to lie to the right of all windows placed so far. There are $O_L(n)$ possible starts and $\gg_L pM\sqrt n$ edges counted across them. For a fixed label on the first shore, two incident edges in the same layout with different roots give a nonzero prescribed difference between labels on the second shore, with at most $\tau_*$ possible positive-root pairs. The reverse argument handles the other shore. The sum of squared degrees over all starts is at most
\[
 O_L\big(pM\sqrt n+\tau_*(pM^2+Mp^2)\big).
\]
The root-square difference of a colliding pair has absolute value below $n$, so the same $\tau_*$ suffices. Mean matching size is $\gg_L p/\tau_*$ for $p\le M$ and $M\ge\sqrt n$. Choose a start attaining that bound and retain precisely its matched copies. This constructs the common layout inductively. The construction applies without using the independence of $A,B,C$ in the counting step; their extremality allows direct comparison to the true scale budget. It produces a layout with many unavoidable edges, and leaves open whether a different adaptive layout can always give a small repair.

[Finite checker](../../work/check_pythagorean_triangle_matchings.py)
