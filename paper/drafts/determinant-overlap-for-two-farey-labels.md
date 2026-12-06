# A determinant bound for overlaps of two rational frequencies

The [ordinary-progression descent](ordinary-progression-descent-for-farey-moments.md) has a critical case in which the second moment of a squared trigonometric sum is estimated separately with one or two denominator labels fixed. We count overlaps with one label fixed, keeping track of the number of active numerators at the other label. This gives a uniform saving.

## Result

Use the notation of the [descent](ordinary-progression-descent-for-farey-moments.md), in particular the record \(N\), the exponent \(\alpha=1-\delta\), \(m_X=D(N)(X/N)^\alpha\), and the squared synthesis norm \(U(X,Q,E)\) normalized by \(m_X\). Let
\[
 0<\delta<1/2,\qquad \frac{\delta}{2-\delta}<\lambda<1/3,\qquad
 c=\frac{(2-\delta)\lambda-\delta}{2}>0,
\]
\[
 \kappa=\min\{(1/3-\lambda)/2,\lambda/4\},\qquad
 \xi=\min\{c/5,\delta\kappa/2,\lambda/24\}.
\]
Then for \(X\le N,\ 1\le Q\le\sqrt X,\ E\subset[1,Q]\cap\mathbb N,\ |E|\le Q^\lambda\),
\[
 U(X,Q,E)\ \ll_{\alpha,\lambda,\epsilon} X^\epsilon Q^{2\delta+c-\xi}
 \qquad(\epsilon>0).
 \tag{1}
\]
For example, at \(\alpha=0.758\) and \(\lambda=0.16\) one has
\[
 c=0.01964,\qquad \xi=0.003928,\qquad 2\delta+c-\xi=0.499712.
\]
Thus the \(q^{-1/2}\)-weighted energy of the normalized Fourier transform of any positive-fraction subset of a record extremizer, at all reduced fractions in a band \(Q/2<q\le Q\) with \(q\in E\), decays by a power of \(N\) for \(X=N,\ N^{\epsilon_0}\le Q\le\sqrt N\) and fixed \(\epsilon_0>0\). This holds uniformly in a common offset, by the same duality argument as in the descent. For every \(1/8<\delta<1/4\), the previous limiting allowable \(\lambda=(1-3\delta)/(2-\delta)\) lies strictly in the range of (1), so by continuity the new allowable \(\lambda\) extends strictly above it.

## Counting overlaps on a denominator band

Work with denominators in a set \(\mathcal D\subset(H/2,H]\) of size \(B\), and \(H\le\sqrt Z,\ Z\le X\). For \(i\in\mathcal D\) let \(U_i\) be a set of reduced numerators modulo \(i\) with \(T\le |U_i|<2T\). Suppose a unit coefficient vector supported there has \(|f_{a/i}|\le 2/\sqrt{BT}\). For a threshold \(R\ge1\), form
\[
 P_2(n)=\sum_{\substack{i,j\in\mathcal D\\ (i,j)\le R}}
          \ \sum_{a\in U_i,b\in U_j}
             f_{a/i}f_{b/j}e(n(a/i+b/j)),\qquad e(t)=\exp(2\pi i t).
\]
Let \(D_0=\max(1,H^3/Z)\), and assume \(4D_0^2<H\). We claim
\[
 \sum_{0\le n<Z}|P_2(n)|^2
  \ll X^{o(1)} R^{O(1)} Z
       \min\{BT,\ B+B^{7/4}\sqrt{D_0/T}\}
  \ll X^{o(1)} R^{O(1)} Z (B+B^{3/2}D_0^{1/3}).
 \tag{2}
\]
The second inequality interpolates \(BT\) and \(B^{7/4}\sqrt{D_0/T}\) with weights \(1/3,2/3\), keeping the additive \(B\). All constants in the powers of \(R\) are absolute.

We use the elementary bound for a trigonometric sum with terms indexed by \(s\), allowing repeated frequencies,
\[
 \sum_{0\le n<Z}\left|\sum_s d_s e(n\theta_s)\right|^2
 \ll Z\sum_{s,t:\ \|\theta_s-\theta_t\|\le 1/Z}|d_s d_t|.
 \tag{3}
\]
Indeed the periodic triangular function of height \(2Z\) and support \(\|x\|\le 1/(2Z)\) has Fourier coefficients \((\sin(\pi n/(2Z))/(\pi n/(2Z)))^2\), with value 1 at zero. They are nonnegative and bounded below by \(4/\pi^2\) on the indicated interval. Expanding its absolutely convergent Fourier series proves (3).

For the first bound in (2), given the first pair of labels and a third reduced frequency, there are \(O(1)\) possibilities for the fourth frequency since the reduced fractions of denominator at most \(H\) have spacing at least \(H^{-2}\ge1/Z\). There are \(O((BT)^3)\) choices of the first three. The weight per quadruple is \(O((BT)^{-2})\).

For the other bound, first Cauchy–Schwarz over the first denominator \(i\), paying a factor \(B\). Apply (3) within each such sum. The resulting count concerns
\[
  \left\|(a-a')/i+b/j-b'/k\right\|\le1/Z,\qquad
  (i,j),(i,k)\le R,\quad a,a'\in U_i,\ b\in U_j,\ b'\in U_k .
 \tag{4}
\]
There is **no** restriction on \((j,k)\). Exact coincidences cost \(O(X^{o(1)}R^{O(1)}(BT)^2)\) quadruples in total before paying the factor \(B\). Indeed after choosing the first pair, the second pair has the same exact sum with small internal gcd. The multiplicity bound in [the high moments](higher-moments-on-farey-bands.md) applies. For clarity, for each possible \(g'=(i,k)\le R\), multiplication by \(g'\) gives two fractions with coprime denominators determined up to a divisor choice by the denominator of the new sum. Their numerators are then unique by CRT, and each fraction has at most \(g'\) preimages. Summing over \(g'\) proves the stated bound.

In the nonexact case write
\[
 h=(a-a')jk+bik-b'ij-lijk,\qquad 0<|h|\le D_0,\qquad l\in\mathbb Z.
\]
Put \(g=(j,k),\ J=j/g,\ K=k/g\). Then \(g\mid h\), so \(g\le D_0\), and
\[
 z=h/g\equiv b i K\bmod J,\qquad 0<|z|\le D_0/g .
\]
For fixed \(j,k\) and \(i\) meeting the gcd restrictions, let \(S_i\) consist of **all units** \(b\bmod j\) satisfying this last congruence for some such \(z\). Set \(S_i=\varnothing\) when the gcd restrictions fail or \(g>D_0\). As \(2D_0<j\), \(z\) and therefore \(h\) are unique for given \(b,i,j,k\). For any \(a\) and such \(b\), the number of \((a',b')\) is at most \((i,k)\le R\). Indeed their sum \(a'/i+b'/k\bmod1\) is prescribed, and the kernel of this sum map on all numerator pairs modulo \(i,k\) has size \((i,k)\). Thus the nonexact count is at most
\[
 2TR\sum_{j,k}\sum_i |U_j\cap S_i|.
 \tag{5}
\]

### Intersections of the permitted numerators

For \(b\in S_i\cap S_{i'}\) take the signed residues \(z,z'\) of \(biK,bi'K\bmod J\) as above. Any two such vectors have determinant divisible by \(J\), and its absolute value is at most \(2D_0^2/g^2<J\). All of them therefore lie on one rational line. A nonempty intersection determines a primitive integer direction \((u,u')\), unique up to common sign, with both components nonzero. For a dyadic \(L\ge1\), consider the intersections with
\[
 L\le\max(|u|,|u'|)<2L.
\]
Each has size \(O(RD_0/L)\). Indeed there are at most \(2D_0/(gL)\) nonzero multiples of the primitive vector in the square of permitted residues. Each vector has at most \(g(i,J)\le gR\) preimages modulo \(j\), as \(K\) is a unit modulo \(J\).

Moreover \(u'z-uz'=0\). Since \(bK\) is invertible modulo \(J\),
\[
                       J\mid u'i-u i'.
 \tag{6}
\]
This uses no cancellation of the scalar multiplier of the primitive vector. The number of ordered quadruples \((i,i',j,k)\) in the height range is at most
\[
                    \min\{B^4,\ X^{o(1)} B^3 L^2\}.
\]
There are \(O(L^2)\) possible directions. When \(u'i-u i'\ne0\), fix \(i,i',k\). Equation (6) gives at most \(X^{o(1)}\) choices of \(J\) by the divisor bound, and \(g\mid k\) gives at most \(X^{o(1)}\) choices of \(g\), determining \(j=gJ\). These bounds are uniform since \(L\le D_0\le H\) and \(H^2\le X\). When \(u'i-u i'=0\), fix \(i,j,k\) and obtain at most one \(i'\).

Summing the intersection sizes over dyadic \(L\), splitting at \(L=\sqrt B\), yields
\[
 \sum_{j,k}\sum_{i,i'} |S_i\cap S_{i'}|
     \ll X^{o(1)} RD_0 B^{7/2}.
\]
Cauchy–Schwarz over \((j,k,b)\) now gives
\[
 \sum_{j,k}\sum_i |U_j\cap S_i|
 \le \left(\sum_{j,k}|U_j|\right)^{1/2}
      \left(\sum_{j,k}\sum_{i,i'}|S_i\cap S_{i'}|\right)^{1/2}
 \ll X^{o(1)}(RD_0 T)^{1/2} B^{11/4}.
\]
Multiply by \(2TR\) from (5), by the outer Cauchy factor \(B\), and by \(O(Z/(BT)^2)\) from the coefficients and (3). Adding the exact coincidences proves (2). In particular the estimate covers \(T\) comparable to \(B\), even if \(j,k\) have a large common factor.

## Inserting the estimate into the descent

First assume \(Q/2<q\le Q\) on \(E\). Ordinary descent by \(v\) retains denominators \(q/v\), still in one band \(H/2<q/v\le H\), where \(H=Q/v\). Use \(Z=\lceil X/v\rceil,\ L_v=v m_{\lceil X/v^2\rceil}\). At any node one can split the current coefficient vector **before** raising the sum to any power. Discard coefficients of magnitude below \(X^{-3}\), whose whole sum has modulus \(O(X^{-2})\) since \(H^2\le X\). Partition first by dyadic coefficient magnitude and then by dyadic number of active labels per denominator in that magnitude range. This costs \(O(\log^2(2X))\) in the squared norm by Cauchy–Schwarz. Normalize each nonempty piece separately, using that their squared norms sum to at most 1. Each piece then satisfies the hypotheses of (2), with \(B\le |E|\). This splitting can be done at each node because the depth for fixed threshold \(R=X^\zeta\) is bounded by \(1/(2\zeta)\). The discarded part can be absorbed by adding 1 to each terminal bound, which after descent costs at most \(O(Q^{2\delta})\) up to subpower factors.

Consequently, if \(4D_0^2<H\), we may take the minimum of the old terminal factor \(T_v\) and the following expression, before adding 1 for the discarded coefficients and allowing the same subpower factors and a terminal \(R^{O(1)}\).
\[
             \left(\frac{Z}{L_v} (|E|+|E|^{3/2} D_0^{1/3})\right)^{1/2}.
 \tag{7}
\]
Indeed on points where the large-gcd error is small, \(|F|^2\le 2|P_2|\) for the normalized piece, and the point count is at most \(L_v\). On the remaining points use the original divisor recursion for this piece. No products of terms in distinct pieces are needed. As in the descent, factors \(R^{O(1)}\) from the moment estimates occur only at termination, and \(\zeta\) can be chosen arbitrarily small after fixing the largest moment.

## The exponent gap

Set \(c'=c-\xi\ge4c/5\). For \(H>1\) use the earlier variables
\[
 r=\log_Q H,\quad u=\log_H Z,\quad n=\lfloor u/2\rfloor\ge1,\quad
 w=r(2n+2-u)\in[0,2r].
\]
An old moment with order \(k\) and \(h\) fixed labels suffices if
\[
 h\lambda+[r(2k-h-u)]_+\le \delta(1-r+r(2k-u))+kc'.
 \tag{8}
\]
We have \((2-\delta)\lambda=\delta+2c\).

If \(w<r\), try \(k=n+1,\ h=1\). Failure implies \(\delta(r-w)>\delta+2c'-\lambda\). For \(k=n+2,\ h=2,3\), the smaller cost is at most \((3-2\delta)\lambda+2\delta w\), by taking weights \(2\delta,1-2\delta\). The available right side is greater than \(2\delta+5c'-\lambda+2\delta w\), which suffices since \(5c'\ge4c\).

If \(w\ge r\), set \(d=w-r\). At \(k=n+1\) the smaller cost for \(h=1,2\) satisfies
\[
 \min(\lambda+d,2\lambda)
 \le (2-\delta)\lambda+\delta d-\delta|d-\lambda|.
\]
This suffices if \(n\ge2\), since \(3c'\ge2c\). It also suffices if \(|d-\lambda|\ge\kappa\), since \(2\xi\le\delta\kappa\).

It remains to consider \(n=1,\ |d-\lambda|<\kappa\). Now \(D_0=H^3/Z=Q^d\), and \(Z\ge X/v\ge Q^2/v\) implies \(3r-d\ge1+r\). Thus
\[
 r-2d\ge(1-3d)/2\ge (1-3(\lambda+\kappa))/2>0.
\]
In particular \(4D_0^2<H\) for large \(Q\). By (7) the cost on the left of (8) for \(k=2\) can be replaced by \(3\lambda/2+d/3\). The available margin with \(c\) in place of \(c'\) is
\[
 \delta(1+d)+2c-3\lambda/2-d/3
 =\lambda/6+(\delta-1/3)(d-\lambda)
 \ge \lambda/6-\kappa/3\ge\lambda/12\ge2\xi.
\]
This proves the claimed saving. For \(H=1\), bounded \(Q\), or \(n+2\) above a sufficiently large fixed moment cutoff, use the trivial \(H^2\) as in the earlier descent. The constants here are uniform when \(\lambda\) ranges in a compact subinterval of the stated open range.

## Arbitrary denominator families

For the general case split \(E\) into dyadic bands of upper endpoint \(Q'=Q^a\) with \(0<a\le1\), treating bounded endpoints trivially. This costs a logarithmic factor. For \(a\le a_0=(1+3\lambda)/2\), the previous unsharpened theorem at \(\min(1,\lambda/a)\) gives exponent in base \(Q\) at most
\[
  2\delta a + ((2-\delta)\lambda-\delta a)/2
  = 2\delta+c-(3\delta/2)(1-a).
\]
At \(a_0\), the loss \((3\delta/2)(1-a_0)\) already exceeds \(\xi\). For \(a\ge a_0\), apply the band result at \(\lambda/a\), which ranges in a compact subinterval of its allowed range. The additional saving in base \(Q\) is
\[
 \min\{((2-\delta)\lambda-\delta a)/10,\ \delta(a/3-\lambda)/4,\
        \delta\lambda/8,\ \lambda/24\}.
\]
This is at least \(\xi-\delta(1-a)/12\), as seen term by term. Together these estimates prove (1).

Even the improved bound still requires a sparse denominator family. It does not control all possible negative contributions to the square kernel and does not prove convergence of the original extremal growth exponent.
