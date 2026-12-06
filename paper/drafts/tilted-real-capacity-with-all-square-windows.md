# Prescribing a relative capacity profile under every true square-window cap

Write \(D(N)\) for the true square-difference-free capacity of
\(I_N=[0,N)\cap\mathbb Z\), and write \(a,b\) for its lower and
upper logarithmic exponents. Suppose the known uniform amplification
is \(D(N)\ge c(N/M)^\lambda D(M)\) for integers \(N\ge M\ge1\).
The current [finite-block amplification](nested-interval-amplification.md)
provides such a \(\lambda\).

Previously, an [all-square-window countermodel](square-window-capped-capacity-with-all-rank-cuts.md)
used a prescribed capacity profile whose logarithmic slopes stayed
below the known amplification exponent. A separate
[ordinary-window countermodel](oscillation-with-all-real-rank-cuts.md)
kept the true upper exponent but imposed no square-window pullback
closure. The construction here uses a decreasing sampling fraction
of the **true** extremal size, instead of comparing the desired
profile's upper slope to \(\lambda\).

## A profile theorem

Fix \(\tau>0\), \(\eta\ge0\) with \(\tau+\eta<\lambda\). Let
\(G:[1,\infty)\to[1,\infty)\) satisfy \(G(1)=1\) and
\[
                 1\le G(y)/G(x)\le(y/x)^\eta
                     \qquad(1\le x\le y).
\]
Set \(f(N)=D(N)/(N^\tau G(N))\). For any prescribed finite
prefix width there is a subfamily of the genuine square-difference-free
sets, of capacity \(F(N)\), such that

1. Writing \(f^\uparrow(N)=\max_{j\le N}f(j)\), there is
   \(\delta>0\) with \(F(N)=(1+O(N^{-\delta}))f^\uparrow(N)\).
   In particular \(F(N)\asymp f(N)\), and \(F\) coincides with
   \(D\) throughout the prescribed finite prefix.
2. The family is hereditary and invariant under translation,
   reflection, square dilation, and pullbacks on every true
   square-step window. In particular all minimal-rank cuts and all
   square-window capacity tests hold simultaneously with the actual
   integer edge relation.
3. In particular \(F(N)\gg(N/M)^{\lambda-\tau-\eta}F(M)\) for
   \(N\ge M\), and the more precise actual-scale comparison is
   \[
      \frac{F(N)}{F(M)}
       \asymp \frac{D(N)}{D(M)}
               \left(\frac M N\right)^\tau\frac{G(M)}{G(N)} .
   \]

For the proof, write \(r=\lambda-\tau-\eta>0\), and decrease
the amplification constant so \(c\le1\). Then
\(f(N)\ge c(N/M)^r f(M)\). If \(M\) attains the running
maximum at \(N\), it follows that \(M\ge c^{1/r}N\). By
monotonicity of \(D\) and the bound on \(G\),
\[
                 1\le f^\uparrow(N)/f(N)
                      \le c^{-(\tau+\eta)/r}.
\]
In particular the distortion factor tends to one as the
two tilt parameters are taken to zero with \(\lambda,c\)
fixed.

Take \(M_*\) at least as large as the chosen prefix, and large
enough that \(\tau D(M_*)/3>4\). Define the nondecreasing cap
\[
             h(L)=\max\left\{D(M_*),
                           \left\lceil\max_{1\le j\le L}f(j)\right\rceil
                         \right\},\qquad L\ge 1 .
\]
Let a true legal set belong to the family when its occupancy
in every \(u+q^2 I_L\), \(q\ge1\), is at most \(h(L)\).
The ordinary interval itself shows \(F(N)\le h(N)\ll f(N)\),
where \(f(N)\gg N^{\lambda-\tau-\eta}\) also handles the
fixed floor \(D(M_*)\). The asserted symmetries hold for every
monotone cap of this form. For example, for square dilation
by \(s^2\), the indices of an intersecting \(q^2\) window
that can hit the dilated set form a progression of step
\((s/\gcd(s,q))^2\). In the old coordinates this is a
square-step window of length at most the original length.
Pullbacks simply multiply the roots of the two window
steps. The [finite Lean cap operator](../../MathlibResearch/SquareWindowProfiles.lean)
already checks the prefix, true pullback, and idempotence properties.

For the lower bound, take \(0<\delta<r/4\), set
\(\epsilon_N=N^{-\delta}\), and sample the points of any
actual \(I_N\) extremizer independently with probability
\[
                         p_N=\frac{1-\epsilon_N}{N^\tau G(N)} .
\]
The expected total is \((1-\epsilon_N)f(N)\). In an internal
square window of length \(L\le N\), the mean sampled occupancy
is at most
\[
       p_N D(L)
        =(1-\epsilon_N)f(L)\left(\frac L N\right)^\tau
                                \frac{G(L)}{G(N)}
        \le(1-\epsilon_N)h(L)\left(\frac L N\right)^\tau.
\]
If \(L\le M_*\) the cap is automatic. For \(M_*<L\le\sqrt N\)
the factorial-moment bound is at most
\([e(L/N)^\tau]^{h(L)}<N^{-4}\) for all sufficiently large
\(N\). For longer \(L\), \(h(L)\gg N^{r/2}\).
The mean is at most \((1-\epsilon_N)h(L)\), so the usual
binomial upper-tail bound is \(\exp(-c_1\epsilon_N^2 h(L))\)
and is smaller than every fixed inverse power of \(N\).
There are at most \(N^3\) internal square-step windows of
length at least two. A window meeting the complement of
\(I_N\) can be shortened to the same-step window that
intersects \(I_N\), using monotonicity of the caps.
Thus all the caps hold with probability tending to one.
The total sampled size is at least
\((1-2\epsilon_N)f(N)\) with probability tending to one
as well, from \(f(N)\gg N^r\). This proves
\(F(N)\ge (1-2\epsilon_N)f(N)\). Apply the same bound at a
width \(M\ge c^{1/r}N\) attaining \(f^\uparrow(N)\) and use
the monotonicity of \(F\). Together with \(F(N)\le h(N)\)
this gives the claimed power-accurate running maximum.

Every extremum of \(F\) is attained by a genuine legal
set. Its minimal-width witness therefore satisfies all the
true contiguous-rank cuts. If desired, the same family can
have its exact capacities simultaneously realized as maximum
window occupancies of one infinite legal set, at every
square step. The earlier [separated embedding
argument](square-window-capped-capacity-with-all-rank-cuts.md)
only needs a monotone unbounded cap. For two finite members,
choose \(L_0\) so that all larger windows have cap at least
their total size. A late translation can avoid every new
cross difference \(j q^2\) with \(1\le j\le L_0\), since
the excluded shifts in \([T,2T)\) number \(O_{L_0,A,B}(\sqrt T)\).
Then embed all finite members in turn, repeating each type.

## Oscillation retaining nearly the full upper exponent

Choose high widths \(X_j\) with \(\log_{X_j}D(X_j)\to b\)
and low widths \(Y_j>X_j\) with \(\log_{Y_j}D(Y_j)\to a\).
They can be interleaved so that
\(\log Y_{j-1}=o(\log X_j)\) and
\(\log X_j=o(\log Y_j)\). Give \(\log G(e^t)\) slope
\(\eta\) on each \([\log X_j,\log Y_j]\) and zero slope
elsewhere. Thus \(\log_{X_j}G(X_j)\to0\) and
\(\log_{Y_j}G(Y_j)\to\eta\), while \(0\le\log_NG(N)\le\eta\)
for all \(N>1\). The profile theorem gives exactly
\[
    \liminf\log_N F(N)=a-\tau-\eta,\qquad
    \limsup\log_N F(N)=b-\tau .
\]
In particular the two exponents differ whenever \(\eta>0\),
even if the original exponent exists. For any
\(\gamma<\lambda\) choose \(\tau,\eta>0\) with
\(\tau+\eta<\lambda-\gamma\). The model keeps the previously
verified uniform amplification at \(\gamma\), every square
window and rank-cut test, and an upper exponent arbitrarily
close to the actual \(b\). It also inherits any absolute
upper bound, for example [Naslund's fixed-power
bound](https://hexagonmath.org/pdf/2611.00293v1), by \(F\le D\).

This preserves actual extrema and actual integer intersections
under the displayed structural tests. It changes which legal
sets are admissible in the whole interval, so an argument that
uses a competing legal set outside the caps can distinguish it
from \(D\). The positive sampling exponent \(\tau\) is used
to control all short windows; this gives \(b-\tau\) rather
than an exact assertion at \(b\).

The [tilted amplification inequality in Lean](../../MathlibResearch/PeakValleyCovers.lean)
checks the loss of \(\tau+\eta\) in the relative exponent.
The [finite verifier](../../work/check_tilted_real_square_window_profiles.py)
checks 900 rational moment comparisons for the local sampling means
and 24,339 family/cap comparisons for three choices of tilt.
At width 24, the actual values of the three tilted-cap problems
are 6, 5, and 4, compared with \(D(24)=10\). Each shares its
specified initial prefix with \(D\). These finite calculations
check the definitions and local algebra. The asymptotic sampling
conclusion uses the proof above.
