# Polynomial donor budgets at genuine square-graph contact bands

Let \(D(N)\) be the unrestricted square-difference-free capacity of
\(I_N=[0,N)\cap\mathbb Z\). Use the known bounds
\[
 D(N)\ll N^{1-\xi},\qquad D(M)\ll (M/N)^\gamma D(N)\quad(M\le N)
\]
for fixed \(\xi,\gamma>0\). The first follows from the
[fixed-power upper bound](https://hexagonmath.org/pdf/2611.00293v1)
and the second from [uniform amplification](nested-interval-amplification.md).
The finite unrestricted
[endpoint examples](endpoint-donors-and-missing-true-capacity-contacts.md)
show that two optimizers can miss contact increments. Here an
asymptotic obstruction holds for arbitrarily chosen legal donors, on
a genuine integer support with capacity uniformly close to the
unrestricted capacity.

## Statement

Choose positive \(\lambda,\pi,\kappa\) with
\[
                   2\lambda+\pi<\xi,\qquad
          \kappa<\lambda,\qquad 2\lambda+\pi+\kappa<1.
\]
For every sufficiently large \(N\) and any specified exact
\(A\subset I_N\), there is a support \(Z\subset I_{N+H}\), with
\(H=N^{2\lambda+\pi+\kappa+o(1)}=o(N)\), such that:

* \(Z\cap I_N=A_0\subset A\) and
  \(|A_0|=(1-o(1))D(N)\). Its exact induced square capacity
  \(D_Z(n)\) is \((1-o(1))D(n)\), uniformly for \(N\le n\le N+H\).
* There are \(K=\lfloor N^\kappa\rfloor\) disjoint arrival bands
  \((z_i^-,z_i^+]\), where the convention is that the new positions
  are \(I_{z_i^+}\setminus I_{z_i^-}\). Each band gives exactly
  \(R=N^{\pi\log_{25}10+o(1)}\) new capacity units. Every unit in
  these bands is a strict increase of the running tilted record
  \(\max_{N\le t\le n} [\log D_Z(t)-\gamma\log t]\).
* Take any \(d\) true independent donor sets and any unrestricted
  palette of at most \(J\) extra physical coordinates. Restrict
  reoptimization to their union with \(A_0\) inside \(Z\).
  The sum of all realized increments in the designated bands is
  at most \(dR D(K)+J\). In particular, capturing a fixed positive
  fraction of the \(KR\) available units requires either
  \(d\gg K/D(K)\gg K^\xi\) donors or \(J\gg KR\) extra
  coordinates.

The upper bound on donor performance already allows complete
reoptimization at every width, and the donors need not be optima
at any particular widths. The contact assertion and the increment
comparison concern the induced support \(Z\). The unrestricted
capacity may have different contact bands.

## A real square graph with consecutive target arrivals

Put \(L=\lfloor N^\lambda\rfloor\) and use targets
\(x_i=iL^2\) for \(0\le i<K\). Their induced graph is exactly
the square-difference graph on \(I_K\), since \(L^2\) is a
square. For each \(i<K-1\), place two later points of the
form \(x_i+r^2\), \(L/2<r<2L/3\), whose only neighbours
in the constructed support are their parent \(x_i\).

Choose the points one at a time. Against any other fixed
coordinate \(z\), the difference has the form \(r^2+c\)
for \(c=x_i-z\ne0\). A collision excludes at most one root.
A square difference requires a representation of \(|c|\)
as a difference or sum of two squares. The corresponding
divisor bounds exclude \(N^{o(1)}\) possible roots, uniformly
for \(|c|\le KL^2+1\). The other targets and the previously
chosen points number \(O(K)\), so they exclude
\(K N^{o(1)}=o(L)\) roots. This leaves a choice in the
stated root interval. Both added points lie strictly
between the target \(x_i\) and the next one.

Once the two later points of a target have arrived, no
maximum independent set of that prefix contains their
parent: replacing it by both points strictly increases
size. Just before \(x_i\) arrives, the capacity is \(2i\),
attained by all earlier added points. Just after its arrival,
the capacity is \(2i+1\), with the target compulsory. The
possible square edges among the targets have no effect on
this count because every earlier target has its two later
points by then.

## Parallel copies and tilted contacts

Let \(P=25^j\asymp N^\pi\), and let \(S_P\subset I_P\) be
the \(R=10^j\) words of length \(j\) using the ten digits
congruent to \(0\) or \(2\bmod5\). Two distinct words have
a nonsquare difference modulo \(P\) in either direction:
after removing the first shared powers of 25, the lowest
different digits give either a nonresidue modulo 5 or odd
valuation one. Place each copy of the preceding graph as
\(s+Pz\), \(s\in S_P\). They have no cross square edges
and no collisions. Each target now arrives in a band of
width at most \(P\), with the later points between successive
bands.

For the placement after \(N\), use an odd squarefree \(Q\)
with an increasing number of prime factors and \(Q=N^{o(1)}\).
Scale all the new positions by \(Q^2\) and translate by
\(N+a\), with \(0\le a<Q\). All new positions have the
same phase modulo \(Q\). For uniformly random \(a\), the
probability that any particular point of \(A\) can have a
square neighbour among the new positions is at most
\(\prod_{p\mid Q}(p+1)/(2p)=o(1)\), because its residue
difference must be a square, including zero, at every
prime factor. Choose a phase and delete from \(A\) only
points passing that necessary test. The resulting \(A_0\)
has no square edges into the new support. Take \(Z\) to
be its union with that support.

The resulting \(H\) is \(\asymp Q^2 P L^2 K\).
Since \(D(N+H)\le D(N)+D(H)\) and
\(D(H)\ll(H/N)^\gamma D(N)=o(D(N))\),
the whole induced-capacity profile is uniformly close
to \(D(n)\). The gap between successive actual capacity
jumps in \(Z\) after \(N\), up through the last target
band, is at most \(O(Q^2 P L^2)\), since every target
band contains jumps and those bands are regularly spaced.
The first such gap from \(N\) satisfies the same bound.
At a jump from capacity \(S\) to \(S+1\) the logarithmic
gain is \(\gg 1/D(N)\). The intervening cost for the
\(\gamma\)-tilt is \(O(Q^2PL^2/N)=o(1/D(N))\) by
\(2\lambda+\pi<\xi\). Thus every such jump strictly
beats the preceding jump's tilted value. Between jumps
the tilted value is decreasing. This proves the record
claim. The target bands in particular each contribute
\(R\) actual capacity units.

## Counting any donor palette

In a target band the only new physical coordinates of
\(Z\) are its \(R\) current target locations. Leaving
out one such coordinate removes a possible unit of
increment, even when the old independent set can be
reoptimized arbitrarily:
\[
 \alpha(W\cap Z\cap I_{z_i^+})-\alpha(W\cap Z\cap I_{z_i^-})
    \le |W\cap (Z\cap I_{z_i^+}\setminus I_{z_i^-})|.
\]
Indeed remove from an optimal later set all the points
outside the earlier interval. Along each of the \(R\)
copies, a legal donor hits at most \(D(K)\) of the
target coordinates by square cancellation; hence every
donor hits at most \(R D(K)\) over all bands. Counting
the \(J\) additional coordinates once gives the claimed
aggregate bound. The same counting holds for fractional
cover of the target coordinates by donors if \(d\) is
replaced by the total donor weight.

There is also a conflict budget for auxiliary palettes that are
not independent. If their union contains \(T\) distinct target
coordinates, any deletion set that makes it a single legal donor
must contain at least \(T-RD(K)\) target coordinates. More
quantitatively, the target part of that union already spans
at least
\[
                     \frac{T^2}{2R D(K)}-\frac T2
\]
true square edges. In a copy containing \(t\) target vertices and
\(e\) of their edges, random-order selection of vertices preceding
all their neighbours gives an independent set of expected size at
least \(t^2/(t+2e)\), by Cauchy–Schwarz. Its size is bounded by
\(D(K)\). Sum the resulting edge inequalities across copies and
use Cauchy–Schwarz for the \(R\) target counts.

This obstruction persists with arbitrary reoptimization
and with the actual square edges at all stages. It does
not show that the unrestricted \(I_n\) optimizers have
the same required coordinates. The relative near-optimal
estimate for the support allows an absolute error that
may exceed the size of the constructed gains. A proof
of the growth exponent that uses real contacts therefore
still needs either unrestricted structure or tolerance
for the loss of these small contact bands.

The [finite checker](../../work/check_polynomial_donor_budget_square_contacts.py)
checks small prefix capacities by exhaustive independent-set
enumeration, and a larger instance by 907,380 cross-copy integer
pair tests and 950 exact tilted-record comparisons. Its 48 target
bands have ten new units each and require at least four donors
for full coverage. Lean checks the
[private-leaf exchange](../../MathlibResearch/SquareShiftExchange.lean)
and the existing
[progression capacity budget](../../MathlibResearch/ProgressionCover.lean).
