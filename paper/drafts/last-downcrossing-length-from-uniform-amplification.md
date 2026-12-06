# Last downcrossings under uniform relative amplification

Let \(D(N)\) be the true finite square-difference-free capacity, with lower and upper log exponents \(a,b\). Work under a known uniform relative amplification estimate
\[
              D(Y)\ge c (Y/X)^\gamma D(X)\quad(1\le X\le Y) .       \tag{1}
\]
The existing [uniform amplification](nested-interval-amplification.md) supplies a fixed \(\gamma>3/4\), so \(\gamma\le a\). The formulation for every integer \(Y\ge X\) follows from the integer-multiplier formulation by monotonicity and taking the integer part of \(Y/X\), with a constant adjustment.

## Guaranteed duration of the last-threshold window

Suppose \(a<\alpha<\beta<b\). Pair an arbitrarily late point above exponent \(\beta\) with a later valley \(V\) satisfying \(D(V)\le V^\alpha\). Write \(L<V\) for the last width before that valley with \(D(L)\ge L^\beta\). The [last-point construction](periods-at-a-downcrossing.md) gives \(D(W)<W^\beta\) for all integers \(L<W\le V\) and \(D(L)<(L+1)^\beta\). Applying (1) to \(L,V\) sharpens the extent of the guaranteed interval to
\[
          V\ge c^{1/(\alpha-\gamma)}L^{(\beta-\gamma)/(\alpha-\gamma)}.  \tag{2}
\]
Indeed \(cL^{\beta-\gamma}V^\gamma\le D(V)\le V^\alpha\). Consequently for every fixed \(t<(\beta-\gamma)/(\alpha-\gamma)\), all sufficiently late such last points have a below-threshold window through \(L^t\). For \(\gamma>0\) this is longer than the range inferred from monotonicity alone, whose guaranteed power is \(\beta/\alpha\).

In particular, a width \(L^\lambda\) with \(\lambda>1\) fits in these windows for suitable \(\alpha,\beta\) whenever
\[
                         b-\gamma>\lambda(a-\gamma).              \tag{3}
\]
If \(a=\gamma<b\), every fixed power width fits, by fixing \(\beta\in(a,b)\) and taking \(\alpha\) sufficiently close to \(a\). For \(\lambda=4/3\), (3) reads \(4a<3b+\gamma\). This is the range where the guarantee (2) covers the geometric scale of the [one-class Pell phases](pell-row-phases-below-square-width.md), subject still to the independent difficulty of protecting the remaining high gaps. The shorter guarantee from monotonicity does not rule out those widths.

The same arbitrary-power conclusion holds if \(a\) equals the supremum of the exponents for which (1) holds, even if the supremum is not attained. Fix \(\lambda\) and \(\beta>a\), take an available \(\gamma\) close enough to \(a\) that \(\beta-\gamma>\lambda(a-\gamma)\), and then take \(\alpha\) close enough to \(a\). The algebraic endpoint comparison underlying (2) is [formally checked in Lean](../../MathlibResearch/PeakValleyCovers.lean).

### Both endpoints on exact quotient-square plateaus

Assume \(b<1\), choose \(t>1\) as in (3), and fix sufficiently small \(\tau>0\) and \(\delta\) with \(2\tau<t-1\) and \(2\tau<\delta<1-b-2\tau\), taking also \(\tau<(1-b)/4\). For almost all choices of \(\alpha,\beta\) in the open region
\[
                a<\alpha<\beta<b,\qquad
                \beta-\gamma>t(\alpha-\gamma),
\]
we can obtain infinitely late endpoint pairs \(L,V\) as above with both endpoints on simultaneous exact plateaus at the quotients \(\lfloor L q^2/r^2\rfloor\) and \(\lfloor V q^2/r^2\rfloor\), for every \(1\le q,r\le\lfloor(L/2)^\tau\rfloor\). The radii at the two endpoints may be taken to be fixed small multiples of \(L^\delta,V^\delta\) respectively.

Use the [metric exact-plateau theorem](metric-exact-plateaus-at-last-downcrossings.md) separately at the two levels. Choose \(V\) as the first later point below \(\alpha\), and \(L\) as its preceding last point at or above \(\beta\). Thus the adjacent crossings are at \(L\) and \(V-1\). Replacing \(V-1\) by \(V\) shifts a grid centre by \(O(V^{2\tau})\), absorbed by the available radius since \(\delta>2\tau\). For \(q>r\), the entire indicated plateau based at \(L\) lies between \(L\) and \(L^t\) for large \(L\). Its left end is above \(L\) because the first positive quotient shift is of order at least \(L^{1-\tau}\), and its right end is \(O(L^{1+2\tau})\). The downcrossing upper constraint \(D(W)<W^\beta\) thus holds at all those forward plateaus simultaneously.

## Structure of a crossing close to shortest possible

Write \(r=(\beta-\gamma)/(\alpha-\gamma)\). If along a sequence of these crossings \(\log V/\log L\to r\), there is a uniform power estimate on the entire segment:
\[
        D(W)=D(L)(W/L)^\gamma L^{o(1)}
                        \qquad(L\le W\le V).                       \tag{4}
\]
The lower bound comes from (1). Applied in reverse to \(W,V\), (1) gives \(D(W)\le c^{-1}W^\gamma V^{\alpha-\gamma}=W^\gamma L^{\beta-\gamma+o(1)}\). The endpoint bound makes \(D(L)=L^{\beta+o(1)}\). The error in (4) is uniform because it comes only from the two endpoints and \(c\).

More quantitatively, any true intermediate gain \(D(W)\ge L^{\beta-\gamma+\epsilon}W^\gamma\) forces
\[
           V\ge c^{1/(\alpha-\gamma)}
                 L^{(\beta-\gamma+\epsilon)/(\alpha-\gamma)}
                    \qquad (L\le W\le V).                          \tag{5}
\]
Thus one gain of a fixed power over the known relative amplifier rules out the shortest-length regime. If \(r>2\), even a trial balanced product at width \(L^{2+o(1)}\) with retention \(L^{-\delta+o(1)}\), for any fixed \(\delta<\beta-\gamma\), would suffice for a gain in (5), since its cardinality would be \(L^{2\beta-\delta+o(1)}\). This is a targeted test of (4) and leaves open crossings with a longer relative plateau before the valley.

## Sharpness with the currently used scalar information

For a restricted family of genuine legal sets, the power in (2) and the profile (4) can both occur. To see this, take \(0<\gamma_0<a_0<\alpha_0<\beta_0<b_0<\sigma<\gamma\), where \(\gamma\) in (1) is an amplifier of the true capacity. Build a continuous function \(F\) of \(x=\log N\). Start with \(F(x)=b_0x\) up to \(x_0=1\). At each point \(x_i\) with \(F(x_i)=b_0 x_i\), take slope \(\gamma_0\) until the exponent \(F(x)/x\) reaches \(a_0\). Then take slope \(\sigma\) until \(F(x)/x\) again reaches \(b_0\), defining \(x_{i+1}\). The two endpoints are given by
\[
 y_i=\frac{b_0-\gamma_0}{a_0-\gamma_0}x_i,\qquad
 x_{i+1}=\frac{\sigma-a_0}{\sigma-b_0}y_i .
\]
Their ratios are fixed and exceed 1. The function \(f(N)=\exp(F(\log N))\) has all relative slopes between \(\gamma_0\) and \(\sigma\), with \(\sigma<\gamma\). The [prescribed-capacity realization](prescribed-smooth-capacity-under-all-square-window-bounds.md) gives one hereditary family of actual square-difference-free sets, closed under the square-window operations, whose capacity \(C\) has \(\log C(N)=F(\log N)+O(1)\). It can agree with \(D\) on any prescribed finite initial range and has uniform amplifier \(\gamma_0\) and limiting exponents \(a_0,b_0\).

On every descending branch the continuous \(\beta_0,\alpha_0\) thresholds occur at \((b_0-\gamma_0)x_i/(\beta_0-\gamma_0)\) and \((b_0-\gamma_0)x_i/(\alpha_0-\gamma_0)\), respectively. The \(O(1)\) logarithmic error and nonzero gaps between the thresholds and the branch slope move the last \(\beta_0\)-high point and first subsequent \(\alpha_0\)-low point by only \(O(1)\) in \(\log N\). The ratios of their logarithms tend to \((\beta_0-\gamma_0)/(\alpha_0-\gamma_0)\), with the corresponding stationary relative amplification profile along the entire segment. These descending segments also rule out every uniform relative exponent larger than \(\gamma_0\), since their length in \(\log N\) tends to infinity. Thus (2) is sharp as a consequence of one uniform amplifier, even with all square-window restrictions in a hereditary family. The unrestricted true capacity requires an additional arithmetic gain such as (5).
