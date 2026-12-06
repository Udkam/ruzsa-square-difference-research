# Keeping the longer progression in the rational frequency estimate

Use the record \(N\), density deficit parameter \(\delta=1-\alpha\), \(m_Z=C_N Z^\alpha\), and \(U(X,Q,E)\) of the [sparse family estimate](sparse-denominator-family-restriction.md). Assume \(1/2\le\alpha<1,\ X\le N,\ 1\le Q\le\sqrt X,\ E\subset[1,Q]\cap\mathbb N\). We prove the following bound, uniform in the choice of \(E\), with any fixed \(0\le\lambda\le1\).
\[
 |E|\le Q^\lambda\quad\Longrightarrow\quad
 U(X,Q,E)\le X^{o(1)} Q^{\,2\delta+c},\qquad
 c=\tfrac12\max\{0,(2-\delta)\lambda-\delta\}.                   \tag{1}
\]
The factor \(X^{o(1)}\) permits \(O_{\alpha,\epsilon}(X^\epsilon)\) for every fixed \(\epsilon>0\). This is useful in the middle range even if many members of \(E\) have a common large divisor.

## Consequence for true square-difference records

For \(\alpha>3/4\), any nonnegative
\[
                    \lambda<\frac{1-3\delta}{2-\delta}
                            =\frac{3\alpha-2}{1+\alpha}             \tag{2}
\]
gives \(2\delta+c<1/2\). For \(X=N,\ Q\ge N^{\epsilon_0}\) with fixed \(\epsilon_0>0\), the normalized Fourier energy of any fixed positive fraction of an extremizer, on reduced fractions with \(Q/2<q\le Q,\ q\in E\), weighted by \(q^{-1/2}\), is therefore \(O(N^{-c_0})\) for some \(c_0>0\). This follows by duality and holds uniformly for a common offset. It holds also for any probability weights on an extremizer whose sum of squares is at most \(N^{o(1)}/D(N)\). These conclusions assume \(|E|\le Q^\lambda\) in the band.

For example at \(\alpha=0.758\) the threshold is \(137/879>0.1558\). The estimate permits \(\lambda=0.15\) for arbitrary denominators, and continues to do so for every larger record slope below 1. The earlier estimate without control of individual divisor multiplicities permitted \(0.031\) at this slope. The stronger bound for sparse *prime* denominators in the earlier note can still be used.

## Descent

At an ordinary progression step \(v\le Q\), let
\[
 Z_v=\lceil X/v\rceil,\quad H_v=Q/v,\quad L_v=v m_{\lceil X/v^2\rceil},
 \quad E_v=\{q/v:q\in E,\ v\mid q\}.
\]
The current point sets are obtained from an original legal subset of \([0,X)\) by taking one class \(a\bmod v\), \(0\le a<v\), and applying \(n\mapsto(n-a)/v\). The quotient need not be legal. Its size is at most \(L_v\), since the original class splits into \(v\) classes modulo \(v^2\) where division by \(v^2\) does preserve legality. Its ambient width is at most \(Z_v\). These two bounds use distinct step sizes.

Define \(U_v\) as the squared Fourier synthesis norm on these point sets, divided by \(L_v\), with unit coefficient norm and minimum denominators in \(E_v\). Discard empty families. In particular \(U_1=U(X,Q,E)\). For fixed positive integer \(K\), set
\[
 T_v=\min\left\{H_v^2,\ 
 \min_{1\le k\le K,\ 0\le h\le k}
 \left(\frac{|E_v|^h(Z_v+H_v^{2k-h})}{L_v}\right)^{1/k}\right\}.
\]
We obtain
\[
                    U_1\le X^{o_K(1)}\max_v v^{2\delta} T_v .        \tag{3}
\]

To check the change of step, take the large-gcd threshold \(R=X^\eta\) fixed throughout a descent. Use the low-gcd tuple argument, fixed denominator labels, and the pointwise bad-tuple inequality from [the high moments](higher-moments-on-farey-bands.md) and [the sparse family estimate](sparse-denominator-family-restriction.md). The terminating part there uses only the ambient length, the upper bound on point count, the frequencies' denominators, and the unit coefficient norm. It is therefore at most \(X^{o_K(1)}R^{O(K^3)}T_v\) here. For the remaining part each pointwise sum \(F_t\) uses only current denominators divisible by \(t>R\). Split the current integer variable as \(a'+t z\), \(0\le a'<t\), with no squaring. The new point set is exactly a class with cumulative step \(vt\) in the original interval, and the frequencies \(t\theta\) have denominators in \(E_{vt}\). The sum over \(a'\) of the squared coefficient norms after merging equal \(t\theta\) is \(t\sum_{\theta:t\mid q_\theta}|f_\theta|^2\), by orthogonality of the \(t\) possible preimages. Thus the continuing part is bounded by
\[
                X^{o_K(1)}\max_{t>R,\ E_{vt}\ne\varnothing}
                        t\,(L_{vt}/L_v) U_{vt}.
\]
The divisor-weight sum for each frequency costs \(X^{o_K(1)}\), exactly as in the previous descent. The depth is bounded by \(1/(2\eta)\). The continuing factors telescope to \(v L_v/m_X\le2v^{2\delta}\). The factor \(R^{O(K^3)}\) is paid only once. Choosing \(\eta\) arbitrarily small proves (3).

## Choosing how many denominators to fix

For \(H=H_v>1\) write
\[
 r=\frac{\log H}{\log Q},\quad u=\frac{\log Z_v}{\log H}\ge2,
 \quad n=\lfloor u/2\rfloor,\quad w=r(2n+2-u)\in[0,2r].
\]
Here \(0<r\le1\). We have \(L_v\ge 2^{-\alpha}v^\delta Z_v^\alpha\) since \(X/v^2\ge1\) and \(C_N\ge1\). Hence for an order \(k\) with \(h\) fixed labels, \(v^{2\delta}T_v\ll Q^{2\delta+c}\) follows if
\[
              h\lambda + [r(2k-h-u)]_+
             \le \delta\big(1-r+r(2k-u)\big)+kc.                    \tag{4}
\]
We have \((2-\delta)\lambda\le\delta+2c\).

* If \(w\ge r\), take \(k=n+1\), and \(h=1\) or 2. With \(z=w-r\ge0\), the smaller left side of (4) is \(\min(\lambda+z,2\lambda)\). The right side is at least \(\delta(1+z)+2c\). The worst difference occurs at \(z=\lambda\), where the desired bound is exactly \((2-\delta)\lambda\le\delta+2c\).
* If \(w<r\), first try \(k=n+1,\ h=1\). If this fails then \(\delta(r-w)>\delta+2c-\lambda\). Take \(k=n+2\) and \(h=2\) or 3. The smaller left side is \(\min(2\lambda+w,3\lambda)\). The right side is at least \(\delta(1+r+w)+3c>2\delta+5c-\lambda+2\delta w\). Since \(0<2\delta\le1\), the worst difference occurs at \(w=\lambda\). There the required bound follows from \((4-2\delta)\lambda\le2\delta+4c\).

The largest moment used is \(n+2\). If \(n+2>K\), the trivial term \(H^2\le X^{1/(K-1)}\) suffices, taking \(K\ge3\) fixed but as large as needed for a prescribed error exponent. For \(H=1\) use the same trivial term. This proves (1).

In [the negative denominator estimate](negative-denominators-outside-growing-prime-sets.md) one can therefore discard any such sparse family in every polynomial-size band, in addition to the previously discarded interval. Indeed Fourier inversion and the complete Gauss bound dominate the absolute signed contribution by the common-offset estimate times an integrable real weight. The loss is a negative power of \(N\). The proof leaves open the possibility that many more denominators contribute concurrently.
