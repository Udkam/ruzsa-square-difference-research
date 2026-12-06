# Joint forward failures on a common grid of two square progressions

Write \(D(n)\) for the true square-difference-free capacity of \(I_n\). Put \(F_j=\log_2 D(2^j)\), \(g_j=F_j/j\), \(a=\liminf g_j\), and \(b=\limsup g_j\). Let \(p,q\) be two distinct fixed primes, for example \(2,3\), and let \(\beta_p=2\log_2p\), \(\beta_q=2\log_2q\). Their integer square powers generate genuinely different dilation progressions.

Fix \(0<\kappa<1\) and \(h_j=\lfloor j^{1-\kappa}\rfloor\). Consider three menus at the same width \(2^j\):

- \(p^{2u}\) with \(u\beta_p\in[h_j,3h_j/2]\).
- \(q^{2v}\) with \(v\beta_q\in[h_j,3h_j/2]\).
- \(p^{2u}q^{2v}\) with both \(u\beta_p,v\beta_q\in[h_j/2,3h_j/4]\).

For \(C\ge1\) and any \(n,M\ge2\), call \(M\) favorable at \(n\) if
\[
          R_n(M)=\frac{D(Mn)}
                  {D(n)^{\,1+\log M/\log n}}\ge 1/C .          \tag{1}
\]
Each entry represents a real integer square dilation. Fix \(\eta>0\) and a high-band cutoff \(\theta<b\). A centre \(j\) is jointly bad if \(g_j>\theta\) and fewer than an \(\eta\)-fraction of the entries in **each of the three menus** are favorable at \(2^j\).

## A common harmonic obstruction

If \(a<b\), the jointly bad centres have infinite harmonic mass. More quantitatively, for every sufficiently late descent from near \(b\) to any fixed value below \(b\), the jointly bad centres between its endpoints have a harmonic mass bounded below in terms of the descent height and the fixed parameters.

To prove this, round the logarithm of any favorable entry \(M\) upwards to an integer \(k=\lceil\log_2 M\rceil\), so \(h_j\le k\le2h_j\) for large \(j\). Monotonicity and \(0\le g_j\le1\) give
\[
    F_{j+k}\ge (1+k/j)F_j-\log_2 C-1.
\]
There are \(\asymp h_j\) entries in either single progression and \(\asymp h_j^2\) distinct entries in the mixed menu. The rounded widths in each single progression are distinct. In the mixed menu at most \(O(h_j)\) entries round to any one width, since for each \(u\) there are only \(O(1)\) eligible \(v\) in a given unit interval. Choosing uniformly among favorable entries of one successful menu gives a forward rule with each atom \(O_\eta(1/h_j)\) and bounded raw deficit.

Apply the [strictly forward bridge](forward-occupation-on-short-square-dilations.md), with its inessential even-width restriction omitted for the rounded states. On jointly bad centres use any rule spread over the full width interval, with raw deficit \(O(h_j)\) from (ordinary) interval division. Only those bad centres then contribute a potentially nonintegrable \(\sum_j1/j\) cost. The finite bridge makes that cost bounded below between a late high start and a later low endpoint. Crucially the test concerns the exact unrounded square endpoints in (1). Rounding is only used in summing the path.

The mixed menu does not weaken the qualitative constant-loss criterion compared with one single progression. Indeed, rounding a mixed logarithmic width to a nearby single-progression width also costs at most a fixed factor by interval division, and each such bin holds \(O(h_j)\) entries. The role of the mixed menu here is to retain the exact arithmetic grid of capacities at a common failure centre.

## Move the entire failure grid onto long exact plateaus

Assume \(b<1\), as in the true square problem, and take \(0<\lambda<1\), \(0<\delta<\lambda(1-b)\). At a large dyadic width \(N=2^j\), let
\[
                      H=\lfloor N^\lambda\rfloor,\qquad
                      W=\lfloor N^\delta\rfloor .
\]
Include all mixed ratios \(M=p^{2u}q^{2v}\) with integer indices \(|u|\beta_p,|v|\beta_q\le2h_j\). This includes both axes and their inverse dilations. Let the candidate \(n\)'s in \([N,N+H)\) lie in any prescribed compatible arithmetic progression of step \(J=N^{o(1)}\) such that every \(Mn\) is integral. For instance, take \(n\) a multiple of all the denominators, and impose any further compatible subpolynomial-modulus phase. If only the nonnegative grid is needed, there is no denominator requirement.

For a proportion \(1-o(1)\) of these candidates, simultaneously at every grid point,
\[
                     D(Mn-W)=D(Mn+W).                        \tag{2}
\]
There are \(O(h_j^2)\) ratios and \(M=N^{o(1)}\), also \(1/M=N^{o(1)}\). A fixed ratio sends the candidates to distinct integer centres in an interval of length at most \(MH\). Failure at one centre means that there is a true jump of \(D\) within distance \(W\). The number of jumps in the relevant image interval is at most \(D(\lceil MH\rceil+2W+2)\), by subadditivity and the fact that increments are zero or one. Each jump excludes at most \(2W+1\) candidates. The total exclusion over the grid is therefore \(N^{\delta+\lambda b+o(1)}\), while the candidate count is \(N^{\lambda-o(1)}\). This extends the [single-progression plateau transport](dyadic-crossings-on-common-capacity-plateaus.md) to the full signed grid.

For the forward entries \(M\) used in (1), there is also the uniform comparison
\[
                   \log R_n(M)-\log R_N(M)
                          =O((H/N)^\gamma)                  \tag{3}
\]
for a fixed uniform amplification exponent \(\gamma>0\) of the true \(D\). Indeed \(D(Mn)-D(MN)\le D(M(n-N))\ll (H/N)^\gamma D(MN)\), and the same argument compares \(D(n)\) with \(D(N)\). Replacing \(\log N\) by \(\log n\) in the exponent of \(D(N)\) has error \(O((H/N)\log M/\log N)\), which is smaller. [Uniform amplification](nested-interval-amplification.md)

Thus if \(j\) is jointly bad at constant \(2C\), for every such plateau candidate \(n\) fewer than an \(\eta\)-fraction of each corresponding forward menu can be favorable at constant \(C\). The menus are still the ones chosen at \(j\). The logarithmic exponent of \(D(n)\) differs from \(g_j\) by \(o(1)\). On a sequence of high-band failures, decreasing the band cutoff by any fixed positive amount retains the high-band condition.

At each width \(s=Mn\) in (2), any one exact extremizer \(A_s\subset I_s\) and its translates by integers \(0\le t\le W\) all fit in a common interval where the capacity is \(D(s)\). In particular both square-step progressions of physical translate starts, \(p^2i\) and \(q^2i\) within \([0,W]\), are available on the same sample. Any pair of translates has a perfect matching in its bipartite conflict graph, counting coincident physical positions as conflicts. If a left subset had fewer right neighbours than its own size, it could be adjoined to all remaining right labels to give more than \(D(s)\) distinct legal positions. This is a direct application of Hall's condition. It holds for every exact host at that grid point, with no need to match a favorable phase in an independently chosen width.

The conclusion is a necessary joint configuration for a hypothetical oscillation of the true \(D\). It supplies exact plateau and phase data for both dilation progressions and their mixtures. An arithmetic inequality that excludes these joint configurations would suffice for the forward propagation argument. No such exclusion follows from the plateau count alone.

Finite checks used \(p=2,q=3\) and \(h_j=128\): 170 distinct mixed products occupy 58 rounded bins, with at most five products per bin. Exact capacity computation gives bilateral plateaus of radius one at widths \(36,9,4\), the two inverse branches of one grid centre. On the exact width-23 seed, all six pairings of the translates at starts \(0,4,8,9\) admit perfect matchings inside the true capacity-10 plateau ending at width 34.
