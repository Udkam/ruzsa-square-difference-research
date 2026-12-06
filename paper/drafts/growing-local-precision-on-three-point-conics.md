# Growing local precision on three-point conics

Use the definitions of \(S,\eta,K_S\) in the [three-point problem](near-equal-coefficients-and-the-zero-tolerance-gap.md), and put \(\tau=\sup_{S\text{ finite}}\tau_S\). For \(N\to\infty\), let \(S=S_N\) contain 2 and eventually every fixed prime. Assume
\[
    \log(2P)\log(2+2|S|)=o(\log N),\quad P=\prod_{p\in S}p,\quad
    0<\eta=\eta_N\le1/8,\quad
    |S|\log(1/\eta)\le(c+o(1))\log N.
\]
For \(0\le c<1/4\),
\[
   \tau\le\liminf\log_N K_S(N,\eta)
    \le\limsup\log_N K_S(N,\eta)\le\max(\tau,3/4+c).                  \tag{1}
\]
Here \(\tau>3/4\) follows for example from the [fixed ranked blocks](square-difference-exponent.md) of [Naslund](https://hexagonmath.org/pdf/2610.00151v1). Iteration of a ranked block on its fixed primes avoids simultaneous local squares, by the rank test at the first separation, so its exponent is at most \(\tau\). Thus (1) proves existence with value \(\tau\) for \(0\le c\le\tau-3/4\). For the first \(\lfloor\sqrt{\log N}\rfloor\) primes one can take \(\eta=\exp(-c\sqrt{\log N})\) for any positive \(c\) in this range. The [moving cutoff estimate](local-square-tests-above-a-moving-cutoff.md) concerns the opposite end of this parameter range, where \(c\ge5/2\) recovers the original problem exactly.

The lower bound follows by taking any fixed list of local primes and its locally avoiding sets. For the upper bound assume \(\max(\tau,3/4+c)<s_1<s_2<t<1\) and a set avoiding the pattern of size \(\ge N^t\). It is an ordinary legal set. The parameter \(\epsilon>0\) in the previous construction can be chosen arbitrarily small after fixing \(s_1,s_2,t,c\). All \(O(\epsilon)\) terms below are independent of the chosen small-prime cutoff \(\theta\) from that construction. Factors constant for fixed \(\theta\) can be absorbed into \(n^{o(1)}\).

## Selecting the conics

Repeat the two progression extractions of the three-point proof. Use just \(\{2\}\) at the first stage, so that the smooth-factor estimate and conditioning are unchanged. The original work scale is \(n\ge N^\nu,\ \nu=(t-s_2)/(1-s_2)>0\). Use the full list \(S\) at the second stage. The [positive mass lemma](multiplicative-prefix-packing-and-positive-local-mass.md) uses cost \(o(\log n)\) because \(s_1-\tau>0\) is fixed. A proportion \(n^{-o(1)}\) of pairs in the second divided coordinates have increasing time, pass every local test and have valuation product \(n^{o(1)}\). We may retain separation \(l n^{-o(1)}\) by the interval cap. Partition into the witnessing pairs of boxes of cost \(o(\log n)\) described in that lemma, subdividing time further into \(n^{o(1)}\) bins smaller than one quarter of the retained separation. One pair of cells has masses \(n^{-o(1)}\) each with the same properties throughout, including fixed valuations. Returning to the first divided coordinates thus gives the conclusions of (4) in the three-point proof.

In particular write \(y-x=w^2gE,\ z-x=w^2gF\). Here \(E>F\ge E/2\), the three labels are odd squarefree, \(g\le n^{O(\epsilon)+o(1)}\), and \(E,F\) have all prime factors \(>n^\theta\), hence are coprime to \(P\). The prime divisors of \(g\) may meet \(S\). The two restricted laws have atom bound \(n^{-s_2+O(\epsilon)+o(1)}\). Their divisor bounds are unchanged up to \(n^{o(1)}\), which the power savings in the twisted mutual residue argument absorb (at fixed \(\theta>0\)). A positive fraction of the product has pairwise coprimality and a soluble
\[
                       F X^2+gY^2=E Z^2 .                              \tag{2}
\]
Throughout these pairs \(y-z=w^2g(E-F)\) is an integer nonsquare, so no solution with \(Z>0\) can have \(X=Z\). Also \(q=(y-z)/(y-x)\ge n^{-O(\epsilon)-o(1)}\).

## Counting short solutions with an additional congruence

For fixed \(F,g\) as above and \(1\le H\le n^{1/4}\), the number of possible \(E\) having any primitive solution of (2) with \(X\ne Z,\ X\equiv Z\bmod H,\ 0<Z\le T\) is
\[
                   \ll n^{O(\epsilon)+o(1)}\sqrt n\,T/H                \tag{3}
\]
for \(1\le T\le n^{O(1)}\). Count solutions including signed \(X,Y\). Primitivity and squarefreeness imply \((X,Z)=1,\ (Z,Fg)=1\). For each \(Z\), \(|X|\le2Z,\ |Y|\le Z\sqrt n\), and \(Y\equiv uX\bmod Z^2\) for one of \(n^{o(1)}\) roots \(gu^2\equiv-F\bmod Z^2\). Since \(X\ne Z\) there are \(O(Z/H)\) choices for \(X\). For \(Z\le\sqrt n\) the number of \(Y\)'s per choice is \(\le n^{o(1)}\sqrt n/Z\).

For \(Z\asymp W\ge\sqrt n\), fix a root branch. In coordinates scaled by \(1/W,1/(W\sqrt n)\), the affine constraints have a difference lattice of determinant \(\asymp H/\sqrt n\), since the unscaled conditions are \(H\mid x,\ y\equiv ux\bmod Z^2\). The number of points in a bounded rectangle is \(O(\sqrt n/H+1/\lambda_1)\), where \(\lambda_1\) is the shortest length. Indeed parallel lines along a shortest primitive vector are spaced by the determinant divided by its length, and \(\lambda_1\) is at most a constant times the square root of the determinant. Only \(\lambda_1\asymp B/\sqrt n,\ B\ll H\) needs separate treatment. The corresponding short vector has
\[
      x=mH,\quad 0<|m|\ll BW/(H\sqrt n),\quad |y|\ll BW,\quad
      k=(Fx^2+gy^2)/Z^2\in\mathbb Z,\quad 1\le k\ll n^{O(\epsilon)+o(1)} B^2 .
\]
Here \(x=0\) would imply \(|y|\ge Z^2\), impossible for large \(n\). In particular only logarithmically many dyadic \(B\)'s need be considered.

For fixed \(m,k\), there are \(n^{o(1)}\) choices of \(Z,y\). Indeed \(kZ^2-gy^2=F m^2H^2\). If \(kg\) is a square, multiply by \(k\) and factor into two integers. Otherwise \(kZ+y\sqrt{kg}\) is an algebraic integer in a real quadratic field of positive norm \(kFm^2H^2\). Its principal ideal divides that integer ideal, with \(n^{o(1)}\) possible divisors by unique factorization of ideals and the ordinary divisor bound in degree two. Both real embeddings have absolute sizes between reciprocal polynomial and polynomial bounds. Generators of each ideal in this range number \(O(\log n)\), since the absolute value above 1 of any real quadratic unit is at least the golden ratio by its integral trace and norm \(\pm1\). This is uniform in the field.

There are therefore at most \(n^{O(\epsilon)+o(1)} B^3 W/(H\sqrt n)\) exceptional branches in this band, allowing all roots for each \(Z\). Multiplying by \(\sqrt n/B\) gives at most \(n^{O(\epsilon)+o(1)} B^2 W/H\), within the budget of (3) because \(H^2\le\sqrt n\). Summing bands proves (3).

## Projective congruences

Use the integral null-vector polynomial from the [three-point lattice construction](three-point-square-perturbations-and-the-ruzsa-exponent.md). In lattice coordinates this is
\[
                   (l^2+m_0 k^2,\,2lk,\,2k^2).
\]
The matrix to original integral coordinates has determinant of absolute value \(EFg\). Its real parameter plane has coordinates \(v=(\sqrt\lambda(l+c_0k),k/\sqrt\lambda)\) and determinant 1, and the raw value of \(Z\) is \(\sqrt{Fg}\,|v|^2\). The angular map to the planar direction on the normalized cone is the double-angle map up to orthogonal transformations. This follows also by substituting the ratio of the two components of \(v\) into the rational circle parametrization in the lattice proof.

At each \(p\in S\) use a primitive projective parameter giving the original target \((1,\sqrt{(E-F)/g},1)\). This target is integral even when \(p\mid g\), since the valuation of \((E-F)/g\) is even and at least \(-1\). Parametrization works projectively over \(\mathbb Q_p\) regardless of whether the target itself belongs to the integral lattice. On a primitive parameter the minimum valuation of the three original coordinates is at most \(v_p(2)+v_p(EFg)\le2\), by the formula and the adjugate. Prescribe the line of this parameter modulo
\[
        p^{a_p},\quad a_p=\lceil\log_p(1/\eta)\rceil+v_p(y-z)+3 .
\]
The \(a_p\)'s are constant across our cells. A parameter primitive at \(p\) on this line gives \(X\equiv Z\bmod p^{a_p-2}\) and both units after primitive normalization. In fact before normalization it is congruent to the target polynomial image times a unit square. The conditions on the lines alone give a sublattice of index
\[
                    D_0=\prod_{p\in S}p^{a_p}\le N^{c+O(\epsilon)+o(1)}
\]
by the valuation product bound. Take a divisor \(D'\le n^{1/4}\) of \(D_0\) of size at least \(\min(D_0,n^{1/4})/P\), by dropping prime factors one at a time.

## Lattice minima and the height bound

Choose a small fixed \(\beta>0\). Except for a power-small fraction of pairs, every nonzero parameter on the lines modulo \(D'\) has raw height
\[
                   Z>T=D'n^{s_2-1/2-\beta}.
\]
Indeed if the parameter has common divisor \(d=\gcd(l,k,D')\), division by its full gcd leaves a primitive parameter satisfying the lines modulo \(D'/d\). Raw height shrinks by at least \(d^2\). Dividing the output by its gcd gives a primitive solution with \(Z\le T/d^2\) and \(X\equiv Z\bmod H\), where \(H=(D'/d)/\gcd(D'/d,P^2)\). This follows from the same projective congruence argument at all surviving exponents above 2. By (3), summing over \(d\mid D'\) and multiplying by the atom bound on \(E\), the exceptional mass for each \(F\) is at most \(n^{-\beta+O(\epsilon)+o(1)}\). Choose \(\epsilon\) small. This estimate does not depend on how the lines or the initial solution were chosen.

Select a soluble nonexceptional pair. In the real parameter plane the full line lattice of determinant \(D_0\) now has shortest length \(\gg\sqrt{T/\sqrt n}\), since \(Fg\le n\). Its covering radius is \(O(D_0\sqrt{\sqrt n/T})\) by a reduced basis. By CRT choose one parameter satisfying the full lines and primitive at each \(p\in S\). Its translate by \(P\) times the full lattice preserves these properties. Its covering radius is larger by the factor \(P=n^{o(1)}\).

Aim in the direction giving \(Z/X=1+\eta q/4\) and positive \(Y\) as in the previous construction. At radius a sufficiently large constant times the covering radius divided by \(\eta q\), rounding in that translate gives absolute ratio error at most \(\eta q/16\). The first normalized component stays bounded away from zero. The second stays positive since it is initially \(\gg\sqrt q\). The resulting height of \(X,Z\) is at most
\[
     n^{O(\epsilon)+o(1)} n D_0^2/T
       \le n^{\beta+O(\epsilon)+o(1)}
            \max(n^{3/2-s_2}D_0,\ n^{5/4-s_2}D_0^2).
\]
Here \(1/\eta=n^{o(1)}\) since \(|S|\to\infty\). Using \(n\le N\), both exponents at scale \(N\) are strictly below \(3/4\) for small \(\beta,\epsilon\), by \(s_2>3/4+c,\ c<1/4\). Primitive normalization and \(U=Z,V=X,R=wgY\) give the forbidden pattern in divided coordinates. Square dilation restores it in the original interval. This contradiction proves (1).

## Exact comparison after allowing small squarefree parts

Assume the same hypotheses with \(c\le\tau-3/4\). Keep the ordinary square-difference restriction at every scale. Apply the extra pattern restriction only when the squarefree part \(r(y-z)\) is greater than a given \(H\in[1,N]\cap\mathbb Z\). Write \(K^{>H}(N)\) for this capacity. Uniformly in \(H\),
\[
           K^{>H}(N)=(N/H)^\tau D(H)\,N^{o(1)}.                         \tag{4}
\]
In particular, as soon as \(H\) has a fixed positive power of \(N\) as its growth exponent, the possibility of an oscillation in the original problem returns. For \(H=\lfloor N^\gamma\rfloor,\ 0<\gamma\le1\), the difference of the two exponents is precisely \(\gamma(b-a)\).

The lower bound follows since the [capacities with two-point tests](local-square-tests-above-a-moving-cutoff.md) satisfy \(B(N,H)\le K^{>H}(N)\), by local necessity. For the upper bound take any fixed \(\tau<s_1<s_2<1\) and maximize occupancy divided by length to power \(s_2\) on an optimizer. If \(\tau=1\) the lower bound already suffices. With \(M,n\) the extracted occupancy and length, \(M\ge n^{s_2}\) by comparison with a singleton. We only need to prove \(n\le H N^{o(1)}\). The same upper-bound computation as for \(B(N,H)\) then finishes the proof.

Suppose instead \(n>HN^\xi\) along a subsequence for fixed \(\xi>0\). This lower bound supplies the positive work-scale exponent previously obtained using \(t>s_2\). All subsequent steps require only \(M\ge n^{s_2}\), the progression cap, ordinary legality and this work-scale lower bound. The two final cells each have size \(\ge M n^{-O(\epsilon)-o(1)}\). In the full first extracted law the probability of a positive gap below \(nN^{-\xi/4}\) or of a positive gap divisible by some \(w^2,\ w>N^{\xi/4}\), is power-small with an exponent depending just on \(s_2,\xi\), by the interval and residue bounds in the two-point proof. Choose \(\epsilon\) small enough that this remains power-small even after restricting the two inputs to the cells. Thus a positive fraction of soluble pairs survive both this exception and the short solution exception. For them \(r(y-z)>H\), also after restoring the square dilation. This gives a prohibited triple and proves (4).

The passage from \(H=1\), where (1) gives convergence, to even a single polynomial cutoff in (4) would therefore require an additional argument. Monotonicity in \(H\) and matching values up to \(N^{o(1)}\) at every subpower cutoff do not provide that argument.
