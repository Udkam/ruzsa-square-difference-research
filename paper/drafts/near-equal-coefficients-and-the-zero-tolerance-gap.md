# Perturbed integer squares and the zero-tolerance growth exponent

Let \(D(N)\) be the usual square-difference-free extremal function. Write \(a,b\) for its lower and upper logarithmic growth exponents. Fix a finite set \(S\) of primes containing 2. Write \(P=\prod_{p\in S}p\) and \(|\cdot|_p=p^{-v_p(\cdot)}\), with \(|0|_p=0\). The absolute value \(|\cdot|_\infty\) is the usual one.

For \(0\le\eta\le1/8\) consider points \(x\le z<y\) of a subset of \([1,N]\cap\mathbb Z\), and integers \(1\le U,V\le N^{3/4}\), \((U,V)=1,\ R>0\). Forbid
\[
 \begin{split}
 U^2(y-x)-V^2(z-x)&=R^2,\\
 \max_{v\in S\cup\{\infty\}}|\Delta|_v&\le\eta,\qquad
 \Delta=\frac{(U^2-V^2)(y-x)}{V^2(y-z)}.                         \tag{1}
 \end{split}
\]
Let \(K_S(N,\eta)\) be the largest cardinality avoiding this pattern. Its tolerance bounds the relative change from \(y-z\) to \((R/V)^2\), including at the specified primes.

## Results

At zero tolerance \(K_S(N,0)=D(N)\). In fact \(K_S(N,\eta)=D(N)\) for \(0\le\eta<N^{-3/4}\), since \(U\ne V\) implies \(|\Delta|_\infty\ge 1/V\). At \(U=V\) the only primitive choice is 1, and the case \(x=z\) tests every pair.

The same equality also holds if \(\eta^{|S|+1}N^{5/2}<1\). For positive \(\eta\), a nonzero \(\Delta\) has reduced denominator at most \(N^{5/2}\). Its numerator would have absolute value \(\le\eta N^{5/2}\) and be divisible by \(\prod_{p\in S} p^{\lceil\log_p(1/\eta)\rceil}\ge\eta^{-|S|}\), which is impossible.

Let \(\tau_S\le a\) be the [growth exponent for avoiding simultaneous local squares](finite-prime-square-difference-exponents.md). For every fixed \(t>\max(3/4,\tau_S)\), there is a \(\kappa=\kappa(t,S)>0\) such that, for all sufficiently large \(N\),
\[
                 K_S(N,N^{-\kappa})<N^t .                            \tag{2}
\]
For every sequence \(0<\eta_N\le1/8\) with \(\eta_N^{-1}=N^{o(1)}\), this gives
\[
 \tau_S\le\liminf\log_N K_S(N,\eta_N)
       \le\limsup\log_N K_S(N,\eta_N)\le\max(3/4,\tau_S).             \tag{3}
\]
In particular if \(\tau_S\ge3/4\) the limit in (3) exists and equals \(\tau_S\), even if \(\eta_N\to0\). The lower bound follows because (1) gives \((R/V)^2=(y-z)(1+\Delta)\), and \(1+\Delta\) is a square unit throughout \(S\). Thus sets avoiding simultaneous local squares avoid (1).

Keeping the actual scale in the last estimate gives the sharper explicit version
\[
 \limsup_{N\to\infty}\log_N K_S(N,N^{-\kappa})
   \le\max(\tau_S,3/4+2|S|\kappa)
       \quad\text{for }0<\kappa<1/(8(|S|+1)).                         \tag{6}
\]

The proof of (2) uses \(x<z<y\) and \(U>V\). It makes both the real and local coefficient ratios close to 1. The [previous three-point construction](three-point-square-perturbations-and-the-ruzsa-exponent.md) instead made the second coefficient highly divisible at the specified primes. We use the moment, reciprocity and lattice arguments from that construction. A second progression extraction keeps the *difference of the two neighbours* locally square without losing control of the common prime factors.

## Two progression extractions

Assume \(\max(3/4,\tau_S)<s_1<s_2<t<1\), and suppose \(|A|\ge N^t\). The endpoint \(t=1\) in (2) follows from any smaller admissible \(t\), and \(t>1\) is immediate. Extract a square-step progression of length \(n\ge N^\nu,\ \nu=(t-s_2)/(1-s_2)\), maximizing occupancy divided by the length to power \(s_2\). In divided coordinates the \(M\ge n^{s_2}\) points obey the normalized square-step cap \((l/n)^{s_2}\). A common square dilation preserves \(\Delta\) and scales \(R\) by an integer.

Take a small fixed \(\epsilon>0\). Use the argument through (3), (4) of the previous three-point construction. A center \(x\) has \(\gg M\) right neighbours at distances \(\asymp n\), all local squares at \(S\) and each of the form \(w^2 a_0 e\). Here \(w,a_0\le n^\epsilon\), \(a_0 e\) is squarefree and prime to \(P\), and \(e\) has all primes \(>n^\theta\) for some fixed \(\theta>0\). Fix \(w,a_0\), the residue of \(e\bmod 4a_0\), and a dyadic interval of distances. This keeps a set \(A'\) of at least \(M n^{-3\epsilon-o(1)}\) neighbours. In subsequent \(O(\epsilon)\) exponents the constants may depend on \(s_1,s_2,t,S\) but stay bounded as \(\epsilon\downarrow0\). Bounded losses depending on \(\theta\) are absorbed in \(o(1)\) with \(\epsilon,\theta\) fixed.

Within \(A'\) maximize occupancy divided by the length to power \(s_1\) and write \(l,j^2,M'\) for the new length, step and occupancy. Comparison with the original cap gives
\[
       M n^{-3\epsilon-o(1)}(l/n)^{s_1}\le M'\le M(l/n)^{s_2}.
\]
Therefore \(l\ge n^{1-O(\epsilon)-o(1)}\), \(j^2\le n^{O(\epsilon)+o(1)}\) by occupied endpoints, and \(M'\ge n^{s_2-O(\epsilon)-o(1)}\). In the second divided coordinates we have the normalized cap \((l'/l)^{s_1}\). Write the original neighbour as \(y=y_0+j^2 i\) and its label as \(e=(y-x)/(w^2a_0)\).

For primes \(p>n^\theta\) that divide \(j\), fixing the class of \(y\bmod j^2\) may constrain divisibility of \(e\). Some may also divide \(w\). Fix the entire subset of primes of \(jw\) that divide \(e\), with product \(m\). This conditioning costs a constant factor since \(jw\le n^{O(1)}\) and only primes \(>n^\theta\) can occur. Put \(g=a_0m,\ E=e/m\). The large labels are prime to \(jw g\). Fix also the signs \((E/p)\) for primes of \(m\), the number of primes of \(E\), and their ordered residues modulo 4. All of these have boundedly many options. Retain a class of positive relative size. Also \(E\bmod4a_0\) is fixed by the original conditioning. The divided-coordinate cap persists with a constant factor.

In the resulting law a fixed \(E\) costs \(\le n^{-s_2+O(\epsilon)+o(1)}\). For \(q\mid E\), necessarily \((q,j)=1\), and \(q\mid y-x\) specifies one class of \(i\bmod q\). For \(q\le\sqrt l\) split it into classes modulo \(q^2\) and use the cap. For \(\sqrt l<q\le l\) count positions and use \(M'\gg l^{s_1}\) (true for sufficiently small \(\epsilon\)). For \(l<q\le n\) there is at most one position, with probability \(\le n^{-s_2+O(\epsilon)+o(1)}\). Choosing \(\epsilon\) small gives throughout
\[
                      \Pr[q\mid E]\ll q^{1-2s_1}.
\]
The labels are all comparable to \(n/(w^2g)\ge n^{1-O(\epsilon)-o(1)}\). Thus the atom and divisor bounds needed for two independent laws hold at their common scale with exponent \(s_1\).

## Local compatibility of the two neighbours

Apply the [positive local pair estimate](multiplicative-prefix-packing-and-positive-local-mass.md) in the new divided coordinates, with exponent \(s_1>\tau_S\) and the fixed cap constant. With positive probability an ordered pair passes all of \(S\) with bounded valuations. By the interval cap, a fixed positive probability remains if the divided gap has to be \(\gg l\). Partition into a fixed number of real bins of width a sufficiently small multiple of \(l\), and at each prime into residue classes with sufficient fixed precision (at least three digits beyond the valuation bound). Two cells of fixed positive mass have their entire ordered product passing, with separation \(\gg l\) and fixed bounded valuations. Choose \(y\) from the higher cell, \(z\) independently from the lower one.

Write \(y-x=w^2g E,\ z-x=w^2g F\). Now \(E>F\), and throughout this product
\[
 y-z\in(\mathbb Q_p^\times)^2\quad(p\in S),\qquad
 y-z\ge n^{1-O(\epsilon)-o(1)},\qquad
 \prod_{p\in S}p^{v_p(y-z)}\le n^{O(\epsilon)+o(1)} .                 \tag{4}
\]
Indeed the original separation is multiplied by \(j^2\) and the valuation product by at most \(j^2\). The law estimates above persist on both cells, with constant losses. The twisted mutual residue proof from (5) of the previous construction now applies. A positive proportion give coprime \(E,F\) and a soluble conic
\[
                       F X^2+gY^2=E Z^2.                              \tag{5}
\]
In particular \((EF/p)=1\) at every prime of \(g\) by the fixed signs and residues. The full term of the reciprocity expansion still has sign \(+1\) even when the two laws are different, as the prime counts and ordered residues were fixed together before choosing the cells.

Take fixed \(0<\beta<s_2-3/4\). The same short-solution count in the previous proof uses the atom bound \(n^{-s_2+O(\epsilon)+o(1)}\) and comparability of \(E,F\). With \(\epsilon\) small enough, at least one of the soluble pairs has no primitive solution with \(0<Z<n^{s_2-1/2-\beta}\). Holzer gives an initial primitive solution with \(Z\le\sqrt{Fg}\). Its normalized time coordinate obeys
\[
                    1\ge\lambda=Z/\sqrt{Fg}\ge n^{s_2-1-\beta}.
\]

## Approximation at all the prescribed places

Take \(\eta=N^{-\kappa}\), where \(\kappa>0\) will be sufficiently small. Use the integral null-vector polynomial of (5) constructed in the previous proof. At \(p\in S\) take the target point in original conic coordinates
\[
                         (1,\sqrt{(E-F)/g},1).
\]
It is \(p\)-integral by (4) and \((g,P)=1\), since \((E-F)/g=(y-z)/(wg)^2\). The lattice has index \(EFg\) coprime to \(P\). Prescribe the two parameters of the polynomial modulo \(p^{h_p+2}\) with
\[
                h_p=\lceil\log_p(1/\eta)\rceil+ v_p(y-z).
\]
As in the previous proof, after primitive normalization this gives \(p\nmid X Z\) and \(X\equiv Z\bmod p^{h_p}\). With \(U=Z,V=X\), it implies \(|\Delta|_p\le\eta\). The joint modulus \(D_0\) for the two parameters is bounded by \(n^{O(\epsilon)+|S|\kappa/\nu+o(1)}\) by (4).

In real coordinates put \(q=(y-z)/(y-x)\ge n^{-O(\epsilon)-o(1)}\). Aim for \(Z/X=1+\eta q/4\), within absolute error \(\eta q/16\). This puts \(0<\Delta<\eta\). Use the planar unit direction with first component \(\sqrt{F/E}/(1+\eta q/4)\) and second component positive. Its first component is bounded below by an absolute constant since \(F/E\ge1/2\), and its second component is \(\gg\sqrt q\). Use the negative-quadrant starting direction, so the parameter giving the target lies in \([-1,1]\). Take the positive denominator parameter \(k\) in its specified residue class of order \(C D_0/(\eta q)\) with large absolute \(C\), and round the numerator parameter in its class. The angular error is \(O(\lambda D_0/k)\) by (5) of the [lattice proof](dense-primitive-projections-near-any-aspect-ratio.md). This suffices for the real tolerance and keeps both planar components positive.

The absolute values of \(X,Z\) are at most \(O(\sqrt n\, k^2/\lambda)\), hence at most
\[
                  n^{3/2-s_2+\beta+O(\epsilon)
                           +2(|S|+1)\kappa/\nu+o(1)} .
\]
Choose \(\epsilon\) and then \(\kappa\) small enough that this exponent is strictly below \(3/4\). Divide the triple by its gcd to make it primitive. The ratio remains unchanged, and the common factor losses at the specified primes were included in the two extra digits. Squarefreeness gives \((X,Z)=1\). The square root \(R=wgY\) now gives (1). This proves (2).

For (6) take any \(t>\max(\tau_S,3/4+2|S|\kappa)\) below 1, then choose \(s_2\) strictly between that maximum and \(t\). Use \(k\) of order \(C D_0\max(1,\lambda/(\eta q))\) instead, giving the same angular precision. Keep \(D_0\le n^{O(\epsilon)+o(1)}N^{|S|\kappa}\). The height bound for \(X,Z\) is now
\[
 \ll n^{O(\epsilon)+o(1)}N^{2|S|\kappa}
     \max(n^{3/2-s_2+\beta},\ \sqrt n\,N^{2\kappa}).
\]
Since \(n\le N\), both terms including the prefactor are \(<N^{3/4}\) after choosing \(\beta,\epsilon\) sufficiently small. These bounds use the allowable coefficient size in the initial problem. Passage to the initial coordinates does not change either coefficient. This proves (6).

## A strict failure of continuity

If \(S\) consists of 2 and any fixed number of primes \(1\bmod4\), then \(\tau_S\le3/4\). Indeed if \(F_S(N)\ge N^t\) for \(t>3/4\), make the first progression extraction with \(3/4<s_2<t\). Local avoidance survives division by a square. The [shared sector theorem](shared-sector-tests-beyond-the-interval.md) on this capped set and common fixed list gives a passing pair, since the angle \(3\pi/8<s_2\pi/2\) and the list cost is constant. This is impossible.

Therefore for these lists the two limits cannot be interchanged even as bounds,
\[
 \lim_{\eta\downarrow0}\limsup_{N\to\infty}\log_N K_S(N,\eta)
 \le 3/4
 < a = \liminf_{N\to\infty}\lim_{\eta\downarrow0}\log_N K_S(N,\eta).
\]
For the real and 2-adic tests alone even the polynomial tolerances exhibit a gap. With \(S=\{2\}\) and \(\kappa=1/1000\), (6) gives an upper exponent of \(0.752\), strictly below [Krachun's lower exponent](https://arxiv.org/abs/2608.01325) of \(0.7527964558\ldots\) for \(D\). This separates a modified extremal function from \(D\). It does not produce two different subsequential exponents of \(D\).

## Real tolerance alone and the number of centres

Use the definition of \(K\) with \(S=\varnothing\) as well. For every \(0<\kappa<1/8\),
\[
       \limsup\log_N K_\varnothing(N,N^{-\kappa})\le3/4.                \tag{7}
\]
Indeed use \(S=\{2\}\) through the construction of the soluble conics, but impose no congruences on the two parameters, so \(D_0=1\). The last height estimate proves (7) since \(\tau_{\{2\}}\le3/4\). In particular the gap from \(D\) persists at real tolerance \(N^{-1/10}\).

There is also a consequence for **ordinary maximizing sets**, at every sufficiently large scale. Fix \(0<\kappa<1/8\) and any \(\rho>0\). There exists \(\delta>0\) such that in every ordinary maximizing set \(A\), all but at most \(D(N) N^{-\delta}\) centres \(x\) have at least \(D(N)^2 N^{-\rho}\) distinct pairs \(x<z<y\) in \(A\) satisfying (1) with \(U>V,\ S=\varnothing,\ \eta=N^{-\kappa}\). The coefficients can vary from pair to pair.

Here are the details, including the extra input for all scales. Use any \(\alpha>3/4\) for which \(D(L)\le C D(N)(L/N)^\alpha\) for all \(L\le N\). This follows from the [uniform amplification bound](nested-interval-amplification.md) using multiplier \(\lfloor N/L\rfloor\ge N/(2L)\). For any square-step progression of length \(L\), its occupancy in \(A\) is at most \(D(L)\), by division by the step. Choose \(3/4<s_1<s_2<\alpha\). If the set of deficient centres \(B\subseteq A\) has size at least \(D(N)N^{-\delta}\), make the first extraction on \(B\). Then
\[
   D(N)N^{-\delta}(n/N)^{s_2}\le M\le C D(N)(n/N)^\alpha,
   \qquad
   M\gg D(N)N^{-\delta\alpha/(\alpha-s_2)} .
\]
Here \(n\gg N^{1-\delta/(\alpha-s_2)}\). Take \(\delta<(\alpha-s_2)/2\), so the proof above applies with fixed \(t\) between \(s_2\) and \(\alpha-\delta\). For its single centre in \(B\), both cells contain \(M n^{-O(\epsilon)-o(1)}\) or more distinct neighbours. A positive fraction of their product gives soluble pairs. The short-solution exception has probability \(o(1)\) by the atom count, so the construction succeeds on a positive fraction of the product. All these pairs lift injectively. First choose \(2\delta\alpha/(\alpha-s_2)<\rho/2\), then take \(\epsilon\) sufficiently small. This contradicts deficiency even counting just neighbours in \(B\).

The same proof works for nonempty \(S\) in the range of (6) if \(\max(\tau_S,3/4+2|S|\kappa)<\alpha\), by choosing \(s_2\) above this maximum. Along any upper-peak sequence with \(|A|=N^{b-o(1)}\) it works with \(\alpha=b\) and \(D(N)\) replaced by \(|A|\), since \(D(L)\le N^{o(1)} L^b\) uniformly over \(L\le N\). The extra subpower factors are absorbed in the strict exponent margins. In particular if \(a<b\), every fixed list containing 2 admits such a positive \(\kappa\) along all upper peaks. None of these counting arguments puts a pair at \(U=V\).

## What would suffice for Ruzsa's question

For example take \(\eta_N=\min(1/8,1/\log(2N))\). If for every \(\epsilon>0\) one could choose a finite \(S_\epsilon\) and find sets of size \(\ge N^{b-\epsilon}\) avoiding (1) at arbitrarily large \(N\), (3) and \(b>3/4\) would imply \(a=b\). In fact this condition is equivalent to \(\sup_S\tau_S=b\), by both sides of (3). This is stronger than the conclusion currently sought.

For each fixed \(N\), taking \(\eta\downarrow0\) recovers \(D(N)\) exactly. The proof of (2) permits only a sufficiently small fixed \(\kappa\), depending on the gap above \(\max(3/4,\tau_S)\). It provides no continuity uniform in \(N\) down to the discrete threshold \(N^{-3/4}\). Passing to zero inside (3) would interchange limits without justification.
