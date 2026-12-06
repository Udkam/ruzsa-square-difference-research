# Large-prime root masks reduce to small moduli above the mixing threshold

Let \(g=mp\), with \(p\) an odd prime not dividing \(m\). Use
normalized counting measure on each residue group. Suppose \(k\)
given square-difference-free templates \(A_i\subset I_H\) are placed
in disjoint integer windows with starts \(s_i\). Let \(S_i=|A_i|>0\).
For each template allow a phase origin \(\eta_i\). Its phase at a
physical point \(x\) is \(x-\eta_i\bmod g\).

An ordered window pair \(i<j\) will be called certified if there
is an integer \(R_{ij}\) with
\[
      g\mid 2R_{ij},\qquad
      R_{ij}^{2}\equiv\eta_j-\eta_i\pmod g
\]
and the certificate excludes every phase difference \(t^2\bmod g\)
for \(t\) in an interval \(J_{ij}\) of at least \(K\) consecutive
integers. Here the root \(R_{ij}+t\) gives a square in the physical
difference interval of the two windows. If a certificate excludes
every possible root phase, it excludes such an interval whenever
one is available. In a host of width \(O(W)\), for disjoint windows
of width \(H\gg\sqrt W\), one may take \(K\gg H/\sqrt W\).
This last observation counts consecutive positive roots in the
difference interval. The choice of \(R_{ij}\) only shifts that
interval of roots by a constant when writing it as \(J_{ij}\).

Let \(B_i\) be the retained part of the actual template, and let
\(X_i\subseteq\mathbb Z/g\mathbb Z\) be its phase support. We
assume for each certified pair that
\[
             X_j\cap(X_i+t^2)=\varnothing\qquad(t\in J_{ij}).
\]
The graph on the templates given by the certified pairs has
maximum degree \(d\). This is a hypothesis on a modular certificate,
stronger than saying that the remaining integer points have no
actual square differences.

## A single rounding budget for all certified pairs

Write \(\mu_i\) for the phase law of the full \(i\)-th template
modulo \(g\), and \(\nu_i\) for the law retaining the same mod-\(m\)
marginal and uniformizing its \(p\) coordinate conditionally. Put
\[
   \delta_i=\|\mu_i-\nu_i\|_{\rm TV},\qquad
   L=\max_{i,u}m\mu_i(u\bmod m),\qquad
   \varepsilon=C\left(\frac{\sqrt g\log(2g)}{K}+p^{-1/2}\right),
\]
where \(C\) is an absolute constant. There exist \(B'_i\subseteq B_i\)
such that every certified pair is protected by phase differences
modulo \(m\) alone, now excluding **all** square residues including
zero. The total loss in fractions of the original templates is
\[
       \frac{1}{k}\sum_i \frac{|B_i\setminus B'_i|}{S_i}
        \ \ll\ \sqrt{mL d\,\varepsilon}
                         +\frac{1}{k}\sum_i\delta_i .
        \tag{1}
\]
In particular, if every pair is certified, at most \(m\) templates
can have any points after the rounding, since one common \(m\)
residue cannot be used by two templates.

To prove (1), first compare the averaging operator by \(t^2\) for
\(t\in J_{ij}\) with the operator closing up the \(m\) coordinate
by all of its square roots and averaging the \(p\) coordinate
uniformly. Their operator-norm difference on the normalized
\(\ell^2\) space is at most \(\varepsilon\). For a character
of reduced denominator \(a\mid g\), first complete the interval
sum modulo \(a\). Full periods give the complete average. The
remaining interval, after subtracting its zero Fourier term,
has a complete Fourier expansion with unnormalized absolute
coefficient sum \(O(a\log(2a))\). All twisted Gauss sums are
\(O(\sqrt a)\). This bound follows on squaring their magnitude
and summing the inner character over residues, since a nonzero
term requires \(a\mid 2h\) for the increment \(h\). The difference
of the two averages is \(O(\sqrt g\log(2g)/K)\). For the complete
average CRT factors its multiplier, and a nontrivial character
on the \(p\) coordinate has multiplier at most \(p^{-1/2}\).
These two estimates give the claimed operator comparison
uniformly in the starting point of \(J_{ij}\) and also for
intervals longer than \(g\).

For \(u\in\mathbb Z/m\mathbb Z\) let \(x_i(u)\) be the proportion
of the \(p\)-coordinate phases of \(X_i\) above \(u\). Define
\[
        w_i(u)=\mu_i(u\bmod m)x_i(u),
        \qquad T_i=\sum_u w_i(u)\le1 .
\]
Apply the operator comparison to the function
\(m\mu_i(u\bmod m)\mathbf 1_{X_i}(u,v)\) and its partner for \(j\).
The certified operator has zero bilinear form. The squared
\(\ell^2\) norm of the \(i\)-th function is at most \(L T_i\).
Consequently
\[
     \sum_{\substack{u,v\bmod m\\ v-u\ \mathrm{square}}}
                          w_i(u)w_j(v)
        \le \varepsilon L\sqrt{T_i T_j}.
        \tag{2}
\]
Here every term on the left occurs at least once in the bilinear
form of the comparison operator, because any square move has
at least one root. The factor \(m\) in each test function cancels
the two normalized counts on the small coordinates.

Form a finite graph on \((i,u)\), joining \((i,u)\) and \((j,v)\)
whenever \(i<j\) is certified and \(v-u\) is a square modulo \(m\).
Its sum of edge weight products is at most
\(k d\,\varepsilon L/2\), by (2). In any graph of \(n\) vertices
with vertex weights \(w_v\), a vertex cover of weight at most
\[
                  2\sqrt{n\sum_{uv\in E}w_uw_v}
                  \tag{3}
\]
exists. Indeed maximize a fractional matching with capacity
\(w_v\) at vertex \(v\), and choose a maximizer with fewest
positive edges. Its support has size at most \(n\). Otherwise
the incidence columns of the supported edges are dependent,
and a real dependence permits varying the edge weights to
zero one of them, preserving the vertex sums and the objective.
The latter is half the sum of vertex sums. Each edge weight
is at most the two endpoint capacities, so Cauchy–Schwarz
bounds the optimum by the square root in (3). By fractional
vertex-cover duality the same cost is attained by a fractional
cover. Taking the cover vertices at level at least \(1/2\) gives
(3). Applying this to the graph on \(km\) vertices and deleting
those coarse residues costs \(O(k\sqrt{m d\,\varepsilon L})\)
in reference retained mass. Actual retained mass lost in row
\(i\) is bounded by its reference cost plus \(\delta_i\).

## A stronger direct bound for dense certification graphs

Let \(\alpha\) be the independence number of the graph of
certified window pairs. The average retained fraction before
rounding satisfies
\[
       \frac1k\sum_i\frac{|B_i|}{S_i}
          \le \frac{\alpha L}{k}(1+m d\varepsilon)
                         +\frac1k\sum_i\delta_i .
       \tag{4}
\]
In particular for complete certification the bound is
\(L/k+mL\varepsilon+k^{-1}\sum_i\delta_i\). The degree \(d\)
need not be small relative to the inverse spectral error in
this complete-graph estimate.

In any graph with independence number \(\alpha\), for
nonnegative \(b_i\) one has
\[
        \sum_i b_i^2+2\sum_{ij\in E} b_i b_j
                              \ge \frac{(\sum_i b_i)^2}{\alpha}.
\]
To see this, minimize the left side at fixed total mass, then
choose a minimizer with smallest support. If an edge joins two
positive coordinates, transferring mass between them changes
the objective linearly, since the combined self- and mutual
terms equal the square of their sum. One endpoint transfer
then reduces the support. Thus the minimizer lies on an
independent set, where Cauchy–Schwarz gives the inequality.

Apply it at each fixed \(u\) with \(b_i=w_i(u)\), and sum over
the \(m\) residues. Put \(T=\sum_i T_i\). The squared sum
across \(u\) is at least \(T^2/m\), and
\(\sum_{i,u}w_i(u)^2\le (L/m)T\). All same-residue cross
terms on certified pairs are included in (2), since zero is
a square move. Thus
\[
               \frac{T^2}{m\alpha}-\frac{L}{m}T
                \le 2\varepsilon L\sum_{ij\in E}\sqrt{T_iT_j}
                \le \varepsilon Ld T .
\]
Divide by \(T\) if it is positive and compare the reference
retention to the true retention, obtaining (5). This bound
does not require changing the templates afterward. Inequality
(1) answers the separate question of actual rounding to a
coarse certificate.

For example, assume \(k=W^{\kappa+o(1)}\), \(m,L=W^{o(1)}\),
\(\varepsilon\le W^{-\beta+o(1)}\), and the average
\(\delta_i\) is power-small. If the actual average retention
is \(W^{-o(1)}\), then (4) requires
\[
                     \alpha\ge W^{\min(\kappa,\beta)-o(1)} .
\]
When the certified graph consists of exactly those pairs
still needing protection, this means that a polynomial-size
collection of templates already has every pair protected
before the common large modulus is used. The premise about
retained mass alone does not identify how those pairs acquired
their protection.

## Actual templates and polynomially many windows

For any fixed menu of templates and any fixed \(m\), average over
primes \(p\asymp P\) with \(p\nmid m\). Set \(S_0=\min_i S_i\).
Provided the interval contains \(\gg P/\log(2P)\) such primes,
\[
      \underset{p}{\mathbb E}\ \frac1k\sum_i\delta_i^2
        \ll \frac{(H/P +mP)\log(2P)}{S_0}.
       \tag{5}
\]
Indeed, in each nonempty residue of \(A_i\) modulo \(m\), divide
the physical coordinates by \(m\) after subtracting the residue.
The resulting set has width at most \(\lceil H/m\rceil\).
The usual finite Parseval estimate bounds the square of the
conditional variation by its nonzero squared Fourier
coefficients modulo \(p\). The fractions \(a/p\) across distinct
primes are \( \gg P^{-2}\)-separated. Apply the [short-arc large
sieve](short-scale-large-sieve-for-square-peak-pairs.md), then
weight the conditional estimates by the mass of their residues.
Cauchy–Schwarz over the residue laws gives (5). Physical
translations and changes of phase origin permute the residue
fibres and separately translate each quotient, so (5) holds
even when these choices depend on the prime. The estimate of
the mean over rows does not require a union bound over the menu.

For example, take \(H=\lfloor W^{9/10}\rfloor\),
\(m=W^{o(1)}\), \(P\asymp W^{3/10}/m\), and
\(k=\lfloor W^{1/12}\rfloor\) preassigned templates of
size at least \(D(H)W^{-o(1)}\). Suppose a scheme using
one common phase modulus \(g=mp\) certifies every window
pair by excluding the complete root interval of that pair.
For all but a vanishing proportion of these primes,
the scheme can retain only a power-small average fraction of
the original templates. In fact \(L\le m=W^{o(1)}\),
\(\varepsilon\ll W^{-3/20+o(1)}\), and (5) is
\(W^{-c+o(1)}\) for some \(c>0\), since
\(D(H)\gg H^\gamma\), \(\gamma>3/4\). Equation (4) then
gives the claim at any polynomial window count. This
implication is conditional on the geometry
admitting the joint phase certificate. It constrains even
arbitrary subsets of residue phases with adaptive choices
of the layout. It leaves open schemes that use the actual
root-neighbour graph, mix many different phase moduli, or
already protect a substantial collection of pairs.

There is a finite difference between this rounding and the
claim that every strong modular mask is already protected
by its small part. For three true extremizers of width 73
at starts \(0,18^2,30^2\), a common certificate modulo six
permits respectively 3, 4, and 5 original points when the
allowed phases are \(0,2,4\). Their coarse phases modulo two
are all zero. To certify every pair at that smaller modulus
requires discarding at least two of those retained groups.
The [integer verifier](../../work/check_large_prime_root_masks.py)
also checks finite versions of the operator comparison and
the weighted graph inequalities.
