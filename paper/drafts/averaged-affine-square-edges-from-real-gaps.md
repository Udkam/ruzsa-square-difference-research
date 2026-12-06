# Averaged affine square edges from real high gaps

Let \(I_N=[0,N)\cap\mathbb Z\). Take square-difference-free \(A,B\subset I_N\) of sizes \(S,T>0\). For an integer \(m\ge N\), let \(E_m\) count pairs at positive square distance in the injective image \(A+mB\). All these edges have distinct high labels. Suppose \(D(v)\ll (v/N)^\gamma D(N)\) for \(1\le v\le N\), with a common implied constant and \(\gamma>3/4\), as given by the [uniform amplification bound](nested-interval-amplification.md). Write \(r_B(h)=|\{b\in B:b+h\in B\}|\),
\[
 R_A(h)=\sum_{a,a'\in A}\rho_h(a'-a),\qquad
 \rho_h(d)=|\{r\bmod h:r^2\equiv d\bmod h\}|.
\]

## From integer edges to root counts and back

For \(1\le h<N\) and \(|d|<N\), the positive roots giving \(r^2=mh+d\) with \(N\le m\le16N\) lie in the interval \([\sqrt{Nh+d},\sqrt{16Nh+d}]\). Its length is between \((\sqrt{15}-\sqrt 2)\sqrt{Nh}\) and \(\sqrt{17}\sqrt{Nh}\). In particular it contains a full set of integer residues modulo \(h\). Conversely it contains at most \(1+\sqrt{17N/h}\) representatives of each residue. A root in the interval with the required residue gives exactly one coefficient \(m\), and distinct positive roots give distinct \(m\). Thus
\[
 \sum_{h=1}^{N-1}r_B(h)R_A(h)
 \ \le\ \sum_{m=N}^{16N}E_m
 \ \ll\ \sum_{h=1}^{N-1}r_B(h)\sqrt{N/h}\,R_A(h).               \tag{1}
\]
This includes \(a=a'\), and only orders by the high label.

The prime-power root formula gives
\[
 \rho_h(d)\le 2^{\omega(h)+1}\sum_{\substack{k^2\mid h\\k^2\mid d}} k.
\]
Indeed, at each prime power \(p^e\mid h\), a zero residue has \(p^{\lfloor e/2\rfloor}\) roots, and a nonzero residue with even valuation \(2j<e\) has at most \(2p^j\) roots at an odd prime and \(4p^j\) at \(2\). The product of the valuation factors is one of the terms in the divisor sum. A residue class of \(A\bmod k^2\) has at most \(D(\lceil N/k^2\rceil)\) points by dividing through by the square. It follows that
\[
 R_A(h)\le 2^{\omega(h)+1}S
                  \sum_{k^2\mid h} kD(\lceil N/k^2\rceil)
             \ll S D(N)N^{o(1)},                                  \tag{2}
\]
uniformly in \(h<N\), using \(2\gamma>1\). For the high factor, \(\sum_{h\le H}r_B(h)\le T D(H)\) for integer \(H\), since the right-hand neighbours of each \(b\) lie in an interval of \(H\) integers. Splitting \(h\) into geometric bands and using \(\gamma>1/2\) gives \(\sum_h r_B(h)\sqrt{N/h}\ll T D(N)\). In particular if both seeds have size at least \(D(N)N^{-o(1)}\), (1) and (2) give
\[
        \frac1{15N+1}\sum_{m=N}^{16N}E_m
                   \le (ST)^2 N^{-1+o(1)}.                         \tag{3}
\]

## When a high gap contributes at the mean scale

Write \(h=h_+u\), where \(h_+\) is the product of the primes \(p\equiv1\bmod4\) occurring to exponent exactly one in \(h\). Then \((h_+,u)=1\). Fix functions \(L,Z\ge1\) with \(L,Z=N^{o(1)}\) and suppose \(S\ge D(N)/L\). Uniformly for every \(h<N\) with \(u\le Z\),
\[
                   R_A(h)\ \ge\ S^2 N^{-o(1)}.                    \tag{4}
\]
Here and in (3) the subpower factors can be taken uniformly in the seeds at each \(N\).

To prove (4), for each \(p\mid h_+\) use the positive semidefinite Paley kernel \(K_p(0)=1\), \(K_p(d)=2/(1+\sqrt p)\) on nonzero squares, and zero otherwise. Its constant eigenvalue is \(\sqrt p\), and its other eigenvalues are nonnegative by the quadratic Gauss sum. The [tensor kernel calculation](truncated-square-positive-kernels.md) gives for \(K=\prod_{p\mid h_+}K_p\)
\[
 \sum_{\substack{a,a'\in A\\ u\mid a'-a}}K(a'-a)
             \ \ge\ \frac{S^2}{u\sqrt{h_+}},                         \tag{5}
\]
by using the constant frequency in each residue class modulo \(u\) and applying Cauchy–Schwarz across classes. The empty product \(h_+=1\) gives the same formula.

For \(g=\gcd(d,h_+)\), the pointwise comparison is \(K(d)\le\rho_{h_+}(d)\sqrt{g/h_+}\), including \(d=0\). The contribution to (5) from \(g>G\) is at most
\[
 \frac{2^{\omega(h_+)}}{\sqrt{h_+}}
    \sum_{\substack{g\mid h_+\\ g>G}}\sqrt g\,
              |\{(a,a')\in A^2:g\mid a'-a\}|.
\]
For \(g\le\sqrt N\), every class modulo \(g\) splits into \(g\) classes modulo \(g^2\), so its occupancy is at most \(gD(\lceil N/g^2\rceil)\). For \(g>\sqrt N\), it is at most \(\lceil N/g\rceil\). In both ranges the occupancy times \(\sqrt g\) is \(\ll D(N)g^{-\delta}\), where \(\delta=2\gamma-3/2>0\). In the second range this uses \(D(N)\gg N^\gamma\) and \(N^{1-\gamma}\le g^{2-2\gamma}\). The tail is therefore at most
\[
        O\!\left(SD(N) h_+^{-1/2}
             2^{\omega(h_+)}\tau(h_+)G^{-\delta}\right).
\]
Choose \(G=N^{o(1)}\) so that \(G^\delta\) is at least a sufficiently large constant times \(LZ\max_{v\le N}2^{\omega(v)}\tau(v)\). The tail is at most half the lower bound in (5). On the remaining terms \(u\mid d\) allows the zero root modulo \(u\), so \(\rho_h(d)\ge\rho_{h_+}(d)\) by the Chinese remainder theorem. Consequently \(R_A(h)\ge S^2/(2u\sqrt G)\), as required.

It follows from (1) that if \(B\) supplies \(T^2N^{-o(1)}\) pairs with \(h/h_+\le Z\), the mean in (3) also has a lower bound \((ST)^2N^{-1-o(1)}\). This captures actual integer edges for a balanced range of coefficients. It leaves two different questions for retention. Even a large mean does not control the best coefficient, and deletion costs depend on the overlap of endpoints. The estimates do not establish the specified high-gap supply for arbitrary near-extremal \(B\).

The [Lean arithmetic lemma](../../MathlibResearch/AffineSquareStepMenu.lean) checks existence and uniqueness of the coefficient from the congruence and the affine range. Separate finite checks at widths 29, 70, and 132 compared direct square tests with root enumeration for 557 signed low-gap and high-gap combinations, counting 25,974 edge occurrences with their true multiplicities. Numerical checks of the Paley kernel inequality used 19 high gaps, including \(h=65\) and \(130\).
