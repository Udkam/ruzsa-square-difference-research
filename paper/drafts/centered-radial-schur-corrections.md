# Eliminating a prescribed initial range from ordered rough certificates

This note starts from the upper triangular operator of the
[ordered box theorem](ordered-local-square-boxes-and-joint-rough-cancellation.md).
It modifies the coefficients before applying
[interval duality](ordered-rough-frequency-certificates.md).
For any prescribed \(R=N^{o(1)}\), a version of the resulting
certificate with fixed excluded prime list uses only denominators
larger than \(R\). Its coefficient norm and largest denominator grow
by powers of \(R\). In particular the conclusion concerns the
**transformed** frequencies. Frequency shifts can move an original
small-denominator contribution into the remaining range.

## Finite setup

Let \(X_1<\cdots<X_m\) be nonempty integer sets with uniform
probabilities \(\mu_i\), and put \(\mu=\sum_i\mu_i\). With
\(e(u)=\exp(2\pi i u)\), write for a rational frequency modulo 1
\[
 G(\theta)=\frac1q\sum_{r\bmod q}e(\theta r^2),
 \qquad q=\operatorname{den}(\theta).
\]
In particular \(G(0)=1\). Let \(P\) be the product of an excluded
prime list. Suppose the strictly upper block operator of
\[
 K(x,y)=\sum_{\substack{q\le Q_0\\ \gcd(q,P)=1}}
        \sum_{\operatorname{den}(\theta)=q}G(\theta)e(\theta(x-y))
\]
has norm at most \(\epsilon>0\), with entries divided by
\(\sqrt{|X_i||X_j|}\) in block \(i<j\), and all other blocks zero.
Take \(2\le R\le\sqrt{Q_0}\).

## A truncated multiplier

For \(p\nmid P,\ p\le R\) choose \(p^{-1/2}\le\lambda_p\le1\).
For each \(h\ge1\) put
\[
 A_{p,h}=(p\lambda_p)^{h-1}\frac{p\lambda_p-1}{1-1/p},
 \quad
 J_{p,h}(z)=A_{p,h}
 \big(\mathbf1_{p^{2h-1}\mid z}
       -p^{-1}\mathbf1_{p^{\max(0,2h-3)}\mid z}\big).
\]
Define the real even periodic multiplier
\[
 Z_R(z)=\sum_{\substack{u\le R,\ (u,P)=1\\
                     v_p(u)\ {\rm odd\ for\ all}\ p\mid u}}
           \prod_{p^{2h-1}\parallel u} J_{p,h}(z).
 \tag{1}
\]
The term \(u=1\) is 1. Every frequency in (1) has denominator at
most \(R\) and coprime to \(P\). Its Fourier coefficient norm
\(\|\widehat Z_R\|_1\) is at most \(2R^3\). Indeed each divisibility
indicator has coefficient norm 1, \(A_{p,h}\le p^h\), and
\(2p^h\le (p^{2h-1})^2\). Sum the resulting bound \(u^2\).

The upper block operator for \(Z_R(x-y)K(x,y)\) therefore has norm
at most \(\epsilon_* =2R^3\epsilon\). Each Fourier mode of the
multiplier acts by conjugation by a diagonal unitary. Write
\(B_\theta\) for the new coefficients in the same Fourier convention.
They are conjugate symmetric, supported at \(q\le R Q_0,\ (q,P)=1\),
and satisfy
\[
 |B_\theta|\le 2\sqrt 2\,R^{7/2}q^{-1/2}.                 \tag{2}
\]
In fact the old conductor in any contributing shift is at least
\(q/R\), and the quadratic Gauss bound is \(|G|\le\sqrt{2/q}\)
at conductor \(q\).

## Exact activation thresholds

For \(q\le Q_0/R,\ (q,P)=1\), all shifts \(\theta-\phi\) with
\(\widehat Z_R(\phi)\ne0\) have conductor at most \(Q_0\).
Thus the convolution giving \(B_\theta\) is exactly
\[
             \mathbb E_t\, Z_R(t^2)e(\theta t^2),           \tag{3}
\]
where \(t\) is uniform modulo any common period of the integrand.
Evenness of \(Z_R\) accounts for the minus sign in the convolution.
No bound on the size of the common period is needed.

In a term of (3), CRT separates the primes. On a uniform local
root \(t\), the difference of indicators in \(J_{p,h}(t^2)\)
is \(\mathbf1_{p^h\mid t}-p^{-1}\mathbf1_{p^{h-1}\mid t}\).
It has mean zero. At local conductor at most \(p^{2h-2}\)
the character of \(t^2\) equals 1 on this support. Consequently
the term at \(u\) vanishes unless \(u\mid q\).

For \(q\le R\) the truncation therefore includes **every** term
that can contribute. In particular \(B_0=1\). On the local axis
at conductor \(p^a\), use the finite density
\[
 1+\sum_{h=1}^{\lceil a/2\rceil} J_{p,h}(t^2).
\]
It gives probability \(\lambda_p^h\) to divisibility by \(p^h\)
for \(0\le h\le\lceil a/2\rceil\), uniformly within each valuation
stratum. Indeed before adding term \(h\) the density on
\(p^{h-1}\mid t\) is \((p\lambda_p)^{h-1}\). After the addition it
is \((p\lambda_p)^h\) on \(p^h\mid t\), and the remaining stratum
gets probability \((1-\lambda_p)\lambda_p^{h-1}\). Subsequent
increments have zero integral there.

Choose \(\lambda_p=1\) at 2 and at odd primes congruent to 3 modulo
4. At such primes the local factor is exactly 1, since the local
character is then trivial almost surely. For \(p\equiv1\bmod4\)
one may also take \(\lambda_p=1\), or take any allowed value.
For reduced local numerator \(b\) the factors at exponents \(2j\)
and \(2j+1\), respectively, are
\[
 \lambda_p^j,\qquad
 \lambda_p^j\left(\lambda_p+(1-\lambda_p)
                \frac{(b/p)\sqrt p-1}{p-1}\right).
 \tag{4}
\]
Indeed the complete unit quadratic sum vanishes at exponent at
least 2 by summing over the highest root digit. At exponent 1
use the ordinary prime Gauss sum. Both factors are in \([0,1]\)
because \(\lambda_p\ge p^{-1/2}\). This proves
\[
                      0\le B_\theta\le1\quad(q\le R).        \tag{5}
\]
Taking all \(\lambda_p=1\) gives \(B_\theta=1\) on this range
whenever \((q,P)=1\).
The multiplier itself need not be pointwise nonnegative.

## Ordered duality with interval-dependent error

Put \(\mathcal F=\{\theta:q>R,\ B_\theta\ne0\}\), and
\(D_R=\sum_{1<q\le R}\sum_{\operatorname{den}(\theta)=q} B_\theta
\le R^2\). For \(2\le t\le m\), discard fewer than \(t\) boxes
and partition the remaining indices into at most \(t\) consecutive
intervals. There is a choice doing this such that for each interval
\(I\) some real polynomial \(F_I(x)=\sum_{\theta\in\mathcal F}
c_{I,\theta}e(\theta x)\) satisfies
\[
 \sum_{\theta\in\mathcal F}\frac{|c_{I,\theta}|^2}{|B_\theta|}
 +\frac{\sum_{i\in I}\int|1-F_I|^2\,d\mu_i}
        {\epsilon_*+D_R |I|/(t-1)}\le1 .                  \tag{6}
\]
Thus the total squared error on retained boxes divided by \(m\)
is at most \(t\epsilon_*/m+R^2/(t-1)\). Also (2) gives
\(\sum_\theta \sqrt q\,|c_{I,\theta}|^2\le2\sqrt2 R^{7/2}\).

To prove (6), call an interval bad if it does not admit the
polynomial. By finite-dimensional Hilbert space duality, a bad
interval supports a real function \(h\) with \(\int h\,d\mu=1\)
and
\[
 \sum_{\theta\in\mathcal F}|B_\theta|
     \left|\int h(x)e(\theta x)\,d\mu(x)\right|^2
 +(\epsilon_*+D_R|I|/(t-1))\|h\|_{L^2(\mu)}^2<1.
\]
Indeed if there were no such function, representing integration
by a unit vector in the direct sum of the weighted Fourier
coordinates and the weighted residual space gives (6), as in
the cited interval duality proof.

Suppose \(t\) disjoint bad intervals \(I_i\) occur in order, with
test functions \(h_i\), Fourier integrals \(z_{i,\theta}\), and
norms \(l_i=\|h_i\|_{L^2(\mu)}\). For \(i<j\) the operator bound
gives
\[
 \left|1+\Re\sum_{\theta\ne0}
              B_\theta z_{i,\theta}\overline{z_{j,\theta}}\right|
        \le \epsilon_* l_i l_j .
\]
Summing over pairs, each low nonconstant frequency contributes at
worst \(-B_\theta\sum_i|z_{i,\theta}|^2/2\) by (5) and the square
of the sum. Here \(|z_{i,\theta}|^2\le |I_i|l_i^2\).
Each high frequency costs at most
\((t-1)|B_\theta|\sum_i|z_{i,\theta}|^2/2\).
The summed error is at most
\(\epsilon_*(t-1)\sum_i l_i^2/2\).
Together these bounds give \(t\) at most the sum of the \(t\)
strictly subunit dual costs, a contradiction. Starting from the
left take the first bad prefix, retain it without its last index,
discard that index and restart. If no bad prefix remains, retain
the whole suffix. The removed indices belong to disjoint bad
intervals, proving the claim without a monotonicity assumption.

## Range and limitations

Under the nonconvergence hypothesis of the ordered box theorem, take
any fixed \(S\) and any \(R=R(N)\to\infty\) with \(\log R=o(\log N)\).
Use a box parameter \(H=o(\log N)\) with \(\log R=o(H)\).
The theorem gives \(m\ge\exp(cH/\log(2P))\), \(\epsilon=N^{-c'}\)
and \(Q_0=N^\nu\), with \(2(1-s)<\nu<1/2\). Taking
\(t=\lfloor\sqrt m\rfloor\) yields vanishing discarded fraction
and vanishing mean square error, with spectrum
\[
                    R<q\le R N^\nu,\qquad (q,P)=1.
\]
Every polynomial retains an \(N^{o(1)}\) squared coefficient norm
with weight \(\sqrt q\). For varying lists the same reasoning works
provided \(\log R\,\log(2P)=o(H)\) in addition to the hypotheses
of the ordered box theorem. The list may be chosen after seeing
the maximizer. Equal-size disjoint batches from that theorem allow
the same estimate in average over their union.

This removes arbitrarily prescribed initial subpower ranges at a
price. It does not eliminate **all** subpower scales simultaneously.
For instance \(q\) just above \(R\) can have a large transformed
coefficient. The factor \(R^{7/2}\), the cost of selecting boxes,
and the shifts of the original frequencies must be taken into
account in applying restriction estimates. No contradiction to
the nonconvergence hypothesis follows here.
