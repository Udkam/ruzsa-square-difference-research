# Negative denominator contributions outside growing prime sets

Assume \(\max(3/4,\sup_{S\text{ finite}}\tau_S)<s<b=\limsup\log_N D(N)\). This holds for suitable \(s\) if the integer exponent does not converge, by the known lower bound and the [finite-prime theorem](finite-prime-square-difference-exponents.md). Use any unbounded sequence of left records of \(D(N)/N^s\). Let \(A\subset[0,N)\cap\mathbb Z\) be **any** maximizing set of size \(M=D(N)\). Define for every \(q\ge1\)
\[
 c_q(A)=M^{-2}\sum_{x<y,\ x,y\in A}\left(\frac{y-x}{N}\right)^4 R_q(y-x),
 \qquad
 R_q(d)=\sum_{u\mid q}\mu(q/u)\#\{z\bmod u:z^2\equiv d\bmod u\}.
\]
Here \(\mu\) denotes the arithmetic Möbius function. This \(R_q\) has the same Gauss sum formula as in the [coprime cancellation identity](rough-denominator-cancellation-on-compatible-boxes.md). Write \(\pi(q)\) for the set of prime divisors of \(q\).

Fix \(2(1-s)<\nu<1/2\) and any \(\epsilon>0\). Let \(k=k(N)\ge1\) satisfy \(k\log(2k)=o(\log\log N)\). Then, for all sufficiently large records, **simultaneously for every list \(S\) of at most \(k\) primes**,
\[
 \sum_{\substack{q\le N^\nu,\ \pi(q)\not\subset S\\ c_q(A)<0}}
                        |c_q(A)|\ \ge\ \exp(-(\log N)^\epsilon).       \tag{1}
\]
For bounded \(k\) the right side can be replaced by a positive constant depending on \(s\), the gap between \(s\) and the layout supremum, and \(k\). The coefficients here always refer to the same full set \(A\) with the same weight. The list may be chosen after seeing all coefficients, and there is no constraint on its prime product. The assertion concerns prime **support**, so a contributing denominator can contain additional primes in \(S\).

In (1) one may discard all denominators in
\[
            \exp((\log N)^\gamma)\le q\le N^{1/(2h)},                  \tag{2}
\]
where \(h\) is any integer \(>3(1-s)/(4s-3)\) and \(1/(3/2-\sigma)<\gamma<1\), with \(\sigma=2(1-s)(h+1)/(h+1-s)<1/2\). In particular when \(s>6/7\) one can take \(h=1\). For smaller \(s\) the range above (2) can remain.

## The total signed sum and its error

In the [coprime cancellation proof](rough-denominator-cancellation-on-compatible-boxes.md) use the entire set on both sides, with \(w(x)=2(x_+)^9\psi(x)\), where \(x_+=\max(x,0)\) and a smooth cutoff \(\psi\) is 1 on \([-1,1]\) and zero outside \((-2,2)\). The real density in the Poisson zero mode is \(W(y)=(y_+)^4\psi(\sqrt{y_+})\). These functions have continuous derivatives through order 3, compact support and bounded third derivatives, sufficient for the three integrations by parts used there. The zero root gets weight zero. The exact kernel integral vanishes since all positive square differences are absent. At every reduced frequency the zero-mode integral extended to the real line gives the corresponding summand of \(c_q\) by Fourier inversion. The large sieve and the nonzero-mode calculation there give
\[
 \left|\sum_{q\le N^\nu}c_q(A)\right|
       \ll N^{3/4}/M+(N/M)N^{-\nu/2}\ll N^{-c}
\]
for some \(c=c(s,\nu)>0\). All signs use the second point minus the first. The exclusion of (2) costs at most \(O(\exp(-c'(\log N)^\gamma))\), as follows from (8) and the final dyadic-band estimate of [the higher moment bound](higher-moments-on-farey-bands.md). Use a power strictly between \(\sigma\) and \(1/2\) still satisfying the strict condition on \(\gamma\), and integrate the common-offset bound against the integrable Fourier transform of \(W\). This controls the sum of absolute values.

## The positive sum supported on a list

Write \(\Delta=2s-3/2>0\). Uniformly for \(q\le\sqrt N\),
\[
                          |c_q(A)|\ll q^{-\Delta}.                    \tag{3}
\]
Indeed each class mod \(q\) contains at most \(qD(\lceil N/q^2\rceil)\le 2M q^{1-2s}\) points by the record. Thus at any common offset the sum of squared normalized amplitudes over all numerators modulo \(q\) is at most \(2q^{2-2s}\), by Parseval. Use the reduced-numerator Gauss bound \(\sqrt{2/q}\) and Fourier inversion for \(W\).

Put \(r=\max(3/4,\sup_{S\text{ finite}}\tau_S)\) and take \(d,g,B,E\) as in the [uniform list estimate](growing-prime-lists-and-square-difference-exponents.md) with parameters \(k,r,s\). In particular \(E=100B^d\) and \(E=(\log N)^{o(1)}\) for the stated \(k\). Choose \(L=C_s E\), with \(C_s\) sufficiently large as specified below. From the arbitrary selected list \(S\) retain \(S'=\{p\in S:p\le e^L\}\), and set
\[
                  m=\prod_{p\in S'}p^{\lfloor L/\log p\rfloor}.
\]
Both \(m\) and \(\prod S'\) are bounded by \(e^{kL}=N^{o(1)}\). At these records the progression bound in the uniform list estimate holds with slope \(s\). Its pair count (4) applies to \(S'\), giving at least \(e^{-E}M^2\) ordered pairs with positive difference locally square at every prime of \(S'\). At most half these pairs have difference \(<Ne^{-3E}\), since the record bounds the count in any interval of length \(\lceil Ne^{-3E}\rceil\) by \(M(2e^{-3E})^s\). Each remaining difference admits a square root modulo \(m\). By the divisor definition of \(R_q\),
\[
                \sum_{q\mid m} c_q(A)\ge \tfrac12 e^{-13E}.
\]
All divisors of \(m\) are below \(N^\nu\) eventually. Every \(q\) supported on \(S\) but not dividing \(m\) exceeds \(e^L\). By (3) the sum of absolute values for these exceptional \(q\le N^\nu\) is at most
\[
 C_0 e^{-\Delta L/2}\prod_{p\in S}(1-p^{-\Delta/2})^{-1}
 \le C_0 e^{-\Delta L/2}(1-2^{-\Delta/2})^{-k}
 <\tfrac14 e^{-13E}
\]
by increasing \(C_s\), since \(E\ge k\). Thus the signed sum on \(S\) is positive by at least \(\tfrac14 e^{-13E}\). Subtract from the small total sum. Even after the loss for (2), at least \(\tfrac18 e^{-13E}\) of negative mass must come from outside \(S\). This proves (1).

The estimate does not bound the combined mass outside a growing prime list from above. For example, many distinct negative terms could all share one small prime and each have a different other prime. The support conclusion alone does not give many pairwise coprime negative denominators.
