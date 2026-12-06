# Square parts of differences in sets larger than the square root of the interval

For \(d\ne0\) write \(|d|=r(d)w(d)^2\), with \(r\) positive and squarefree. Fix \(t>1/2\) and \(\epsilon>0\). There is \(c=c(t,\epsilon)>0\) with the following property at all sufficiently large \(N\). For **any** \(A\subset[1,N]\cap\mathbb Z\) of size \(M\ge N^t\), assign to each \(x\in A\) a positive integer \(j_x\le\sqrt N\). The assignment can be made so that except on \(O(M^2 N^{-c})\) distinct ordered pairs,
\[
       w(y-x)/\gcd(w(y-x),j_x)\le N^\epsilon .                         \tag{1}
\]
The same conclusion holds with \(\gcd(j_x,j_y)\) in place of \(j_x\) by applying (1) in both directions at \(\epsilon/2\). No square-difference assumption is needed for this assertion.

## Compression consequence

Suppose now \(A\) has no positive square difference. For \(1\le H\le N\) the number of distinct ordered pairs with \(r(y-x)\le H\) is at most
\[
                O(M^2N^{-c})+2M N^{\epsilon+o(1)} D(H).                 \tag{2}
\]
Indeed at fixed \(x\), on the good pairs there are at most \(N^\epsilon\) times the divisor count of \(j_x\) possible values of \(w\). At fixed \(w\) and sign, \(y\mapsto |y-x|/w^2\) embeds the neighbours into \([1,H]\) and preserves square avoidance. If at least \(M^2 N^{-o(1)}\) ordered pairs have the property, then
\[
                             M\le N^{o(1)} D(H) .                       \tag{3}
\]
This follows by taking arbitrary fixed \(\epsilon>0\). In particular if **all** distinct pairs have the property, write \(L(N,H)\) for the largest such \(M\) with ordinary avoidance. Uniformly for \(1\le H\le N\),
\[
       D(H)\le L(N,H)\le N^{o(1)}\max(\sqrt N,D(H)).                    \tag{4}
\]
For the upper bound, violation by a fixed power would supply some fixed \(t>1/2\) for (3). The lower bound uses an ordinary maximizing set in the first \(H\) positions.

## Large primes and repeated congruences

Let \(\mu\) be uniform on \(A\). For \(p\) prime define \(a_p(x)=\mu\{y:y=x\bmod p^2\}\). Fix \(u>0\). For any fixed \(v>0\) there is a power saving
\[
       \mathbb E_{x\sim\mu}\!
       \sum_{N^u<p\le\sqrt N} a_p(x)\mathbf1_{a_p(x)<N^{-v}}
                  \ll N^{-c_1},\qquad c_1=c_1(t,u,v)>0 .               \tag{5}
\]
Use dyadic bands \(W<p\le2W\), truncated at either endpoint of the range. At every \(x\in A\) the sum of the \(a_p(x)\)'s in a band is \(O_u(1)\), by counting the distinct prime divisors of each nonzero \(y-x\) and adding \(O(W/M)\) for \(y=x\).

Choose small \(\zeta>0\) with \(1-t+2\zeta<1/2\), and the least \(k\ge1\) for which \(Q=W^k\ge N^{(1-t)/2+\zeta}\). Then \(k=O_u(1)\) and \(Q\le\sqrt N\). For \(k\ge2\) use \(W<N^{(1-t)/2+\zeta}\) and minimality. We claim
\[
      \mathbb E_x\sum_{p_1,\ldots,p_k\ \mathrm{distinct}}
                        \prod_i a_{p_i}(x)\ll N^{-c_2} .               \tag{6}
\]
In the Fourier expansion of \(a_p\), the terms with frequencies of reduced denominator \(1\) or \(p\) sum to \(\mu\{y:y=x\bmod p\}/p\). Their sum over the band is \(O_u(W^{-1}+M^{-1})\) pointwise by the same divisor count. Removing them from (6) costs \(O_{k,u}(W^{-1}+M^{-1})\), by telescoping the products and using the pointwise constant bound also on the sum of the absolute values of the resulting primitive parts.

Write \(e(t)=\exp(2\pi i t)\), \(\widehat\mu(\alpha)=\sum_x \mu(x)e(\alpha x)\). The remaining terms in (6) are
\[
       q^{-2}\widehat\mu(-\textstyle\sum_i h_i/p_i^2)
                            \prod_i\widehat\mu(h_i/p_i^2),
       \quad q=\prod_i p_i,\quad h_i\bmod p_i^2,\quad p_i\nmid h_i .
\]
Apply Cauchy–Schwarz with weight \(q^{-2}\). The sum of squared product factors is at most
\[
                  \left(\sum_p\mathbb E_x a_p(x)\right)^k=O_{k,u}(1)
\]
by Parseval, dropping distinctness and including all frequencies. The other sum of squares is bounded by
\[
   \frac{k!}{Q^2}\sum_{q\le 2^k Q}\;\sum_{\substack{h\bmod q^2\\(h,q)=1}}
                          |\widehat\mu(h/q^2)|^2
     \ll_{k} \frac{N^{o(1)}}{M}\left(Q+\frac N{Q^2}+\sqrt N\right).
\]
Here the CRT gives a primitive numerator, uniquely determining all the indexed numerators given the primes. Unique factorization leaves at most \(k!\) prime orders. The last step is the [square-moduli large sieve, Baier–Zhao, (1.5) and Theorem 1](https://arxiv.org/pdf/math/0512271#page=1), with \(\sum_x\mu(x)^2=1/M\). All three terms save a fixed power by the choice of \(Q\). This proves (6).

Let \(T(x)\) be the light-class sum in (5) restricted to the band. Terms with distinct primes in \(T(x)^k\) are bounded by the unrestricted nonnegative products in (6). Repetitions contribute at most \(\binom{k}{2} N^{-v}T(x)^{k-1}\) by summing over one repeated pair of indices. The pointwise bound and Hölder now give a power saving on \(\mathbb E T\). Sum logarithmically many bands to prove (5).

## Decomposition into progressions

Choose \(1/2<s<t'<t\), and put \(\nu=(t'-s)/(1-s)>0\). As long as the remaining set has size \(\ge N^{t'}\), choose a progression of square step \(j^2\) maximizing its remaining occupancy \(m\) divided by length \(n\) to power \(s\). Take its occupied points as a part and remove them. The endpoints may be taken occupied. By comparison with the full interval \(m\ge N^{t'-s} n^s\), so \(n,m\ge N^\nu\). In divided coordinates \(x=x_0+j^2 i\) this part gives mass at most \((l/n)^s\) to every square-step progression of length \(l\le n\), by maximality. Put \(j_x=j\) in this part. Give remaining points label 1 and discard pairs starting there, of proportion at most \(N^{t'-t}\).

For \(x\) in a fixed part and any \(y\ne x\), put \(R=w(y-x)/\gcd(w(y-x),j)\). For any \(d\mid R\), the possible coordinates \(i\) form a subset of one residue class modulo \(d^2\). Indeed for \(p^a\parallel d\), one needs \(p^{2(v_p(j)+a)}\mid y-x_0-j^2i\), which fixes \(i\bmod p^{2a}\) or is impossible. The fraction of the part in that class is
\[
                  \ll_s d^{-2s}+m^{-1}                                \tag{7}
\]
by the cap for \(d^2\le n\) and counting the possible single position otherwise.

Fix \(u>0\) with \(2u<\min(\nu,\epsilon)\). If \(R>N^\epsilon\) and its primes are all \(\le N^u\), multiply successive prime factors, with multiplicity, to get a divisor in \([N^u,N^{2u}]\). Summing (7) over this range saves a fixed power uniformly for each part and each \(y\).

It remains to treat a prime \(p>N^u\) dividing \(R\), hence \(p^2\mid y-x\). Choose \(v>0\) so small that \(2v<\min(2su,\nu)\). If \(a_p(x)<N^{-v}\), then (5) bounds the averaged probability over all \(x,y\). For the other cases, the total number of primes having any residue class modulo \(p^2\) of mass at least \(N^{-v}\) is \(O_u(N^{2v})\). Indeed \(\sum_{N^u<p\le\sqrt N}\mathbb E_x a_p(x)=O_u(1)\) over the full range by the divisor count, and a heavy class contributes at least \(N^{-2v}\). Use (7) with \(d=p\) on these primes, again uniformly in the part and \(y\). This saves a fixed power. Averaging over parts with weights \(m/M\) proves (1).

## Relation to the original exponent

When \(H=\lfloor N^\gamma\rfloor\) and \(\gamma a\ge1/2\), formula (4) gives the respective exponents \(\gamma a,\gamma b\), where \(a,b\) are those of \(D\). Thus in this range convergence for the restricted problem is equivalent to convergence for the original one. At unrestricted maxima and fixed \(\gamma<1\), the [amplification bound](square-parts-and-dilations.md) already gives \(D(H)/D(N)\ll (H/N)^\alpha\) for a fixed \(\alpha>1/2\). Consequently (2) makes the fraction of small-kernel pairs **power-small** there. One cannot transport a full maximum to that shorter interval by assuming the hypothesis of (3). The new estimate applies also far below the ordinary maximum, where the earlier gap-tail bound with numerator \(D(N)\) may give no saving.
