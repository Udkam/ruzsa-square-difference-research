# Inserting one zero digit into a genuine square-difference-free set

Let \(I_N=\{0,\ldots,N-1\}\), let \(D(N)\) be the largest size of a square-difference-free subset of \(I_N\), and put
\[
 \Psi_P(x)=(x\bmod P)+4P\lfloor x/P\rfloor .
\]
This strictly increasing injection sends \(I_N\) into \(I_{4N}\). For \(P=4^k\) it inserts one zero quaternary digit immediately above the \(k\) lowest digits. Given a set \(U\), write \(\alpha_K(U)\) for the maximum number of its points covered by the union of \(K\) genuinely square-difference-free sets. The covering sets may be chosen after seeing the entire image and may cross all its parts.

## Failure at any prescribed interior cut

Fix \(0<\sigma<1/2\). Prescribe functions \(K(N)\ge1\) integral and \(F(N)\to\infty\), both \(N^{o(1)}\). For **every** sufficiently large \(N\) and **every** square \(P=t^2\) with \(N^\sigma\le P\le N^{1-\sigma}\), there is a square-difference-free \(E\subset I_N\) with
\[
 |E|\ge D(N)N^{-o(1)},\qquad
 \alpha_{K(N)}(\Psi_P(E))=o(|E|/F(N)).
 \tag{1}
\]
The errors are uniform in the cut. The set can depend on the cut and the budgets. In particular both \(\log_N|E|\) and \(\log_N D(N)\) differ by \(o(1)\). On its own this says nothing about the image of an exact maximizer.

We prove at once a variant needed below. Allow an auxiliary integer \(q=N^{o(1)}\), including \(q=1\). Use the fixed power saving \(D(n)\ll n^{1-\kappa}\). Choose an integer \(L=N^{o(1)}\) at least \((\log N)^2\) with \(K F D(L)/L=o(1)\). Constants below are independent of \(P\). There is a prime \(\ell\in[L,2L]\) coprime to \(6tq\): by the prime number theorem the sum of \(\log\ell\) over this interval is asymptotic to \(L\), whereas \(\log(6tq)=O(\log N)\). Choose \(g>\sqrt{12P}\) in the class \(3t\bmod q\ell\), with \(\ell\) dividing \(g-3t\) exactly once. Of the first two candidates at most one is excluded, since \(\ell\nmid q\). Define
\[
 s=g^2-12P>0,\qquad d=3P+s=g^2-9P=(g-3t)(g+3t).
\]
Since \(\ell\nmid 6t\), \(\ell\) divides \(d\) exactly once. Also \(q\mid d\). The bound \(g-\sqrt{12P}\le2q\ell\) gives
\[
 s=O(\sqrt P\,q\ell+(q\ell)^2),\qquad Ls+q=o(P),\qquad Ld+P+q=o(N).
\]
[Fixed power-saving input](https://github.com/openai/math/blob/main/lean/docs/182.md)

Let \(Z\) attain \(D(n_0)\), where \(n_0=\lfloor N/(4\ell^2)\rfloor\). With one common \(h\) uniform in \(I_P\), form \(y=\ell^2z+h\) and retain \(z\) when
\[
             (y\bmod P)+(L-1)s+q-1<P .
\]
Each low residue is uniform, so some \(h\) retains \((1-o(1))D(n_0)\) seeds. Let \(E\) be the union, over these seeds, of \(y+dI_L\). The margin bounds ensure \(E+I_q\subset I_N\). Two points with different indices \(j\in I_L\) have difference \(\ell^2(z-z')+d(j-j')\), of \(\ell\)-adic valuation exactly one; this rules out equality and either sign of a square. For equal indices the difference is \(\ell^2(z-z')\), so the square condition reflects back to \(Z\). The progressions are disjoint and their union is genuinely square-difference-free. Covering \(I_N\) by \(O(\ell^2)\) translates of \(I_{n_0}\) gives \(D(N)\ll\ell^2 D(n_0)\), hence \(|E|\gg D(N)/L\).

For each \(0\le u<q\) and each retained seed, the margin gives the exact identity
\[
       \Psi_P(y+u+dj)=\Psi_P(y+u)+(12P+s)j
                      =\Psi_P(y+u)+g^2j,\quad 0\le j<L.       \tag{2}
\]
In fact its low digit rises by \(s j\), while its quotient rises by \(3j\). A genuine table takes at most \(D(L)\) points from each image progression by pulling it back along its square step. As the image progressions are disjoint, the fraction covered by any \(K\) tables is at most \(KD(L)/L\). This gives (1).

## A perturbation of any prescribed exact maximizer

For every specified maximizer \(A_0\subset I_N\) the same construction gives a square-difference-free \(A\) with \(|A\mathbin{\triangle} A_0|=o(D(N))\) and a distinguished \(B\subset A\) such that
\[
 |B|\ge D(N)N^{-o(1)},\qquad
 \alpha_K(\Psi_P(B))=o(|B|/F).
 \tag{3}
\]
This controls the distinguished subset, which may occupy a vanishing fraction of \(A\).

Choose \(q\) to be the product of a slowly growing number of distinct odd primes, with \(q=N^{o(1)}\). The signed squares modulo \(q\), including zero, form a set of density \(\rho_q\le 2(2/3)^{\omega(q)}=o(1)\) by the Chinese remainder theorem. Take the largest residue class \(E'\) of \(E\bmod q\). It consists of **whole** progressions because \(q\mid d\), and contains at least \(|E|/q\) points. If its residue is \(r\), average over \(u\in I_q\) the number of \(a\in A_0\) for which \(a-r-u\bmod q\) is a signed square. For one \(u\) the number of such points is at most \(\rho_q D(N)\). Delete them from \(A_0\), and add \(B=E'+u\). The two parts are disjoint and no cross difference is a signed square even modulo \(q\). The resulting set \(A\subset I_N\) has size at most \(D(N)\), so no more points were added than were removed. Its symmetric difference from \(A_0\) is at most \(2\rho_q D(N)\). Formula (2) applies to every retained progression of \(B\), proving (3).

## A bound in the other direction

For every genuine \(U\subset I_N\) and every \(P\ge1\),
\[
 \alpha_1(\Psi_P(U))\ \ge\
 \frac{|U|}{\min(P,\lceil N/P\rceil)}.
\]
Choose either the largest low-residue class or the largest quotient class. Within the former the image multiplies differences by four; within the latter it preserves them. This proves the bound even for nonsquare \(P\). Thus cuts within \(o(\log N)\) digits of either end always preserve the size exponent. For a balanced cut, (1) obstructs a **prescribed** subpower allowance and relative retention. Since the obstructing length \(L\) is itself subpower, (1) does not force a positive loss in the size exponent of the best image subset. Nor does (1) exchange the choice of \(E\) and the choice of cut.

The finite slice bound is formalized in [ProgressionCover.lean](../../MathlibResearch/ProgressionCover.lean), and the finite padding identities and injectivity in [DigitPadding.lean](../../MathlibResearch/DigitPadding.lean). The estimates selecting \(L,\ell\), the planted near-maximizers, and the asymptotic statements above are paper proofs. A separate construction handles [all balanced quaternary cuts for one input](adaptive-zero-insertion.md). The general limit question is recorded in [Ruzsa's paper, section 4](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4).
