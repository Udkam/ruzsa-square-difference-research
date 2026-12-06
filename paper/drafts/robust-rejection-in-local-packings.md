# A bound for local packings with many rejecting coordinates

A fractional covering condition on the rejecting coordinates permits a single predecessor at each point. The resulting error in the log cardinality is \(O_\epsilon(\rho^{-1}\log(2P))+\epsilon L\), where \(\rho\) measures the strength of the cover. The coordinate weights can depend on the point.

## Statement

Use binary strings ordered lexicographically for time, and one coordinate in \(\mathbb Z_p\) for each prime \(p\) in a finite set \(S\). Put \(P=\prod_{p\in S}p\), and \(b_i=2\) on the time axis and \(b_i=p\) on a prime axis. Write \(v_i(x,z)\) for the first differing digit position, counting from 0, with the units digit first at a prime. A finite packing \(A\) of budget \(L\ge0\) satisfies
\[
                    C(x,z)=\sum_i v_i(x,z)\log b_i\le L
\]
for all distinct points. Thus no coordinates coincide at such a pair. Write \(B(x,z)\) for the axes rejecting the direction \(x\to z\). Time rejects if time decreases. A prime rejects if \(z_p-x_p\) fails to be a square in \(\mathbb Q_p\).

Let \(0<\rho\le1\). At each \(x\) allow nonnegative weights \(\lambda_i(x)\) of sum 1. Assume for each directed comparison of distinct points that
\[
                 \max_{w\in\{x,z\}}\sum_{i\in B(x,z)}\lambda_i(w)
                      \ge\rho .                                       \tag{1}
\]
In particular only the weights at the destination need supply the bound if desired. For the [layout exponent](finite-prime-square-difference-exponents.md) \(\tau_S\), we claim
\[
       \boxed{\quad |A|\le
          \exp\big((\tau_S+\epsilon)L+
                   O_\epsilon(\rho^{-1}\log(2P))\big) \quad}             \tag{2}
\]
for each fixed \(0<\epsilon<1\), uniformly in all the other parameters. There is no factor \(\log(2+|S|)\) in the error.

## A common discrete threshold

Choose \(T=C_\epsilon\log(2P)\ge1\) with \(C_\epsilon\) sufficiently large. At each point form
\[
                 a_i(x)=\left\lfloor
                   T\lambda_i(x)/(\rho\log b_i)\right\rfloor .
\]
Group points by this vector. Its cost \(\sum_i a_i\log b_i\) is at most \(T/\rho\). There are at most \(\exp(O(T/\rho))\) possibilities, since the integer \(\prod b_i^{a_i}\le e^{T/\rho}\) determines the vector up to at most \(1+T/(\rho\log 2)\) allocations of the exponent of 2. This grouping is done only once.

Inside each group, with vector \(a\), (1) implies for every direction
\[
                  \sum_{i\in B(x,z)} (a_i+1)\log b_i\ge T .              \tag{3}
\]
This discrete condition is inherited by every subset and after deleting common prefixes of even length on the prime coordinates and arbitrary length on time. Indeed the signs, local-square judgments, and time order are unchanged. The vector \(a\) itself stays fixed throughout the proof.

Call a comparison unprotected if there is no rejecting axis with \(v_i\le a_i\). By (3) each unprotected comparison has cost at least \(T\).

## The layout at a point

Given a vector \(e_i\ge0\) of positions of cost \(H=\sum_i e_i\log b_i\), prescribe time length \(e_i+1\), and on each odd prime the smallest even length at least \(e_i+1\). At prime 2 take the smallest even length at least \(e_i+3\). The resulting boxes have cost \(q\) satisfying \(H\le q\le H+\log(8P^2)\). A rejection at position \(\le e_i\) excludes that directed comparison of boxes by time order or by the modular square test on residues.

Points with no incoming unprotected comparison give a layout at \(e=a\), with at most one point per box. Indeed every comparison between such points is rejected at some prescribed position. Their number is at most \(\exp(\tau_S(T/\rho+\log(8P^2)))\).

For each other point \(x\), choose an incoming unprotected comparison \(y\to x\) of minimum cost, and let \(e_i=v_i(y,x)\). Group these points by \(e\). Within each such group record the digits of \(x\) at positions \(e_i\), using positions \(e_i-2\) through \(e_i+2\) instead for prime 2 and omitting negative positions. Also record any last prime digit added by rounding up to even length. At fixed \(e\) there are at most \(O(P^2)\) classes.

Each class occupies at most \(\exp(\tau_S q)\) distinct boxes of the shape prescribed by \(e\). To check the layout rule, suppose same-class \(x,z\) are distinct, the time bin of \(z\) is at least that of \(x\), and the signed CRT difference of their residues from \(x\) to \(z\) is a square modulo the common square modulus. Put \(f_i=v_i(x,z)\). The recorded digits guarantee \(f_i\ne e_i\), with separation at least 3 at prime 2. Hence \(y\ne z\). In the direction \(y\to z\), each axis inherits its position and judgment from the smaller of \(e_i,f_i\). This uses addition of signed differences at primes, preserving the leading unit modulo the prime or modulo 8 at 2, and the first differing bit on time. On axes with \(f_i<e_i\), the assumed bin order and modular square tests guarantee acceptance. Any rejection therefore comes from \(y\to x\) at its old position, strictly above \(a_i\). So \(y\to z\) is unprotected.

If any \(f_i<e_i\), the resulting incoming comparison at \(z\) has cost strictly below \(H\), impossible since the predecessor profile at \(z\) also has cost \(H\). Thus \(f_i>e_i\) on every axis with the extra gap at 2. Agreement of rounding digits gives the very same box. This proves the layout rule. In contrast to [using a passing predecessor](local-square-clique-or-independence.md), the predecessor here can itself be rejected at many axes.

## Summation

For a fixed vector \(a\) prove by induction on \(\lfloor L/T\rfloor\) the bound
\[
                 D\exp((\tau_S+\epsilon)L),\qquad
                 D=2\exp(T/\rho+\log(8P^2)).
\]
Use only (3) and the cost bound on \(a\). The no-predecessor points cost at most half this target, since \(\tau_S\le1\). For \(L<T\) they exhaust the set.

In a predecessor class \(T\le H\le L\). For \(q\le L\) delete the common prefixes within each occupied box. This reduces the budget to \(L-q\) and preserves (3). For \(q>L\) the box holds at most one point. In both cases the count per box is at most
\[
                (8P^2)^2 D\exp((\tau_S+\epsilon)(L-q)),
\]
using induction or \(q-L\le\log(8P^2)\), respectively. Including the layout count and the number of classes per profile, the combined predecessor part divided by the target is at most
\[
 O(P^6)\sum_{e:\ H\ge T}e^{-\epsilon H}
 \le O(P^6)e^{-\epsilon T/2}\prod_i(1-b_i^{-\epsilon/2})^{-1}
 \le (2P)^{O_\epsilon(1)}e^{-\epsilon T/2}.
\]
There are at most \(1+\log_2 P\) axes. Taking \(C_\epsilon\) large makes this ratio at most one half. This proves the induction. Summation over the initial discrete threshold groups proves (2).

## Integer application and limitation

For points in \([0,N)\cap\mathbb Z\) use time \(x/N\) and the integer prime coordinates, giving budget \(\log N\) as in the [predecessor proof](predecessor-compression-of-local-square-codes.md). If only positive differences have the stipulated weight of rejecting primes, give time weight \(1/2\) and halve the prime weights to obtain (1) at half the original \(\rho\). Hence \(\rho^{-1}\log(2P)=o(\log N)\) implies \(\log_N|A|\le\tau_S+o(1)\). In particular fixed positive \(\rho\) allows \(\log P=o(\log N)\).

Rejection somewhere on each pair alone only guarantees \(1/(1+|S|)\) with uniform weights. No proof is given that arbitrary integer extremizers, or arbitrary local avoiding packings, satisfy (1) with an economical choice of \(S,\rho\).
