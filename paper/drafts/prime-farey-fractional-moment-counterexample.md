# Why the ambient Farey moment cannot be interpolated at the spacing threshold

The [integer moment argument](higher-moments-on-farey-bands.md) applies the ambient large sieve to powers of a trigonometric polynomial with small common divisors among the denominator labels. The critical real moment for this approach would be \(r=\log X/\log Q\). We give a polynomial-size counterexample for **every** \(2<r<3\). It uses only one numerator on each of many distinct prime denominators. Its large values pass the pointwise test excluding dominance by large common divisors, and occur on a set with a strong interval mass bound.

More precisely, fix \(0<b<1/2\), set \(r=3-2b\), and let \(Q\to\infty\) along an integer sequence. Take \(X=\lfloor Q^r\rfloor\). There are a polynomial \(F\) on reduced fractions of prime denominator in \((Q/2,Q]\), with sum of squared coefficient moduli 1, and a set \(E\subset[0,X)\cap\mathbb Z\), such that
\[
\begin{split}
  |E|&\asymp Q^{3-3b},\qquad \min_{n\ne n'\in E}|n-n'|\gg X/|E|,\\
  \min_{n\in E}|F(n)|&\ge Q^{b/2-o(1)},\\
  \frac1X\sum_{n\in E}|F(n)|^r&\ge Q^{b(1/2-b)-o(1)}.                  \tag{1}
\end{split}
\]
In the notation of the integer moment argument, the pointwise majorant \(W(n)=\sum_{t>R}\tau(t)^{2K}|F_t(n)|^2\) is at most \(2^{2K}\) everywhere for any fixed \(K\) and \(R\ge1\). Hence (1) still holds on the part where \(|F(n)|^2>C_K W(n)\), for any fixed \(C_K\). Replacing the moment order \(r\) by \(\log_Q X\) makes no difference to the exponents.

## A grid and a family of prime labels

Take dyadic \(Q\) with at least \(Q/(\log Q)^2\) primes in \((Q/2,Q]\). There are arbitrarily large such \(Q\), since otherwise the sum of prime reciprocals would converge. This contradicts the Euler product for the divergent harmonic series. Take a power of two \(J\in[Q^{b/2},2Q^{b/2})\). For each prime \(p\) in the band and each odd integer \(m\in[J,2J)\), there is a unique \(d\in[0,m)\) with
\[
                  p=mA+dJ
\]
for an integer \(A\). Here \(d\ne0\) since \(p\) is prime, and \(Q/(5J)\le A\le Q/J\) for large \(Q\). For fixed \(A,p\) there is at most one such \(m,d\), as \(2J^2<A\). Averaging over \(A\), some fixed \(A\) thus has a set \(\mathcal P\) of \(D\) distinct prime labels with
\[
                         J^2/(\log Q)^2\ll D\ll J^2 .
\]
Put \(B=A+J\) and \(c=m-d\), so each label has a representation \(p=cA+dB\) with \(1\le c,d<2J\).

Take \(U=\lfloor Q/(1000J^2)\rfloor\). Use the points
\[
       n=A^2u+ABv+B^2w
         =A^2(u+v+w)+AJ(v+2w)+J^2 w,\qquad 1\le u,v,w\le U.
\]
All lie below \(X\) since \(B\le 2Q/J\). These points have spacing at least \(J^2\). Indeed the lower two terms have combined range at most \(3AJU+J^2U<A^2/2\), and the last term has range \(<AJ/2\). Compare the triples \((u+v+w,v+2w,w)\) lexicographically, noting that they determine the original triples. Thus the set \(E\) has \(U^3\asymp Q^{3-3b}\) elements and the spacing claimed in (1).

Write \(e(t)=\exp(2\pi\mathrm i t)\). At label \(p=cA+dB\), take the numerator \(a_p=d^2 A^{-2}\bmod p\), which is nonzero. Then
\[
                    a_p n\equiv d^2u-cdv+c^2 w\pmod p .
\]
The absolute value on the right is at most \(12J^2U<p/16\). Consequently
\[
              F(n)=D^{-1/2}\sum_{p\in\mathcal P}e(a_p n/p)
\]
has real part at least \(\cos(\pi/8)\sqrt D\) on all of \(E\). This proves (1), using \(3-3b+rb/2-r=b(1/2-b)\). Each nontrivial divisor \(t\) supporting \(F_t\) is one of the primes, with \(|F_t(n)|^2=1/D\). This proves the pointwise assertion as well.

## Dual energy and the missing square-step hypothesis

Put
\[
                 s=\frac{3-3b}{3-2b}\in(3/4,1).
\]
The uniform law \(\mu\) on \(E\) satisfies \(\mu(I)\ll |I|/X+1/|E|\ll(|I|/X)^s\) on intervals of \(1\le |I|\le X\) positions by the spacing estimate. Nevertheless
\[
              \sum_{p\in\mathcal P}|\widehat\mu(a_p/p)|^2
                       \gg D=Q^{b-o(1)},\qquad b>2(1-s).
\]
In particular an estimate by \(Q^{2(1-s)+o(1)}\) relying only on size and interval regularity fails for every such \(s\).

This example does **not** refute the desired \(o(Q^{1/2})\) energy bound for integer records. The displayed frequencies alone contribute only \(Q^{b+o(1)}\). Also, fixing \(v,w\) gives a fully occupied progression of square step \(A^2\) and length \(U\). Its mass \(U^{-2}\) exceeds \((U/X)^s\) by a polynomial factor with exponent
\[
             s(2-b)-2(1-b)=\frac{b(1-b)}{3-2b}>0
\]
in \(Q\). The grid itself has square differences. Thus a proof using the full square-step restrictions in the terminating moment estimate remains possible. The counterexample concerns the ambient fractional replacement, even with the common-divisor exclusion and the interval bound.
