# Explicit depth and mass bounds for simultaneous local squares

This note quantifies the compact product lemma in the
[fixed-prime exponent theorem](finite-prime-square-difference-exponents.md).
All logarithms are natural. Write \(\tau=\tau_S\) for the supremum of the
layout exponents there. The estimate below allows a slowly increasing
number of primes. Its depth bound grows quickly with that number.

## Digit boxes and the bound

Use \(d=1+|S|\) axes. Time is a binary word read in lexicographic order.
The other axes have bases \(p^2\) for \(p\in S\), with units digits first.
Let \(\lambda\) be the largest logarithm of these bases, including 2.
A box specifies a prefix of arbitrary length in each present axis.
Its cost \(n\) is the sum of the lengths times the logarithms of the
respective bases. Thus a shape (the tuple of lengths) has \(e^n\) boxes.
Deleting the prefixes in a box will be called rescaling.

On any nonempty subproduct, a witness consists of two positive-mass boxes
such that **every** ordered pair from their product has increasing time
if present, and second minus first a nonzero square in \(\mathbb Q_p\)
at each present prime. We use strict lexicographic order, so disjoint
ordered time prefixes suffice even at adjacent binary intervals. For the
integer embedding \(x\mapsto x/N\), take the terminating expansion at
dyadic rationals. The order on the embedded points then agrees exactly
with numerical order. No positive lower bound on the time gap is assumed.
Rescaling preserves all the comparisons inside a box.

Fix \(0<\delta\le 1-\tau\) and put
\[
 g=\delta/d,\qquad \varepsilon=g^2/(64d),\qquad K_0=1+\lambda.
\]
For \(j=1,\ldots,d\) successively use \(K=K_{j-1}\) and set
\[
 P_j=\frac{100}{g}\bigl(dK+d^2+d/g\bigr)+\frac4\varepsilon,\qquad
 K_j=\frac{16}{g^2}
       \left(1+\lambda+\frac3\varepsilon(K+P_j)\right).
 \tag{1}
\]
In particular
\[
 K_d\le (1+\lambda)\left(2\,000\,000\,(d/\delta)^8\right)^d .
 \tag{2}
\]
Indeed \(d\le1/g\), \(K\ge 1+\lambda\), and
\(P_j\le556K/g^3,\ 3/\varepsilon\le192/g^3\).

**Finite-depth assertion.** On any \(j\)-axis subproduct, \(1\le j\le d\),
if a probability law gives every box of cost \(n\le K_j\) at most
\(\exp(-(\tau+jg)n)\) mass, then there is a witness with each box of
cost at most \(K_j\).

**Mass and prefactor assertion.** Suppose instead that on the full
product the mass of every box of cost \(n\le H\) is at most
\(C\exp(-(\tau+\delta+\gamma)n)\), where \(C\ge1\), \(\gamma>0\), and
\[
 H=K_d+\frac{\log(2C)}{\gamma}.
 \tag{3}
\]
Then there is a witness whose two boxes both have cost at most \(H\)
and original mass at least
\[
 \eta=2^{-d-1}\exp(-2H).
 \tag{4}
\]

## Proof of the finite-depth assertion

Use induction on \(j\). At a given \(j\), write \(K=K_{j-1}\),
\(P=P_j\), \(u=\tau+(j-1)g\). Consider a probability law with a window
of costs \(0\le n\le L\), a mass bound \(e^{-tn}\) in that window, and
no witness whose two costs are at most \(L\). Initially take
\(L=K_j,\ t=u+g\). We give an operation raising \(t\) to
\(t+\varepsilon/2\) while keeping the two properties on the window
\[
 L'=\frac{L-K}{1+\varepsilon/(t-u)}-P .
 \tag{5}
\]
We use it only while \(t\le1\) with \(L'\ge\lambda\), as justified below.

Put \(A=L'+P\). For one shape of cost \(0<n\le A\), call a box heavy if
its mass is at least \(e^{-(t+\varepsilon)n}\). In the rescaled law
conditioned on a heavy box, a further box of cost \(m\le L-n\) has mass at
most \(e^{\varepsilon n-tm}\). This bound holds also for any projection,
by leaving the other axes unrestricted.

When \(j\ge2\), omit each one of the present axes in turn. In the
projection to the other \(j-1\) axes, maximize box mass times \(e^{um}\)
over \(m\le L-n\). There are finitely many boxes, and the empty prefix
gives 1. The maximizing box costs at most \(\varepsilon n/(t-u)\).
Condition and rescale there. The resulting bound is \(e^{-um'}\) for
all further costs \(m'\le K\), by maximality and
\(n+\varepsilon n/(t-u)+K\le L\).
By induction there is a witness in this projection. Restore the
maximizing prefix, so each witness box now costs at most
\[
 H_n=K+\varepsilon n/(t-u)
\]
in the coordinates rescaled from the original heavy box.

For each heavy box record one such ordered witness for each choice of
omitted axis. Also record the top two bits of the residue specified at
2 if the 2-adic prefix is nonempty. These records define a color. For
\(j=1\) the witness list is empty, so this step needs no induction
hypothesis. The number of boxes up to cost \(h\) on any subproduct is
at most \(2^d e^{2h}\), since
\(\sum_{\text{shapes}}e^{-n}\le (1-1/2)^{-d}\).
The number of colors is at most \(4(2^d e^{2H_n})^{2d}\).

For a fixed color and shape, let \(Q\) be the product of the specified
prime powers and let \(B\) be the number of time prefixes, with 1
for missing factors. Encode a box by its CRT residue \(r\bmod Q\) and
time index \(l\) (zero if time is absent). These pairs form a layout
of the fixed-prime theorem. Indeed, suppose a pair of distinct boxes
of this color has \(r_2-r_1\) square modulo \(Q\) and \(l_2\ge l_1\).
On each differing odd prime prefix the valuation and unit modulo \(p\)
already force a nonzero local square. If two 2-adic prefixes of bit
length \(2h\) differ, their common top two bits give valuation at most
\(2h-3\), so the unit modulo 8 is determined as well. A differing
time prefix forces increase.

All axes with equal prefixes form a proper subset. If this subset is
nonempty, omit any axis on which the prefixes differ. From the common
recorded witness omitting that axis, use only the prefixes on the
equal axes. Extend the two original boxes accordingly, the first by
the first witness box and the second by the second. Each extension
has positive mass by the choice of the witness in the corresponding
conditional law. Restoring common prefixes preserves the comparisons,
and every new cost is at most \(n+H_n\le L\). If there are no equal
axes the original boxes already give a witness. Both cases contradict
the absence of a witness in the window. Thus each color has at most
\((BQ)^\tau=e^{\tau n}\) boxes. This argument uses at most \(j\)
projected witnesses per heavy box.

By the mass bound, \(t-\tau\ge g\) and \(4d\varepsilon/(t-u)\le g/16\),
all heavy boxes of this shape together have mass at most
\[
 4\,2^{2d^2}\exp(4dK-gn/2).
\]
Sum over shapes with \(P\le n\le A\). Since
\(\sum_{\text{shapes}}e^{-gn/4}\le(1-2^{-g/4})^{-d}\le(8/g)^d\),
the sum is at most
\[
 4\,2^{2d^2}(8/g)^d\,\exp(4dK-gP/4)<1/2.
\]
The last inequality follows from (1), using
\(\log(8/g)\le 4/g\) for \(0<g\le1\).

Delete the union of these heavy boxes and normalize the remaining
law. For every box with \(P\le n\le A\), its new mass times
\(e^{(t+\varepsilon/2)n}\) is at most \(2e^{-\varepsilon n/2}<1\).
Maximize this ratio over all costs at most \(A\). The root gives 1,
so the maximizing cost is at most \(P\). Condition and rescale there
to obtain the new bound through \(A-P=L'\). Any witness in this window
would lift to one in the old window. This proves (5).

Let \(J\) be the first number of operations making the slope greater
than 1. Then \(J\le3/\varepsilon\). Put
\(f_i=1+\varepsilon/(g+i\varepsilon/2)\). The product is
\[
 \prod_{i=0}^{J-1} f_i
 =\frac{(g+J\varepsilon/2)(g+(J+1)\varepsilon/2)}
 {g(g+\varepsilon/2)}\le16/g^2 .
\]
Equation (5) gives \(L_{i+1}\ge L_i/f_i-(K+P)\). Thus for every
\(i\le J\), the recursively planned window has
\(L_i\ge K_jg^2/16-i(K+P)\ge1+\lambda\).
The last window admits the partition by a single digit in any
present axis. Its mass bounds sum to less than 1, a contradiction.
This completes the induction, including \(j=1\).

## A reusable step with arbitrary input window

Consider any \(j\)-axis subproduct, write \(\lambda_{\min}\) for its
smallest log base, and allow \(d\ge j\) to be any dimension bound.
Suppose \(u\ge\tau\) and \(0<g\le1-u\). Assume a cost window \(K\ge0\)
suffices at slope \(u\) on every subproduct omitting exactly one of
the \(j\) axes. That is, a bound \(e^{-un}\) throughout that window
forces a witness whose two costs are each at most \(K\).
For \(j=1\) this assumption is empty and one may take \(K=0\).
Then at any slope \(t\ge u+g\) a sufficient window on the \(j\) axes is
\[
 K_* = F(d,g)(1+K+\lambda_{\min}),\qquad
 F(d,g)=2\,000\,000\,(d/g)^8 . \tag{6}
\]

To see this, weaken the slope to \(u+g\) and apply the same operations
with \(\varepsilon=g^2/(64d)\) and \(P\) from (1) using the given \(K\).
The proof only requires \(t-u\ge g,\ t-\tau\ge g\) during the operations.
It needs a single digit solely for the final contradiction, so the
required final window can be \(1+\lambda_{\min}\). In particular the
same operations work whenever the planned windows are at least this
large. With \(z=d/g\ge1\) one has
\(P\le556 z^3(1+K+\lambda_{\min})\), \(3/\varepsilon\le192z^3\)
and \(16/g^2\le16z^2\). Thus (6) is at least
\((16/g^2)(1+\lambda_{\min}+(3/\varepsilon)(K+P))\), as required.
Here \(\tau\) may also be replaced by any upper bound for the layout
exponents on the current axes.

## Proof of the mass bound

Delete all boxes of cost at most \(H\) whose original mass is less
than \(\eta\). Their union has mass at most \(1/2\) by the box count
above. In the normalized restriction maximize mass times
\(e^{(\tau+\delta)n}\) over costs at most \(H\). The root gives 1
and the ratio is bounded by \(2Ce^{-\gamma n}\). Hence the maximizing
prefix costs at most \(\log(2C)/\gamma\). After conditioning and
rescaling there the finite-depth assertion applies through \(K_d\).
Restore the prefix. Both witness boxes have positive residual mass,
so neither could have had original mass below \(\eta\).
The same argument works on any subproduct with any sufficient
window \(K_*\) at slope \(t_*\). In (3) replace \(K_d\) by \(K_*\)
and in the hypothesis replace \(\tau+\delta+\gamma\) by
\(t_*+\gamma\). Formula (4) still holds for any dimension bound \(d\).

## Interval consequence

Write \(F_S(N)\) as in the fixed-prime theorem. For \(t=\tau+2\delta\le1\),
maximize \(F_S(m)/m^t\) over \(m\le N\). For a uniform point of a
maximizer at that \(m\), in the digit embedding, every box of cost
\(n\le\log m\) has mass at most
\[
 \left(\frac{\lceil m e^{-n}\rceil}{m}\right)^t
 \le 2 e^{-tn}.
\]
Indeed its integer positions form a progression of square step \(Q\),
and the quotient set still avoids simultaneous local squares. The
law has no witness at any depth. Applying (3) with \(C=2,\gamma=\delta\)
gives \(\log m<K_d+\log(4)/\delta\). Consequently
\[
 F_S(N)\le N^{\tau+2\delta}
 \exp\big((1-\tau-2\delta)(K_d+\log(4)/\delta)\big).
\]
For example, if \(S=S_N\) and
\(d\log(2d)=o(\log\log N)\), \(1+\lambda\le(\log N)^{1-c}\)
for a fixed \(c>0\), this gives
\(\log_N F_{S_N}(N)\le\tau_{S_N}+o(1)\).
Use any sufficiently small fixed \(\delta>0\) and the trivial
bound \(F_S(N)\le N\) when \(\tau+2\delta>1\), then send \(\delta\)
to zero. These hypotheses do not cover every list whose product is
\(N^{o(1)}\). In particular the estimate does not control all primes
up to \(N\), which would be sufficient for the original integer problem.
