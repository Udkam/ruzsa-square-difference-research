# Three-point perturbations of a square difference

Write \(a,b\) for the lower and upper logarithmic exponents of \(D\). Fix a finite set \(S\) of primes containing 2, and put \(P=\prod_{p\in S}p\). Write \(\tau_S\le a\) for the [local avoidance exponent](finite-prime-square-difference-exponents.md). We give a sufficient condition for \(a=b\) using additional forbidden **integer** equations among points of a single set. No passage from ordinary square avoidance to this condition is known here.

## Statement

For each \(N\) let \(W=W_N=N^{o(1)}\) be a multiple of \(2P\) supported on \(S\). Take \(0<\xi=\xi_N\le1/4\), with \(1/\xi=N^{o(1)}\). For a set \(A\subset[1,N]\cap\mathbb Z\) consider distinct points \(x<z<y\) and put \(d=y-x,\ h=z-x\). The additional forbidden pattern is
\[
\begin{gathered}
  1<d/h<1+\xi,\qquad v_p(d)=v_p(h)\quad(p\in S),\\
  U^2 d-V^2 h=R^2,\qquad (U,V)=1,\quad W\mid V,\quad
  1+\xi/2<U/V<1+\xi,\quad 1\le U,V\le N^{3/4},\quad R\in\mathbb Z_{>0}.
\end{gathered}                                                          \tag{1}
\]
Let \(J_S(N)\) be the maximum size of an ordinary square-difference-free set avoiding (1). Then
\[
 \tau_S\le\liminf\log_N J_S(N)\le\limsup\log_N J_S(N)
                   \le\max(3/4,\tau_S).                                 \tag{2}
\]
Thus this strengthened problem has growth exponent \(\tau_S\) whenever \(\tau_S\ge3/4\). The upper bound applies even without ordinary square avoidance. In particular if some sequence of ordinary upper peaks has subsets of relative size \(N^{-o(1)}\) avoiding (1) for one fixed \(S\), then \(a=b\), since \(b>3/4\) by [Krachun](https://arxiv.org/abs/2608.01325).

For the lower bound, at \(p\in S\) the expression \(1-(V/U)^2(h/d)\) is a unit square in \(\mathbb Q_p\), by the identical valuations and \(2P\mid V\). In particular it is \(1\bmod8\) at 2. Hence (1) forces \(d\) to be a square at every prime of \(S\). All sets counted by \(F_S(N)\) in the local avoidance theorem are eligible for \(J_S(N)\).

## A capped subset and small factors of its gaps

Suppose \(\max(3/4,\tau_S)<s<t<1\) and \(|A|\ge N^t\). As in the [corner theorem](three-quarter-threshold-for-uniform-square-projections.md), maximize occupancy divided by length to power \(s\) on all square-step progressions. Take the occupied positions in divided coordinates on the resulting progression of length \(n\ge N^{(t-s)/(1-s)}\). Their count is \(M\ge n^s\). Their uniform measure \(\mu\) gives at most \((l/n)^s\) to every square-step progression of length \(l\le n\). We work in these coordinates. All prescribed subpower parameters remain subpower at \(n\). Returning to the original coordinates multiplies gaps by a common square, preserving (1).

The [local pair estimate](multiplicative-prefix-packing-and-positive-local-mass.md) gives a fixed positive mass of increasing pairs whose difference is a square in every \(\mathbb Q_p,\ p\in S\). The square-step cap gives its box hypothesis by rounding the number of positions up, with a constant factor. Discard gaps \(<c_0 n\) with sufficiently small fixed \(c_0>0\), using the interval cap. We show that for each sufficiently small fixed \(\epsilon>0\) one can further require
\[
                 d=w^2 a_0 e,\qquad w,a_0\le n^\epsilon,                 \tag{3}
\]
where \(a_0e\) is squarefree, all primes of \(a_0\) are \(\le n^\theta\) and all primes of \(e\) exceed \(n^\theta\), for a fixed sufficiently small \(\theta=\theta(s,S,\epsilon)>0\). A fixed positive mass still remains.

Indeed the distinct-pair probability of a square divisor \(w^2\) with \(w>n^\epsilon\) is bounded by \(O(\sum_{w>n^\epsilon}w^{-2s})\). For the product of distinct small prime factors it suffices to prove
\[
 \sum_{p\le n^\theta}\log p\,\Pr[p\mid y-x]
                           \ll_s \theta\log n+o(\log n).                \tag{4}
\]
At \(p\le\log n\) use the bound \(O(p^{1-2s})\) by splitting into classes modulo \(p^2\). Above \(\log n\) use \(\Pr[p\mid y-x]=(1+E_p)/p\) where \(E_p=\sum_{0<a<p}|\widehat\mu(a/p)|^2\). By (8) of the [high moment estimate](higher-moments-on-farey-bands.md) with one distinct prime, \(\sum_{p\le Q}E_p\ll Q^\rho(1+\log n)\) for some \(\rho<1/2\) and all \(Q\le n^{\theta_0}\) for a fixed \(\theta_0>0\). The [capped-set extension](rough-squarefree-cores-at-polynomial-cutoff.md) applies. Sum in dyadic bands. The \(E_p\) terms are \(o(\log n)\), and the constant terms use Chebyshev's estimate and partial summation. This proves (4). Choose \(\theta\le\theta_0\) small enough and apply Markov's inequality. Since the original gaps are local squares throughout \(S\), the squarefree part is coprime to \(P\).

Some fixed center \(x\) has \(\gg_{s,S}M\) such right neighbours. Choose a uniform neighbour, and condition on fixed \(w,a_0\), the residue class of \(e\bmod 4a_0\) and an interval of gap sizes of ratio at most \(1+\xi/8\). There is a choice of probability at least \(n^{-3\epsilon-o(1)}\) by counting the options. The resulting law of \(e\) has maximum atom \(\le n^{-s+3\epsilon+o(1)}\), because the gap now determines the neighbour uniquely. Its divisor probabilities are \(\le n^{3\epsilon+o(1)}q^{1-2s}\) for \(q\mid e\), by the square-step cap for \(q\le\sqrt n\) and the shift count for larger \(q\).

## Conditioning away a common divisor

Fix \(3/4<s'<s\) and write \(\sigma'=2s'-1\). Take the largest integer \(m\le n\) with \(\Pr[m\mid e]\ge m^{-\sigma'}\). Then \(m\le n^{(3\epsilon+o(1))/(2s-1-\sigma')}\). Condition on \(m\mid e\), and write \(E=e/m,\ g=a_0m\). By maximality
\[
              \Pr[q\mid E]\le q^{-\sigma'}\quad(q>1).
\]
We have \(E\asymp n/(w^2g)\), \(g\le n^{O_{s,s'}(\epsilon)+o(1)}\), \((E,g)=1\), and the maximum atom is \(\le n^{-s+O_{s,s'}(\epsilon)+o(1)}\). Fix also the individual signs \((E/p)\) at \(p\mid m\), the number of prime factors of \(E\), and their individual residues modulo 4 in increasing prime order. All these choices cost a bounded factor depending on \(\theta\). With \(\epsilon\) sufficiently small, at the scale \(L\) equal to the largest remaining \(E\), the atom and divisor hypotheses of the [mutual residue lemma](mutual-quadratic-residues-and-square-grid-projections.md) hold with \(s'\). Also \(L\ge n^{1-O_{s,s'}(\epsilon)}\). The fixed residue class modulo \(4a_0\) for \(e\) fixes \(E\) there since \(m\) is coprime to \(4a_0\).

Draw \(E,F\) independently with this law. They correspond to gaps \(w^2gE,w^2gF\). We require \(E>F\) and
\[
 (E,F)=1,\quad (-gF/p)=1\ (p\mid E),\qquad
                 (gE/q)=1\ (q\mid F).                                   \tag{5}
\]
To ensure the strict order, first restrict the two independent laws to an upper and a lower half separated by their median, discarding the possible median atom. The restrictions retain constant mass. The relative size bound on the gaps persists.

Here is the twist needed in the mutual residue argument. We already have \((EF/p)=1\) for every \(p\mid g\) by the fixed small residues and selected signs. All three labels are odd. The full term of the expanded test (5), on coprime inputs, equals
\[
            (-1/E)(g/(EF))(F/E)(E/F)=1
\]
by \(E\equiv F\bmod4\), \(EF\equiv1\bmod4\), quadratic reciprocity and \((EF/g)=1\). Complementary tests still agree. In every other term the factors from \(-g,g\) are separate bounded weights on the two inputs. The tensor and coprime-moment estimates there use absolute coefficient and marginal bounds, so these weights do not change their power savings. The products of primes selected from the two labels have fixed residues modulo 4 as required for the fixed reciprocity sign. Thus (5) has probability bounded below depending on \(\theta\).

## Choosing a sufficiently long initial solution

[Holzer's theorem](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7016D74F58D7A99CB28679798A61AD2B/S0008414X00025797a.pdf/div-class-title-minimal-solutions-of-diophantine-equations-div.pdf) now yields a primitive integer solution
\[
                   F X^2+g Y^2=E Z^2,\qquad 0<Z\le\sqrt{Fg}.
\]
The congruences required are precisely (5) and the already enforced square residues \(EF\bmod g\). Pairwise coprimality and squarefreeness ensure nonzero coordinates, since \(E,F\) are both large and have disjoint prime supports. They also imply \((X,Z)=1\) for every primitive solution.

For any fixed \(0<\Delta<s-3/4\) we can take \(Z\ge n^{s-1/2-\Delta}\), by choosing \(\epsilon\) sufficiently small. Indeed for each \(F\), each positive \(Z\) below this threshold and each possible \(1\le |X|\le2Z\), the congruence \(gY^2\equiv-FX^2\bmod Z^2\) has at most \(4^{\omega(Z)}\) roots. There are none if any prime of \(Z\) divides \(gF\), by coprimality and squarefreeness. Since \(|Y|\le Z\sqrt n\), each choice admits \(\ll n^{o(1)}\sqrt n/Z\) values of \(Y\), each fixing \(E\). Thus the probability of any such short solution is \(\le n^{-\Delta+O_{s,s'}(\epsilon)+o(1)}\). It cannot exhaust the positive mass in (5).

## The real ratio and divisibility of the coefficient

Use the [unimodular lattice parametrization](dense-primitive-projections-near-any-aspect-ratio.md) with the following changes. At each prime dividing \(EFg\) impose the root congruence on the other two coordinates satisfied by the initial vector \((-|X|,-|Y|,Z)\). For instance at \(p\mid E\) take \(X=\beta Y\bmod p\), \(F\beta^2=-g\bmod p\). These congruences have total index \(EFg\). Divide the coordinates by \(\sqrt{Eg},\sqrt{EF},\sqrt{Fg}\), respectively. This gives a lattice of covolume 1, integral for the standard Lorentz form since its bilinear form on the original lattice is divided by \(EFg\). Its initial primitive null vector has time coordinate
\[
                  \lambda=Z/\sqrt{Fg}\in[n^{s-1-\Delta},1].
\]
In the basis constructed in that proof the null vector polynomial has coordinates
\[
                (l^2+m_0 k^2,\ 2lk,\ 2k^2),\qquad m_0\in\mathbb Z .
\]
Its normalized direction is (5) of the lattice proof with parameter \(\lambda(l/k+c)\), \(|c|\le1/2\), and its positive time coordinate is \(k^2(1+(\lambda(l/k+c))^2)/\lambda\).

We explain the simultaneous congruence prescription. At each \(p\mid P\) the original lattice basis is invertible over \(\mathbb Z_p\) since \((EFg,P)=1\). The vector with original coordinates \((0,\sqrt{E/g},1)\) is defined over the \(p\)-adic integers because \(w^2 gE\) passed the local square test. In lattice coordinates \((A_1,B_1,C_1)\) the null equation is \(B_1^2-2A_1C_1+m_0 C_1^2=0\). Thus the vector is projectively parametrized by \(l:k=B_1:C_1\) if \(C_1\ne0\), and by \(1:0\) otherwise. Normalize \(l,k\) to be \(p\)-integral with at least one unit. The three polynomial coordinates then have common \(p\)-valuation at most \(v_p(2)\), by looking at \(2k^2\) for unit \(k\) and the first coordinate otherwise. Consequently specifying \(l,k\) modulo \(p^{v_p(W)+2}\) suffices to preserve \(W\mid X\) locally after making the resulting vector primitive, with \(Z\) a unit at \(p\). The joint CRT modulus \(W P^2\) is subpower.

In real coordinates require \(Z/X\) close to \(1+3\xi/4\). The desired first planar unit component is \(\sqrt{F/E}/(1+3\xi/4)\), and the second is the positive complementary component. Both are positive and the second is \(\gg\sqrt{\xi}\). The direction is reached with parameter of absolute value at most 1 because the initial direction is in the negative quadrant. Choose a positive \(k=n^{o(1)}\) in the prescribed class sufficiently large compared with \(WP^2/\xi\). Round \(l\) within its prescribed class. The parameter error is \(O(\lambda WP^2/k)\). By the Lipschitz bound 2 this gives positive components and \(1+\xi/2<Z/X<1+\xi\). The height in the original \(X,Z\) coordinates is
\[
   \ll \sqrt n\, n^{o(1)}/\lambda\le n^{3/2-s+\Delta+o(1)}<n^{3/4}.
\]
Divide the integer triple by its common factor. At the prescribed primes the normalization was already accounted for. At all other primes it can only lower the height. Take \(U=Z,V=X\) in this primitive solution, which makes \(R=wgY\). Both gaps have the same valuations on \(S\) and the desired ratio. This proves (1) and the upper bound in (2).

The implication needed for the original problem would retain upper-peak size while removing these extra triples, for at least one fixed \(S\). Ordinary avoidance controls the relation at \(U=V=1\). The height, ratio and divisibility controls here still leave the constructed coefficients genuinely different.
