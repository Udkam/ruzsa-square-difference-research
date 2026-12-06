# A maximal inequality over polynomially large square-root denominators

For \(3/4<s<1\), let \(N\) be a left record of \(D(N)/N^s\), and let \(A\subset[0,N)\cap\mathbb Z\) attain \(D(N)=M\). Give each point mass \(1/M\), writing \(\mu\) for this measure. Put
\[
 R_q(t)=\sum_{v\mid q}\mu_{\rm Mob}(q/v)\#\{z\bmod v:z^2=t\bmod v\},
 \qquad T_qg(x)=\int R_q(y-x)g(y)\,d\mu(y).
\]
Here \(\mu_{\rm Mob}\) is the Möbius function. Fix \(0<b_0<s-\eta<s\). There is a partition \(A=A_R\sqcup A_B\) and a constant \(c=c(s,b_0,\eta)>0\) such that for \(i=R,B\)
\[
 \boxed{\quad
 \left\|\mathbf 1_{A_i}\max_{N^{b_0}\le q\le N^{s-\eta}}
             |T_q(\mathbf 1_{A_i}g)|\right\|_{L^2(\mu)}
       \le N^{-c}\|g\|_{L^2(\mu)} .\quad}                                  \tag{1}
\]
The same partition works when the difference is reversed. The red input may give outputs on all of \(A\), and the blue output may receive inputs from all of \(A\). This gives one partition for every complex vector and all later choices of the modulus at each individual point. Quantifiers concern sufficiently large records. The proof extends the [prime row estimate](two-colour-maximal-prime-row-estimate.md), keeping its \(\sigma=2s-1,\ \delta=1-s,\ \theta_0=(3\delta+s)/4\).

## Many large rows at the same squarefree modulus

All \(d\le N\) satisfy
\[
                         \mu(x=r\bmod d)\le 2d^{-\sigma}.                  \tag{2}
\]
For \(d\le\sqrt N\) split into \(d\) classes modulo \(d^2\) and use the record. For larger \(d\), use \(\lceil N/d\rceil/M\le 2N^\delta/d\). Recall \(M\ge N^s\).

For odd squarefree \(q\), \(R_q=\chi_q=\prod_{p\mid q}\chi_p\), where \(\chi_p\) is the Legendre symbol, zero on multiples of \(p\). This follows from the prime root count and CRT. We first prove (1) for such \(q\), allowing the lower cutoff \(N^{b_0/2}\). For a unit input \(g\), call a residue \(r\bmod q\) large if \(|T_qg(r)|\ge N^{-\lambda}\). Fix any small \(0<u<1\). For sufficiently small \(\lambda>0\) there are at most \(N^u\) large residues at any one such \(q\).

Indeed suppose their set \(B\) has size \(>N^u\). Take a largest divisor \(f\mid q\) with some residue class containing at least \(|B| f^{-u/2}\) members. The divisor 1 is admissible. Restrict to that class and view the remaining rows as a set \(B'\) modulo \(d=q/f\). Then \(d\ge |B'|>N^{u/2}\). Its uniform distribution has
\[
                 \Pr[r=t\bmod e]\le e^{-u/2}\qquad(e\mid d),              \tag{3}
\]
where \(e\) in the right hand side denotes the divisor raised to a power. A violation for \(e>1\) would qualify the larger divisor \(fe\).

Align the integrals defining the large rows by unit complex phases and average those rows. The common factor at \(f\) has modulus at most one. Hence for the aligned average \(F(y)\) of the residual \(\chi_d(y-r)\) characters, Cauchy–Schwarz followed by monotonicity of probability norms gives
\[
                N^{-2k\lambda}\le\int |F|^{2k}d\mu
                 \le 2d^{-\sigma}\sum_{y\bmod d}|F(y)|^{2k}.              \tag{4}
\]
In the complete moment take \(2k\) independent uniform rows from \(B'\). At a prime \(p\mid d\) call the tuple degenerate if the residues all have even multiplicities. For \(t\mid d\) the probability of degeneracy at every \(p\mid t\) is at most
\[
                             C_k^{\omega(t)}\,t^{-ku/2}.
\]
Choose a pairing of the \(2k\) indices separately at each such prime, and reveal the rows successively. Each equality is imposed on the later index. The product of the resulting divisor constraints over all indices is \(t^k\), giving the bound by (3) and the union bound over pairings.

At a degenerate prime bound the complete sum by \(p\). At the others use the [Weil bound for nonsquare polynomials, Theorem 3.7](https://people.cs.uchicago.edu/~laci/papers/span1.pdf#page=14) to get \(O_k(\sqrt p)\). Factor by CRT and sum over all possible degenerate sets. For fixed \(k>1/u\), the complete moment in (4) is at most
\[
 C_k^{O(\omega(d))}\sqrt d\sum_{t\mid d} t^{1/2-ku/2}
                         \le N^{o(1)}\sqrt d .
\]
Here and below, fixed powers of divisor counts and fixed constants raised to \(\omega(n)\) for \(n\le N^{O(1)}\) are \(N^{o(1)}\), by the elementary divisor bound. Since \(d>N^{u/2}\) and \(\sigma>1/2\), (4) is impossible for small enough \(\lambda\). This argument requires no lower bound on individual prime factors.

## Many different squarefree moduli with a large row

In a band \(Q/2<q\le Q\) select one large row at each of \(B>0\) odd squarefree moduli. Align their integrals as above. For any bounded positive integer \(k\), the corresponding analogue of (4) in the prime note is
\[
                 N^{-2k\lambda}\le M^{-1}N^{o(1)}
                                (NB^{-k}+Q^k).                            \tag{5}
\]
To prove it, expand the interval moment of the aligned average. A tuple of \(2k\) moduli containing a prime of multiplicity one has zero complete mean. At every such prime, the unnormalized Fourier transform of the local factor in the product has modulus at most \(\sqrt p\). At a prime of multiplicity \(j\ge2\) use \(p\le p^{j/2}\). Thus the unnormalized transform modulo the lcm is bounded by \((q_1\cdots q_{2k})^{1/2}\le Q^k\), and interval completion costs \(O_k(Q^k\log(2N))\).

There are at most \(N^{o(1)} B^k\) tuples without a prime of multiplicity one. For each \(I\subset[2k]\) of size at least two, record the product \(v_I\) of primes with incidence set exactly \(I\). This encodes the tuple injectively. In row \(j\) the subvector \((v_I:j\in I)\) has product \(q_j\) and takes at most \(B N^{o(1)}\) values, by the fixed-order divisor bound. Every variable belongs to at least two rows. Under the uniform law on the encodings, the sum of the \(2k\) row entropies is at least twice their joint entropy. Indeed expand each entropy in the same variable order and condition on all earlier variables to decrease each summand. This proves the count. Bounding each such interval sum by \(N\) proves (5).

## Two colours suffice

Use the small-band choice of \(k\ge2\) in the prime note for \(b_0/2\le\theta=\log_N Q\le\theta_0\). It has strict uniform margins in \(\delta/\sigma<k\theta<s\). For \(1/2\le\theta\le s-\eta\) use \(k=1\), with strict margins since \(\delta/\sigma<1/2\). Empty ranges can be skipped. In both cases (5) gives \(B\le N^{\delta/k+3\lambda}\) for large \(N\), and the union of all large rows has small mass by (2) and the bound \(N^u\) per modulus. Choose \(u\) small enough compared with the margins, then \(\lambda\) sufficiently small. Split bands at range boundaries.

For the remaining \(N^{\theta_0}<q\le\sqrt N\), (5) with \(k=1\) gives a list of at most \(N^{\delta+2u}\) large rows per unit input across all bands. Greedily take such lists covering new mass \(>N^{-u}\) until no such choice exists. Colour the covered points red, the others blue. Thus the exceptional union on blue has small mass for every input, and red is covered by at most \(N^{\delta+3u}\) progressions of steps \(l>N^{\theta_0}\). Only the mass of the union is used.

For red-supported unit input repeat the second moment of the \(B\) selected rows on each covering progression. After substitution \(y=y_0+lj\), a term modulo \(q\) is a translated character with modulus \(q/(q,l)\) in \(j\), times a constant of magnitude at most one. Each remaining modulus occurs at most \(\tau(l)\) times, including modulus 1. Two unequal remaining moduli have a singleton prime, so the completion bound \(O(Q\log(2N))\) applies. This gives
\[
 N^{-2\lambda}\le N^{\delta+3u-s+o(1)}
                    (N^{1-\theta_0}/B+Q).
\]
The second term is negligible, as \(\delta+1/2<s\). Thus there are at most \(N^{2\delta-\theta_0+3u+2\lambda+o(1)}\) such moduli. Their large-row union on all of \(A\) has small mass by \(2\delta<(1+\sigma)\theta_0\). All small masses have power savings for sufficiently small \(u,\lambda\). Since the characters are pointwise bounded by one, the squarefree maximal estimate follows. Reversing the difference multiplies the character by \(\chi_q(-1)\).

## Returning to all denominators

Write \(q=h^2d\) with \(d\) squarefree. We handle \(h\ge N^\xi\) by a positive majorant independent of \(d\). For odd \(p\), the differences of the local root counts give, for \(j\ge1\),
\[
 R_{p^{2j}}(t)=p^j\mathbf1_{p^{2j}\mid t}-p^{j-1}\mathbf1_{p^{2j-1}\mid t},
 \quad
 R_{p^{2j+1}}(t)=p^j\mathbf1_{p^{2j}\mid t}\chi_p(t/p^{2j}),
\]
interpreting the second term as zero outside its indicated divisibility. At 2 with \(j\ge1\), both increments have absolute value \(\le C 2^j\mathbf1_{2^{\max(0,2j-4)}\mid t}\). Indeed beyond the valuation plus three the count has stabilized, and the unit root count never exceeds four. Also \(R_2=0\). Writing \(a=(16,h^2)\) and \(h_o\) for the odd part of \(h\), we obtain
\[
 |R_q(t)|\le K_h(t)= C h\sum_{v\mid\operatorname{rad}(h_o)}
                       v^{-1}\mathbf1_{h^2/(av)\mid t}.
\]
Each indicated congruence splits into \(av\) classes modulo \(h^2\), of mass at most \(2h^{-2s}\) each by the record and \(h^2\le N\). Therefore the positive symmetric kernel \(K_h(y-x)\) has \(L^2(\mu)\) norm \(\le N^{o(1)}h^{-\sigma}\) by its row sums. Using the sum of squares of these norms bounds the maximal operator for \(h\ge N^\xi\) by
\[
                         N^{-\xi(\sigma-1/2)+o(1)}.
\]
This estimate needs no partition. It works for all \(q\le N\) with such \(h\).

For \(h<N^\xi\), split \(q=t v\) where \(v\) is the odd squarefree product of the primes of \(d\) outside \(2h\). Then \(t\le2h^3,\ (t,v)=1\). Choose \(\xi\) small enough that \(v\ge N^{b_0/2}\) for large \(N\). Expand \(R_t\) in additive characters modulo \(t\). Its Fourier coefficients are normalized Gauss sums at reduced frequencies, with absolute sum \(O(\sqrt t)\). Each mode just modulates input and output, so the squarefree maximal bound still applies, with the same partition. Summing over \(t\le2N^{3\xi}\) costs \(O(N^{9\xi/2})\). Choose \(\xi\) still smaller than required by the fixed squarefree saving. CRT gives \(R_q=R_t\chi_v\), proving (1).

The same proof allows the upper endpoint \(M N^{-\eta}\) in (1). Indeed, use (5) with \(k=1\) above \(\sqrt N\). The term \(Q/M\le N^{-\eta}\) can still be absorbed, and \(N/M\le N^\delta\) bounds the remaining term. All moduli are at most \(N\). In the extension to all denominators the squarefree part used in the small-\(h\) proof has only decreased. These results also hold for an arbitrary \(A\) of size \(M\ge N^s\) satisfying the same square-step progression cap \(2M(l/N)^s\) for lengths \(l\le N\), increasing absolute constants. No step of the proof requires exact optimality beyond those hypotheses.

## Consequences for the oscillation problem

Inside either colour the \(L^2(\mu)\) norm of a sum of these kernels over a list assigned separately at each source point is polynomially small, for lists of length \(\le N^\gamma\) with sufficiently small fixed \(\gamma>0\). Bounded complex coefficients depending on the source and the denominator are allowed. The destination version follows by adjunction. For a union of the two lists with common coefficients \(b_q,\ |b_q|\le1\), apply inclusion–exclusion as in the prime note. The intersection is bounded by Cauchy–Schwarz over denominators on the two gated input vectors and the single-denominator norm from (1).

In particular take any choices \(n(x)\le N^{s-\eta}\). On each colour the kernel of the number of roots of \(z^2=y-x\bmod n(x)\) can be replaced in operator norm, with power-saving error, by
\[
                        \sum_{q\mid n(x),\ q<N^{b_0}} R_q(y-x).             \tag{6}
\]
This follows from Möbius inversion and the divisor bound. If all prime factors of \(n(x)\) are \(\ge N^{b_0}\), only the constant 1 remains. In the latter case one can also count simultaneous nonzero local squares at these primes. Off the pairs with some such prime dividing \(y-x\), the root count is \(2^{\omega(n(x))}\) times their indicator. Dividing by this bounded factor, (6) with squarefree modulus \(\operatorname{rad}(n(x))\) and (2) give the following statement. For any two subsets \(X,Y\) of the same colour with sizes at least \(M N^{-o(1)}\), the proportion of pairs passing all the tests assigned at \(x\) is
\[
                           |X|^{-1}\sum_{x\in X}2^{-\omega(n(x))}
                                      +O(N^{-c'})
\]
for some fixed \(c'>0\). The possible nonunit pairs cost \(O(N^{-b_0\sigma+o(1)})\), using the bounded number of prime factors. This applies also to simultaneous unit square tests.

If the integer exponent oscillates, form the [ordered families](ordered-local-square-boxes-and-joint-rough-cancellation.md) separately on both colours. They still cover \(1-o(1)\) of the record. Choose \(s-\eta>1/2\). In the small-norm rough kernel one may delete any of the above point-dependent lists of **all** denominators \(\ge N^{b_0}\) inside the cutoff, with a power saving. This follows by the same block rescaling and assembly as in the prime note. The statement about assigned prime factors moreover counts positive differences passing additional local tests simultaneously with all the original ones, uniformly for every ordered pair of groups and every source assignment. The restrictions on the product and the minimum size of the new primes matter. There is no bound here on the sum over the full dense band or on tests with many small factors in (6). The growth exponent remains unresolved.
