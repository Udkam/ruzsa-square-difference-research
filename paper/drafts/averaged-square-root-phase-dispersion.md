# Averaged circular dispersion for actual cross-window square roots

Write \(I_H=[0,H)\cap\mathbb Z\) and \(e(t)=e^{2\pi i t}\). The [pointwise
two-window cut](endpoint-concatenation-by-square-root-phase-dispersion.md)
bounded the mass of a short phase arc by covering it with physical intervals.
Here the distance between the windows can vary. Averaging only the low
frequencies over the possible root centers extends the range of that cut.

## Short arcs at almost all root centers

For a nonempty \(A\subset I_H\) of size \(S\), let \(\mu_r\) be the law of
\(x\bmod r\) for uniform \(x\in A\), and let \(J_r(Q)\) be the largest
\(\mu_r\)-mass of any circular arc of length \(Q\) in \(\mathbb R/r\mathbb Z\).
For integers \(M\ge8\) and \(1\le Q\le M/8\),
\[
   \frac1M\sum_{M\le r<2M}J_r(Q)^2
      \ll \left(\frac Q M\right)^2+\frac{H}{MS}+\frac Q S .
   \tag{1}
\]
There is no square-difference restriction on \(A\) in (1).

Put \(m=\lfloor M/(4Q)\rfloor\ge2\) and
\(\widehat\mu(t)=S^{-1}\sum_{x\in A}e(tx)\). The Fejér kernel of order
\(m\) is at least an absolute constant times \(m\) within distance
\(Q/(2r)\) of its center. After translating it to majorize the selected
arc and using Cauchy–Schwarz,
\[
 J_r(Q)^2\ll m^{-2}
          +m^{-1}\sum_{1\le a<m}|\widehat\mu(a/r)|^2.
 \tag{2}
\]

Reduce each \(a/r\) to lowest terms. Its denominator is at least
\(M/m\asymp Q\). For reduced denominators \(d\in[D,2D)\), each
frequency occurs at most \(O(M/D)\) times. The distinct reduced
frequencies are separated on the circle by \(\gg D^{-2}\). The
[elementary short-arc large sieve](short-scale-large-sieve-for-square-peak-pairs.md)
therefore bounds the sum of the squared normalized coefficients on
this dyadic group, with multiplicities, by
\[
                       O\!\left(\frac{M}{D}\frac{H+D^2}{S}\right).
\]
Summing over \(D\) gives \(O(M(H/Q+M)/S)\). Averaging (2) proves (1).
Keeping the multiplicities grouped by the reduced denominator is
needed here. Bounding every multiplicity by \(M/Q\) before applying
the sieve at scale \(M\) gives a larger term.

## Real square-free gluing below the three-quarter scale

Let \(W\) tend to infinity and fix \(1/2<\theta<3/4\).
Take \(H=\lfloor W^\theta\rfloor\), \(M\asymp\sqrt W\), and two
preassigned genuine square-difference-free sets in \(I_H\), each of
size at least \(D(H)W^{-o(1)}\). For all but \(O(W^{1-c})\) offsets
\(s\in[M^2,(2M)^2)\), with \(c>0\) depending on \(\theta\) and the
uniform size lower bound, one can put the second template at \(s\),
then keep \(1/2-o(1)\) of each template at its original position in
that layout. The resulting union is genuinely square-difference-free.
The same statement holds simultaneously for all pairs chosen from
a preassigned menu of \(W^{c'}\) templates for some \(c'>0\).

In fact, take \(r=\lfloor\sqrt s\rfloor\). For a cross-window square
difference \((r+k)^2\), its distance from \(r^2\) is at most \(H+4M\),
so \(|k|\le H/M+4\). Set \(Q=O((1+H/M)^2)\) large enough to contain
each boundary arc of the cut with margin \(k^2\). Modulo \(r\) the
cross difference is \(k^2\), so every genuine cross-edge has circular
distance at most \(Q/2\) after taking the implicit constant large
enough. The previous two-arc split may use this modulus \(r\): it
bisects both phase laws up to the mass in the two boundary arcs, and
then the opposing retained arcs are separated by more than the
largest \(k^2\).

For \(Q\asymp H^2/W\) and \(S\ge H^\gamma W^{-o(1)}\) with
\(\gamma>3/4\), each term on the right of (1) is a fixed negative
power of \(W\). The last term remains a power saving right up to
\(\theta=3/4\), because \(2/3<\gamma\). Markov's inequality and a
union bound show that all the template laws have small boundary
arcs for all but \(O(MW^{-c})\) root centers, on decreasing \(c\) if
needed. A root center corresponds to \(2r+1=O(M)\) possible offsets.
This yields the stated bound for bad offsets. Translating the
templates has no effect on their maximum arc masses.

One consequence is a simultaneous placement for \(K=o(\log W)\)
given width-\(H\) near-extremal templates in a host of width \(O(W)\).
Choose their starts independently in disjoint ranges of length
\(\asymp W/K\) centered at regularly spaced locations. The ranges
can be made narrow enough that all separations are between
\(\gg W/K\) and \(O(W)\). At such separations the same estimates,
applied on dyadic root ranges, lose only \(W^{o(1)}\), including
the bound on the number of bad integer offsets. Each chosen
pair of starts has probability \(O(KW^{-c})\) of a bad offset.
There is thus a placement with no bad pair. Perform the splits
along the complete graph of template pairs. When a template
with current retained fraction \(u\) is split, its new fraction
is at least \(u/2-O(W^{-c''})\), since its boundary masses are
bounded by those of the original template. All templates
therefore retain \(2^{-(K-1)}-O(W^{-c''})=W^{-o(1)}\) of their
points. This logarithmic window count falls short of the
polynomial count needed to attain the ambient-scale capacity.

## Choosing a common modulus for a weighted template menu

Let the templates \(A_i\subset I_H\) each have at least \(S_0\)
points, and put arbitrary weights \(w_i\ge0\) on their indices with
\(\sum_i w_i=1\). Write \(J_{i,g}(B)\) for their length-\(B\)
arc concentrations modulo \(g\). For \(1\le B\le G/8\), (1)
and Markov give
\[
 \frac1G\sum_{G\le g<2G}
       \sum_{i:J_{i,g}(B)>\delta}w_i
 \ll \delta^{-2}
        \left(\left(\frac BG\right)^2
                    +\frac{H}{G S_0}+\frac B{S_0}\right).
 \tag{5}
\]
In particular discarding a small total weight, rather than controlling
every template, removes the need for a union bound over the template
menu. The arc concentrations do not depend on the physical origins
later assigned to the templates.

For instance, take \(H=W^\theta\), \(Q\asymp H^2/W\),
\(G\asymp W^\lambda\), \(S_0\ge H^\gamma W^{-o(1)}\), and choose
\(B\asymp (Q+1)W^\xi\) for a small fixed \(\xi>0\). In the
range \(1/2<\theta<3/4\), the right-hand parenthesis has a
fixed power saving if
\[
                 \lambda>\max\{2\theta-1,\ \theta(1-\gamma)\}.
\]
For these moduli one can apply a common-phase cut to the remaining
templates if the real cross-edges satisfy the previously specified
small-offset condition for the chosen \(g\). For example, when the
graph of still unprotected pairs admits a \(\chi\)-coloring, the
[common-mask argument](endpoint-concatenation-by-square-root-phase-dispersion.md)
keeps nearly \(1/\chi\) in every remaining template whenever
\(\chi^2\delta\) has a power saving and there are only polynomially
many templates. The estimate gives a dispersion condition for
selecting the modulus. It does not provide the geometry or prior
protections needed to make all the cross-edges compatible with it.

There is a quantitative reason to keep these requirements separate.
For one fixed pair at distance \(\asymp W\), a certificate centered
at a root \(R\) that is a multiple of \(m\) and whose square is at
distance \(O(H)\) from the pair separation has only
\(O(1+H/\sqrt W)\) possible \(R\)'s. Each such \(R\) has \(W^{o(1)}\)
divisors. Thus the pair admits at most
\((1+H/\sqrt W)W^{o(1)}\) candidate values of \(m\), even if \(m\)
is allowed to range over an entire dyadic interval. This may be
smaller than the exceptional set allowed by (5). Averages over
all candidate moduli alone do not ensure that a fixed geometric
pair has a modulus with small arc masses.

## Boundary of the certificate that excludes every root phase

Let \(3/4<\theta<1\), and instead center the two windows at distance
\(p^2\), for a prime \(p\asymp\sqrt W\). Take
\(K=\lfloor H/(4p)\rfloor\). For \(1\le k\le K\) the root
\(p+k\) produces a square lying inside the actual difference
interval of the two windows. Any certificate based on excluding
all their mod-\(p\) phase differences must avoid the moves
\(k^2\bmod p\), \(1\le k\le K\).

For a nonzero frequency \(a\bmod p\), completing the interval sum
gives
\[
              \left|\sum_{k=1}^K e(ak^2/p)\right|
                    \ll \sqrt p\log(2p).
 \tag{3}
\]
Indeed, Fourier-expand the interval indicator on \(\mathbb Z/p\mathbb Z\).
Its unnormalized coefficient absolute sum is \(O(p\log(2p))\) by
the geometric series. Each complete quadratic sum after inserting
the linear twist has magnitude \(\sqrt p\), by completing the square
and squaring the untwisted sum. Orthogonality and Cauchy–Schwarz now
show that if \(X,Y\subset\mathbb Z/p\mathbb Z\) have no such moves
from \(X\) to \(Y\), then
\[
        \frac{|X|}{p}\frac{|Y|}{p}
                          \ll \frac{p\log^2(2p)}{K^2}.
 \tag{4}
\]
Here \(K/\sqrt p\) grows by a fixed power.

For all but a vanishing proportion of primes in \([M,2M)\), both
initial templates have mod-\(p\) laws close to uniform in total
variation. By Parseval the square of the distance is bounded by
the sum of the nonzero squared normalized Fourier coefficients.
The frequencies \(a/p\), over these primes and \(1\le a<p\), are
distinct and separated by \(\gg M^{-2}\). The same large sieve
bounds their total squared coefficients by \(O((H+M^2)/S)\).
Dividing by the number of primes gives \(O(M\log M/S)=o(1)\),
because \(S\ge H^\gamma W^{-o(1)}\) and \(\theta\gamma>1/2\).
Consequently for these primes, (4) forces one of any two
phase-certified retained fractions to be \(o(1)\). A mask
certified by mod-\(p\) exclusion discards every possible phase
edge, including some that have no underlying actual point pair.
The obstruction therefore applies to this certificate and
leaves genuine above-threshold integer gluing open.

The [finite verifier](../../work/check_averaged_square_root_phase_dispersion.py)
checked 1,440 arc bounds, 9,747 reduced-frequency entries,
and 990 finite prime completions. The mod-\(r\) arc cuts
were separately applied to 75 genuine layouts with 655 original
cross-window square edges. Lean checks the root offset congruence
for every divisor of twice the root center.
