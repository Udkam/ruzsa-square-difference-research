# Shared prime tests at infinite precision under a first-digit budget

The [variable-depth sector bound](variable-symmetric-depth-kernels-and-ordered-square-pairs.md)
controls point-dependent finite moduli whose square completions fit
in the ambient interval. Here the tests have unlimited precision.
The first digit at each shared prime is retained exactly. We truncate
the **joint** cost of higher layers, bounding the diagonal of the
resulting matrix and estimating the discarded entries off the diagonal.

## Statement

Fix \(3/4<s_0<s\le1,\ 0\le\Theta<s\pi/2,\ \eta>0\).
Let \(A\subset[0,N)\cap\mathbb Z\) have \(M\) points, with uniform
probability \(\mu\). Assume every progression of positive square step
and \(1\le l\le N\) positions has mass \(\le C_N(l/N)^s\), where
\(C_N\ge1,\ C_N=N^{o(1)}\). Assign a finite prime list \(S_x\) to
each point, with no size constraint on the union. Use one choice
of the following parameters for each prime in the union.

* At \(p\equiv1\bmod4\) take \(c_p=\sqrt p,\ \theta_p=0\).
* At \(p\equiv3\bmod4\) take \(1<c_p\le p^{2s_0-1}\) and
  \(\theta_p=\arctan((p-c_p)/(\sqrt p(c_p-1)))\).
* At 2 take \(c_2=2^{3/2},\ \theta_2=3\pi/8\).

Suppose at every point
\[
 \prod_{p\in S_x}c_p\le M N^{-\eta},\qquad
 \sum_{p\in S_x}\theta_p\le\Theta .                         \tag{1}
\]
There are at least \(M^2 N^{-o(1)}\) ordered pairs \(x<y\) such that
\[
 y-x\ge N^{1-o(1)},\qquad
 y-x\in(\mathbb Q_p^\times)^2\quad(p\in S_x\cap S_y),\qquad
 \prod_{p\in S_x\cap S_y}p^{v_p(y-x)}\le N^{o(1)} .        \tag{2}
\]
The estimates are uniform given the fixed parameters and an upper
bound for \(C_N\). They also apply to any subset of relative size
\(N^{-o(1)}\), at the cost of decreasing \(\eta\) slightly and
increasing \(C_N\) by a subpower factor.

For instance, on symmetric primes the budget allows prime product
up to \(M^2N^{-2\eta}\), including products larger than \(N\).
One asymmetric odd prime with \(c_p=\sqrt p\) has angle \(\pi/4\).
The prime 2 alone among asymmetric primes is also allowed with
any number of symmetric primes, for a suitable \(\Theta\).

## Multiplicities and row estimates

Put \(L=\log N\). Each list has \(k=O_\Theta(L/\log(2+L))\)
primes. Indeed the angle bound forces \(c_p\gg_\Theta\sqrt p\)
for odd asymmetric primes, and the product of \(k\) distinct primes
is at least \((k+1)!\). Uniformly per list there are \(N^{o(1)}\)
nonnegative exponent arrays of total exponent at most \(O(L)\),
by the binomial bound \(\binom{k+O(L)}k\). Also any fixed
constant to the power \(k\) is \(N^{o(1)}\).

Write \({\rm sf}(d)\) for the squarefree part of \(d\) after removing
its largest square divisor. For \(d\le D\le N\) and any integer \(x\),
\[
 \mu\{y:0<|y-x|\le D,\ d\mid y-x\}
 \ll C_N(D/N)^s d^{-s}{\rm sf}(d)^{1-s}.                 \tag{3}
\]
Put \(u={\rm sf}(d)\). If \(du\le D\), split each side into \(u\)
progressions of square step \(du\) and length \(\le\lceil D/(du)\rceil\).
Otherwise count at most \(2D/d\) individual positions, using
\(M^{-1}\le C_N N^{-s}\) and \(D/d<u\). For \(d>D\) the set is empty.

## Layers and their truncation

Use the circulant square kernels and the Fourier coefficient bounds
proved in the variable-depth note. In detail, at odd \(p\)
put \(d_p=pc_p,\ b_p=2(p-c_p)/(p-1)\). The exact local kernel off
zero is \(b_p d_p^j\) at valuation \(2j\) with square unit, and zero
otherwise. Its finite version \(L_{p,h}\) at modulus \(p^{2h+1}\)
has these same values below valuation \(2h+1\), and value
\(c_p d_p^h\) on multiples of \(p^{2h+1}\). This is the average of
the even-precision kernel at \(p^{2h+2}\) over fibers modulo
\(p^{2h+1}\). Consequently \(L_{p,0}-1\) and
\(\Delta_{p,h}=L_{p,h}-L_{p,h-1}\) for \(h\ge1\) have all Fourier
coefficients in the sector of angle \(\theta_p\) about the positive
real axis. Averaging retains the old coefficients and discards
higher conductors, so the same assertion holds for the differences.

The first kernel is bounded by \(2+c_p\mathbf1_{p\mid z}\).
Writing \(I_v=\mathbf1_{p^v\mid z}\), the increment satisfies
\[
 |\Delta_{p,h}(z)|\le
 d_p^h\left(p^{-1}I_{2h-1}+2I_{2h}+c_p I_{2h+1}\right).     \tag{4}
\]
At 2 use \(L_{2,h}=K_{2,h+1}\) from the variable-depth note
(modulus \(2^{2h+2}\)). Then \(L_{2,0}\) is absolutely bounded,
and \(|\Delta_{2,h}(z)|\ll2^{3h/2}\mathbf1_{2^{2h-2}\mid z}\).
This follows by iterating the unit-versus-multiple-of-4 recursion
through \(h-1\) levels. The limiting kernel off zero is supported
on nonzero 2-adic squares, with value \(O(2^{3j/2})\) at
valuation \(2j\).

Write \(J\) for the all-ones matrix, and \(E_p\) for the diagonal
indicator of \(p\in S_x\). Take entrywise products over the union
of the lists of the formal factors
\[
       J+E_p(L_{p,0}-J)E_p+
             \sum_{h\ge1} E_p\Delta_{p,h} E_p ,
\]
using argument \(y-x\). In the expansion keep terms of height
\(t=\prod p^{h_p}\le U\), where both initial summands have \(h_p=0\).
Call the resulting finite matrix \(B_U\). Each nonempty term with
nonzero entries uses gated primes contained in some one list.
By (1) its Fourier rank-one decomposition uses coefficients in
the sector of angle \(\Theta\). Indeed each gated Fourier mode is
a positive semidefinite rank-one matrix times its coefficient,
and entrywise products preserve that form. Thus \(B_U-J\) is a sum
of positive semidefinite matrices rotated by angles at most \(\Theta\).

For bounds on entries recombine the two initial summands. Only
shared primes contribute, and their height-zero factors are
\(L_{p,0}\). For \(1\le U\le N\), counting the height arrays gives
\[
 |B_U(x,x)|\le N^{o(1)} U^{2s_0}\prod_{p\in S_x}c_p .
 \tag{5}
\]
Here the diagonal increment is bounded by \(c_p d_p^h\) at odd
primes and by \(c_2\,2^{3h/2}\) at 2.

Off the diagonal the untruncated expression \(B_\infty\) stabilizes
and equals the product of the exact shared kernels. For a fixed row,
majorize an absent height-zero factor by the same initial bound as a
present one. Expand (4) and the initial bounds. In (3) each odd-prime
term of (4) costs at most \(2p^{-2(s-s_0)h}\), since the three
divisibility factors are respectively
\(p^{1-2hs},p^{-2hs},p^{1-2s-2hs}\).
Height zero costs \(O(1)\), and the dyadic estimates give the same
decay up to an absolute factor. Each nonzero term off the diagonal
has \(t\le 2N\), since its required odd-prime divisibility contains
\(p^h\) at each positive height and the dyadic factor loses at most
one power of 2. Counting the arrays and choices above shows
\[
 \int_{0<|y-x|\le D}|B_\infty-B_U|(x,y)\,d\mu(y)
 \le N^{o(1)}(D/N)^s U^{-2(s-s_0)}.                      \tag{6}
\]
The same bound without the last factor holds for \(B_\infty\).
Moreover for its entries with \(\prod_{\rm shared}p^{v_p(y-x)}>U^2\)
the last factor can be retained. Indeed on nonzero entries every
valuation is even, and the exact product at valuations \(2j_p\)
is at most \(O(1)^{1+k}\prod p^{2s_0 j_p}\). Apply (3) with
\(d=\prod p^{2j_p}\) and sum over the possible arrays.

## Positive direction and the diagonal

Take \(1-s<a<1-2\Theta/\pi\). Let \(w_T\) be the convolution of
\(\mathbf1_{z>0}z^{a-1}e^{-\pi z}\) with \(T e^{-\pi T^2z^2}\).
Its Fourier transform has argument of magnitude at most \(a\pi/2\)
by the Gamma integral. Integrating the rotated positive semidefinite
decomposition against this transform, conjugating each matrix by
the physical Fourier phases, gives
\[
 \sum_{x,y}\mu(x)\mu(y)B_U(x,y)w_T((y-x)/N)\ge c_a>0
\]
uniformly for \(T\ge1\). The \(J\) contribution alone suffices by
integrating frequencies \(|\xi|\le1/8\), where the Fourier sum of
the physical probability on \([0,1]\) is bounded away from zero.

For \(0<|z|\le1\), \(w_T(z)\ll_a |z|^{a-1}\), and
\(w_T(0)\ll_a T^{1-a}\), by splitting the convolution at
distance \(|z|/2\) from the origin or rescaling by \(T\).
For \(z\le-\delta<0\) it is \(O_a(T^{1-a}e^{-cT^2\delta^2})\).
Summing (6) over dyadic distance scales is convergent because
\(s+a-1>0\). Thus replacing off-diagonal entries by \(B_\infty\),
discarding valuation products \(>U^2\), and discarding distances
at most \(\delta N\) costs at most
\[
 N^{o(1)}(U^{-2(s-s_0)}+\delta^{s+a-1}).
\]
Choose \(U=\delta^{-1}=N^{o(1)}\) tending to infinity fast enough
to make this vanish, then \(T=\delta^{-1}\log N\). The diagonal
cost is \(N^{-\eta+o(1)}\) by (1) and (5). The negative distances
left over contribute \(o(1)\) by the Gaussian bound. Each retained
entry with its physical weight is at most \(N^{o(1)}\), and a
nonzero one passes every exact shared test. This proves (2).

The argument needs the angle budget and a power margin in the
first-digit product. It does not establish that integer extremizers
can be described by such lists.
