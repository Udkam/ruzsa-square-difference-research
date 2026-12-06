# Long square conflicts in the physical union of short translates

Write \(I_n=[0,n)\cap\mathbb Z\), and let \(D(n)\) be its square-difference-free capacity. Let \(A\subset I_N\) be an exact extremizer, \(S=D(N)\), \(L\subset I_U\) be a nonempty set of \(k\) layer indices, and \(q\ge1\) be integral. Use the physical union
\[
V=\bigcup_{i\in L}(A+q^2i)\subset I_B,\qquad B=N+q^2(U-1).
\]
For \(B\ge2\) put \(K=1+6\max_{1\le d<B}\tau(d)\), and write \(M=D(B)\). Let \(m\) be the square-difference-free capacity of \(L\). Each coordinate has at most \(m\) labels, since two coincident labels with indices at square distance would violate the square-difference condition on \(A\). Hence
\[
|V|\ge\frac{Sk}{m},\qquad m\le D(U).
\tag{1}
\]
Allow any nonempty \(W\subset V\), put \(w=|W|\), and let \(G_{\ge T}(W)\) be the graph on \(W\) of positive-square edges whose physical length is at least \(T\), for a positive integer \(T\). Set
\[
p=\frac{D(T)}{2(2T-1)}.
\]

**Long-edge bounds.** The independence number of \(G_{\ge T}(W)\) is at most \(M/p\). Its maximal matchings have size at least \((w-M/p)/2\). Moreover, with absolute constants \(c,C>0\), its edge count satisfies
\[
e(G_{\ge T}(W))\ \ge\
c\,\frac{w^2}{M}\left(1+\log_+\frac{pw}{MK}\right)-C\,\frac{w}{p},
\tag{2}
\]
where \(\log_+x=\max(0,\log x)\). In particular if \(pw/(MK)\ge B^\delta\), for fixed \(\delta>0\) and sufficiently large \(B\), every maximal matching covers at least \(w-M/p\) distinct physical vertices and
\[
e(G_{\ge T}(W))\gg_\delta \frac{w^2}{M}\log B.
\tag{3}
\]
The same inequalities hold if \(M\) is replaced by any upper bound for the full square graph independence number on \(W\). In particular, a narrower containing interval gives its actual local capacity as an alternative choice of \(M\).

## Independent sampling within fixed-width blocks

Partition the integer line into half-open blocks of width \(T\). The origin of this partition is arbitrary. Choose one parity of block index uniformly. Within each active block with local coordinate \(x\in I_T\), choose independently an integer \(h\) uniformly from \([-(T-1),T-1]\), translate one fixed size-\(D(T)\) template in \(I_T\) by \(h\), and keep its intersection with the block and \(W\). Let \(X\) be the resulting random subset of \(W\).

Conditional on activation of a block, exactly \(D(T)\) of the \(2T-1\) shifts include any given \(x\). Thus every site \(x\in W\) is selected with probability \(p\). All within-block square edges are excluded. Points in distinct active blocks are at distance at least \(T+1\), so all square edges on \(X\) belong to \(G_{\ge T}(W)\). Endpoints of an eligible square edge in distinct blocks are jointly selected with probability at most \(2p^2\), using independence conditional on parity. Long edges whose block indices have opposite parity have zero probability. In particular,
\[
\mathbb E|X|=pw,\qquad
\mathbb E e(G[X])\le 2p^2 e(G_{\ge T}(W)).
\tag{4}
\]
Here \(G\) is the full physical square graph. Applying the same sampling to any independent set \(J\) in \(G_{\ge T}(W)\) gives a fully square-difference-free set on every outcome, so \(p|J|\le M\). The unmatched vertices of a maximal matching are independent in the long graph, giving the asserted matching bound. Equivalently any vertex cover of the long graph has size at least \(w-M/p\).

For the stronger edge count, the physical square graph on distinct integer coordinates has at most \(K\) common neighbours per pair of distinct sites. This follows from the exterior difference-of-squares factorizations and the interior sum-of-two-squares count. Consequently, a neighbourhood of degree \(d\) spans at most \(Kd\) edges. The [sparse-neighbourhood estimate used for labelled translates](layered-square-conflicts-on-exact-plateaus.md#proof), now with multiplicity one, gives for a nonempty realised \(X\)
\[
1+\frac{2e(G[X])}{|X|}\gg
\frac{|X|}{M}\left(1+\log_+\frac{|X|}{MK}\right).
\]
This is the average-degree lower bound after substituting \(\alpha(G[X])\le M\). After multiplication by \(|X|\), its resulting inequality also holds for empty \(X\), with the right side defined to be zero there. Use (4) and Jensen's inequality. The function \(z^2(1+\log_+(z/(MK)))\) for \(z\ge0\) is convex, as its derivative increases on both sides of \(MK\) and jumps up there. This proves (2). In the polynomial regime of (3), the subtractive term is lower order.

## A mesoscopic consequence using true local capacities

Suppose \(M\ll S\) and \(W\) retains a fixed positive fraction of \(V\). For full \(L=I_U\) the ratio governing the bound is
\[
\frac{pw}{M}\gg \frac{D(T)/T}{D(U)/U}.
\tag{5}
\]
Thus at any two lengths with a large local density ratio, long square edges alone have a nearly perfect matching in the physical union of translates. If the ratio is polynomial in \(B\), their edge count also has the logarithmic enhancement in (3). Each root \(r\) supplies at most \(w\) edges, so at least \(\gg_\delta (w/M)\log B\) distinct roots occur there.

For example, take \(q=1\), \(U=\lfloor N^\eta\rfloor\) with \(0<\eta<1/2\), and \(T=\lfloor N^\theta\rfloor\) with \(0<\theta\) and \(\theta(1-\gamma)<\eta(1-b_0)\). Here \(D(t)\gg t^\gamma\) follows from the [known lower exponent](https://arxiv.org/abs/2608.01325), for any fixed \(\gamma<0.7527964558\ldots\), and \(D(t)\ll t^{b_0}\) is a [known strict power upper bound](https://hexagonmath.org/pdf/2611.00293v1) with \(b_0<1\). Splitting the containing interval into at most two pieces gives \(M\le2S\). The right side of (5) then exceeds a fixed positive power of \(N\) and \(K=B^{o(1)}\), so (3) applies to this genuinely short range of layer shifts. The same conclusion holds for arbitrary dense subsets of the physical support, without a lower bound on label multiplicity at individual coordinates.

For \(q=1\) and full \(L\), the ratio can be evaluated from the actual gap profile of the unmodified extremizer. If \(a_1<\cdots<a_S\) enumerate its elements, then
\[
|V|=U+\sum_{j=1}^{S-1}\min(U,a_{j+1}-a_j).
\]
Indeed the new interval starting at \(a_{j+1}\) adds its whole \(U\) points if it misses the previous interval, and otherwise adds only the difference of the starts. Thus a direct lower bound on this truncated gap sum could extend the long-edge conclusion to larger \(T\) than (5) alone ensures. That would require information on the exact extremizer beyond the maximum occupancy of length-\(U\) intervals.

In particular when \(T\ge U\), the density profile alone cannot certify divergence of the right side of (5). Subadditivity gives \(D(T)\le\lceil T/U\rceil D(U)\), hence \(D(T)/T\le2D(U)/U\). A physical length cutoff larger than the entire shift budget would automatically separate all original labels of a retained edge by at least the excess over that budget. The lower bound (1) on \(w\) does not by itself give that stronger conclusion.

## A simultaneous lower and upper cutoff

For \(2\le Z\le B\), partition \(I_B\) into \(J=\lceil B/Z\rceil\) intervals of width at most \(Z\). Set \(M_Z=D(Z)\), \(K_Z=1+6\max_{1\le d<Z}\tau(d)\), and keep only square edges of length in \([T,Z)\). Let \(w_j\) be the number of points of \(W\) in block \(j\). The unmatched vertices of a maximal matching of the retained graph have no such edges even within each block. Their number is at most \(JM_Z/p\), by applying the independence bound block by block. Summing (2) over the blocks and using the same convexity in the occupancies \(w_j\), the retained edge count is at least
\[
c\,\frac{w^2}{JM_Z}\left(1+\log_+\frac{pw}{JM_ZK_Z}\right)-C\,\frac{w}{p}.
\tag{6}
\]
This bound counts only edges with both endpoints in the same block. Adding the retained edges between blocks can only increase the count. The argument keeps \(D(Z)\) at its actual finite value.

In the polynomial example above, put \(\rho=\eta(1-b_0)-\theta(1-\gamma)>0\). If \(0<\xi<\rho\) and \(Z=\lfloor N^{1-\xi}\rfloor\), then \(JM_Z\ll N^\xi S\) by monotonicity, and \(pw/(JM_ZK_Z)\ge N^{\rho-\xi-o(1)}\). Thus square conflicts with genuinely intermediate lengths, between \(N^{\theta+o(1)}\) and \(N^{1-\xi+o(1)}\), still admit a matching covering \(1-o(1)\) of every dense \(W\), and obey the logarithmic edge density bound (6). The existing [uniform amplification bound](nested-interval-amplification.md) improves \(JM_Z\ll S N^{\xi(1-\gamma)}\) and allows \(\xi(1-\gamma)<\rho\).

This argument places polynomial lower and upper cutoffs on the physical edge lengths. It leaves open concentration within the resulting band, including the distribution by original endpoint labels rather than physical positions. The small finite checker verifies the sampler, its pair probabilities, the projection bound, and certified maximal matchings in several actual translate unions. The finite fixtures do not test the asymptotic constants in (2) or (6).
