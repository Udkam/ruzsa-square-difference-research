# Joint residue entropy at interval capacity records

Write \(I_N=\{0,\ldots,N-1\}\), let \(D(N)\) be the greatest size of an integer subset of \(I_N\) avoiding positive square differences, and put \(b=\limsup_N\log D(N)/\log N\). All logarithms are natural. The random integer throughout is one uniform point \(X\) of one specified set \(A\). The random prime sets used to define the measurements are sampled independently of this point.

## Entropy at genuine records

Suppose \(N\to\infty\), \(|A|=D(N)=M=N^{\beta+o(1)}\), and there is a number \(\sigma\in[0,1]\) such that

\[
 D(L)\le M(L/N)^\sigma\qquad(1\le L\le N). \tag{1}
\]

Fix \(0<\kappa<1\). Take an integer \(r\ge1\), fixed or varying with \(r=o(\log N/\log\log N)\), and set \(P=N^{\kappa/(2r)}\). Choose \(S\) uniformly among the \(r\)-subsets of the primes in \([P,2P]\). Put \(Q_T=\prod_{p\in T}p^2\) for \(T\subseteq S\). Uniformly in the choice of \(S\), \(\log Q_S=(\kappa+o(1))\log N\). For a discrete law \(p\), write \(H_2(p)=-\log\sum p_i^2\) for collision entropy and \(H(p)=-\sum p_i\log p_i\) for Shannon entropy. Define

\[
 \lambda=\max\left\{\frac{(1-\sigma)(1-\beta)}{3/2-\sigma},\ \frac{3\kappa}{2}-\beta\right\}.
\]

Then with probability tending to one over \(S\), uniformly for each prescribed maximizing set satisfying these assumptions,

\[
 \frac{H(X\bmod Q_S)}{\log Q_S}\ \ge\
 \frac{H_2(X\bmod Q_S)}{\log Q_S}\ \ge\
 1-\lambda/\kappa-o(1). \tag{2}
\]

For fixed \(\sigma<b\), one can choose records in (1) with \(\beta=b\). Indeed maximize \(D(L)/L^\sigma\) up to successively chosen upper peaks. The maximizing widths tend to infinity and have logarithmic exponent tending to \(b\), by comparison with the upper peaks. A diagonal choice lets \(\sigma\uparrow b\). If \(3/4<b<1\), the square-root choice \(\kappa=1/2\) gives entropy ratio at least

\[
 1-\frac{4(1-b)^2}{3-2b}-o(1)>b-o(1). \tag{3}
\]

Optimizing the right side of (2) over \(\kappa\) gives \(\kappa_*=2(2-b)/(3(3-2b))\) and ratio at least \(1-3(1-b)^2/(2-b)-o(1)\). Both lower bounds increase with \(b\). The project's [verified all-scale construction](monotone-time-changes-for-joint-prime-alphabets.md) gives \(b\ge0.7580764250805\), yielding bounds \(0.84222898939\) and \(0.85862169633\) respectively. The optimum modulus exponent depends on the true \(b\). Typical joint cuts spend **more** entropy per unit log scale than the record exponent. The quantifier permits an arbitrary fixed choice of a maximizing set at each width. It does not assert one good prime set works simultaneously for all choices of the maximizer.

## Orthogonal decomposition and proof

On \(G_S=\prod_{p\in S}\mathbb Z/p^2\mathbb Z\), use uniform probability as reference measure. Write \(f_T(y)=Q_T\Pr(X\bmod Q_T=y)\), lifted cylindrically to \(G_S\), and \(f_\emptyset=1\). Define

\[
 u_T=\sum_{V\subseteq T}(-1)^{|T|-|V|}f_V,\qquad E_T=\|u_T\|_2^2.
\]

Conditional expectations over any one coordinate in \(T\) annihilate \(u_T\). Hence the \(u_T\) are orthogonal and \(f_S=\sum_{T\subseteq S}u_T\). Equivalently, write \(F(\alpha)=M^{-1}\sum_{x\in A}e^{2\pi i x\alpha}\). Then \(E_T\) sums \(|F(a/d)|^2\) over reduced fractions in \([0,1)\) whose denominator divides \(Q_T\) and has **exactly** the prime support \(T\). Both exponents one and two are included for each prime. In particular \(E_\emptyset=1\).

Let \(J\) be the number of primes in \([P,2P]\). For each \(1\le t\le r\),

\[
 \mathbb E_S\sum_{T\subseteq S,\ |T|=t} E_T
 \le \frac{\binom rt}{\binom Jt}\frac{(2P)^{4t}+4\pi N}{M}. \tag{4}
\]

Indeed the inclusion probability of a fixed support is \(\binom rt/\binom Jt\). Across all \(t\)-element supports the reduced fractions are distinct, with denominators at most \((2P)^{2t}\). Their circular separation is at least \(\Delta=(2P)^{-4t}\). Center disjoint arcs of length \(\Delta\) at them. Summing the fundamental theorem of calculus on these arcs bounds the sum of squared evaluations of \(F\) by \(\Delta^{-1}\int|F|^2+\int|(|F|^2)'|\). The second term is at most \(2\|F\|_2\|F'\|_2\le4\pi N/M\), and \(\int|F|^2=1/M\).

Put \(v=t/r\). The prime number theorem gives \(J\gg P/\log P\). Since \((r\log P)^r=N^{o(1)}\), (4) is at most

\[
 N^{1-\beta-\kappa v/2+o(1)}+N^{-\beta+3\kappa v/2+o(1)}. \tag{5}
\]

All errors here are uniform for \(1\le t\le r\). Independently, division by the square \(Q_T\) preserves absence of square differences in each residue class, whose ambient length is at most \(\lceil N/Q_T\rceil\). Hypothesis (1) gives

\[
 E_T\le\|f_T\|_2^2\le\|f_T\|_\infty\le Q_T^{1-\sigma}(1+Q_T/N)^\sigma.
\]

Summing over \(\binom rt=N^{o(1)}\) choices costs only \(N^{o(1)}\). Thus the expected energy of order \(t\) also has bound \(N^{\kappa(1-\sigma)v+o(1)}\). For \(v\ge0\), the minimum of \(\kappa(1-\sigma)v\) and \(1-\beta-\kappa v/2\) is at most their crossing value \((1-\sigma)(1-\beta)/(3/2-\sigma)\). The second exponent of (5) is at most \(3\kappa/2-\beta\). Adding the orders gives \(\mathbb E_S\|f_S\|_2^2\le N^{\lambda+o(1)}\). Markov's inequality, for example at \(\log N\) times this upper bound, proves (2) since \(H_2(X\bmod Q_S)=\log Q_S-\log\|f_S\|_2^2\). Jensen gives \(H\ge H_2\).

In fact a point may choose its joint modulus after inspecting its entire value. Fix a list of \(m\le N^\eta\) tuples, each marginally sampled uniformly before observing \(X\), and allow any assignment \(x\mapsto i(x)\) from points to list positions. For the tagged output \(C=(i(X),X\bmod Q_{S_{i(X)}})\), the event \(C=(i,y)\) is contained in \(X\bmod Q_{S_i}=y\). Squaring and summing these probabilities bounds the collision probability of \(C\) by the sum of the \(m\) ordinary collision probabilities. The preceding proof and \(Q_{S_i}\ge N^\kappa\) show that the expectation of this last sum is at most \(N^{-\kappa+\lambda+\eta+o(1)}\). Thus, simultaneously for every assignment on menus of probability tending to one,

\[
 H(C)\ge H_2(C)\ge (\kappa-\lambda-\eta-o(1))\log N. \tag{5a}
\]

In particular, at a diagonal upper record, if \(\eta<\kappa(1-b)-\lambda\), even point-dependent selection on such a menu spends strictly more entropy than \(b\,\mathbb E\log Q_{S_{i(X)}}\) at leading order. The count applies to ordinary random menus. A list constructed from specially chosen rare tuples is a separate possibility.

## Two primes give a vanishing absolute entropy deficit

For \(r=2\), \(\kappa=1/2\), the preceding bounds admit a substantial strengthening. For **every** prescribed \(A\subseteq I_N\) of size \(N^{\beta+o(1)}\), \(\beta>3/4\), the true law modulo \((pq)^2\) approaches the uniform law on that whole group, on average in total variation by a negative power of \(N\). Here \(p,q\) are a uniformly sampled distinct pair of primes from \([N^{1/8},2N^{1/8}]\). In particular the mean *absolute* Shannon entropy deficit tends to zero. This assertion makes no analogous claim of an absolute collision-entropy deficit at every modulus.

For a prime \(p\), let \(d_p\) be the total variation of \(X\bmod p^2\) from uniform. Choose an indicator attaining its positive discrepancy and subtract its uniform mean to form \(v_p\). Then \(\|v_p\|_\infty\le1\), its uniform mean is zero and \(\mathbb E_A v_p=d_p\). Put \(Y=J^{-1}\sum_p v_p(X\bmod p^2)\). For distinct \(p,q\), the product \(v_pv_q\) is supported in the exact two-coordinate interaction. Consequently \(|\mathbb E_A v_pv_q|=|\int u_{\{p,q\}}v_pv_q|\le\sqrt{E_{\{p,q\}}}\). With \(\epsilon=\beta-3/4\), (5) at \(t=r=2\) gives

\[
 \left(J^{-1}\sum_p d_p\right)^2\le\mathbb E_A Y^2
 \le J^{-1}+\mathbb E_{p\ne q}\sqrt{E_{\{p,q\}}}
 \le N^{-1/8+o(1)}+N^{-\epsilon/2+o(1)}. \tag{5b}
\]

Since \(f_{pq}-1=(f_p-1)+(f_q-1)+u_{\{p,q\}}\), the joint total variation is at most \(d_p+d_q+\sqrt{E_{\{p,q\}}}/2\). Its mean is at most \(N^{-c+o(1)}\), with \(c=\min(1/16,\epsilon/4)>0\). Entropy continuity gives the absolute Shannon claim. For a menu of up to \(N^\eta\) such pairs, \(\eta<c\), the expected sum of the joint total variations still tends to zero by a negative power. The adaptive terminal-residue decision procedures described below consequently have transcript probabilities obtained to vanishing total variation by substituting ordinary uniform residues at every terminal candidate. Uniform substitution on different terminal moduli is consistent for such procedures, since all residues are realized by a single uniform coordinate modulo their least common multiple. If the procedure reveals its full terminal residue and item, its conditional-on-the-menu entropy is \(\mathbb E\log Q_{S_{i(X)}}+o(1)\) on typical menus: in the uniform reference law each realized terminal outcome \((i,y)\) has probability exactly \(1/Q_{S_i}\), and \(\log Q_{S_i}=O(\log N)\). An arbitrary code whose choice depends on unqueried point information retains the separate collision bound (5a).

Even a private choice \(i(X)\) based on the whole point satisfies \(H(C)\ge\mathbb E\log Q_{S_{i(X)}}-o(1)\) on such typical small menus. To see this, write \(w_{iy}=\Pr(C=(i,y))\le\Pr(X\bmod Q_{S_i}=y)\). Then \(\sum_{iy}(w_{iy}-1/Q_{S_i})_+\) is at most the sum of the individual total variations. For \(w\ge u=1/Q_{S_i}\), integrating the derivative of \(v\log(v/u)\) from \(u\) to \(w\) gives \(w\log(w/u)\le(1+\log Q_{S_i})(w-u)\). Summation bounds the possible positive tagged entropy deficit by \((1+\log\max_i Q_{S_i})\sum_i d_{S_i}=o(1)\). Here \(d_{S_i}\) denotes the joint total variation at candidate \(i\). This is a lower bound; additional randomness or a privately chosen tag can increase the entropy above the expected log modulus.

The same two-prime argument works for every fixed \(2(1-\beta)<\kappa<2\beta/3\) with \(p,q\in[N^{\kappa/4},2N^{\kappa/4}]\). In (5) the full-support energy has mean at most \(N^{-\epsilon_\kappa+o(1)}\), where \(\epsilon_\kappa=\min(\beta+\kappa/2-1,\beta-3\kappa/2)>0\). The resulting mean total variation exponent is \(c_\kappa=\min(\kappa/8,\epsilon_\kappa/4)\).

## Recovering a joint law from proper submoduli

Now set \(\kappa=1/2\). No capacity or record assumption is needed here. Let \(A\subseteq I_N\) have \(M=N^{\beta+o(1)}\), \(\beta>3/4\). Fix \(4(1-\beta)<\theta<1\), put \(k=\lceil\theta r\rceil-1\), and write \(e_S=\sum_{T\subseteq S,\ |T|>k}E_T\). Formula (5) gives

\[
 \mathbb E_S e_S\le N^{-\delta+o(1)},\qquad
 \delta=\min\{\theta/4-(1-\beta),\ \beta-3/4\}>0. \tag{6}
\]

Given just the marginal laws on all submoduli of at most \(k\) primes, form \(g_S=\sum_{|T|\le k}u_T\). This sums to one under uniform measure, but it can take negative values. A genuine probability density is \(\widehat f_S=(g_S)_+/\int(g_S)_+\). Orthogonality gives \(\|f_S-g_S\|_2^2=e_S\). Clipping at zero cannot increase the pointwise error against the nonnegative \(f_S\). Normalizing costs at most the preceding \(L^1\) error again, hence the total variation distance between the actual and reconstructed laws is at most \(\sqrt{e_S}\). In particular its mean is \(N^{-\delta/2+o(1)}\). Coupling the two finite laws with disagreement probability equal to their total variation shows that their entropies differ by at most \(h(\varepsilon)+\varepsilon\log Q_S\), where \(\varepsilon\) is their actual total variation and \(h\) is binary entropy. Their average absolute entropy difference tends to zero.

This remains valid for a menu of \(m\le N^\eta\) full tuples, each marginally sampled uniformly, with \(\eta<\delta/2\). No independence between menu items is required. Consider any deterministic procedure observing congruences of \(X\) and terminating at an item \(S\) in the menu. Require that each earlier query on that path divide the terminal \(Q_S\), and report the item and terminal residue. For each item, the residues that take that terminal path are specified by that residue alone. Consequently the sum of the absolute errors over all terminal outcomes, using \(\widehat f_S\) on each item's terminal events, is at most twice the sum of the individual total variations. If the predicted mass is positive, renormalization adds at most the same absolute error. This yields one bound for every decision procedure on the realized menu. The expected sum of the individual variations is at most \(N^{\eta-\delta/2+o(1)}\), hence on menus of probability tending to one the transcript laws are within a negative power in total variation and \(o(1)\) in entropy. The terminal alphabet has at most \(m\max_S Q_S\) symbols. Independent public randomness is allowed by conditioning on the seed. Measurements carrying extra point information beyond the terminal residue require separate accounting.

## Retaining a joint entropy deficit in a shorter, point-dependent code

For the same \(S,k\) write \(K_S=\log Q_S-H(X\bmod Q_S)\). There is a choice \(T(X)\subseteq S\), \(|T(X)|\le k\), such that the actual tagged output \(C=(T(X),X\bmod Q_{T(X)})\) obeys

\[
 \mathbb E\log Q_{T(X)}-H(C)
 \ \ge K_S-r\log 6-\log2-2\sqrt{e_S}\log Q_S. \tag{7}
\]

For each residue vector choose \(T\) maximizing \(f_T(x_T)\) among \(|T|\le k\), with fixed tie breaking. The empty subset ensures the maximum is at least one. The expansion of \(g_S\) has absolute coefficient sum at most \(\sum_{T\subseteq S}2^{|T|}=3^r\), so \(|g_S(x)|\le3^r\max f_T(x_T)\). Under the true law, \(f_S>2|g_S|\) has mass at most \(2\int|f_S-g_S|\le2\sqrt{e_S}\). Off this exceptional set, \(\log f_S\le\log 2+r\log3+\log f_{T(X)}(X_T)\). On it use \(\log f_S\le\log Q_S\) and \(\log f_{T(X)}(X_T)\ge0\). Since \(K_S=\mathbb E\log f_S\), this compares the full deficit to the expected selected log-density. Finally the comparison probability on pairs \((T,y)\) given by \(2^{-r}\Pr(X\bmod Q_T=y)\), for all \(T\subseteq S\), bounds the actual output entropy by its cross entropy. This adds at most \(r\log2\) and proves (7).

Here \(\mathbb E\log Q_{T(X)}\le(\theta+o(1))\log Q_S\). A macroscopic joint deficit on a tuple with small high-order tail thus has almost the same absolute size in a shorter code, including the cost of communicating the chosen subset. Computing its tag may inspect the full point. Its leaves still lie in true square fibres, so they satisfy the capacity inequality

\[
 \log M\le H(C)+\mathbb E\log D(\lceil N/Q_{T(X)}\rceil)
\]

whenever \(A\) avoids square differences. This implication does not require online residue queries or full residue classes at every leaf. The analysis provides neither an exceptional cheap tuple at every peak nor a low-entropy leaf code on every record. The relation between the lower and upper growth exponents of \(D\) remains open.

## Finite arithmetic check

In \(I_{73}\) use the exact twenty-point maximizer \(A=\{0,2\}+5\{0,1,2,3,4\}+\{0,50\}\) from the [finite enumeration](ranked-type-homogenization.md). For each \(V\) form counts \(n_{V,y}=\#\{x\in A:x\equiv y\pmod{Q_V}\}\). The exact expression \(E_T=\sum_{V\subseteq T}(-1)^{|T|-|V|}Q_V\sum_y n_{V,y}^2/400\) was checked against direct evaluation of \(\int(f_S-g_S)^2\). Total variation below is for the clipped and normalized reconstruction.

| Prime set \(S\) | Maximal retained support \(k\) | \(Q_S\) | Tail \(e_S\) | Negative entries of \(g_S\) | Total variation |
|---|---:|---:|---:|---:|---:|
| \(2,3\) | 1 | 36 | \(181/200\) | 0 | \(13/30\) |
| \(2,5\) | 1 | 100 | \(123/50\) | 30 | \(138/265\) |
| \(2,3,5\) | 2 | 900 | \(6069/200\) | 391 | \(3957/4934\) |

At this width \([73^{1/8},2\cdot73^{1/8}]\) contains exactly the primes 2 and 3. In (5b) the maximizing indicator sets for the single-prime discrepancies are \(\{0,2\}\bmod4\) and \(\{2,7\}\bmod9\), giving \(d_2=1/10\), \(d_3=7/90\), \(\mathbb E_A(v_2v_3)=1/36\), and \(\mathbb E_A Y^2=169/1296\). The total variation of the actual joint law from uniform is \(17/36\). The table separately checks the reconstruction identities and shows concretely why clipping is needed. The tail energies are large, as is permitted at these widths and choices of moduli.
