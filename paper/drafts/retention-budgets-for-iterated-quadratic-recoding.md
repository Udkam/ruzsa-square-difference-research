# Retention budgets for iterated quadratic recoding

The [quadratic matching obstructions](disjoint-square-conflicts-in-quadratic-recoding-menus.md) force real deletions from the image of a Cartesian product. A deletion count has to be normalized by the subsequent scale growth before it can obstruct transfer of an exponent. The following exact bookkeeping separates this issue from control of the actual square graph.

## Folded multiplication and its logarithmic loss

Suppose a step takes a set of size \(S_i\) in width \(n_i\) to a set of size \(S_{i+1}\) in width \(n_{i+1}\). Let the fold be an integer \(k_i\ge2\) and write
\[
 n_{i+1}=c_i n_i^{k_i},\qquad S_{i+1}=r_i S_i^{k_i},\qquad
 P_0=1,\quad P_j=\prod_{i<j} k_i .
\]
Here \(c_i\ge1\) measures width overhead and \(0<r_i\le1\) measures total retained fraction, including duplication and deletion. Successive division by \(P_j\) gives the exact identity
\[
\frac{\log S_j}{\log n_j}
 =\frac{\log S_0-\sum_{i<j} P_{i+1}^{-1}\log(1/r_i)}
        {\log n_0+\sum_{i<j}P_{i+1}^{-1}\log c_i}.             \tag{1}
\]
Upper bounds on the two nonnegative sums give corresponding lower bounds for the exponent. In particular, losses and width overhead bounded by a constant per folded step cost \(O(1/\log n_0)\) in the exponent, uniformly through arbitrarily many steps. This still holds if their logarithms are \(O(k_i)\), as for a constant factor per constituent multiplication, since \(k_i/P_{i+1}=1/P_i\). The comparison applies to the scales reached by the construction. Covering intermediate widths requires a separate overlap condition, for instance the [summable reach-chain criterion](arbitrary-finite-reach-for-multiplicative-capacity.md).

For exact squaring of widths, \(\log n_i=2^i\log n_0\). A loss \(r_i=n_i^{-\delta_i}\) then subtracts exactly \(\delta_i/2\) from the exponent at that step. Thus a bound on \(\sum_i\delta_i\) is the appropriate retention budget in this regime. For example, a guarantee \(\log(1/r_i)\ll(\log n_i)/(\log\log n_i)^{1+\eta}\), \(\eta>0\), gives a total normalized loss that tends to zero as the starting width tends to infinity. A bound \(\log(1/r_i)\ll\log\log n_i\) gives the stronger total bound \(O(\log\log n_0/\log n_0)\).

## What disjoint-edge certificates can force

If a finite graph contains only the edges in one matching, an independent set can keep at least half its vertices. More generally a graph given by at most \(J_i\) matchings has maximum degree at most \(J_i\), so it has an independent set of relative size at least \(1/(J_i+1)\). These are statements about the relaxation that keeps only the certified edges. To infer the same retention from the entire integer image, one also needs to control the other actual square edges and its cardinality before deletion.

Consequently, even a perfect matching of square conflicts at every exact squaring step cannot, through its matching certificates alone, charge more than
\[
             \sum_{i\ge0}\frac{\log 2}{2^{i+1}\log n_0}
             = \frac{\log 2}{\log n_0}
\]
against the propagated exponent. Allowing any fixed polylogarithmic number \(J_i\) of complete matching layers per step still costs only \(O(\log\log n_0/\log n_0)\) in this relaxation. The exact-seed quadratic lower bound \(\Omega(D(n_i)^3/n_i)\) is an absolute deletion requirement; its certified matching alone also cannot produce a larger exponent charge. A stronger arithmetic obstruction must force polynomially small retention, or accumulating normalized losses, or width overhead of comparable size. It must also address the possibility of choosing the recoding rule at each step.

Fixed ordinary dilation has a different budget. If \(n_i=q^i n_0\), a fixed loss on every step has to be compared with the fixed increment \(\log q\). A retained fraction \(r\) each time can then cost \(\log(1/r)/\log q\) in the limiting exponent. The vanishing costs above use multiplicative growth of the **logarithm** of the width.
