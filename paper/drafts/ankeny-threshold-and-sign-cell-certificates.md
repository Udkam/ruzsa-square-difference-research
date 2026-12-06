# Sign-cell realizations of rough frequency certificates and the Ankeny threshold

Under the nonconvergence assumption \(\liminf\log_N D(N)<s<\limsup\log_N D(N)\) with \(s>3/4\), the [ordered rough certificate note](ordered-rough-frequency-certificates.md) partitions \(1-o(1)\) of an optimizer \(A\subset[0,N)\cap\mathbb Z\) at a left record of \(D(N)/N^s\) into \(N^{o(1)}\) pieces, on each of which a real trigonometric polynomial \(F(n)=\sum_{\theta\in\mathcal F}c_\theta e(n\theta)\) supported on reduced denominators \(1<q\le N^\nu\) coprime to \(P=\prod_{p\in S}p\) approximates the constant \(1\) in \(L^2\), with Gauss-weighted coefficient budget \(\sum_\theta |c_\theta|^2/|G_\theta|\le1\) and positive/imaginary Gauss budget
\[
          \sum_{\Re G_\theta\ge0,\ G_\theta\ne0}\frac{|c_\theta|^2}{|G_\theta|}
          +\sum_{\Im G_\theta\ne0}\frac{|c_\theta|^2}{|G_\theta|}
          \ll (\log m)^{-1}\to0 .
\]
That note left open whether a stronger restriction estimate—using genuine integer square-difference-freeness, the full square-step progression cap, and the suppression of \(\Re G_\theta\ge0\) terms—could rule out approximating \(1\) on each sparse piece.

We prove unconditionally in ZFC (without assuming oscillation) that **every** optimizer \(A_0\) of \(D(N)\) admits such a partition into \(\le e^H\) pieces covering \((1-o(1))D(N)\), on **every** piece of which a real polynomial supported exclusively on prime denominators \(p>Y\) with strictly negative real Gauss sums \(G_\theta=-1/\sqrt p<0\) equals \(1\) **identically**, with total Gauss-weighted norm tending to \(0\). We also prove that for subset-normalized square-step-capped legal sets, the \(q^{-1/2}\)-weighted prime-band synthesis norm blows up throughout the sub-Ankeny range \(Q=(\log N)^A\) (\(1\le A<2\)), collapsing precisely at \(A=2\). Finally, we record why even an unattained optimal global Farey bound \(U(N,Q)\ll Q^{2(1-s)}\) across all \(2\le Q\le\sqrt N\) would not by itself eliminate the negative tail in [signed denominator sums](negative-denominators-outside-growing-prime-sets.md).

## Exact constant-one synthesis from purely negative Gauss sums

Let \(p\equiv1\bmod4\) be prime, so \(p\ge5\), \(\chi_p(-1)=1\), and for every \(1\le b<p\) the normalized quadratic Gauss sum is real:
\[
       G_{b/p}=\frac1p\sum_{r\bmod p}e(br^2/p)=\frac{\chi_p(b)}{\sqrt p}.
\]
In particular, \(G_{b/p}=-1/\sqrt p<0\) if and only if \(\chi_p(b)=-1\). Restricting solely to these \((p-1)/2\) nonresidue numerators defines the real symmetric sum
\[
               \Phi_p^-(t)=\sum_{\substack{1\le b<p\\\chi_p(b)=-1}}e(bt/p).
\]
Using \(\mathbf 1_{\chi_p(b)=-1}=(1-\chi_p(b))/2\) on \(1\le b<p\), character orthogonality and the prime Gauss evaluation \(\sum_{b=1}^{p-1}\chi_p(b)e(bt/p)=\chi_p(t)\sqrt p\) give, for every integer \(t\),
\[
   \Phi_p^-(t)=
   \begin{cases}
     (p-1)/2,& p\mid t,\\
     (-1-\sqrt p)/2,& \chi_p(t)=+1,\\
     (-1+\sqrt p)/2,& \chi_p(t)=-1.
   \end{cases}                                                              \tag{1}
\]

Crucially, the sign of \(G_{b/p}\) depends only on the frequency \(b/p\), whereas the real polynomial coefficient \(c_{b/p}\) may take either sign. Given a shift \(a_p\in\mathbb Z\) and a target sign \(\sigma\in\{+1,-1\}\), set
\[
   \psi_{p,a_p,\sigma}(y)=
   \begin{cases}
     \dfrac{2}{\sqrt p-1}\,\Phi_p^-(y-a_p),& \sigma=-1,\\
    -\dfrac{2}{\sqrt p+1}\,\Phi_p^-(y-a_p),& \sigma=+1.
   \end{cases}
\]
By (1), \(\psi_{p,a_p,\sigma}(y)=1\) **identically** whenever \(\chi_p(y-a_p)=\sigma\), while every nonzero Fourier coefficient of \(\psi_{p,a_p,\sigma}\) sits on a reduced fraction \(b/p\) with \(G_{b/p}=-1/\sqrt p<0\) and conjugate-symmetric coefficients \(c_{-b/p}=\overline{c_{b/p}}\). Its \((-\Re G_\theta)_+\)-weighted squared norm is at most
\[
   \frac{p-1}{2}\sqrt p\left(\frac{2}{\sqrt p-1}\right)^2
   =2\sqrt p\,\frac{\sqrt p+1}{\sqrt p-1}\le 6\sqrt p
   \qquad(p\ge5).                                                           \tag{2}
\]

## Universal sign-cell partition of arbitrary optimizers

**Theorem 1.** Let \(Y=Y(N)\ge2\) and \(H=H(N)\to\infty\) satisfy \(Y\log(2+Y)=o(H)\) and \(H=o(\log N)\) (matching all admissible parameter regimes of the [ordered box theorem](ordered-local-square-boxes-and-joint-rough-cancellation.md)). Let \(A_0\subset[0,N)\cap\mathbb Z\) be **any** nonempty set. Set \(k=\lfloor H/\log 2\rfloor\ge2\) and \(W=\max(Y,\lceil k(\log k)^2\rceil)\), and let \(p_1<\cdots<p_k\) be the first \(k\) primes congruent to \(1\bmod4\) strictly exceeding \(W\). Then:

1. There exist shifts \(a_{p_i}\in\{0,\ldots,p_i-1\}\) such that removing \(E=\{y\in A_0:y\equiv a_{p_i}\bmod p_i\text{ for some }1\le i\le k\}\) discards at most \(|A_0|/(\log k)^2=o(|A_0|)\) points.
2. Partitioning \(A_0\setminus E\) into at most \(2^k\le e^H\) sign cells
   \[
      Z_\sigma=\bigl\{y\in A_0\setminus E:\chi_{p_i}(y-a_{p_i})=\sigma_i
                       \text{ for }1\le i\le k\bigr\},\qquad
      \sigma\in\{+1,-1\}^k,
   \]
   the real polynomial \(F_\sigma(y)=k^{-1}\sum_{i=1}^k\psi_{p_i,a_{p_i},\sigma_i}(y)\) satisfies:
   * \(F_\sigma(y)=1\) identically for every \(y\in Z_\sigma\) (zero \(L^2\) error);
   * every active frequency \(\theta\) has prime denominator \(p_i>Y\) (hence \((q_\theta,P)=1\) for \(P=\prod_{p\le Y}p\)) and strictly negative real Gauss sum \(G_\theta=-1/\sqrt{p_i}<0\) (zero budget on \(\Re G_\theta\ge0\) and \(\Im G_\theta\ne0\));
   * its Gauss-weighted norm vanishes asymptotically:
     \[
        \sum_\theta\frac{|c_{\sigma,\theta}|^2}{(-\Re G_\theta)_+}
        \le \frac{6}{k^2}\sum_{i=1}^k\sqrt{p_i}
        \ll \frac{\log k}{\sqrt k}\to0 .                                    \tag{3}
     \]

**Proof.** For each \(p_i\), averaging over \(a\in\{0,\ldots,p_i-1\}\) gives \(\min_a|\{y\in A_0:y\equiv a\bmod p_i\}|\le|A_0|/p_i\). Since \(p_i>W\ge k(\log k)^2\), summing over \(1\le i\le k\) bounds \(|E|\) by \(|A_0|k/W\le|A_0|/(\log k)^2\). Because \(Y\log(2+Y)=o(H)\) implies \(Y=o(k)\), the prime number theorem in progressions modulo \(4\) gives \(p_k\ll W+k\log k\ll k(\log k)^2\). Summing (2) divided by \(k^2\) yields (3).

Similarly, in the [shifted certificate formulation](centered-radial-schur-corrections.md) with arbitrary subpower cutoff \(R=N^{o(1)}\), taking just \(k=1\) prime \(p_1\equiv1\bmod4\) in \((R,2R]\) already splits \((1-1/R)|A_0|\) into two cells on which \(\psi_{p_1,a_{p_1},\pm1}\equiv1\) with \(\sum_\theta\sqrt{q_\theta}|c_\theta|^2\le6\sqrt{2R}\ll R^{7/2}\), showing that the polynomial norm growth at least \(\Omega(\sqrt R)\) in that reduction cannot be removed without tracking inter-cell order.

## Sub-Ankeny blowup of subset-normalized Farey restriction

Write \(a=\liminf\log_N D(N)>3/4\). Fix \(3/4<s<a\) and \(1\le A<2\). For a nonempty legal subset \(Z\subset[0,n)\cap\mathbb Z\) satisfying the constant-one square-step progression cap
\[
                 |Z\cap R|\le |Z|\,(l/n)^s                                  \tag{4}
\]
on every positive square-step progression \(R\) of \(1\le l\le n\) positions, define the subset-normalized prime-band synthesis norm
\[
   U_{\rm sub}(n,Q)=\sup_{\|f\|_2=1}\frac{1}{|Z|}\sum_{y\in Z}
     \left|\sum_{\substack{Q/2<p\le Q\\p\text{ prime},\ (b,p)=1}}
            f_{b/p}e(by/p)\right|^2 .
\]

**Theorem 2.** Fix \(3/4<s<a\) and \(1\le A<2\). There exist arbitrarily large integers \(n\) and genuine integer square-difference-free sets \(Z\subset[0,n)\cap\mathbb Z\) of size \(|Z|=n^{a-o(1)}\) satisfying (4) such that, at \(Q=2(\log n)^A\),
\[
   Q^{-1/2}U_{\rm sub}(n,Q)\ \gg_A\
   \frac{(\log n)^{1-A/2}}{\log\log n}\longrightarrow\infty .               \tag{5}
\]

**Proof.** Fix \(s<t<a\), so \(D(N)\ge N^t\) for all sufficiently large \(N\). Put \(L=\log N\) and \(k=\lfloor L/(\log L)^2\rfloor\). Since \(A\ge1\), the interval \([L^A,2L^A]\) contains at least \(k\) primes \(p_1,\ldots,p_k\equiv1\bmod4\) for large \(N\), with product \(\prod_{i=1}^k p_i\le\exp(O(L/\log L))=N^{o(1)}\). Taking independent uniform centers \(a_{p_i}\bmod p_i\) on an optimizer \(A_0\subset[0,N)\) of size \(D(N)\), some choice retains \(Z_0=\{y\in A_0:\chi_{p_i}(y-a_{p_i})=-1\text{ for }1\le i\le k\}\) of size \(|Z_0|\ge 3^{-k}D(N)=D(N)N^{-o(1)}\).

As in [forced prime-test failures](ordered-peak-pairs-forced-to-fail-many-prime-tests.md), maximize \(|Z_0\cap R|/n^s\) over positive square-step progressions \(R\) in \([0,N)\) of length \(1\le n\le N\). Comparing with the whole interval gives \(|Z_0\cap R|/n^s\ge|Z_0|/N^s\ge N^{t-s-o(1)}\); since \(|Z_0\cap R|\le D(n)\le n\) (or \(n^{a+o(1)}\) along lower-limit scales \(N\)), we have \(n\ge N^{t-s-o(1)}\) and in fact \(n=N^{1-o(1)}\) when \(N\) is chosen along a sequence with \(D(N)=N^{a+o(1)}\) and \(D(m)\le m^{a+o(1)}\) for \(m\ge N^{t-s}/2\). Dividing out the square step \(d^2\le N/n\le\exp(O(L/\log L))\) discards at most \(O\bigl(\frac{L/\log L}{\log L}\bigr)=o(k)\) primes dividing \(d\), and translating centers on the remaining \(k'\ge(1-o(1))k\) primes yields \(Z\subset[0,n)\) of size \(n^{a-o(1)}\) satisfying (4) and \(\chi_p(y-a_p')=-1\) on \(k'\) primes in \([L^A,2L^A]\subset(Q/4,Q]\), where \(Q=2(\log n)^A\) (splitting into at most two dyadic bands). On the heavier band, \(F(y)=k'^{-1}\sum\psi_{p,a_p',-1}(y)=1\) on \(Z\) while \(\sum|c_{b/p}|^2\ll L^{-A/2}\sum\sqrt p\,|c_{b/p}|^2\ll k'^{-1}\asymp(\log\log n)/\log n\). Normalizing \(f_{b/p}=c_{b/p}/\|c\|_2\) gives \(U_{\rm sub}(n,Q)\gg(\log n)/\log\log n\), proving (5). At \(A=2\) (\(Q\asymp(\log n)^2\), Ankeny's GRH cutoff), the exponent \(1-A/2\) vanishes.

## Remark on full-record Farey bounds in signed denominator sums

In the record-normalized [signed denominator identity](negative-denominators-outside-growing-prime-sets.md), the positive local contribution on \(S_N=\{p\le y(N)\}\) established by the [prefix packing theorem](multiplicative-prefix-packing-and-positive-local-mass.md) has lower bound \(\exp(-O_\Delta(y(N)\log y(N)))\). Even if the strongest conceivable global Farey restriction bound \(U(N,Q)\ll Q^{2(1-s)}\) held uniformly for **every** \(2\le Q\le\sqrt N\) without logarithmic or polynomial losses, summing \(Q^{-1/2}U(N,Q)\ll Q^{-(2s-3/2)}\) over \(Q>y(N)\) would still yield \(O(y(N)^{-(2s-3/2)})\gg\exp(-O_\Delta(y(N)\log y(N)))\) whenever \(y(N)\to\infty\). Concretely, placing \(25B_0\) (\(B_0\) optimal on \(\lfloor N/25\rfloor\)) on \(0\bmod25\) and placing a legal set of size \(\eta D(N)\), \(\eta=\exp(-C y(N)\log y(N))\), split across two classes \(\{0,u\}\bmod p\) with \((u/p)=-1\) at the least prime \(p>y(N)\) on \(2\bmod25\) preserves \((1/26)D(N)\) points and obeys \(U(N,Q)\ll Q^{2(1-s)}\) everywhere, while producing \(c_p\le-\Omega(\eta^2)\) from a single prime above \(y(N)\).

## Finite verification

The [verification script](../../work/check_permutation_lifted_and_sign_cells.py) checks 1,935 exact prime Gauss evaluations and realizations of (1), and partitions the exact \(14\)-point optimizer of \(D(50)=14\) into purely negative-Gauss sign cells for \(k=1,4,16,64,128\), confirming \(F_\sigma(y)=1\) to machine precision on every point and monotonic decay of the maximum \((-\Re G_\theta)_+\)-weighted budget from \(17.5466\) (\(k=1\)) down to \(0.6207\) (\(k=64\)) and \(0.4357<1\) (\(k=128\)). These results establish sharp obstructions to single-segment certificate elimination and sub-Ankeny subset restriction, leaving the original convergence problem open.
