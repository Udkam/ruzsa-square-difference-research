# Many injective projections with square differences near any given aspect ratio

Suppose \(b=\limsup\log D(N)/\log N>3/4\), and \(A,B\subset[1,N]\cap\mathbb Z\) are square-difference-free sets of size \(N^{b-o(1)}\) each. Take any \(C\subset A\times B\) of size \(N^{2b-o(1)}\).

* There are \(N^{1-o(1)}\) different positive primitive coefficient pairs \(U,V\le\sqrt N\) producing a positive square difference under \((x,y)\mapsto U^2x+V^2 y\) on \(C\).
* Take any \(a_N>0\) with \(a_N+a_N^{-1}=N^{o(1)}\) and any \(0<\xi_N<1/2\) with \(\xi_N^{-1}=N^{o(1)}\). There are at least \(N^{1-o(1)}\) different positive primitive pairs with
\[
                \sqrt N<U,V\le N^{1/2+o(1)},\qquad
                |U/(a_N V)-1|\le\xi_N
\]
giving such a conflict. These projections are injective even on the entire grid and have width \(\le N^{2+o(1)}\).

In each assertion at least \(N^{4b-o(1)}\) increasing input pairs admit a projection in the indicated family. The upper height \(N^{1/2+o(1)}\) in the second assertion is chosen by the proof. It need not be a specified function of \(N\). Neither assertion specifies a single slope that must fail or gives a positive proportion of all slopes.

## Counting conflicts on a small family of directions

Use uniform probabilities on \(A,B\) denoted by \(\mu,\nu\). Fix \(3/4<s<b,\ \delta=1-s\). At these peaks every arithmetic progression of square step and length \(l\le N\) has probability at most \(N^{o(1)}(l/N)^s\), by division by the step and the uniform bound \(D(l)\le N^{o(1)}l^b\). Also each point has mass \(\le N^{-s+o(1)}\).

For every fixed \(\epsilon>0\), any family of at most \(N^{1-\epsilon}\) primitive pairs of height \(\max(U,V)\le N^{1/2+o(1)}\) accounts for a power-small fraction of increasing input pairs with both gaps \(\ge N^{1-o(1)}\). Here the denominator is \(|A|^2 |B|^2\), and we can count with multiplicity in the family. All subpower bounds can be fixed as functions of \(N\) before the estimate. In particular solutions of height \(\le N^{1/2-\epsilon}\) cover only a power-small fraction.

Work dyadically at \(T\le\max(U,V)<2T\). Write \(Z=NT^2\). An eligible square has a positive root in \([N^{-o(1)}\sqrt Z,3\sqrt Z]\). Take a smooth nonnegative majorant \(w\) of the indicator of this interval in units of \(\sqrt Z\), supported inside \([N^{-o(1)},4]\) and with each fixed derivative \(N^{o(1)}\). By Fourier orthogonality the normalized conflict count for one slope is at most
\[
 \int_{\mathbb T} |\widehat\mu(U^2\theta)|^2 |\widehat\nu(V^2\theta)|^2
       \left|\sum_r w(r/\sqrt Z)\exp(2\pi i r^2\theta)\right|d\theta .
\]
The majorant counts all gap signs and both whole sets even when the requested pairs are in a thinning \(C\). In the Farey cell of \(a/q\) of order \(\lceil64\sqrt Z\rceil\), put \(\theta=a/q+t/Z\). The root sum is bounded for fixed \(L\ge2\) by
\[
                 N^{o(1)}\sqrt{Z/q}\,(1+|t|)^{-L}.
\]
This is the [Poisson estimate on the root classes](record-farey-restriction-by-gcd-slicing.md). The cell has \(|t|\le\sqrt Z/(64q)\). In the zero mode, changing variables to the squared root gives smooth derivative costs \(N^{o(1)}\). In every nonzero mode \(j\) the derivative of the phase has magnitude \(\gg |j|\sqrt Z/q\) throughout the support. Repeated integration by parts and the complete Gauss bound \(\sqrt{2q}\) give the displayed estimate.

For \(Y\ge1\) use the envelopes
\[
 E_\mu(u)=\sum_{a\bmod u,\ (a,u)=1}
       \sup_{|t|\le4Y}|\widehat\mu(a/u+t/N)|^2 .
\]
Uniformly up to \(u\le N^{1+o(1)}\),
\[
 \begin{split}
 E_\mu(u)&\le Y N^{o(1)}\min(u^{2\delta},N^\delta),\\
 \sum_{u\le W} E_\mu(u)/u&\le Y N^{o(1)}(1+W/N^s).                \tag{2}
 \end{split}
\]
Indeed integrate the squared function and its squared \(t\)-derivative on \([-4Y-1,4Y+1]\) to bound each supremum by the elementary one-dimensional Sobolev inequality. The differentiated measure has absolute weights \(\le2\pi\mu\). At any common shift the sum of squares over **all** numerators is \(\ll u\Pr[x\equiv x'\bmod u]\) by orthogonality. Split a class into \(u\) classes modulo \(u^2\) when \(u\le\sqrt N\). For larger \(u\) each class has at most \(N/u+1\) places. Summing the probability over \(u\le W\) costs at most \(N^{o(1)}\) off the diagonal by the divisor bound and \(W/|A|\) on it. The same bounds hold for \(\nu\).

## Primitive squared directions modulo a denominator

For \(q\) fixed put \(m=(U^2,q), n=(V^2,q)\). They are coprime. Fix two images \(aU^2,aV^2\bmod q\) of a reduced numerator \(a\). For given \(U,V\) they determine \(a\) uniquely. Let \(f\) be the square root of the largest square dividing \(mn\). The two images occur on at most
\[
                  N^{o(1)}(1+T^2 f/q)                                \tag{3}
\]
primitive pairs in the height band. To see this, at \(p^j\parallel q\) one image is a unit. Divide the other image by it to obtain the square of the corresponding quotient of \(U,V\). The quotient lies in at most four residue classes modulo \(p^{j-\lfloor v_p(mn)/2\rfloor}\). For a nonzero image this follows by taking out its even valuation before the unit-root bound. For a zero image divisibility by \(p^{\lceil j/2\rceil}\) suffices. For any one set of these local choices the determinants of all pairs of directions are multiples of \(q/f\). Distinct positive primitive directions have nonzero determinant. Their angles are separated by \(\gg q/(fT^2)\) using the length bound \(2\sqrt2 T\), which proves (3).

For \(|t|\le Y\) the normalized offsets fall within the envelopes. Write \(J\) for the number of tested directions in the band. Summing the conflict count and integrating the root bound over dyadic \(Y\) costs at most the sum of \(N^{o(1)}Y^{1-L}\) times
\[
 \frac{T}{\sqrt N}\sum_{q\le 65\sqrt N T}q^{-1/2}
       \sum_{mn\mid q,\ (m,n)=1}
 \min\left(J/T^2,\ T^{-2}+f/q\right)E_\mu(q/m)E_\nu(q/n).          \tag{4}
\]
Here \(Y=1\) covers the central region. Unattained images are harmless because the summands are nonnegative.

## Summation

First consider just the weight \(f/q\) in (4) without the prefactor \(T/\sqrt N\). Put \(u=q/m,\ v=q/n,\ k=(u,v)\), so \(q=[u,v]\) and \(m=v/k,\ n=u/k\). The full weight becomes
\[
 \frac{\sqrt k}{uv\sqrt{\operatorname{sf}(u/k)\operatorname{sf}(v/k)}},
\]
where \(\operatorname{sf}\) is the squarefree part. Assume \(u\le v\), interchanging the two measures for the other half, and put \(V_0\le v<2V_0\). For fixed \(u,k\mid u\) use
\[
             \sum_{j\le X}\operatorname{sf}(j)^{-1/2}
                       \ll \sqrt X\log(2X),
\]
by writing \(j=l^2 h\) with \(h\) squarefree. Summing over \(v\) divisible by \(k\), then the divisors of \(u\), then \(u\) by (2), bounds the band by
\[
 Y^2 N^{o(1)} V_0^{-1/2}\min(V_0^{2\delta},N^\delta)(1+V_0/N^s)
 \le Y^2 N^{o(1)}(V_0^{2\delta-1/2}+N^{3/2-2s}).
\]
Restoring the actual factor in (4) relative to \(f/q\) costs at most
\[
              \min\left(\frac{Jq}{fT\sqrt N},
                       \frac{T}{\sqrt N}+\frac{q}{fT\sqrt N}\right)
              \ll N^{o(1)} .
\]
Thus bands \(V_0\ge N^\kappa\) save a power for any fixed \(\kappa>0\). In lower bands \(q\le4N^{2\kappa}\). Take \(0<\epsilon<1\), \(\kappa=\epsilon/16\). For \(T\le N^{1/2-\epsilon/4}\) use the second alternative, and otherwise use the first with \(J\le N^{1-\epsilon}\). Both save a power. Sum dyadically in all parameters with \(L=6\). This proves the small-family bound.

## Null vectors with a prescribed direction

The [mutual residue theorem](mutual-quadratic-residues-and-square-grid-projections.md) supplies \(N^{4b-o(1)}\) increasing pairs in \(C\) with gaps \(d=w_1^2 e,\ h=w_2^2 f\), \(w_i=N^{o(1)}\), coprime squarefree \(e,f=N^{1-o(1)}\) with boundedly many prime factors all exceeding a fixed power of \(N\). They are mutually squares modulo each other. Holzer supplies a primitive triple \(e u^2+f v^2=r^2\), \(u,v>0,\ 0<r\le\sqrt{ef}\). This already gives the first assertion by the small-family bound.

On all but a negligible fraction of these pairs we may assume
\[
                       \lambda=r/\sqrt{ef}\ge N^{-o(1)} .
\]
Indeed for any fixed \(\kappa>0\) a smaller value than \(N^{-\kappa}\) gives a primitive projected conflict of height \(\le\sqrt N N^{-\kappa}\), by taking \(w_2u,w_1v\) and dividing out their gcd. Apply the small-family bound and let \(\kappa\) tend slowly to zero. The rest of the proof works separately at each retained gap pair.

Take \((-u,-v,r)\) as a starting integral vector. For each prime dividing \(e\) fix the linear congruence \(Z=\beta_p Y\bmod p\), \(\beta_p^2=f\bmod p\), satisfied by this vector. At each prime of \(f\) use \(Z=\alpha_p X\bmod p,\ \alpha_p^2=e\bmod p\). This defines a lattice of index \(ef\) in integer coordinates \(X,Y,Z\). Apply the diagonal transformation
\[
           (X,Y,Z)\longmapsto (X/\sqrt f,\ Y/\sqrt e,\ Z/\sqrt{ef}).
\]
The resulting lattice \(\Lambda\) has covolume 1. The bilinear form with matrix \(\operatorname{diag}(1,1,-1)\), denoted by \(B\), is integral on it, by the prime congruences and squarefreeness. Hence its Gram determinant in any lattice basis is \(-1\). Write \(Q(v)=B(v,v)\).

The starting vector now equals \(v_0=(\lambda n,\lambda)\) with \(n\) a unit plane vector in the negative quadrant. It is primitive in \(\Lambda\). Unimodularity gives \(w\in\Lambda\) with \(B(v_0,w)=-1\). Choose \(E\) completing \(v_0\) to a basis of the kernel in \(\Lambda\) of \(B(v_0,\cdot)\). In the basis \(v_0,E,w\) the determinant gives \(Q(E)=1\). Thus \(E=(n_\perp,0)+c v_0\), where \(n_\perp\) is one of the two unit perpendiculars to \(n\). Adjust \(E\) by multiples of \(v_0\) to have \(|c|\le1/2\), and \(w\) by multiples of \(E\) to have \(B(E,w)=0\). Put \(v_1=2w+Q(w)v_0\). This is null with \(B(v_0,v_1)=-2\), \(B(E,v_1)=0\), so
\[
 v_1=\lambda^{-1}(-n,1)+2c(n_\perp,0)+c^2 v_0 .
\]
All vectors \(v_0 l^2+2E l k+v_1 k^2\), \(l,k\) integers, are null vectors of \(\Lambda\). At \(k>0,\ t=\lambda(l/k+c)\), their last coordinate is \(k^2(1+t^2)/\lambda\), and the planar unit direction is
\[
                     \frac{(t^2-1)n+2t n_\perp}{1+t^2}.           \tag{5}
\]

The desired direction in the positive quadrant has ratio of first to second component \(a_N\sqrt{d/h}\). Both components are \(\ge N^{-o(1)}\). It is covered by (5) with \(|t|\le1\) since its dot product with \(n\) is negative. The map has Lipschitz constant 2. Take \(k\) a power of two, \(k\ge2,\ k=N^{o(1)}\), large enough to approximate the target by rounding \(l\), with freedom to change \(l\) by a bounded amount. The allowed angular error may be taken to be a sufficiently small constant times \(\xi_N\) times the smaller desired component. Choose \(k\) still larger by a subpower factor if needed so that after a loss of a factor \(w_1w_2\) the two original projected coefficients both exceed \(\sqrt N\). Indeed they are respectively \(\sqrt h,\sqrt d\) times the two plane coordinates, and the normalized height is \(\ge k^2\). These choices remain uniform subpower choices by all the bounds above.

Take \(l\) odd. In the lattice basis \(v_0,E,w\) the three coefficients are \(l^2+Q(w)k^2, 2lk,2k^2\), with gcd 1. After returning to integer coordinates a common prime factor can therefore divide only the index \(ef\). For fixed \(k\), at each \(p\mid ef\) the starting vector is nonzero modulo \(p\) in the original coordinates, by primitivity. At least one coordinate of the integer vector polynomial in \(l\) has nonzero leading coefficient, excluding at most two values modulo \(p\). There are boundedly many such primes and each grows as a power of \(N\). Thus a bounded number of consecutive odd candidates suffices to avoid all of them. We have obtained primitive integer coordinates \(X,Y,Z>0\), with \(X,Y\) coprime as any common prime would divide \(Z\).

Finally take \(U=w_2X,V=w_1Y\) and divide by their gcd, at most \(w_1w_2\). Their ratio meets the target, and both are \(>\sqrt N\) and \(\le N^{1/2+o(1)}\) since \(k,\lambda^{-1}=N^{o(1)}\). The conflict is the square of \(w_1w_2Z\) before removing the common factor. Coprimality and the size of the coefficients give injectivity. The small-family bound gives the asserted number of distinct projections in this range.

The bad projections may be a subpower fraction of the available ones. A particular projection can escape the count. This argument does not establish the existence or nonexistence of the one-dimensional exponent.
