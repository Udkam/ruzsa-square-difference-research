# Multi-root matchings and divisor-layer losses for affine products

Write \(D(V)\) for the square-difference-free capacity of \(I_V=[0,V)\cap\mathbb Z\), and set
\[
 T_V=\max_{1\le n\le V^2}\tau(n),\qquad
 H_V=\exp\!\left(\frac{\log V}{\log\log V}\right).
\]
Both are \(V^{o(1)}\). A single modular square edge can have many actual square roots in an asymmetric product. The following construction takes advantage of those roots on one near-exact high input. The matching counts are for disjoint high pairs, not simply the number of roots.

**Theorem.** Fix \(\varepsilon>0\) and let \(E\subset I_V\) be any exact extremizer. There is one legal \(B\subset I_V\) with \(|B\triangle E|=O(D(V)/H_V)\) such that, for every square \(4\le m\le V^{1/2-\varepsilon}\) and every signed nonzero \(d\) with \(|d|<m\) that is square modulo \(m\), there are
\[
       \gg \frac{\sqrt V\,\rho_m(d)^2}{mH_V T_V}              \tag{1}
\]
disjoint pairs \(b_-<b_+\) in \(B\) such that \(d+m(b_+-b_-)\) is a positive square, where \(\rho_m(d)\) is the number of roots of \(d\) modulo \(m\). The high differences may vary among the matched pairs. The estimates hold as \(V\to\infty\), at fixed \(\varepsilon\).

## Divisor control and a balanced assignment of candidate endpoints

Fix \((m,d)\) and take all roots \(r\) of \(d\) modulo \(m\) in
\[
       [\sqrt{mV}/8,\sqrt{mV}/4].
\]
There are \(K\asymp \rho_m(d)\sqrt{V/m}\) of them. They give \(K\) distinct integers \(e_r=(r^2-d)/m\) between 1 and \(V/2\). These integers are nonsquare. Indeed \(r>m\) for sufficiently large \(V\) in this range, and distinct squares \(r^2,(qs)^2\) with \(q^2=m\) cannot differ by the nonzero \(d\) of absolute value less than \(m\). Compare the [single short-root lemma](short-root-rigidity-for-adaptive-affine-products.md).

The bound \(K\le V^{1/2+o(1)}\) follows from \(\rho_m(d)\le 2^{\omega(m)+1}\sqrt m\). For a prime power \(p^f\), the zero residue has \(p^{\lfloor f/2\rfloor}\) roots. A nonzero residue with even valuation \(2j<f\) has at most \(2p^j\) roots for odd \(p\) and at most \(4p^j\) for \(p=2\), by the unit root count after removing the common squared factor. Odd valuation is impossible. The Chinese remainder theorem gives the bound.

Take the greater half of the old set \(E\) in either \([0,V/2)\) or \([V/2,V)\), with all half boundaries interpreted integrally. Write \(S\) for its cardinality, so \(S\ge D(V)/2\). For each old point \(x\) in this half, every \(x+e_r\) in the left case or \(x-e_r\) in the right case is a candidate endpoint in \(I_V\). Each old point has \(K\) distinct candidates. Two different old points share at most \(T_V\) candidates, since a shared endpoint gives
\[
                  r^2-(r')^2=\pm m(x-x')
\]
with nonzero right-hand side. Factoring the difference of squares shows that there are at most \(\tau(m|x-x'|)\) possible ordered pairs of positive roots. Thus the distinct candidate endpoints of any subset of at least \(S/2\) old points number at least
\[
   \frac{(S'K)^2}{S'K+S'(S'-1)T_V}
                  \gg K^2/T_V \qquad (S'\ge S/2).            \tag{2}
\]
Here \(K=o(S)\) follows from the uniform growth lower bound \(D(V)\gg V^\gamma\) for some fixed \(\gamma>1/2\). [Uniform amplification](nested-interval-amplification.md)

Assign distinct candidate positions to old anchors, with a maximum of
\[
                   L=\left\lceil K^2/(S T_V)\right\rceil
\]
positions per old point. A maximal assignment has \(\gg K^2/T_V\) positions. If it has at least \(SL/2\), this is immediate. Otherwise at least \(S/2\) anchors have not used their quota, and every candidate of these anchors must already have been assigned. Use (2). Trim the assigned positions to a set \(Y\) with \(|Y|\asymp K^2/T_V\), retaining its assigned anchor \(x(y)\) at every position. The uniform estimates on \(K,S\) give \(L=o(\sqrt V)\).

## One perturbation works for all the root bundles

Mark each integer in \(I_V\) independently with probability \(p=(H_V\sqrt V)^{-1}\). Define \(B\) by deleting from \(E\) all points at positive square distance from a mark and adjoining all marks with no other mark at positive square distance. This makes \(B\) genuinely legal. The expected old deletions are \(O(p\sqrt V D(V))\), and the expected number of new points is at most \(pV\). Thus \(\mathbb E|B\triangle E|\ll D(V)/H_V\).

For a fixed bundle, a mark at \(y\in Y\) will certify the pair \(\{y,x(y)\}\) provided it is unblocked. Let a potential marking position \(z\ne y\) block \(y\) if it is at positive square distance from \(y\) or \(x(y)\). Also allow blocking if \(z\in Y\) and the assigned pairs at \(y,z\) have a common point. Each \(y\in Y\) has \(O(\sqrt V+L)=O(\sqrt V)\) potential blockers. Each \(z\) blocks at most \(\Delta=O((L+1)\sqrt V)\) positions in \(Y\), by the load cap. A pair certified by an unblocked mark lies in \(B\). Different unblocked marked positions certify disjoint pairs.

Here is the simultaneous probability bound. Independently give each mark colour red or blue, with equal probabilities. If more than \(p|Y|/4\) marked positions in \(Y\) are blocked by other marks, fix one marked blocker for each. Conditional on the uncoloured marks, the expected number of red victims of their chosen blue blockers is one fourth of the number blocked. Since this count never exceeds the number blocked, with probability at least \(1/7\) it is at least one eighth of that number. In particular it would exceed \(p|Y|/32\).

Reveal the blue marks first. Let \(W\) be the sum over blue positions of their number of potential victims in \(Y\). Each summand is at most \(\Delta\), the blue indicators are independent, and \(\mathbb EW=O(p\sqrt V |Y|)=O(|Y|/H_V)\). The exponential Markov bound with the exponent divided by \(\Delta\) gives
\[
        \Pr\bigl(W>|Y|/256\bigr)\le \exp(-c|Y|/\Delta)
\]
for a fixed \(c>0\) and large \(V\). On the complementary event, at most \(|Y|/256\) candidate positions have blue blockers. Conditionally on all blue marks, the remaining positions are independently red with probability \(p/(2-p)\le p\). A binomial tail bound shows that more than \(p|Y|/32\) red victims occur with probability at most \(\exp(-c'p|Y|)\). Together with the conditional recolouring argument, the probability of more than \(p|Y|/4\) blocked marked positions has the same bounds up to a constant factor. An ordinary binomial bound also gives at least \(p|Y|/2\) marked positions in \(Y\) outside probability \(\exp(-c''p|Y|)\).

We have \(p|Y|\asymp \sqrt V\,\rho_m(d)^2/(mH_V T_V)\), bounded below by a positive power of \(V\) in the stated range. Moreover
\[
 \frac{|Y|}{\Delta}\gg
    \min\!\left\{\frac{S}{\sqrt V},\,\frac{K^2}{T_V\sqrt V}\right\}
\]
is a positive power as well. There are at most \(O(V^2)\) root bundles \((m,d)\). The union bound therefore gives a probability tending to one that every bundle certifies at least \(p|Y|/4\) pairs. Together with Markov's inequality for \(|B\triangle E|\), this proves (1).

## Consequences for true capacities and nested square divisors

Let \(A\subset I_U\) be legal, fix \(U\le q^2=m\le CU\), and allow thinning of the image of \((a,b)\mapsto a+mb\) on \(A\times B\). Write \(\ell_a\) for the number of deleted points from the row at \(a\). For an integer \(g\mid q\) with \(4\le m_g=(q/g)^2\le V^{1/2-\varepsilon}\), partition \(A\) into the actual residue fibres \(A_c=A\cap(c+g^2\mathbb Z)\). Within a fibre, divide its low differences and the square-step coefficient by \(g^2\). The result is a genuine affine product with step \(m_g\), and its low differences have absolute value less than \(m_g\).

In particular, when \(m\) itself is in range, a low modular edge of signed difference \(d\) forces \(\ell_x+\ell_{x'}\gg \sqrt V\,\rho_m(d)^2/(mH_VT_V)\). Thus any fractional matching on the low graph, with nonnegative weights and total weight at each vertex at most one, gives a lower bound on the global deletion count by its weighted sum of these edge requirements. This retains the effect of different root multiplicities.

For a difference \(d=g^2d'\) in one of the fibres, the root counts satisfy \(\rho_m(d)=g\rho_{m_g}(d')\). Indeed \(g^2\mid r^2\) forces \(g\mid r\), and after dividing out \(g^2\) each root class modulo \(m_g\) has \(g\) lifts modulo \(m/g\). The normalized argument also works when only \(m_g\) is in the range of (1).

Let \(G(m_g)=\inf_{\ell\ge1}D(m_g\ell)/D(\ell)\), and let \(R_g\) be any integer less than a sufficiently small constant times \(\sqrt V/(m_g H_V T_V)\). By the [true-capacity row obstruction](short-root-rigidity-for-adaptive-affine-products.md), each fibre has at most \(G(m_g)\) rows that have fewer than \(R_g/2\) deletions. Consequently
\[
\boxed{\quad
  \#\{a\in A:\ell_a\ge R_g/2\}\ \ge\
          \sum_{c\bmod g^2}(|A_c|-G(m_g))_+ .\quad}           \tag{3}
\]
This applies to every available divisor of the chosen \(q\), with the same \(B\), even if \(q\) is selected after seeing the inputs. To combine several such bounds, put their distinct integer thresholds \(\lceil R_g/2\rceil\) in increasing order \(t_1<\cdots<t_j\), with \(t_0=0\). If \(N_i\) is the largest right-hand side in (3) at threshold \(t_i\), the total deletion count is at least \(\sum_i(t_i-t_{i-1})N_i\). This follows by summing the row-tail counts over integer thresholds.

For \(g=1\), the per-row threshold improves the one-difference \(D(V)/(H_V\sqrt V)\) as soon as \(V/(mD(V)T_V)\) tends to infinity. A nontrivial divisor then increases the threshold by \(g^2\), subject to the actual fibre caps on the right of (3). For example, if \(a=\liminf\log_nD(n)<b=\limsup\log_nD(n)\), along low peaks with \(D(U)=U^{b-o(1)}\) one has
\[
 \sum_c(|A_c|-G(m_g))_+
          \ \ge D(U)-g^2 (m/g^2)^a=(1-o(1))D(U)
\]
for an exact low input and any \(g^2=U^{\theta+o(1)}\) with \(\theta<(b-a)/(1-a)\). Such a divisor gives the full \(g^2\) gain without losing the order of the number of charged rows. This remains an absolute deletion bound and does not give a fixed relative loss on the full Cartesian image.

[Integer verification](../../work/check_multi_root_matches.py) enumerates 248 roots across all their residue classes in 12 signed fixtures, checks 2,932 difference-of-squares codegrees and verifies 166 disjoint surviving pairs on the actual integer supports.
