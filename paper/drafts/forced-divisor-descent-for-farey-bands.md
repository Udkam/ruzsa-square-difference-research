# Starting the rational-frequency descent at a prescribed divisor

A family of denominators with a common divisor can be handled on the corresponding ordinary progressions before taking any moment. The longer progression controls the loss between adjacent integer orders. The argument also works for fractional covers by divisor families.

## Statement

Use the [ordinary-progression descent](ordinary-progression-descent-for-farey-moments.md). In detail, let \(1/2\le\alpha<1,\ \delta=1-\alpha\), and let \(N\) satisfy
\[
 C_N=D(N)/N^\alpha=\max_{1\le j\le N}D(j)/j^\alpha,\qquad m_X=C_N X^\alpha .
\]
For \(1\le X\le N,\ 1<Q\le\sqrt X,\ E\subset[1,Q]\cap\mathbb N\), let \(U(X,Q,E)\) be the supremum, over square-difference-free \(A\subset [0,X)\cap\mathbb Z\) and unit coefficient vectors \(f\), of
\[
 \frac1{m_X}\sum_{x\in A}\left|\sum_\theta f_\theta e(x\theta)\right|^2,
 \qquad e(t)=\exp(2\pi i t).
\]
Frequencies are taken modulo 1 with reduced denominators in \(E\). Set
\[
             c(r)=\frac{\delta}{1+\delta}[(3-2\delta)r-1]_+ .
\]
If a positive integer \(u\le Q\) divides all denominators in \(E\), then
\[
     U(X,Q,E)\ll_{\alpha,\epsilon}
          X^\epsilon Q^{2\delta+c(\log_Q(Q/u))}\qquad(\epsilon>0).
 \tag{1}
\]
In particular the exponent is \(2\delta\) once \(Q/u\le Q^{1/(3-2\delta)}\).

More generally, let nonnegative numbers \(w_u\) for \(1\le u\le Q\) satisfy \(\sum_{u\mid q} w_u\ge1\) for each \(q\in E\). Then
\[
      U(X,Q,E)\ll_{\alpha,\epsilon} X^\epsilon Q^{2\delta}
           \sum_{u\le Q}w_u Q^{c(\log_Q(Q/u))}.
 \tag{2}
\]
The cost is per divisor in the cover. In particular an upper bound relying only on the length of a short divisor list can allow many different denominators per member of that list.

## Starting on ordinary progressions

For a step \(v\le Q\), put
\[
 Z_v=\lceil X/v\rceil,\quad H_v=Q/v,\quad L_v=v\,m_{\lceil X/v^2\rceil}.
\]
As in the descent, let \(U_v\) be the supremum normalized by \(L_v\) for the quotient of one residue class modulo \(v\) of an original legal set, using reduced denominators \(q/v\) with \(q\in E,\ v\mid q\). Every such point set has size at most \(L_v\), by splitting the original class modulo \(v^2\) before applying the record. The quotient by \(v\) alone need not avoid square differences.

If \(u\mid q\) throughout \(E\), substitute \(x=a+uz\) in the original synthesis problem. Merge terms with the same new frequency \(\phi=u\theta\bmod1\), defining
\[
            g_{a,\phi}=\sum_{\theta:\,u\theta=\phi\bmod1} e(a\theta)f_\theta .
\]
The new reduced denominators are exactly \(q/u\). Orthogonality in \(a\bmod u\) gives
\[
 \sum_{a=0}^{u-1}\sum_\phi |g_{a,\phi}|^2=u\sum_\theta|f_\theta|^2=u .
\]
Hence \(U(X,Q,E)\le uL_u U_u/m_X\). Start the [ordinary descent](ordinary-progression-descent-for-farey-moments.md) from this node, keeping only the moment options with zero fixed labels. Every continuing factor has the form \(t L_{vt}/L_v\) up to divisor losses, and subsequent steps remain multiples of \(u\). Including the initial factor, the product telescopes to \(v L_v/m_X\le 2v^{2\delta}\). Thus, for each fixed positive integer \(K\),
\[
 U(X,Q,E)\le X^{o_K(1)}
 \max_{\substack{v:\ u\mid v,\ v\mid q\ {\rm for\ some}\ q\in E}}
 v^{2\delta}\min\left\{H_v^2,\min_{1\le k\le K}
      \left(\frac{Z_v+H_v^{2k}}{L_v}\right)^{1/k}\right\}.
 \tag{3}
\]
Here \(X^{o_K(1)}\) permits \(O_{\alpha,K,\epsilon}(X^\epsilon)\) uniformly in \(N,E,u\). To see why the initial step changes no error term, use the same threshold \(R=X^\eta\) for subsequent large gcds. Each subsequent step has multiplier \(>R\); there are at most \(1/(2\eta)\) of them. The starting step has exact coefficient orthogonality and incurs no such loss. The low-gcd multiplicity factor \(R^{O(K^3)}\) in the moment estimate is paid only at the final node. Take \(\eta\) small after fixing \(K\) and the desired error exponent.

## Overlap of adjacent orders

At a node with \(H=H_v>1\), set \(r=\log_Q H\) and \(y=\log_Q Z_v\). Then \(0<r\le\log_Q(Q/u)\), \(y\ge1+r\ge2r\), and \(L_v\ge 2^{-\alpha} v^\delta Z_v^\alpha\). For a proposed extra exponent \(c\ge0\), order \(k\) in (3) suffices for the upper bound \(O(Q^{2\delta+c})\) if
\[
 [2kr-y]_+\le\delta(1-r+2kr-y)+kc .
\]
This holds on the entire interval
\[
 2kr-\frac{\delta(1-r)+kc}{1-\delta}
    \ \le\ y\ \le\
 2kr+1-r+\frac{kc}{\delta}.
 \tag{4}
\]
The interval at \(k=1\) begins no later than \(2r\), and adjacent intervals at \(k,k+1\) overlap precisely when
\[
           (3-2\delta)r-1\le \frac{k+\delta}{\delta}\,c .
\]
Thus \(c=c(r)\) covers every \(y\ge2r\) if all orders are allowed. With cutoff \(K\), a \(y\) beyond the last right endpoint satisfies \(Z_v>H^{2K}\), in which case the trivial bound \(H^2\le X^{1/K}\) suffices. For \(H=1\) the trivial bound also works. Use monotonicity of \(c(r)\) in (3) and choose \(K\) sufficiently large to prove (1).

When the starting divisor is 1, \(2\delta+c(1)=4\delta/(1+\delta)\), recovering the unrestricted worst gap from the first two moments. It is strictly smaller than \(1/2\) for \(\delta<1/7\). A larger initial divisor decreases the gap even when no denominator is discarded in that family.

For (2), use duality to express the squared norm on any one point set as an upper bound on \(\sum_\theta |\sum_{x\in A} z_x e(x\theta)|^2\) for \(\sum_x |z_x|^2=1\), with normalization by \(m_X\). Cover each frequency in this nonnegative sum by all divisors of its reduced denominator with their weights \(w_u\). Apply (1) separately for each divisor and sum. The dual bound is unchanged by a common frequency offset.

## Smooth factors on a polynomial-size band

Suppose \(X=N,\ N^{\epsilon_0}\le Q\le\sqrt N\) for a fixed \(\epsilon_0>0\), and \(E\subset (Q/2,Q]\). Let \(\mathcal P_N\) be any prime pool of size \((\log N)^{1+o(1)}\) or smaller. It can depend on the record and need satisfy no bound on the prime sizes. Suppose each \(q\in E\) has a divisor supported on that pool with
\[
                            u\ge Q^{1-\beta}.
\]
There are only \(N^{o(1)}\) possible such divisors up to \(N\). Indeed for fixed \(0<a<1\) their count is at most
\[
 N^a\prod_{p\in\mathcal P_N}(1-p^{-a})^{-1}
 \le N^a\exp(O_a((1+|\mathcal P_N|)^{1-a})),
\]
by ranking the primes from smallest to largest. The exponential factor is \(N^{o(1)}\), and \(a\) is arbitrarily small. Taking each admissible divisor once in (2) gives \(U(N,Q,E)\le N^{o(1)}Q^{2\delta+c(\beta)}\) for \(0\le\beta\le1\).

For \(\alpha>3/4\) the strict condition \(2\delta+c(\beta)<1/2\) is equivalent to
\[
 \beta <\frac{1+(1+\delta)(1/2-2\delta)/\delta}{3-2\delta}.
\]
Under this condition, normalized Fourier energy of a uniform positive-fraction subset of a record extremizer, summed over reduced fractions on the band with weights \(q^{-1/2}\), decays by a power of \(N\). Duality gives the same result for complex point weights of squared norm \(\le N^{o(1)}/D(N)\), uniformly for a common offset. At \(\alpha=0.758\) the threshold for \(\beta\) is approximately \(0.43009\). For example \(\beta=0.42\) gives \(2\delta+c(\beta)<0.49506\). This permits a family of all multiples of one divisor of size about \(Q^{0.58}\), even if its remaining factors vary without restriction.

A dense family whose members have no such common or smoothly supported part can still occupy the gap between integer orders. This estimate alone cannot establish convergence of the exponent for integer square differences.
