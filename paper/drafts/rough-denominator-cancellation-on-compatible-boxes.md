# Coprime denominator cancellation between two fixed boxes

Assume \(b=\limsup\log_N D(N)>\max(3/4,\tau_S)\) for some fixed finite prime set \(S\). Take \(\max(3/4,\tau_S)<s<b\) and left records of \(D(N)/N^s\), choosing arbitrary maximizing sets \(A\subset[0,N)\) with \(M=D(N)\). The notation \(\tau_S\) is as in the [finite-prime limit theorem](finite-prime-square-difference-exponents.md). If the original exponent does not converge, the hypothesis holds for **every** fixed \(S\), since \(\tau_S\le\liminf\log_N D(N)\) and a known lower exponent exceeds \(3/4\).

Define
\[
 R_q(d)=\frac1q\sum_{a\bmod q,\ (a,q)=1}\sum_{r\bmod q}
                         e\big(a(r^2-d)/q\big),\qquad e(z)=e^{2\pi i z}.
\]
These are real multiplicative functions of \(q\) for fixed \(d\). Write \(P=\prod_{p\in S}p\).

**Conclusion.** After passing to a subsequence there are subsets \(X,Y\subset A\) defined by two fixed boxes in normalized time and residues supported on \(S\), with \(|X|,|Y|\gg M\). All \(y-x\) from \(X\times Y\) are \(\gg N\), are squares in every \(\mathbb Q_p,\ p\in S\), and have a common valuation at each such prime. For each fixed \(2(1-s)<\gamma\le1/2\),
\[
 \sum_{\substack{1<q\le N^\gamma\\(q,P)=1}}
        \frac{1}{|X||Y|}\sum_{x\in X,y\in Y}R_q(y-x)=-1+o(1).       \tag{1}
\]
If \(s>6/7\), every fixed \(0<\gamma\le1/2\) works. In this case one may also require that \(q\) contain a prime \(\le(\log N)^L\) for any fixed \(L>1/(1/2-4(1-s)/(2-s))\).

## Proof

Take a weak limit of the uniform probabilities in the digit product for \(S\) and time. The record bound gives box masses \(\le v^s\), as in the finite-prime limit theorem, since square progression restrictions of \(A\) are legal for \(D\). The compact product lemma gives the two boxes with positive limiting masses. Shrink around a support pair to fix all valuations and a positive time gap.

Here is the required full denominator identity for any two such separated subsets of a genuine legal set, independent of the prime conditions. Use a smooth weight \(w\) supported in \((0,2)\) such that \(w(\sqrt{d/N})/(2\sqrt{d/N})=1\) for the range of cross distances. Form the normalized square kernel \(K_N\) of [the Farey estimate](record-farey-restriction-by-gcd-slicing.md) and \(P_X(\xi)=|X|^{-1}\sum_{x\in X}e(x\xi)\), likewise \(P_Y\). We have \(N\int P_X\overline{P_Y}K_N=0\) by orthogonality. Apply the same Farey partition of order \(B_N=\lceil16\sqrt N\rceil\) and Poisson formula as in that estimate.

For \(Q\le q<2Q,\ q\le B_N\), the sum of \(|P_X(a/q+u/N)\overline{P_Y(a/q+u/N)}|\) over reduced fractions is \(O(N/M)\), uniformly for common offset \(u\), by the large sieve and Cauchy–Schwarz. Replacing the kernel on each cell by its Poisson zero mode costs, in the normalized integral, at most
\[
 O_{w,J}\big((N/M)Q^{-1/2}(Q/\sqrt N)^{J-1}\big)
\]
per dyadic band. Indeed the nonzero-mode kernel is \(O_{w,J}(Q^{-1/2}(Q/\sqrt N)^J)\) on the cell, and the allowed offset interval has length \(O(\sqrt N/Q)\). Extending each zero-mode integral to all \(u\in\mathbb R\) has the same error bound since the cell contains \(|u|\le c\sqrt N/Q\) and the real transform decays as \((1+|u|)^{-J}\). Taking \(J=3\) and summing costs \(O_w(N^{3/4}/M)=o(1)\). Fourier inversion in the extended mode gives exactly the normalized average of \(R_q(y-x)\) after summing the numerators. Thus the sum of these averages over \(q\le B_N\) is \(o(1)\).

Also, for **any subset** of a dyadic denominator band the sum of absolute values of the individual averages is \(O_w((N/M)Q^{-1/2})\), by the same common-offset estimate and integrability of the real transform. Equivalently use the exact Fourier expression for \(R_q\) at offset zero, with the complete Gauss sum bounded by \(\sqrt{2q}\). Hence discarding any terms with \(q\ge c_0N^\gamma\), for fixed \(c_0>0\), costs \(o(1)\) when \(\gamma>2(1-s)\). For \(s>6/7\) the restriction estimate (1) in the Farey note applied separately with point weights \(\mathbf1_X,\mathbf1_Y\) gives the stated stronger cutoffs by the same dyadic summations as in that note.

By CRT and sorting additive frequencies by their reduced denominators,
\[
 R_{uv}(d)=R_u(d)R_v(d)\quad((u,v)=1),\qquad
 \sum_{i=0}^j R_{p^i}(d)=\#\{r\bmod p^j:r^2\equiv d\bmod p^j\}.
\]
On the cross distances, at \(p\in S\) write the common valuation as \(2h_p\). For \(j\le 2h_p\) the count is \(p^{\lfloor j/2\rfloor}\). For \(j>2h_p\) it is \(p^{h_p}\) times the unit square root count modulo \(p^{j-2h_p}\). This unit count is 2 at odd primes and \(1,2,4,4,\ldots\) at 2. Thus \(R_{p^i}(d)\) are constants on all cross pairs, vanish for \(i>2h_p+3\), and sum to a positive number. Write \(H=\prod_{p\in S}p^{2h_p+3}\).

Truncate the full sum at \(N^\gamma\), split \(q=uv\) with \(u\mid H\) supported on \(S\) and \((v,P)=1\), omitting zero terms. Replacing each remaining cutoff \(v\le N^\gamma/u\) by \(v\le N^\gamma\) costs \(o(1)\) by the band estimate with \(c_0=1/H\). The full sum becomes the coprime sum times the fixed positive product of the local root counts, up to \(o(1)\). Removing \(v=1\) proves (1). The extra roughness exclusion for \(s>6/7\) is applied to the coprime sum at the end.

The two boxes and the subsequence can depend on \(S\). Enlarging \(S\) changes the tested cross spectrum, so (1) does not force a divergent sum in any single spectrum. No estimate here rules out its cancellation by primes escaping every fixed list.
