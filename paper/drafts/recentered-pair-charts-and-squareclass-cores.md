# Recentered square windows, Hall deficiency and squareclass refinement

Let \(A\subset I_N=\{0,\ldots,N-1\}\) have no positive square difference, with \(N\ge3\). Draw \(X\) with a probability law \(\mu\) of support \(A\). A chart \(C\) of length \(L\) is a translated progression inside the ambient interval. The encoder may inspect the whole point and draw any chart containing it. At exponent \(s\), its price is \(I(X;C)-s\mathbb E\log(N/L)\). A quotient support without positive square differences has conditional entropy at most \(\log D(L)\). All logarithms below are natural. [General price dual](weighted-square-fibre-information-on-true-peaks.md) · [Earlier uniform-core criterion](greedy-information-prices-and-uniform-peak-cores.md)

## Exactly how a two-point chart can compress a true set

Allow every translated square-step window of lengths two and three. The length-two windows see at most one point, and every source point belongs to one. A length-three window can contain a pair precisely at its two endpoints. Therefore the available pairs are exactly the edges of the undirected graph \(G\) on \(A\) with \(xy\in E(G)\) when \(|x-y|=2q^2\) for a positive integer \(q\). This includes every root that fits in the actual interval.

Write \(t_j=(N/j)^s\), \(K=2t_3/t_2=2(2/3)^s\), and take \(0<s\le1\). Let \(N_G(T)\) be the open neighborhood of \(T\), and set
\[
 d=\max_{T\subseteq A\,\text{independent in }G}\bigl(\mu(T)-\mu(N_G(T))\bigr).
\]
The optimum over all random encoders is
\[
 \Phi=H(\mu)-\log(2t_3)+\Delta,\qquad
 \Delta=\max_{0<v_x\le K,\ v_x+v_y\le2\ (xy\in E)}\sum_x\mu_x\log v_x.                    \tag{1}
\]
Indeed the positive-weight dual normalizes the singleton constraints to \(t_2\mu_x\theta_x\le1\) and the pair constraints to \(t_3(\mu_x\theta_x+\mu_y\theta_y)\le1\). Set \(v_x=2t_3\mu_x\theta_x\). Length-three singletons have weaker constraints. In particular \(v\equiv1\) is feasible.

Let \(c=\min(K-1,1/4)\). Then
\[
           (c-c^2)d^2\ \le\ \Delta\ \le\ d\log K .                              \tag{2}
\]
To see the matching meaning of \(d\), make two copies of \(A\) with vertex capacities \(\mu_x\) and connect opposite copies along the edges of \(G\) in both directions. By max-flow/min-cut the maximum flow is \(1-\max_T(\mu(T)-\mu(N_G(T)))\), allowing all \(T\). For each \(T\), the set \(J=T\setminus N_G(T)\) is independent and \(N_G(J)\subseteq N_G(T)\setminus T\). Passing to \(J\) never reduces the excess. Symmetrizing the optimal edge flows yields weights \(w_{xy}\) on unordered edges with \(\sum_{y}w_{xy}\le\mu_x\) and \(2\sum_{xy\in E}w_{xy}=1-d\). Conversely any such weights give a feasible double-cover flow of that value.

On each edge, \(\log v_x+\log v_y\le0\). Summing with weights \(w_{xy}\) leaves unmatched mass \(d\), each of its log terms at most \(\log K\). For the other direction choose an independent \(T\) attaining \(d\). Set \(v=1+e\) on \(T\), \(v=1-e\) on its neighbors, and \(v=1\) elsewhere, with \(e=cd\). This respects all constraints. Both signs satisfy \(\log(1\pm e)\ge\pm e-e^2\) for \(0\le e\le1/4\). The weighted sum is at least \(ed-e^2\), giving (2).

Thus the counting lower bound \(H(\mu)-\log(2t_3)\) is attained exactly when a fractional pairing saturates all source mass. If the excess is at least \(u>0\), there is a genuine subset \(T\subseteq A\) with
\[
 \mu(T)-\mu(N_G(T))\ge u/\log K.
\]
Every pair in \(T\) avoids **both** positive squares and twice positive squares. Every twice-square edge from \(T\) into the rest of \(A\) ends in its displayed neighborhood. For a uniform near-extremal source this retains a fixed fraction whenever \(u\) is bounded below. Conversely every uniform source satisfies \(d\le D_{1,2}(N)/|A|\), where \(D_{1,2}(N)\) is the joint avoidance capacity. The existing joint lower constructions make an estimate on that capacity a substantive additional problem. [Joint squareclass constructions](several-squareclasses.md)

## A second squareclass permits more charts at a bounded information gain

For any \(j\ge0\) and \(q\ge1\), a subset avoiding the two classes still avoids both after dividing a single residue fibre by \(2^jq^2\). Indeed multiplying a square or twice a square by \(2^j q^2\) stays in their union. There is a general limit to what extra such certified charts can save at intermediate scales.

Suppose a random encoder outputs any integer-step chart \(W=a+t I_L\) containing \(X\), and factor its positive step as \(t=dq^2\) with \(d\) squarefree. In the parent quotient reveal \(J=((X-a)/t)\bmod d\). The nonempty child charts have square step \(td=(dq)^2\), lengths \(\ell_j\) summing to \(L\), and at most \(h=\min(d,L)\) different residues. If the parent charts are legal for the capacity argument, the change in information price to this square-only encoder satisfies
\[
 \begin{split}
  \operatorname{price}(W,J)-\operatorname{price}(W)
   &=H(J\mid W)+s\mathbb E\log(\ell_J/L)\\
   &\le \mathbb E\log\sum_j(\ell_j/L)^s
    \le (1-s)\mathbb E\log\min(d,L).                               \tag{3}
 \end{split}
\]
The first inequality is the Gibbs variational bound applied conditionally on each realized chart. The last uses concavity of \(u^s\) and \(\sum_j\ell_j=L\). The calculation actually needs only the membership of \(X\) in its parent. Random or point-dependent choices and arbitrary previous transcript information are allowed. Retaining the old transcript gives the stated upper bound, and merging identical child charts can lower the price further. For this prescribed refinement the constant is attained already on \(A=\{0,6\}\subset I_7\), with uniform source and the legal parent chart \(0+2I_4\). Its two quotient points are 0 and 3, its children have equal length, and their labels are equiprobable. [Earlier progression refinement under an additive capacity charge](peak-valley-progression-covers.md)

After any number of nested subdivisions whose composed step has squarefree kernel 1 or 2, (3) at the terminal chart costs at most \((1-s)\log2\) once. For a fixed family of allowed prime factors, the cost is at most \((1-s)\sum_{p}\log p\), with the sum over the distinct fixed primes contributing to the kernel. Thus making the extracted core divide safely by all dyadic steps provides no leading-order advantage from chart enlargement alone. More generally, suppose every square-only encoder costs at least \(\delta\log N\), but a legal integer-step encoder costs at most \(o(\log N)\). For \(0<s<1\), (3) forces
\[
       \mathbb E\log\min(d,L)\ge(\delta/(1-s)-o(1))\log N.           \tag{4}
\]
This comparison requires the refined lengths to be allowed by the square-only lower bound. For an intermediate band the lengths range from \(\lfloor L/d\rfloor\) to \(\lceil L/d\rceil\) when \(d\le L\). Bounded kernels preserve any slightly enlarged exponent band. A single growing prime can contribute a large kernel. The count concerns its size and probability of use. For contained windows with \(L\ge2\), \(d(L-1)\le N-1\), so \(\log\min(d,L)\le\tfrac12\log(2N)\). This also holds for \(L=1\).

Legality of the parent quotient improves the maximum possible saving. Write \(b=\limsup_{n\to\infty}\log D(n)/\log n\). For each realized chart put \(h=\min(d,L)\). Its conditional information increment is at most
\[
 \min\bigl((1-s)\log h,\ \log D(L)-s\log h+s\log 2\bigr).                \tag{5}
\]
Indeed, its conditional residue entropy is at most the entropy of the quotient point and hence at most \(\log D(L)\). Every child length is at most \(2L/h\). Combine this with (3). For any fixed \(\epsilon>0\), \(D(L)\le C_\epsilon L^{b+\epsilon}\) at all lengths. For \(L\ge2\) the containment of the progression gives \(hL\le 2N\), and \(L=1\) contributes zero. With \(y=\log h\) and \(B=b+\epsilon\), the second entry in (5) is consequently at most \(B\log(2N)-(B+s)y+O_\epsilon(1)\). The maximum of its minimum with \((1-s)y\) is at their intersection, up to the same additive constant. Taking expectations, then letting \(\epsilon\downarrow0\), gives the uniform upper bound
\[
 \operatorname{price}(W,J)-\operatorname{price}(W)
 \le \left(\frac{b(1-s)}{1+b}+o(1)\right)\log N.                       \tag{6}
\]
Thus every legal integer-step chart protocol can be converted at this cost. A specified square-only lower bound must again cover its child lengths. When \(b<1\), quotient independence strictly lowers the coefficient \((1-s)/2\) from the physical span estimate for \(s<1\).

## Sharpness against all translated square charts in an intermediate band

Suppose \(1/2<b<1\), as follows from the available lower and upper estimates for this problem. Choose upper-peak widths \(L\to\infty\), with \(M=D(L)=L^{b+o(1)}\), and any actual maximizing set \(E\subset I_L\). There is a prime \(p\in[M,2M]\) and a subset \(S\subset E\) of size \(\gg M/\log M\) whose residues modulo \(p\) are distinct. In fact every nonzero difference from \(E-E\) is smaller than \(L<M^2\), hence is divisible by at most one prime in this band. Averaging equal-residue pairs over the \(\gg M/\log M\) primes finds a \(p\) whose residue counts \(n_i\) satisfy \(\sum_i n_i^2\ll M\log M\). Cauchy–Schwarz gives the required number of occupied residues, and one may keep a representative of each. [Bounds establishing the required range of \(b\)](square-radix-equidistribution.md)

Set \(A=pS\subset I_N\), \(N=pL\), and \(U_0=\lfloor L/p\rfloor\). In the physical set every nonzero difference has \(p\)-adic valuation one, while its quotient \(S\) already avoids all squares. Thus the single integer-step chart \(pI_L\) is legal and costs exactly \(-s\log p\). For any square chart \(C=a+h^2 I_U\) wholly inside \(I_N\), at any translation and any positive root,
\[
 |A\cap C|\le
 \begin{cases}
 1,&p\mid h,\\
 D(\lceil U/p\rceil),&p\nmid h .
 \end{cases}                                                          \tag{7}
\]
In the first case the original points \(pS\) are all in different classes modulo \(p^2\). In the second case a position \(z\in I_U\) with \(a+h^2z\in pS\) lies in one residue class modulo \(p\). Putting \(z=z_0+pk\) and dividing the physical point by \(p\) gives a translate of \(h^2k\) in \(S\), proving (7).

Fix \(1/2\le s\le1\). Uniformly for \(U_0\le U\le N\) this gives
\[
       \frac{|A\cap C|}{U^s}\le N^{o(1)}U_0^{-s}.                     \tag{8}
\]
For \(U\le p\), (7) gives at most one point. For \(U\ge p\) use \(D(\lceil U/p\rceil)\le N^{o(1)}(U/p)^b\), uniformly in \(U\). The maximum of \(p^{-b}U^{b-s}\) on \([p,N]\) is at an endpoint. At \(p\) the value is \(p^{-s}\le U_0^{-s}\). At \(N\) the quotient by \(U_0^{-s}\) is \(L^{b-2bs+o(1)}\le L^{o(1)}\). This proves (8). The same bound holds to \(N^{o(1)}\) if the lower cutoff \(U_0\) is replaced by any \(U_0 N^{o(1)}\).

Take uniform \(X\) in \(A\). Conditional entropy is at most the logarithm of the actual occupancy. Consequently (8) bounds the price of **every** randomized square-chart encoder, using these lengths, below by \(\log |S|-s\log(N/U_0)-o(\log N)\). Conversely, assigning each point a containing ordinary window of length \(U_0\) costs at most \(\log |S|-s\log(N/U_0)\), since its label entropy is at most \(\log|S|\). The two bounds also apply, to the same logarithmic precision, in the fixed intermediate exponent band
\[
  N^\eta\le U\le N^{1-\eta},\qquad \eta=\frac{1-b}{1+b}.
\]
Indeed \(U_0=N^{\eta+o(1)}\), an ordinary window at the rounded lower endpoint is available, and the integer parent of length \(L\) lies strictly inside this band since \(b>1/2\). Subtracting the price of the one legal integer chart gives
\[
 \inf_{\text{square charts in band}}\operatorname{price}
       -\operatorname{price}(pI_L)
     =\left(\frac{b(1-s)}{1+b}+o(1)\right)\log N.                    \tag{9}
\]
For the endogenous lower cutoff \(U_0\), all children of the displayed integer chart also fit, so this is sharp against the best square encoder at the same leading coefficient as (6). For the fixed exponent band the assertion is the direct comparison (9), independent of endpoint rounding. The inner set \(S\) keeps \(D(L)/O(\log L)\) points from a true maximizer. Its integer image has size \(N^{b/(1+b)+o(1)}\); it is not an outer near-maximizer. Thus (9) identifies a genuine sharp gain from a growing squarefree kernel and the size limitation of this example.

## A real peak on which randomization changes the verdict

For uniform \(A\) of size \(M\), let \(\nu\) be the ordinary maximum matching size. In a deterministic encoder, points sharing a chart form disjoint pairs, while each unpaired point can take a length-two singleton. Relative to \(b_0=\log(M/(2t_3))\), the optimal deterministic price is exactly \((1-2\nu/M)\log K\) higher. An additional disjoint pair is beneficial since \(K>1\).

At \(s=3/4\), take the lexicographically 74th maximum set in \(I_{34}\),
\[
  A=\{0,3,10,13,15,18,20,23,30,33\}.
\]
Its graph consists of stars with centers 18 and 15 and respective leaves \(\{0,10,20\}\), \(\{13,23,33\}\), together with isolated vertices 3 and 30. The union of leaves and isolates is an eight-point subset avoiding the two classes, with just two neighbors. Both the ordinary and fractional matching numbers equal two. However the full random channel is strictly better even than random mixtures of uniform fractional pairs and uniform singletons. For one star, symmetry and concavity permit a common leaf value \(u\). The unconstrained stationary point of \(3\log u+\log(2-u)\) is \(u=3/2\), while \(1<K<3/2\), so at the maximum all leaves and isolates have value \(K\) and both centers have value \(2-K\). These values satisfy the center cap and attain the unconstrained upper bound with the leaf cap in place. Hence
\[
 \begin{array}{ll}
 \Phi_{\mathrm{det}}=b_0+\tfrac6{10}\log K=+0.0220557451\ldots,\\[2pt]
 \Phi=b_0+\tfrac8{10}\log K+\tfrac2{10}\log(2-K)=-0.0292254964\ldots.
 \end{array}
\]
A channel attaining the latter sends each center to one of its three edges uniformly. Each leaf uses its incident edge with probability \(K/(3(2-K))\) and otherwise its singleton. The isolated points use singletons. On a used edge the conditional probabilities of leaf and center are \(K/2\) and \(1-K/2\). This directly describes the nonuniform conditional distribution responsible for the sign change.

At the same exponent, all 308 maximum sets of \(I_{34}\), all 226 of \(I_{56}\), and all 12 of \(I_{73}\) pass the random price threshold zero with just these length-two and length-three windows. Deterministically the counts are 307, 226 and 12. All twelve sets at \(N=73\) admit a genuine perfect matching, including the two whose full-residue charts had strictly positive optimal prices in the previous test. At \(N=35\) there is an eleven-point maximum set with a fractional perfect pairing and no integral perfect pairing. The script enumerates real interval extrema, computes ordinary and double-cover matchings, and certifies the price signs by rational powers. [Executable finite check](../../work/check_recentered_twice_square_hall.py) · [Full-residue benchmark](greedy-information-prices-and-uniform-peak-cores.md)

The pair windows have constant length. Their leading price is \(H(\mu)-s\log N+O(1)\), so their finite successes and the new joint-avoidance core do not establish the original intermediate-scale condition or a stronger asymptotic bound on \(D(N)\).
