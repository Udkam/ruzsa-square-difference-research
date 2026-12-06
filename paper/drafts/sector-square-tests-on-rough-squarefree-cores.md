# Unit-square tests on rough squarefree parts

Use the [rough squarefree part theorem](rough-squarefree-cores-at-polynomial-cutoff.md) with \(3/4<s<b\). Fix \(3/4<s_0<s\), \(0\le\Theta<s\pi/2\), and \(0<\zeta<1/2\). Choose a common list \(S\) of primes of product \(P\le N^\zeta\), possibly different at every peak, and parameters as in the [shared sector theorem](shared-sector-tests-beyond-the-interval.md) with total angle at most \(\Theta\). Thus

* for \(p\equiv1\bmod4\) take \(c_p=\sqrt p,\ \theta_p=0\),
* for \(p\equiv3\bmod4\) take \(1<c_p\le p^{2s_0-1}\), \(\theta_p=\arctan((p-c_p)/(\sqrt p(c_p-1)))\),
* at 2 take \(\theta_2=3\pi/8\).

There is a fixed \(c>0\), allowed to depend on these fixed margins, such that all conclusions of the rough part theorem hold together with
\[
      (m,P)=1,\qquad m\in(\mathbb Q_p^\times)^2\quad(p\in S).
\]
For example all symmetric primes in a list of product \(\le N^\zeta\) can be combined with the prime 2. This forces \(m\equiv1\bmod8\) if 2 is included. It is also possible to combine the symmetric primes with one arbitrary odd asymmetric prime, at angle \(\pi/4\), or with several asymmetric primes if their angles fit.

## Setup

First use the progression cap and size \(M\ge N^s\) of the rough part theorem. In passing from a peak to this setting, replace \(\zeta\) by a slightly larger number below \(1/2\) to allow for the change in scale. In the block sieve omit all primes of \(S\). Its nonnegative product of target functions is denoted by \(V\), and its signed lower bound (2) by \(T\). All Fourier estimates there still hold, with all denominators coprime to \(P\). For large \(N\) at least one block is nonempty, since the product of all primes \(\le N^\chi\) exceeds \(N^\zeta\) by Chebyshev's estimate. Hence \(V(0)=0\). We will also use
\[
 |T(d)|\le N^{o(1)}\quad(0<|d|\le N).                            \tag{1}
\]
Indeed in any expanded product an absolute term requires \(av^2\mid d\), where \(a,v\) are the products of the corresponding block variables. At most \(\tau(|d|)^2\) choices occur. Each weight \(v t^{\Omega(v)}\) is \(N^{o(1)}\), by the small-block cost estimate even with all \(r_B\) increased by one. The block restrictions determine the split uniquely. There are only \(O(\log\log N)\) products in (2).

Use the kernels \(B_U,B_\infty\) of the shared sector theorem with common list \(S\) and \(U=N^\epsilon\), for a small fixed \(\epsilon>0\). Each frequency of \(B_U\) has denominator \(e\) supported on \(S\) with
\[
 R(e)=e\,\operatorname{sf}(e)\ll P^2 U^2,\qquad
 |\widehat B_U(a/e)|\le C^{\omega(e)}R(e)^{s_0-1}.              \tag{2}
\]
The constant coefficient is 1, and the others lie in the sector of angle \(\Theta\). Indeed height \(j\) at odd \(p\) adds only conductors \(p^{2j},p^{2j+1}\) for \(j\ge1\), and the height-zero layer uses \(1,p\). At an even exponent \(2j\) the coefficient is \((c_p/p)^j\). At an odd exponent \(2j+1\) it is this times a coefficient of magnitude \(\le C(c_p/p+p^{-1/2})\le C p^{2s_0-2}\). At 2 the contraction per two levels is \(1/\sqrt2\) after the initial levels, and height \(j\) uses conductors through \(2^{2j+2}\). See the [coefficient computation](variable-symmetric-depth-kernels-and-ordered-square-pairs.md). Disjoint conductor layers allow multiplication of the bounds with no further multiplicity.

Use the positive real-line weight \(w_T\) of the shared sector theorem, writing \(w_A\) here for its version with smoothing parameter \(A_0=N^\epsilon\) (the subscript \(A\) refers to this parameter). It convolves \(\mathbf1_{t>0}t^{\alpha-1}\exp(-\pi t)\) with \(A_0\exp(-\pi A_0^2t^2)\), for
\[
                    1-s<\alpha<1-2\Theta/\pi .
\]
Its Fourier transform has angle at most \(\alpha\pi/2\) and magnitude \(\ll (1+|\xi|)^{-\alpha}\exp(-\pi(\xi/A_0)^2)\).

## A mixed restriction estimate

Choose \(\epsilon>0\) so \(2\zeta+4\epsilon<1\). Let \(\gamma,h,a_0\) be as in (1) of the rough part theorem. Increase \(\gamma<1\) if necessary so \(\gamma>1-2(s-s_0)\), and choose the block parameter \(\lambda>\gamma\) as before. Decrease the sieve exponent \(\chi>0\) so the largest denominator in \(T\) is \(\le N^{a_1}\) with \(0<a_1<a_0(1-2\zeta-4\epsilon)\).

For \(\exp((\log N)^\gamma)\le Q\le N^{a_1}\), let \(\mathcal F_Q\) contain reduced fractions \(b/q\) with \(Q/2<q\le Q\), \((q,P)=1\). For \(1\le Z\le N^{2\epsilon}\) we claim
\[
 \frac1Z\int_{-Z}^Z \sum_{a\bmod e}\sum_{\phi\in\mathcal F_Q}
 |\widehat\mu(a/e+\phi+\xi/N)|^2\,d\xi
       \ll R(e)^{1-s} Z^{-s} Q^{1/2-3h}.                         \tag{3}
\]
To see this, take all intervals \([v,v+D]\) of real length \(D=N/(4Z)\). Plancherel in the sliding variable \(v\) gives
\[
 \frac1Z\int_{-Z}^Z|\widehat\mu(\theta+\xi/N)|^2d\xi
 \ll \frac1D\int_{\mathbb R}
       |\widehat{\mu|_{[v,v+D]}}(\theta)|^2dv .
\]
Indeed the modulus of the Fourier transform of the interval is \(\gg D\) at real frequencies of magnitude at most \(Z/N\). Summing over \(a\bmod e\) splits into classes modulo \(e\) with cost \(e\). Splitting further modulo \(R(e)\) by Cauchy–Schwarz costs \(\operatorname{sf}(e)\). Each divided class in the interval has length at most \(X=\lfloor D/R(e)\rfloor+1\), which exceeds \(N^{a_1/a_0}\) for large \(N\). Multiplication by \(R(e)\) permutes each set of primitive numerators. The synthesis estimate behind (1) of the rough part theorem on this divided class is \(m_X Q^{1/2-3h}\) in counting measure, with \(m_X=M(X/N)^s\). It has the same uniform bound on every descendant, since its factor counting prime divisors uses \(1+\log N\) and \(Q\le X^{a_0}\). Thus the sum over \(\phi\) on one class is bounded by \(O((X/N)^s Q^{1/2-3h})\) times the \(\mu\)-mass of the class in the interval. Summing masses and integrating in \(v\) costs \(D\). This proves (3).

## Positivity and errors

Consider the pair average of \(T(d)B_U(d) w_A(d/N)\) with \(d=y-x\). For a low sieve denominator, each sector Fourier coefficient times the real-line transform has nonnegative real part after multiplication by the nonnegative sieve coefficient. The phases contribute squared moduli of \(\widehat\mu\). The two constant arithmetic modes and \(|\xi|\le1/8\) give a lower bound \(\gg (\log N)^{-C}\) as in the sector theorem.

For high sieve denominators bound absolutely by (2), (3) and \(|\widehat T(q)|\ll q^{-1/2+h}\). The real-frequency dyadic sum costs \(O(\sum_Z Z^{1-\alpha-s})=O(1)\), with \(Z=1\) covering the origin. Beyond \(N^{2\epsilon}\) the Gaussian makes the cost negligible even using polynomial bounds for the counts and sizes of all coefficients. The sum over sector denominators costs at most
\[
 \sum_{e\mid P^\infty} C^{\omega(e)}R(e)^{-(s-s_0)}
 \le \exp\left(O\left(\sum_{p\mid P}p^{-2(s-s_0)}\right)\right)
 \le\exp(O((\log N)^{1-2(s-s_0)})).
\]
The last bound follows by distinctness and \(\omega(P)=O(\log N)\). Summation of \(Q^{-2h}\) absorbs this cost. The overall average is therefore \(\gg(\log N)^{-C}\).

The diagonal is nonpositive since \(T(0)\le0\) and \(B_U(0)\ge0\) by the sector. Off the diagonal replace \(B_U\) by \(B_\infty\) with negligible error. Indeed (1) and (6) of the shared sector theorem on dyadic distances give a cost \(\le N^{o(1)}U^{-2(s-s_0)}\), using \(w_A(d/N)\ll |d/N|^{\alpha-1}\) and \(s+\alpha>1\). Now \(B_\infty\ge0\), so replace \(T\) by the larger \(V\).

For each fixed \(0<\eta<\epsilon\) the same row bounds, with \(V\le N^{o(1)}\), discard \(|d|\le N^{1-\eta}\) and entries with \(\prod_{p\mid P}p^{v_p(d)}>N^{2\eta}\) at power-small cost. At \(d<-N^{1-\eta}\) the Gaussian tail costs less than any power. On remaining pairs \(V B_\infty w_A\le N^{(2s_0+1-\alpha)\eta+o(1)}\). Let \(\eta\) decrease sufficiently slowly to zero. This gives \(M^2 N^{-o(1)}\) positive pairs. Every sector valuation is even with square unit. Multiply the sector square root of the divisible part into the sieve's \(w\). The remaining \(m\) is a unit square at each sector prime. Discard repeated factors above the sieve cutoff outside \(S\) and the private-list exceptions as in the rough part theorem. Return to original coordinates, which preserve local square classes and the squarefree part.

The total angle constraint is substantial. These estimates do not put arbitrary simultaneous unit tests on the rough part. They also leave many possible nontrivial squarefree parts and do not determine convergence.
