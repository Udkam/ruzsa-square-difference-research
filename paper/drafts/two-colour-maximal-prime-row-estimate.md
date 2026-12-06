# A two-colour maximal estimate for shifted prime characters on records

Write \(D(N)\) for the square-difference-free capacity of \([0,N)\cap\mathbb Z\). Fix \(3/4<s<1,\ 0<b_0<1/2\) and take any left record of \(D(N)/N^s\), with optimizer \(A\) of size \(M\). Write \(\delta=1-s,\ \sigma=2s-1\) and \(\mu=M^{-1}\mathbf 1_A\), using counting measure as reference. All measures on subsets below are restrictions of \(\mu\) without renormalization. Write \(\mathcal P\) for the primes in \([N^{b_0},\sqrt N]\), odd for large \(N\). Put
\[
 T_p g(x)=\int\chi_p(y-x)g(y)\,d\mu(y),\qquad
 \chi_p(t)=\left(\frac{t}{p}\right).
\]
There is \(c>0\) depending only on \(s,b_0\), and a partition \(A=A_R\sqcup A_B\), such that
\[
 \left\|\mathbf 1_{A_i}\max_{p\in\mathcal P}|T_p(\mathbf 1_{A_i}g)|\right\|_{L^2(\mu)}
            \le N^{-c}\|g\|_{L^2(\mu)}\quad(i=R,B).                         \tag{1}
\]
More precisely, the red estimate allows outputs on all of \(A\), and the blue estimate allows inputs on all of \(A\). The partition is the same for every complex input. Only two properties of the record enter the proof,
\[
 M\ge N^s,\qquad \mu(x=r\bmod p)\le 2p^{-\sigma}\quad(p\in\mathcal P).
 \tag{2}
\]
Indeed one residue splits into \(p\) residues modulo \(p^2\), where the divided sets avoid squares and have length at most \(\lceil N/p^2\rceil\).

## Two moment estimates for large rows

Normalize \(\|g\|_{L^2(\mu)}=1\). Let \(B_p(g)\) be the residues \(r\bmod p\) where \(|T_p g(r)|\ge N^{-\lambda}\). Given a small fixed \(u>0\), one can take \(\lambda>0\) sufficiently small in terms of \(s,b_0,u\) so that
\[
                           |B_p(g)|\le N^u.                                   \tag{3}
\]
For \(B=|B_p(g)|>0\), multiply the \(B\) characters by complex phases aligning their integrals, and take their average \(f(y)\). Cauchy–Schwarz and the probability normalization give \(N^{-2k\lambda}\le\int |f|^{2k}d\mu\) for any integer \(k\ge1\). By (2) and the [Weil polynomial sum bound, Theorem 3.7](https://people.cs.uchicago.edu/~laci/papers/span1.pdf#page=14), the latter is at most
\[
 C_k\big(p^{1-\sigma} B^{-k}+p^{1/2-\sigma}\big).
\]
In the complete moment at most \(C_k B^k\) tuples have every residue repeated evenly, and for all others the monic polynomial is a nonsquare of degree \(2k\). First take \(k\) large, then \(\lambda\) small, using \(\sigma>1/2\) and \(p\ge N^{b_0}\).

In a band \(Q/2<p\le Q,\ Q=N^\theta\le\sqrt N\), take one large row at each of \(B\) different primes and again align phases. For any fixed \(k\ge1\), their average \(f(y)\) satisfies
\[
 N^{-2k\lambda}\le\int |f|^{2k}d\mu
 \le C_k M^{-1}\big(N B^{-k}+Q^k\log(2N)\big).                              \tag{4}
\]
The even-multiplicity terms in the full interval moment cost at most \(N\) each. In every other term the product at the odd-multiplicity primes is a translate of a primitive quadratic character of squarefree conductor \(d\le Q^{2k}\), by CRT. At the other primes omit one residue each by inclusion–exclusion. On each resulting progression the character is still a translated primitive character times a constant, since the new step is coprime to \(d\). The interval sum costs \(O(\sqrt d\log(2d))\) by completion. Indeed each normalized Fourier coefficient has modulus at most \(d^{-1/2}\) by the prime Gauss bound and CRT, the mean vanishes, and summing the geometric progression bounds over nonzero frequencies gives the estimate. Empty bands and \(B=0\) need no estimate.

## Ranges and the partition

Put \(\theta_0=(3\delta+s)/4\), so \(3\delta/2<\theta_0<s/2\) and \(2\delta<(1+\sigma)\theta_0\). Use dyadic bands ending at \(\sqrt N\), cut at \(N^{\theta_0}\) if necessary. Bands below the cut may instead be taken downwards from the cut.

For every \(b_0\le\theta\le\theta_0\) some integer \(k\ge2\) satisfies \(\delta/\sigma<k\theta<s\), with uniform positive margins and bounded \(k\). In fact the open intervals \((\delta/(k\sigma),s/k)\) overlap for successive \(k\ge2\) since \(3\delta<2s\sigma\), and one can use compactness. By (4) the number of primes with a large row is at most \(N^{\delta/k+3\lambda}\) for large \(N\). By (2)–(3) their total row mass, counted with multiplicity, is \(O(N^{\delta/k+3\lambda+u-\sigma\theta})\). This gives a power saving on the whole set.

For \(p>N^{\theta_0}\), the list of large rows of any one unit input has size at most \(N^{\delta+2u}\), by (3)–(4) with \(k=1\), taking \(\lambda\) small enough and absorbing the band count. Start with all points blue. Whenever the union of the rows of one such list contains blue mass \(>N^{-u}\), recolour that part red. Stop when none exists. After at most \(N^u\) steps the red set lies in a union of at most \(N^{\delta+3u}\) residue classes at primes \(>N^{\theta_0}\). This procedure allows **all** unit inputs from the original space at every step. It is a finite existence argument because the starting set and all row lists are finite. On the remaining blue points the exceptional union has mass at most \(N^{-u}\) for every input. Even the sum of masses with multiplicity is small, since the excess over the union costs at most
\[
             N^{2\delta+4u}(N^{1-2\theta_0}+1)/M
\]
by counting pairwise intersections via CRT. The inequality \(2\theta_0>3\delta\) gives a power saving.

For a unit input supported on red, take any one upper band and again choose one large row at each of \(B>0\) primes. Cauchy–Schwarz gives \(N^{-2\lambda}\le\int_{A_R}|f|^2d\mu\) for their aligned average. Evaluate the latter on the covering progressions. On a progression modulo \(q\) the contribution to the unnormalized squared sum before division by \(B^2\) is
\[
                 O\big(B(N/q+1)+B^2Q\log(2N)\big).
\]
To see this, separate the at most one term with \(p=q\) by \(|z+w|^2\le2|z|^2+2|w|^2\). The other distinct-prime cross terms are bounded by completion as in (4), and the diagonal counts the length. Thus
\[
 N^{-2\lambda}\ll N^{\delta+3u-s}
              (N^{1-\theta_0}/B + Q\log(2N)).
\]
The second term is negligible since \(\delta+1/2<s\). We obtain \(B\ll N^{2\delta-\theta_0+3u+2\lambda}\). By (2)–(3) the total large-row mass on all of \(A\) is small since \(2\delta<(1+\sigma)\theta_0\).

Choose \(u\) sufficiently small compared with the strict margins above, then choose \(\lambda\) as required. Summing \(O(\log N)\) bands leaves a power saving. The pointwise upper bound \(|T_p g|\le1\) and the threshold \(N^{-\lambda}\) outside the exceptional union prove (1).

## Independent prime deletions at each endpoint

Inside either colour, allow each point \(x\) to specify a list \(L(x)\subset\mathcal P\) of at most \(N^\gamma\) primes. The same is allowed at \(y\) with a different list \(L'(y)\). For sufficiently small fixed \(\gamma>0\) depending only on \(s,b_0\), the kernel
\[
             \sum_{p\in L(x)\cup L'(y)} b_p\chi_p(y-x),\qquad |b_p|\le1,
 \tag{5}
\]
has \(L^2(\mu)\) operator norm \(O(N^{-c'})\) for some \(c'>0\). Either single endpoint is controlled by \(N^\gamma\) times (1), using the adjoint and \(\chi_p(-1)\) if necessary. For the intersection use the whole-space single-prime norm \(\|T_p\|\le 2p^{1/2-\sigma}\). This follows by projecting both vectors to sums on residues, applying (2) and using the Gauss bound for convolution on \(\mathbb F_p\). Cauchy–Schwarz over \(p\) on the two restricted vectors then costs at most \(N^\gamma\), by their list sizes. This proves (5) via inclusion–exclusion.

One may include cofactors \(t\le N^\zeta\) for sufficiently small fixed \(\zeta>0\). For each \(t\), select its own lists and constants, and multiply (5) by \(R_t(y-x)\) of the [ordered family estimate](ordered-local-square-boxes-and-joint-rough-cancellation.md). This costs \(O(\sqrt t)\) in norm by the sum of absolute Gauss coefficients, since each Fourier mode acts by unitary diagonal multipliers. Summing costs \(O(N^{3\zeta/2})\), still leaving a power saving. For \(\zeta<b_0\), these terms are exactly weighted \(R_{tp}\) with a uniquely specified large prime. Global truncations and coprimality tests on \(tp\) can be built into the constants.

## Clipping large prime residues globally

In particular all exceptionally popular prime residues can be cut out of the corresponding prime terms in this manner. Put \(r_*=3\delta/(2+\delta)\) and fix \(r>r_*\). Call a residue at \(p\) heavy if its \(\mu\)-mass is at least \(p^{r-1}\). Outside mass \(O(N^{-c''})\), each point hits only \(O_{s,b_0,r}(\log N)\) heavy classes across all the primes. This last claim uses only \(M\ge N^s\).

Indeed in one band let \(Z(x)\) count the heavy class hits, \(F=\int Z\,d\mu\). A prime with heavy mass \(f_p\) has at most \(p^{1-r}f_p\) heavy classes. CRT on \(k\) distinct primes gives
\[
 \int {Z\choose k}d\mu\le C_k M^{-1}(N+Q^k)Q^{-kr}F^k .
\]
For \(z=\log N/\log Q\ge2\), take \(k=\lfloor z\rfloor\) or \(k=\lfloor z\rfloor+1\). The smaller of the two values of \(\max(\delta z/k,1-sz/k)\) is at most \(r_*\). On \(m\le z\le m+1\) its maximum occurs at \(z=m(m+1)/(m+\delta)\) and is \(\delta(m+1)/(m+\delta)\). Hence the prefactor is polynomially small, uniformly since \(z\le1/b_0\). Jensen applied to \((Z-k+1)_+^k/k!\) first gives \(F\le2k\) for large \(N\), then the factorial moment bounds the mass with \(Z\ge k\). Sum over the bands. The bound \(r_*\) is the same exponent that arises in the [sparse family estimate](sparse-denominator-family-restriction.md).

## Application and limitation

Under the oscillation assumptions of the ordered family estimate, delete the exceptional points of the clipping argument and perform the family extraction separately on both colours. The robust version of that estimate leaves at most \(2Me^{-\rho H}\) additional points uncovered. Every ordered block has size \(M N^{-o(1)}\) and each family has \(N^{o(1)}\) blocks. To pass from the \(L^2(\mu)\) bounds to a block with the normalization there costs \(M/\sqrt{|X_i||X_j|}=N^{o(1)}\). Upper triangular assembly within a family costs at most the number of blocks. Consequently the common rough kernel still has polynomially small operator norm after deleting (5) and its indicated cofactor versions, even adaptively by endpoint and by family. In particular the cross-average cancellation of the constant 1 must survive clipping to light rows at both ends for all those denominators.

This leaves sums over many individually weak biases, smaller primes, and other composite denominators. Point-dependent deletion also destroys the translation invariance needed for an unmodified Fourier-polynomial duality argument. No assertion of convergence follows here.
