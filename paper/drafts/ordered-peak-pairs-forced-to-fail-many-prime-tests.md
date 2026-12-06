# Forced failures between two large parts of a legal set

Write \(b=\limsup\log D(N)/\log N\). Fix \(3/4<s'<b\) and \(0<\varepsilon<1\). On a sequence of hosts of size \(X\to\infty\) there are sets \(A=A_1\cup A_2\) with the following properties.

* \(A\) avoids positive square differences, \(|A_1|=|A_2|=X^{b-o(1)}\), and \(A_1\) lies strictly to the left of \(A_2\).
* In each part the fraction of points in any square-step progression of \(l\) positions is at most \(C(l/X)^{s'}\), with \(C\) independent of \(X\).
* There is one list of primes \(p\asymp_\varepsilon\log X\) of product \(\le X^\varepsilon\) such that **every** gap from the first part to the second is a nonsquare unit at \(\gg(\log X)^\alpha\) of the primes, for some fixed \(\alpha>0\).

Thus the [simultaneous near-hit estimate](simultaneous-near-hits-on-private-prime-lists.md) cannot in general guarantee even a bounded number of failures under its progression hypotheses, including for legal sets of upper-peak exponent and a common list. This example concerns specified pairs of parts. It gives no certificate within the individual parts.

## Making one part avoid prescribed squares

Take \(s'<s<t<b\) and \(0<2\alpha<\min(s-s',2s-1)\). There are left records \(N\) of \(D(N)/N^t\) with \(D(N)=N^{b-o(1)}\). Indeed maximize this quotient up to any sequence of upper peaks. The record quotients diverge and their logarithms divided by the record log lengths have limsup at least \(b-t\). Write \(L=\log N\). Take the primes in \([cL,2cL]\) for \(c>0\) small in terms of \(\varepsilon\). By the prime number theorem their count \(k\asymp_c L/\log L\) and product \(\le N^{\varepsilon/2}\).

For a maximizing legal set, select points \(y\) with \(\chi_p(y-a_p)=-1\) at every chosen prime. The Legendre characters are zero at zero. Taking independent uniform centres \(a_p\) shows that some choice leaves \(\ge e^{-O(k)}D(N)\) points. Maximize \(M/n^s\) over square-step progressions of \(n\) positions in the host, with \(M\) the number selected there. The record gives
\[
             e^{-O(k)}D(N)(n/N)^s\le M\le D(N)(n/N)^t,
\]
so \(n\ge Ne^{-O(k)}\), \(M=n^{b-o(1)}\). In quotient coordinates the resulting set \(B\subset[0,n)\) is legal and its uniform law \(\mu\) gives any square-step progression of \(l\) positions mass at most \((l/n)^s\) by composition and trimming. The step is \(\le e^{O(k)}\), hence divisible by at most \(O(k/\log L)=o(k)\) selected primes. Discard those primes. On the others, translating the centres and dividing them by the square step gives revised centres, again denoted by \(a_p\), with \(\chi_p(y-a_p)=-1\) for all \(y\in B\).

## Matching many centres without losing the progression bound

Let \(P\) be the product of the remaining primes, \(g=\lfloor L^\alpha\rfloor\). Choose independent uniform residues \(u_p\). On the unshifted copy of \(B\) retain \(x\) if \(x=u_p\bmod p\) for at least \(g\) primes. Write \(B'\) for the retained subset. Let \(e_j\) be the elementary symmetric sum of order \(j\) of the numbers \(1/p\), including \(e_0=1\), and \(E=e_g\). We have \(E=n^{-o(1)}\), for instance by using a single summand. The retention probability lies between \(E\prod_p(1-1/p)=(1-o(1))E\) and \(E\), by exact and inclusive counts of \(g\)-subsets. Also
\[
             e_{g-j}/E\le (C g\log L)^j,\qquad 0\le j\le g.          \tag{1}
\]
Indeed \(i e_i\) is the sum over \((i-1)\)-subsets of their weight times the remaining reciprocal sum, which is \(\gg 1/\log L\) for \(i\le g=o(k)\).

For a progression \(R\) of step \(d^2\) and length \(l\ge\sqrt n\) put
\[
                V_R=\int_R {\,\#\{p:x=u_p\bmod p\}\choose g}\,d\mu(x).
\]
For each fixed positive integer \(h\),
\[
                \mathbb E V_R^h\le
                  \left(C_h E (l/n)^s d^{2\alpha}\right)^h.          \tag{2}
\]
To check this, expand over the \(h\) points and their respective \(g\)-subsets of primes. Condition on any consistent previous choices, fixing centres on a set \(W\) of at most \(hg\) primes. For the next subset write \(J\) for its intersection with \(W\). The unexposed choices cost at most \(e_{g-|J|}\) after averaging. Ignore the conditions at primes of \(J\) dividing \(d\). The other conditions specify a residue of the progression index modulo \(m=\prod_{p\in J,\ p\nmid d}p\). Splitting it into \(m\) classes modulo \(m^2\) and applying the square-step bound gives mass \(\le 2(l/n)^s m^{1-2s}\), since \(m^2\le\exp(O(g\log L))<\sqrt n\). Hence the sum over \(J\), after division by \(2E(l/n)^s\), is at most
\[
        \prod_{\substack{p\in W\\p\nmid d}}(1+Cg\log L\,p^{1-2s})
        \prod_{\substack{p\in W\\p\mid d}}(1+Cg\log L)
                    \ll_h d^{2\alpha}.
\]
The first product is bounded by \(2\alpha<2s-1\). In the second each factor is at most \(p^{2\alpha}\) for large \(N\). Applying this bound successively to the last remaining variable proves (2).

Taking the whole host in (2) with \(h=2\), the retention probability and the Paley–Zygmund inequality give probability bounded below that \(\mu(B')\ge E/3\). We can simultaneously impose
\[
                    \mu(B'\cap R)\le C' E (l/n)^{s'}                 \tag{3}
\]
on all square-step progressions. For \(l<\sqrt n\) use the original bound and \(E=n^{-o(1)}\). For longer progressions trim to the host, then use aligned dyadic blocks of index length \(l\) on each residue class modulo \(d^2\), allowing padding at the boundary. Any trimmed progression of length \(\ge\sqrt n\) is covered by at most two such blocks with length between its length and twice its length. For these blocks we only need \(d^2\le4n/l\), and their number at each length is \(O((n/l)^{3/2})\) after summing \(O(n/l+d^2)\) over the steps. By (2), \(V_R\ge\mu(B'\cap R)\) and Markov, the probability that some needed block exceeds \(K E(l/n)^{s'}\) is at most
\[
              O((C_h'/K)^h)\sum_{l\ {\rm dyadic},\ \sqrt n\le l\le2n}
                            (l/n)^{h(s-s'-\alpha)-3/2}.
\]
Choose \(h\) large, then \(K\) large. This probability is less than the preceding positive lower bound. Covering proves (3) with a larger constant.

## Putting the parts in order

By CRT translate \(B'\) by an integer \(v\) with \(v=a_p-u_p\bmod p\) at all primes and \(-3n\le v\le-2n\), possible since \(P=o(n)\). Use \(B'+v\) for the first part. Every \(x\) of this part agrees with at least \(g\) centres. For every \(y\in B\) each such prime sees \(\chi_p(y-x)=-1\).

Choose a uniform subset of \(B\) of size \(M'=|B'|\) for the second part. Some choice preserves the progression bound of exponent \(s'\) with constant independent of \(N\). For lengths below \(\sqrt n\) this follows deterministically by \(|B'|/M\ge E/3\). For longer lengths the expected count is \(\le M'(l/n)^s\), and the target \(2M'(l/n)^{s'}\) is \(\ge n^{b-s'/2-o(1)}\) for \(l\le n\). The hypergeometric upper tail and a union bound over the polynomially many trimmed progressions give the claim.

Translate both parts into a host of size \(X=4n\). Both remain legal and the cross gaps are all nonsquares. Their progression bounds change by a constant factor. Since \(\log n\sim L\), the product, size and failure-count bounds follow. Exact cardinality optimality of the union is not claimed.
