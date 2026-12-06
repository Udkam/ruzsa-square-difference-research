# Real square wedges across integer affine slopes

Let \(A,B\subset I_N=[0,N)\cap\mathbb Z\) be square-difference-free. For integers \(N\le m\le16N\), place the true square-edge graph of \(A+mB\) on the shared labels \(A\times B\). The map \((a,b)\mapsto a+mb\) is injective. One may discard edges with equal low labels. Write \(E_m\) for the selected edge count and \(J_m=\sum_v\binom{d_m(v)}2\) for its shared-endpoint count. The total of the \(J_m\) is the joint quantity behind the [matching bound from degree moments](joint-high-difference-moments-in-affine-rows.md), with the coefficient allowed to vary. The [first-moment slope count](averaged-affine-square-edges-from-real-gaps.md) counts one high gap at a time.

## A fixed wedge with nonproportional gaps uses few coefficients

Fix a centre \((a,b)\) and two distinct neighbouring labels \((a_i,b_i)\), \(i=1,2\). Put \(h_i=b_i-b\ne0\), \(d_i=a_i-a\), \(\eta_i=|h_i|\), and \(\delta_i=\operatorname{sgn}(h_i)d_i\). A simultaneous square witness has positive roots with \(r_i^2=m\eta_i+\delta_i\), so
\[
 \eta_2r_1^2-\eta_1r_2^2=C,
 \qquad C=\eta_2\delta_1-\eta_1\delta_2.                         \tag{1}
\]
When \(C\ne0\), this fixed labelled wedge can survive for only \(N^{o(1)}\) choices of \(m\), uniformly over all the labels.

To see the uniformity, write \(\eta_1\eta_2=kg^2\) with \(k\) squarefree, and put \(X=\eta_2r_1\), \(Y=gr_2\), \(n=\eta_2C\). Then \(X^2-kY^2=n\ne0\) with \(|n|\ll N^3\) and \(1\le X+\sqrt kY\ll N^2\). If \(k=1\), factoring \((X-Y)(X+Y)=n\) gives at most \(O(\tau(|n|))\) possibilities. Otherwise divide \(X,Y\) by their common divisor \(s\), where \(s^2\mid n\). A primitive pair \((x,y)\) of norm \(n'=n/s^2\) has \(y\) invertible modulo \(|n'|\), since a prime dividing both would also divide \(x\). The residue \(t=x/y\pmod{|n'|}\) satisfies \(t^2\equiv k\), with the unique residue understood when \(|n'|=1\). Squarefreeness of \(k\) gives at most \(2^{\omega(|n'|)+1}\) residues. An odd prime not dividing \(k\) has at most two roots and each lifts uniquely. At a prime dividing \(k\), the only possible prime-power modulus has exponent one. At 2 there are at most four roots for an odd \(k\), and the even squarefree case vanishes modulo 4.

Two solutions in one residue class give a quotient of their positive numbers \(x+y\sqrt k\) in \(\mathbb Z[\sqrt k]\) with norm one. Multiplying by the denominator's conjugate, both coefficients in the numerator are divisible by \(|n'|\), by the congruence defining the residue. If the quotient is greater than one, its conjugate is its positive reciprocal. Its two integer coefficients are positive and its value exceeds 2. Hence a residue class has \(O(\log(2N))\) solutions in the displayed size range, irrespective of the discriminant or regulator. Summing over \(s\) gives \(O(\tau(|n|)^2\log(2N))=N^{o(1)}\) possibilities. Each root pair determines \(m\) uniquely by (1) and the original square equations.

## Proportional gaps and the good-gap subgraph

If \(C=0\), the three labels are collinear in the genuine input coordinate plane, since \(d_1/h_1=d_2/h_2\). A simultaneous witness moreover forces \(|h_1|/|h_2|\) to be a rational square. Thus the two high gaps have the same squarefree kernel \(c\). On a fixed line from the original centre, all neighbours with high-gap squarefree kernel \(c\) have high coordinates \(b\pm cs^2\) for positive integers \(s\). There are at most \(2\sqrt{N/c}\) such coordinates, each determining at most one low coordinate on the line.

In particular, restrict the graphs to high gaps \(h\ge N^{1-o(1)}\) for which \(h/h_+\le N^{o(1)}\), with \(h_+\) the product of the primes congruent to one modulo four appearing exactly once in \(h\). Then \(\operatorname{sf}(h)\ge h_+\ge N^{1-o(1)}\). Each edge can share an endpoint in at most \(N^{o(1)}\) proportional-gap wedges. The total number of these wedges is at most \(N^{o(1)}\sum_mE_m\). The nonproportional wedge bound above therefore controls coefficient persistence without contamination from collinear labels on this subgraph. It does not bound how many distinct nonproportional wedges appear. Counting all triples of input labels still loses a factor of order \(N\) over the uniform random second-moment scale.

If the good gaps supply \(T^2N^{-o(1)}\) actual pairs, where \(T=|B|\ge D(N)N^{-o(1)}\), moving to the long-gap subgraph does not change the subpower scale of the first-moment lower bound. Indeed there are at most \(T D(H)\) pairs with gap at most \(H\). Choose \(H=N/N^{o(1)}\) using uniform amplification so this is a small fraction of the hypothesized good-gap count. Deleting equal-low-label edges is also harmless at that scale. On a good gap all prime-power factors except the squarefree part \(h_+\) have product subpower, so each equal-low-label root count is subpower. The contribution from equal low labels is at most \(|A|N^{o(1)}\) per retained gap before the high-pair multiplicity, while the good-gap lower bound is \(|A|^2N^{-o(1)}\) for a near-optimal low set.

## A small random coefficient menu and common deletion

Suppose the two original seeds are near optimal in the sense \(|A|,|B|\ge D(N)N^{-o(1)}\), with \(v=|A||B|\). On any selected true subgraphs of the slopes, uniformly for labels \(z\),
\[
          \sum_m d_m(z)\ll D(N)^2N^{o(1)},\qquad
          \max_m d_m(z)\ll D(N)N^{o(1)}.                             \tag{2}
\]
For the first estimate keep an old centre fixed. The root count of the earlier mean argument bounds the number of roots for a signed high gap \(h\) by \(O(\sqrt{N/h}\,\rho_h(d))\) per prospective low difference. With the low centre fixed, the prime-power estimate and square-residue fibres give \(\sum_{a'\in A}\rho_h(\pm(a'-a))\ll D(N)N^{o(1)}\). On the high side, shell summation gives \(\sum_{b'\in B\setminus\{b\}}\sqrt{N/|b'-b|}\ll D(N)\), since each band of high distances of size \(H\) has at most \(2D(H+1)\) points and the uniform amplification exponent is greater than \(1/2\). For the second estimate fix the coefficient. Each prospective high neighbour contributes only \(O(\sqrt{N/|h|})\) possible low endpoints by the length of the square-root interval and the injectivity of the low labels. The same high shell sum applies. These bounds do not require the high-gap hypothesis.

Assume now \(\sum_m E_m\ge v^2N^{-o(1)}\), as in the conditional good-gap regime. Sample \(r\) slopes independently and uniformly from the integer interval. Treat the resulting edge list as a multigraph on the shared input labels. An input deletion that works for all the sampled coefficients covers every occurrence. If the total edge count is \(E\) and the multigraph degrees are \(d(z)\), then any common deletion has size at least \(E^2/\sum_zd(z)^2\) by Cauchy–Schwarz. A matching gives a sharper denominator \(\sum_z d(z)^2-\sum_{u<v}p_{uv}^2\), where \(p_{uv}\) is the number of appearances of the edge \(uv\). In fact the closed line-graph neighbourhood of an occurrence of \(uv\) has size \(d(u)+d(v)-p_{uv}\). The random-order independent set on that line graph followed by Cauchy–Schwarz gives the sharper bound. In expectation, each \(p_{uv}\) is binomial, so this correction can be computed from actual edge persistence frequencies.

Averaging the quotient by Cauchy–Schwarz and using (2) gives
\[
 \mathbb E[\text{minimum common deletion}]
        \ge v N^{-o(1)}\min\left(1,\frac{rD(N)}N\right).               \tag{3}
\]
Indeed the mean of \(E\) is at least \(rv^2N^{-1-o(1)}\). The single-slope part of the expected denominator is at most \(r D(N)v^2N^{-1+o(1)}\), using the uniform degree bound and the mean edge upper bound. The distinct-sample part is at most \(r^2v^3N^{-2+o(1)}\), using independence of sampled coefficients, the uniform bound on accumulated degrees in (2), and the total mean degree. Taking \(r\) of order \(N/D(N)\) therefore provides a common deletion of order \(vN^{-o(1)}\) for some such menu. The result concerns a single input support that must work on all the sampled slopes. Separately adapting the deletion to the chosen coefficient remains unconstrained at a constant proportional scale.

The checker uses two untouched exact 10-point seeds in width 29. With equal-low-label edges removed, it verifies 20,114 edges and 22,800 wedge occurrences over the 436 integer slopes. Of these wedges 1,316 have proportional gaps. The most persistent nonproportional labelled wedge occurs at three coefficients, whereas a proportional one occurs at nineteen. The checker also evaluates the common deletion bound for four sampled slopes using the exact edge persistence correction.
