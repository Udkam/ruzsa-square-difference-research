# A triangular operator on all locally compatible pairs

The following bound applies to any square-difference-free set \(A\subset [0,N)\cap\mathbb Z\). It removes both the physical separation and the fixed-valuation assumptions of the [ordered-box estimate](ordered-local-square-boxes-and-joint-rough-cancellation.md). It does not require a record or hypothetical oscillation.

Let \(S\) be a finite prime list with product \(P\le N^C\) for fixed \(C\), allowing \(P=1\). Define
\[
 R_q(d)=\sum_{v\mid q}\mu(q/v)\#\{z\bmod v:z^2\equiv d\bmod v\}.
\]
For \(1\le B\le\sqrt N\) let \(T\) be the matrix on \(A\) with entry
\[
 T(x,y)= {\bf1}_{x<y}\,{\bf1}_{y-x\in(\mathbb Q_p^\times)^2\ \forall p\in S}
              \sum_{\substack{q\le B\\(q,P)=1}}R_q(y-x).
\]
Then with counting measure
\[
 \|T\|_{2\to2}\le N^{o_C(1)}\big(\sqrt P\,N^{3/4}+PN B^{-1/2}\big).       \tag{1}
\]
In particular if \(|A|\ge N^s,\ s>3/4,\ B=N^\nu,\ 2(1-s)<\nu\le1/2,\ P=N^{o(1)}\), the operator acting by integration against the uniform probability on \(A\) has norm at most \(N^{-c}\) for every fixed \(c<\min(s-3/4,s-1+\nu/2)\), for large \(N\). With \(\nu=1/2\) the same power saving persists for \(P\le N^\eta\) if \(\eta<s-3/4\), with \(c<s-3/4-\eta\).

## Short separated rectangles

First consider a legal set in an interval of integer length \(L\). Write \(e(t)=\exp(2\pi i t)\). By sorting additive frequencies by reduced denominator and applying Möbius inversion,
\[
 R_q(y-x)=\sum_{(a,q)=1,\ 0\le a<q}
       G(a/q)e((x-y)a/q),\qquad G(a/q)=q^{-1}\sum_{r\bmod q}e(ar^2/q).
\]
Here \(|G|\le\sqrt{2/q}\). On any two intervals of lengths at most \(D\), the matrix summing these expressions over any subset of \(Q/2<q\le Q\) has norm
\[
                         \ll (D+Q^2)Q^{-1/2}.                            \tag{2}
\]
Apply the spacing large sieve to the two input vectors, translated separately to intervals starting at zero, then Cauchy–Schwarz. The same estimate holds at common offset \(\beta\) in the exponentials, also for the sum of absolute values of the individual frequency pairings.

Take two intervals of equal length \(D\) with \(D\le y-x\le 4D\) throughout. On their legal points the sum through \(B_D=\lceil16\sqrt{8D}\rceil\) has norm \(O(D^{3/4})\). Here are details of the rescaling in the [Farey zero-mode argument](rough-denominator-cancellation-on-compatible-boxes.md). Put \(V=8D\), choose fixed \(w\in C_c^\infty((0,2))\) equal to \(2z\) for \(1/\sqrt8\le z\le1/\sqrt2\), and set
\[
 K(\xi)=V^{-1/2}\sum_\ell w(\ell/\sqrt V)e(\ell^2\xi).
\]
The matrix \(V\int_{\mathbb T}e((x-y)\xi)K(\xi)d\xi\) vanishes by legality. Split at the mediants of consecutive Farey fractions of order \(B_D\). In the cell of \(a/q\) write \(\xi=a/q+u/V\). The cell contains \(|u|\le V/(2q B_D)\) and is contained in \(|u|\le V/(q B_D)\). Poisson summation on the root classes modulo \(q\) gives zero mode \(G(a/q)\int w(z)e(uz^2)\,dz\) and error
\[
 O_w\big(q^{-1/2}(q/\sqrt V)^3\big).
\]
Indeed the \(j\ne0\) modes have complete twisted Gauss sums bounded by \(\sqrt{2q}\) before division by \(q\), and phase \(uz^2-j\sqrt V z/q\) with derivative of magnitude \(\gg |j|\sqrt V/q\) on the support. Three integrations by parts give a summable bound. The zero-mode transform decays as \(O_w((1+|u|)^{-3})\) by the substitution \(z^2\).

Replacing each cell kernel by its zero mode and extending each integral to the full \(u\)-axis thus costs \(O_w((D+Q^2)Q^{-1/2}(Q/\sqrt V)^2)\) in norm per denominator band. This follows by the common-offset estimate as in (2), using the cell length for the first error and integrating the decaying tail for the second. Their sum is \(O(D^{3/4})\). Fourier inversion of the extended integrals introduces the factor \(w(\sqrt{(y-x)/V})/(2\sqrt{(y-x)/V})=1\). This proves the rectangle bound.

## The full triangle

For arbitrary \(B\ge1\), extending or shortening the rectangle cutoff to \(B\) by (2) gives norm
\[
                         \ll D^{3/4}+D B^{-1/2}+B^{3/2}.
\]
Partition all pairs of distinct ordered legal points using dyadic intervals of length \(D=2^j,\ j\ge0\), with fixed origin. Choose the largest \(D\) for which the two interval indices differ by at least 2. Such \(D\) exists because difference 1 is forbidden. Translate the whole length \(L\) interval to start at zero first. At the chosen scale the parent indices differ by at most 1, so the indices differ by 2 or 3. This rule gives entire rectangles with \(D\le y-x\le4D\). Each row interval and each column interval participates in at most two rectangles per scale, so the norm at that scale is at most twice the maximum block norm. Summing scales gives
\[
 \left\|{\bf1}_{x<y}\sum_{q\le B}R_q(y-x)\right\|
 \ll\log(2L)(L^{3/4}+LB^{-1/2}+B^{3/2}).                               \tag{3}
\]
The same decomposition with (2) alone bounds any triangular sum over a subset of \(B/u<q\le B,\ u\ge1\), by
\[
                    \ll\log(2L)(L\sqrt{u/B}+B^{3/2}).                   \tag{4}
\]
These bounds allow \(B>\sqrt L\).

## Removing the local factors

Each compatible difference \(d\) has a unique \(S\)-supported \(t\) with \(t^2=\prod_{p\in S}p^{v_p(d)}\). For a fixed \(t\) split \(A\) into classes modulo \(t^2\). The resulting operator is block diagonal, and each class divided by \(t^2\) after translation is legal of length at most \(L=\lceil N/t^2\rceil\). Write \(d'=d/t^2\). In this block the exact test for this \(t\) is that \(d'\) be a square unit at every prime of \(S\). Its indicator \(W(d')\) is periodic modulo \(4P\), using unit residues modulo odd primes and modulo 8 at 2. Its Fourier coefficients have \(\ell^1\) norm \(\le\sqrt{4P}\) by Parseval. Entrywise multiplication by \(W\) thus costs at most \(\sqrt{4P}\) in operator norm, since each individual character acts by unitary diagonal factors.

On this mask, \(R_u(d')=b_u\) is constant for each \(S\)-supported \(u\). These constants are nonnegative and vanish unless \(u\mid4P\). Indeed the prime-power root counts at successive exponents starting at zero are \(1,2,2,\ldots\) for odd primes and \(1,1,2,4,4,\ldots\) at 2. The \(R\)-values are their successive increments after exponent zero, and multiplicativity follows from CRT. Write \(b=\sum_u b_u\ge1\). For \((q,P)=1\) we have \(R_q(d)=R_q(d')\) by the invertible change of root variable by \(t\). On the mask the desired sum is exactly
\[
 b^{-1}\sum_{q\le B}R_q(d')+
 \sum_u\frac{b_u}{b}\sum_{\substack{B/u<q\le B\\(q,P)=1}}R_q(d').
\]
Apply (3), (4) in quotient coordinates, and multiply by \(W\). The second term is a convex average with \(u\le4P\). Using \(L\le N,\ B^{3/2}\le N^{3/4}\) gives (1) up to the number of possible \(t\) and a logarithm.

Finally \(|S|\le C\log N/\log2\). For any fixed \(0<z<1\) the number of such \(t\le\sqrt N\) is at most \(N^{z/2}\prod_{p\in S}(1-p^{-z})^{-1}\le N^{z/2}\exp(O_z(1+|S|^{1-z}))\). This is \(N^{o_C(1)}\) upon taking \(z\) arbitrarily small. Summation proves (1).

## Consequence for oscillation

Under the oscillation and list hypotheses of the ordered-box theorem, its first two large boxes already give at least \(|A|^2 N^{-o(1)}\) compatible ordered pairs. Testing (1) with constant vectors on the **whole** optimizer, then dividing by this pair count, gives
\[
 \mathbb E\left[\sum_{\substack{1<q\le N^\nu\\(q,P)=1}}R_q(y-x)
 \ \middle|\ x<y,\ y-x\text{ locally square on }S\right]=-1+O(N^{-c'})
\]
for uniform independent \(x,y\in A\) and some \(c'>0\). This includes pairs with arbitrarily short separation or large local valuations. A lower bound on the pair count is still needed when \(P\) is a fixed positive power of \(N\). The signs in the remaining sum allow cancellation, so (1) does not establish or refute convergence.
