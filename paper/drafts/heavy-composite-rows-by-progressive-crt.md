# Counting heavy residue classes at composite moduli

Two estimates below use successive intersections of residue classes. The first controls classes heavy relative to every proper divisor. The second counts large squarefree character responses with multiplicity in the [two-colour maximal inequality](maximal-square-denominator-operator-on-records.md). The criteria for heaviness and for a large response are different.

## Heavy relative to every proper divisor

Fix \(3/4<s<1,\ \delta=1-s\), and give an arbitrary \(M\)-point subset of \([0,N)\cap\mathbb Z\) uniform probability \(\mu\), with \(M\ge N^s\). For \(q\ge2\) write \(D_q(a)=a+q\mathbb Z\). Call a residue class **primitive heavy** at exponent \(r\) if it has positive mass and
\[
 \mu(D_q(a))\ \ge\ (q/g)^{r-1}\,\mu(D_g(a))
               \qquad(g\mid q,\ g<q).                                 \tag{1}
\]
For a prime this is the ordinary heavy-residue test \(\mu(D_q(a))\ge q^{r-1}\). No factorization restrictions on \(q\) are imposed.

Let \(Z(x)\) count the primitive heavy classes containing \(x\) over all \(2\le q\le\sqrt N\). If
\[
                             r>r_*=\frac{3\delta}{2+\delta},
\]
then
\[
                   \int Z\,d\mu\ \le\ N^{o(1)}.                         \tag{2}
\]
The implied constants depend only on \(s,r\) and the desired arbitrarily small error exponent. In particular, outside mass \(O(N^{-\gamma/2})\) each point hits at most \(N^\gamma\) such classes for any fixed \(\gamma>0\). This is weaker than the logarithmic pointwise bound for [prime classes](two-colour-maximal-prime-row-estimate.md), but allows all prime powers and all overlaps of factors.

### Selecting incidence lists

We may assume \(r<1\) by decreasing it if necessary. Work in one band \(Q/2<q\le Q\le\sqrt N\), writing \(Z\) now for the band count and \(F=\int Z\,d\mu\). Suppose \(F\ge N^\gamma\) for some fixed \(0<\gamma<1/2\). Among the at most \(L=2+\lceil\log_2 N\rceil\) nonzero dyadic ranges of \(Z\), choose \(D=\{B\le Z<2B\}\) with \(\int_D Z\,d\mu\ge F/L\). Then \(B\ge F/(2L)\). Write \(\mu_D\) for restriction to \(D\).

Drop from the list any class capturing less than \(L^{-2}\) of its own mass within \(D\). This discards at most \(F/L^2\) incidences by mass within \(D\). At points of \(D\) with fewer than \(B/4\) surviving classes, the surviving incidence mass is at most \(\int_D Z\,d\mu/4\). Therefore points with at least \(B/4\) surviving incidences contribute \(\gg F/L\) surviving incidence mass. Call these points good.

A useful count holds for any compatible intersection of a bounded number of classes with lcm \(l\). An additional class must agree with this intersection modulo \(g=(l,q)\). Put \(b=q/g\), the factor by which the lcm increases. For fixed \(g\mid l\) and dyadic \(B'/2<b\le B'\), \(b>1\), there are at most
\[
                               2B L^2 (B')^{1-r}                        \tag{3}
\]
surviving choices. Indeed with \(a\bmod g\) fixed by the intersection, each choice has \(\mu_D\)-mass at least \(L^{-2}(B')^{r-1}\mu_D(D_g(a))\) by (1). The sum of their \(\mu_D\)-masses is at most \(2B\mu_D(D_g(a))\) since \(Z<2B\) on \(D\). If the latter class has zero mass there are no surviving choices. The first class of a tuple, before fixing any intersections, has at most \(F Q^{1-r}\) choices by (1) at \(g=1\).

### Choosing the final lcm

Put \(t=(2+\delta)/3\). The strict margins
\[
                         \delta/r<t,\qquad 3t/2<s/(1-r)                \tag{4}
\]
hold because both become equalities at \(r=r_*\). At a good point start a tuple from **each** surviving class containing it. Extend the tuple using surviving classes at the same point. Whenever an extension is used, require \(b\ge N^{\gamma/3}\). The number of forbidden choices with smaller growth is at most \(\tau(l)N^{\gamma/3}=o(B)\) as long as \(l\le N^{O(1)}\), since there is at most one class for each \(q=gb\) at the point.

We can arrange at least \(B/16\) choices at every extension and terminate in a bounded number of steps with
\[
                        N^t/2\ \le\ l\ \le\ N^{3t/2}.                    \tag{5}
\]
If \(Q\le N^{t/2}\), multiply until \(l\ge N^t\). No increment exceeds \(N^{t/2}\). If \(Q>N^{t/2}\), split the incident list according to whether its growth factor relative to the **first** modulus exceeds \(N^{t/2}\). If the larger-growth pool contains at least \(B/8\) rows, use it for a second step and then stop. The new lcm is \(>N^t/2\) and \(\le Q^2\le N\). Otherwise retain the smaller-growth pool, of size at least \(B/8\), for all extensions until \(l\ge N^t\). Relative to any later lcm these growth factors only decrease. Removing the \(o(B)\) forbidden choices still gives the proposed branching count. The lower bound \(N^{\gamma/3}\) on each increment ensures a bounded number of steps.

Give each extension weight \(16/B\) and each starting class weight 1. The sum of products of weights over terminated tuples at a good point is at least the number of starting classes there, by backward induction over the bounded tree. Integrating gives a lower bound \(\gg F/L\).

For an upper bound drop the point-dependent pool restrictions, count all compatible tuples satisfying (5), and integrate on the full intersection of their classes. For a fixed length and sequence of dyadic upper endpoints \(B'_j\) of the growth factors, put \(W=Q\prod_jB'_j\). Then \(W\) is within a bounded factor of the final lcm. At each step there are \(N^{o(1)}\) choices of \(g\mid l\), uniformly by the divisor bound. The initial count and (3), including all the weights, give at most \(F N^{o(1)} W^{1-r}\) total tuple weight. The intersection is one class modulo the final lcm, with mass
\[
                        \ll_{\gamma} N^\delta/W+N^{-s}.
\]
There are \(N^{o(1)}\) sequences of bins and lengths. Equations (4) and (5) bound the integrated total by \(F N^{-c}\) for some \(c>0\), contradicting the lower bound. Since \(\gamma>0\) is arbitrary, summing \(O(\log N)\) bands gives (2).

## What can be clipped on a record

In the [maximal inequality](maximal-square-denominator-operator-on-records.md), choose a small positive \(\gamma\) within the allowed endpoint-list exponent. Delete the exceptional **points** in (2). In either colour, one may then delete from the kernel the terms \(R_q(y-x)\) for polynomial-size \(q\le\sqrt N\) whose class at either endpoint is primitive heavy, with a power-saving error in \(L^2(\mu)\) operator norm on the remaining points. This follows by the endpoint deletion result there, using each point's incident list and allowing the indicated common bounded coefficients.

A heavy class at \(q\) failing (1) need not be included on this list. For any given point, maximize \(g^{1-r}\mu(D_g(x))\) over \(g\mid q\). If \(q^{1-r}\mu(D_q(x))>1\), every maximizer is \(>1\) and satisfies (1). This identifies a heavy ancestor but does not give a bound on the number of its multiples. Deleting all such multiples cannot be justified by (2) alone.

## Multiplicity in the squarefree maximal estimate

Use a record \(\mu\) and the notation of the [maximal inequality](maximal-square-denominator-operator-on-records.md), with \(\sigma=2s-1\) and \(\theta_0=(3\delta+s)/4\). Take fixed \(0<b_0<s-\eta<s\). Use odd squarefree \(q\in[N^{b_0},N^{s-\eta}]\). A large row for an input \(f\) of norm \(\le1\) means
\[
              \left|\int\chi_q(y-a) f(y)\,d\mu(y)\right|
                    \ge N^{-\lambda},\qquad a\bmod q .
\]
For suitable fixed choices of the small parameters, the partition in that proof has the following strengthening. On blue, the integral of the number of large rows containing the point, summed over the moduli, is \(O(N^{-c})\) for every input of norm \(\le1\). For inputs supported on red, the same assertion holds on all of \(A\). Here \(c,\lambda>0\) are uniform in the input.

Only the blue assertion for a band \(Q/2<q\le Q,\ N^{\theta_0}<q\le\sqrt N\) requires a new argument. In the other ranges and for red-supported input, the row estimates in the cited proof bound the sum of the masses directly. We separate the parameters in that proof. Fix a small \(u>0\) for the greedy stopping mass \(N^{-u}\), then \(\zeta>0\) with \(2\zeta<u\). Take a small \(a>0\) for the losses in all list counts, and then a sufficiently small \(\lambda>0\). The moment arguments there give, uniformly for every input of norm \(\le1\),

* at most \(N^{\delta+a}\) large rows in the middle range, and
* at most \(N^{\sigma\beta+a}\) in any band \(B'/2<b\le B'=N^\beta\) of odd squarefree moduli \(N^\zeta\le b\le N^{\theta_0}\).

For the second estimate the cited small-band proof applies with lower cutoff \(\zeta\), since the input and even the pool of moduli can be chosen after the initial proof. Decrease the loss in the per-modulus row count and then \(\lambda\) to meet \(a\) in both estimates. The greedy blue construction with this threshold still leaves a red cover by at most \(N^{\delta+a+u}\) progressions, which suffices for the red estimates when \(u,a\) are small. One can include all middle moduli even if only a shorter subrange was originally requested.

For a fixed input let \(Z\) now count hits of large rows in the middle band. At a point with \(Z>N^{2\zeta}\), start a tuple from each incident row. Extend by incident rows of growth \(b=q/(q,l)\ge N^\zeta\), where \(l\) is the lcm already formed. Such an extension exists as long as the tuple length is bounded, since only \(N^{\zeta+o(1)}\) moduli at the point can have smaller growth. Write
\[
             A_0=\frac{(2\delta-\theta_0)_+}{1-\sigma}\le1/4,
             \qquad A_1=A_0+\varepsilon'
\]
with \(\varepsilon'>0\) sufficiently small. Stop if the sum of \(\log_N b\) of the extensions reaches \(A_1\), or if a single increment exceeds \(N^{\theta_0}\). The tuple length is at most \(2+A_1/\zeta\). The number of stopped tuples incident at such a point is at least \(Z\), since their initial rows distinguish them.

For the count of possible tuples use dyadic growth bins cut at \(N^{\theta_0}\) and classify the final step by whether it exceeds that threshold. Given earlier rows, choose \(g=(q,l)\mid l\) in \(N^{o(1)}\) ways. Its required residue \(r_g\) is determined by compatibility. Since \(q\) is squarefree, \((g,b)=1\). Large responses at such \(q\) are large responses at \(b\) with input
\[
                           f_g(y)=\chi_g(y-r_g)f(y)
\]
of norm \(\le1\). The row at \(b\) and the required residue at \(g\) determine the row at \(q\). A small-growth step in bin \(B'=N^\beta\) therefore has at most \(N^{\sigma\beta+a+o(1)}\) choices. For the last step one can always use the global \(N^{\delta+a}\) bound, even if it is a small-growth step.

Write \(Q=N^\theta\), let \(z\) be the sum of the bin exponents of all extensions, and denote its value before the last extension by \(z_-\). Uniformly \(z_-\le A_1+o(1)\) since the length is bounded. Each intersection has mass at most
\[
                    N^{\delta-\theta-z+o(1)}+N^{-s}.
\]
Multiply by the count of tuples, splitting the two terms of this bound. Ignore for the moment a common additive exponent \(O_{s,\zeta}(a)+o(1)\).
For the first term with all increments small the resulting exponent is at most
\[
                     2\delta-\theta_0-(1-\sigma)z<0 ,
\]
with a fixed margin since \(z\ge A_1\). If the final step is large, use the global bound at that step. The exponent is then at most \(3\delta-2\theta_0<0\). For the second term always use the global bound at the last step, giving at most
\[
                 2\delta+\sigma A_1-s+o(1)<0
\]
since \(2\delta+\sigma/4-s\le-1/8\). Choose \(\varepsilon'\) and then \(a\) small enough to preserve these margins. The number of bin sequences is \(N^{o(1)}\). Thus \(\int_{\{Z>N^{2\zeta}\}} Z\,d\mu\) is polynomially small on all of \(A\). On the remaining blue points the integral is at most \(N^{2\zeta-u}\) by the greedy stopping rule. Summing the bands proves the assertion.

This multiplicity estimate concerns large responses of squarefree characters. It does not sum the weak responses of all the moduli, nor does it establish the growth exponent for integer square differences.
