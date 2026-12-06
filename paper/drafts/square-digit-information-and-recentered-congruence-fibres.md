# Square-digit information on true interval maximizers

Let \(D(N)\) be the maximum size of a subset of \(I_N=\{0,\ldots,N-1\}\) having no nonzero square difference. Write \(a,b\) for its lower and upper logarithmic exponents. We consider the ordinary coordinate of a uniformly sampled point of an actual maximizing set. The digit variables below belong to that one point; they are different from independent samples of subsets in several windows.

## An observable one-digit test on the whole maximizer

Let \(A\subset I_N\) be square-difference-free, \(M=|A|>0\). Choose an integer radix \(U=q^2\ge4\), \(k=\lceil\log_U N\rceil\), and write the uniform point as \(X=\sum_{i=0}^{k-1}U^i X_i\), padding leading zeroes. Put \(d=D(U)\), and let \(W\) be any finite auxiliary observation jointly distributed with \(X\). For each position \(i\), knowing \(W\) and all digits except \(X_i\), form the section of \(A\) in that coordinate. Its cardinality is at most \(d\): points in the section differ by the square multiple \(U^i\) of their digit differences. It can, if desired, be extended to any square-difference-free digit set containing it.

Independently redraw the missing digit from \(\mathcal L(X_i\mid W)\) and let \(e_i\) be the probability of missing the chosen section or its legal extension. Then, with \(h\) binary entropy in nats,

\[
\log M \le H(W)+k\log d+\sum_{i=0}^{k-1}
       \bigl[h(e_i)+e_i\log(U/d)\bigr].
\tag{1}
\]

For fixed \(W=w\) and fixed remaining digits, the redrawn digit has the same law \(p_i^w\) regardless of those remaining digits. If it misses the proposed list with conditional probability \(e\), partitioning into membership and nonmembership bounds \(H(p_i^w)\) by \(h(e)+(1-e)\log d+e\log U\). Average, use concavity of \(h\), and use \(H(X)\le H(W)+\sum_iH(X_i\mid W)\). The joint law of the true digits is arbitrary.

For an explicit peak-to-valley implication, choose square radices \(U\to\infty\) with \(\log_U D(U)\to a\); monotonicity and interval partitioning allow rounding valley widths to the next square. Take arbitrary peaks \(N\) with \(\log U=o(\log N)\) and arbitrary exact maximizers at these peaks. If \(a<1\), (1) gives

\[
\frac1k\sum_i e_i\ \ge\
\frac{b-a-H(W)/\log N-o(1)}{1-a+o(1)} .
\tag{2}
\]

In particular, a vanishing average error after a sublogarithmic observation would force \(a=b\). This criterion tests separate digit redraws; independence of a full resampled string is unnecessary. Finding such observations on the unconditioned peak maximizers remains open.

## A low-cost congruence which defeats independent digit generators

Choose a prime \(p\ge U\) coprime to \(U\), for instance \(U<p<2U\). In the original full radix coordinates, fixing \(X\bmod p\) and all digits except one determines the remaining digit, because its coefficient is a unit and its range has size at most \(p\). Thus for any nonempty residue slice \(A_c=\{x\in A:x\equiv c\bmod p\}\), every Cartesian product contained in \(A_c\) is a singleton. For a random original point and \(v>1\),

\[
\Pr\bigl(|A_{X\bmod p}|<M/(pv)\bigr)\le 1/v .
\tag{3}
\]

At any peak with \(\log U=o(\log N)\), take \(v\to\infty\), \(\log v=o(\log N)\). The observation uses at most \(\log p=o(\log N)\) nats and almost every resulting slice retains the original cardinality exponent. Producing the exact uniform slice as a mixture of independent full-digit generators requires at least \(|A_c|\) components and seed entropy at least \(\log|A_c|\). Sampling one uniformly chosen point as the seed achieves both bounds.

**Constant-error stability.** Suppose a mixture of digit product laws \(\nu=\sum_w p_w\nu_w\) has total variation distance at most \(\epsilon<1/3\) from the uniform law on \(A_c\). There must be at least \((1-3\epsilon)|A_c|\) distinct mode strings among its components. For seed entropy, the bound \(H(W)\ge (1-3\epsilon)\log|A_c|-h(3\epsilon)\) holds when \(3\epsilon\le 1/2\); more generally one may replace \(h(3\epsilon)\) by \(\log 2\).

To prove this, let \(\nu_w\) be a single product law. Set \(t=\nu_w(X\equiv c\bmod p)\), and let \(d_i\) denote the largest atom of its digit \(i\). Each weighted digit modulo \(p\) has that same largest atom. For any two independent finite-group summands with largest atoms \(\alpha,\beta\), the largest atom of the sum is at most \(\alpha\beta+(1-\alpha)(1-\beta)\). Indeed the dot product of their probability vectors at a prescribed sum is at most the dot product of their decreasing rearrangements; bound the product-sum of all remaining entries by the product of their total masses. Convolution also cannot increase the largest atom of either factor. If \(t>1/2\), every prefix sum and each \(d_i\) have modal probability at least \(t\). Iteration yields

\[
2t-1\le\prod_i(2d_i-1)\le\left(\prod_i d_i\right)^2.
\]

Hence the probability that the entire generated string differs from its componentwise mode is at most \(2(1-t)\); this also holds trivially for \(t\le1/2\). Averaged over \(W\) the decoding error is at most \(2\epsilon\), since the target slice always satisfies the congruence. The law of the decoded mode is within \(3\epsilon\) of the uniform slice. This proves the support bound. For entropy, project off-slice modes to any fixed point in the slice, couple the result to the uniform law with error at most \(3\epsilon\), and apply the finite-alphabet conditional entropy bound.

## Which information survives square recentering

There is a positive counterpart for the very same starting maximum. A finite adaptive procedure asks for the residue of the uniform point of \(A\) modulo integers \(m_1,m_2,\ldots\). Each query, including the decision to stop, depends only on previous answers. Let \(C=\mathbb E\sum_j\log m_j\). At a reached leaf the transcript specifies one residue class modulo \(m=\operatorname{lcm}(m_1,m_2,\ldots)\). Augment the transcript by the residue modulo the square \(Q=m\,\mathrm{sf}(m)\), where \(\mathrm{sf}\) is the square-free kernel. The empty transcript uses \(m=Q=1\). For this final transcript \(W\),

\[
H(W)\le2C,\qquad \mathbb E\log(N/L_W)\le2C+\log 2 ,
\tag{4}
\]

where \(L_w\) is the number of points of \(I_N\) in the final class. Indeed the initial entropy chain costs at most \(C\) and the final answer costs at most \(\mathbb E\log(Q/m)\le C\). For each nonempty class \(L_w\ge N/(2Q)\): if \(Q\le N\) use \(\lfloor N/Q\rfloor\ge N/(2Q)\), and otherwise \(L_w=1\).

In the new coordinates, subtract the least element of the ambient class and divide by \(Q\). The resulting set \(B_w\subset I_{L_w}\) is square-difference-free and the conditional point is uniform there. The entropy identity is

\[
\log|A|=H(W)+\mathbb E\log |B_W|.
\]

In particular, for **every exact maximizer** in the original complete interval,

\[
0\le\mathbb E\log\frac{D(L_W)}{|B_W|}\le H(W)\le2C .
\tag{5}
\]

The middle inequality uses \(D(L_W)\le D(N)=|A|\). For a nonmaximal \(A\) add \(\log(D(N)/|A|)\) to the right. Thus \(C=o(\log N)\) preserves the scale and optimality exponents with probability \(1-o(1)\), by Markov's inequality. In particular if \(N\) is at a genuine upper peak, almost every normalized fibre remains at that peak in both its size exponent and the exponent of its ambient true capacity. Before recentering, (3) allows the same fibres to have maximal independent-digit generation cost.

**An upper-transfer criterion on completed optimizers.** Fix \(s>0\). Suppose that for every sufficiently large \(N\) there is an exact maximizer and a residue procedure as above with \(L_w<N\) on all nonempty leaves and

\[
H(W)\le s\,\mathbb E\log(N/L_W).
\tag{6}
\]

Then \(D(N)\ll_s N^s\). Use strong induction: at the leaves replace \(|B_w|\) by the full maximum \(D(L_w)\le c L_w^s\). The entropy identity and (6) bound \(\log D(N)\) by \(\log c+s\log N\). A different completed maximum may be used for the next induction step. One need only establish (6) on strict upper records of \(D(N)/N^s\): if the ratios were unbounded, an arbitrarily large new record would have every smaller \(D(L_w)/L_w^s<D(N)/N^s\), contradicting the same calculation. Establishing (6) for \(s\) tending to the valley exponent is the unresolved compression step. If a modulus identifying the entire point is allowed, (6) for that choice is just \(\log D(N)\le s\log N\). To obtain an independent transfer, one can require every positive leaf width to belong to \([N^\eta,N^{1-\eta}]\) for a fixed \(0<\eta<1/2\). The proof above still applies with this extra requirement.

**Including the true deficit in each fibre.** Write \(F_s(t)=\log(D(t)/t^s)\). Before replacing each leaf by its whole interval capacity, the identity reads
\[
 F_s(N)=\mathbb E F_s(L_W)+H(W)-s\,\mathbb E\log(N/L_W)
                  -\mathbb E\log\frac{D(L_W)}{|B_W|}.              \tag{7}
\]
Thus, at a strict upper record and for any procedure with all \(L_w<N\), the entropy excess \(H(W)-s\,\mathbb E\log(N/L_W)\) is strictly greater than the loss against complete local optimizers. The sufficient inductive criterion still works if the right side of (6) is increased by this actual mean loss. It leaves an alternative to finding a low entropy partition. A large local loss can also permit a contradiction, provided its lower bound follows from the genuine integer cross edges or another independently verified constraint.

## An exact interval example

In \(I_{73}\) take \(A=E\cup(50+E)\), where \(E=\{0,2\}+5\{0,1,2,3,4\}\). This is one of the [enumerated exact maximizers of size 20](ranked-type-homogenization.md#L138). With radix \(U=4\) and prime \(p=5\), \(X\bmod 5\) costs just one bit: both nonempty fibres have ten points. Each requires ten point-mass components for an exact independent-digit mixture. After revealing \(X\bmod25\), each of the ten resulting classes in \(I_{73}\) has ambient length three in normalized coordinates and carries precisely \(\{0,2\}\). Every quotient is therefore an exact maximizer in \(I_3\), so the deficit in (5) is zero. Here the loss of independent-digit structure and recovery of exact arithmetic optimality can be read from the same full-interval optimizer.

The entropy-to-scale ratio of this square cut is exactly \(\log(10)/\log(73/3)=0.7213957883\ldots\). On all twelve exact maximizers, the one-step criterion (6) at \(s=3/4\) holds for none with \(Q=4,9,16\) and for exactly five with \(Q=25\). Their lexicographic indices are \(2,3,4,8,10\) in the linked enumeration, counting from one. These classifications use the integer comparison
\[
20^{80}\prod_{r:c_r>0} L_r^{3c_r}\le 73^{60}\prod_{r:c_r>0}c_r^{4c_r},
\]
where \(c_r=|A\cap(r+Q\mathbb Z)|\) and \(L_r=1+\lfloor(72-r)/Q\rfloor\). The classification and the ten exact quotient sets can be reproduced with the existing enumeration script. The ratio at larger lengths remains to be determined. [Finite verification](../../research/ranked_extremizer_pairs.py)
