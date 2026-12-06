# A bound on signed projection conflicts, including zero

Under the hypotheses on \(A,B,\mu,\nu,s\) in the [small-family estimate for projections](dense-primitive-projections-near-any-aspect-ratio.md), let \(\mathcal F\) contain at most \(N^{1-\epsilon}\) positive primitive pairs of height \(\le N^{1/2+o(1)}\), for fixed \(\epsilon>0\). Then
\[
 \sum_{(U,V)\in\mathcal F}
  \Pr\bigl[U^2(x'-x)+V^2(y'-y)\in\{0,1,4,9,\ldots\}\bigr]\le N^{-c}
\]
for some fixed \(c=c(s,\epsilon)>0\) and sufficiently large \(N\). Here \(x,x',y,y'\) are independent with laws \(\mu,\mu,\nu,\nu\). In particular no lower bound on either gap or on the resulting root is needed. The proof also applies to arbitrary probabilities with the same square-step cap \(N^{o(1)}(l/N)^s\).

## Envelopes including the real frequency coordinate

Use the notation of the previous proof and \(Y\ge1\). Define
\[
 E_\mu(u)=\sum_{a\bmod u,\ (a,u)=1}\int_{-8Y}^{8Y}
       \left(|g_a(t)|^2+|g_a'(t)|^2\right)dt,\qquad
 g_a(t)=\widehat\mu(a/u+t/N).
\]
For \(uY\le N^{1+o(1)}\), we have
\[
 E_\mu(u)\le N^{o(1)}\min(Y^{1-s}u^{2-2s}, N^{1-s}),\qquad
 \sum_{u\le W} E_\mu(u)/u\le N^{o(1)}(Y^{1-s}+YW/N^s).             \tag{1}
\]
For the second estimate take \(Y\le N^{1+o(1)}, W\le N^{1+o(1)}\). For both estimates use the [sliding interval inequality](sector-square-tests-on-rough-squarefree-cores.md) with window length \(D=N/(32Y)\) in each integral. It costs \(O(Y/D)\) times the integral over the sliding variable of the squared Fourier transform restricted to that window. Derivative weights have magnitude bounded by \(2\pi\) times the original weights. Summing over all numerators and integrating gives the upper bound
\[
                O(Yu)\Pr[|x-x'|\le D,\ x\equiv x'\bmod u].
\]
The diagonal contribution is \(\le N^{o(1)}Yu/N^s\). Off the diagonal, splitting into classes modulo \(u^2\) when \(u^2\le D\), and otherwise counting the at most \(2D/u\) possible nonzero shifts, bounds the first expression by \(N^{o(1)}Y^{1-s}u^{2-2s}\). Counting shifts also gives \(N^{1-s+o(1)}\) always. Both absorb the diagonal since \(Yu\le N^{1+o(1)}\). To sum with weight \(1/u\), pay the divisor bound only on nonzero gaps and use the interval cap when \(D\ge1\). This gives (1).

## Integration before taking the supremum

Take a smooth kernel supported on \([-4,4]\) and at least 1 on \([-3,3]\) in scaled root coordinates. In the same Farey cells the root sum bound becomes
\[
                  O(\sqrt{Z/q}(1+|t|)^{-1/2})
\]
by the quadratic second derivative estimate for the Poisson zero mode. All other modes obey the previous nonstationary bounds. At \(|t|\asymp Y\) (also \(|t|\le1\) for \(Y=1\)), an occurring \(q\) satisfies \(qY\ll\sqrt N T\).

For fixed images of \(aU^2,aV^2\bmod q\), the integral of the product of squared Fourier magnitudes over \(|t|\le Y\) is bounded by a constant times the product of the two individual integrals defining the envelopes at those images. Indeed \(\max(U,V)\ge T\), so in that coordinate change variables by \(U^2/T^2\) or \(V^2/T^2\), respectively, which lies in \([1,4)\). In the other coordinate use the one-dimensional Sobolev supremum bound. This avoids a further factor \(Y\).

The determinant multiplicity proof is unchanged. In (4) there replace the factor \(Y^{1-L}\) by \(Y^{-1/2}\), use (1), and retain \(qY\ll\sqrt N T\). In the summation with weight \(f/q\), at larger image denominator \(v\asymp V_0\) the cost, including \(Y^{-1/2}\), is now at most
\[
 N^{o(1)}(YV_0)^{-1/2}
 \min(Y^{1-s}V_0^{2-2s},N^{1-s})
               (Y^{1-s}+YV_0/N^s)
 \le N^{o(1)}\big((YV_0)^{3/2-2s}+N^{3/2-2s}\big),
\]
since \(YV_0\ll\sqrt N T\le N^{1+o(1)}\). The relative prefactor is again \(\le N^{o(1)}\) throughout. If \(YV_0\ge N^{\epsilon/16}\) (taking \(0<\epsilon<1\)) this already saves a power. Otherwise \(q\le4N^{\epsilon/8}\) and the previous small-band argument applies verbatim. Sum logarithmically many dyadic bands in \(Y,V_0,T\).

This proves the count with multiplicity, even for opposite coordinate directions giving substantial cancellation of the two large terms. It estimates projections of one common product law and does not control a different input law at each direction.
