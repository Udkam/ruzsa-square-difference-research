# Repeating a square-distance test at separated scales

For a finite nonempty set \(S\) of positive integers, let \(\gamma(S)\) be the infimum of the constant term of a real cosine polynomial supported on \(0,\pm S\), nonnegative on the circle and equal to 1 at zero. Write \(\delta(S)\) for the supremum of upper densities of subsets of the integers avoiding every distance in \(S\). Both definitions extend to an infinite set, with finite polynomials in the first. Fan, Lott, Magyar, Matolcsi and Ruzsa obtain a power saving for **cube** distances. Their product in Section 2 is a factorization over prime-power denominators of a complete exponential sum with an arithmetic weight on the root variable. Its local factors are real and nonnegative. These details matter when attempting to apply it to squares. [The paper, definitions and Section 2](https://arxiv.org/html/2611.05267v1) · [Existing interval theta estimates for squares](square-graph-theta.md)

## Actual density for arbitrarily many dilations

Let \(d=\max S\) and take any finite or infinite sequence of positive integers with \(K_{i+1}/K_i\ge R\), where \(R\ge16(d+1)^2\). No divisibility condition is imposed. With \(G=\bigcup_iK_iS\),
\[
 (1-O(d/\sqrt R))\delta(S)\ \le\ \delta(G)\ \le\ \delta(S).                 \tag{1}
\]
The lower bound is realized by an integer set with an ordinary asymptotic density at least the stated quantity. For \(S=\{u^2:1\le u\le H\}\) and \(K_i=q_i^2\), the relative loss is \(O(H^2/\min_i(q_{i+1}/q_i))\). Consequently testing infinitely many separated blocks of square roots alone can preserve almost the entire single-block density. That density is between \(D(H^2)/(2H^2)\) and \(D(H^2)/H^2\). [Single-block comparison and periodic optimality](truncated-square-periods.md)

Here is the construction. Given any circle targets \(z_i\), there is a real \(\alpha\) with
\[
                  \|K_i\alpha-z_i\|\le\frac1{2(R-1)} \quad\text{for all }i. \tag{2}
\]
First hit \(z_1\) exactly. At stage \(j>1\), move by at most \(1/(2K_j)\) to hit \(z_j\) exactly. The moves converge absolutely and, following stage \(i\), their total is at most \(1/[2K_i(R-1)]\).

Set \(m=\lfloor\sqrt R\rfloor\) and use \(z_i=1/m\). Take \(B\subseteq\{0,\ldots,m-d-1\}\) avoiding \(S\) with \(|B|\ge (m-d)\delta(S)\). Such a window exists by averaging in a periodic optimizer for the finite forbidden set. Modulo \(m\), \(B\) also avoids every directed difference in \(\pm S\), since wrapping by a distance at most \(d\) cannot join its two ends. On the circle place an open interval centered at each \(b/m\), \(b\in B\), with common length \(1/m-d/[2(R-1)]\). Write \(V\) for their union. For \(s\in S\), every difference of two centers is at circular distance at least \(1/m\) from \(s/m\). By (2), \(sK_i\alpha\) is within \(d/[2(R-1)]\) of \(s/m\). The open intervals therefore exclude \(sK_i\alpha\) from \(V-V\).

The set of integers \(n\) with \(n\alpha+\xi\in V\) avoids \(G\). For irrational \(\alpha\) it has density \(|V|\) by equidistribution. For rational \(\alpha\) choose a phase \(\xi\) whose finite orbit visits \(V\) with frequency at least \(|V|\), by averaging over \(\xi\). The density bound is \((1-d/m)(1-md/[2(R-1)])\delta(S)\). The upper bound follows by splitting any \(G\)-avoiding set into residue classes modulo \(K_1\), dividing each class by \(K_1\) after translation, and applying the finite-window bound for \(S\) as the length tends to infinity.

If a period \(p\) realizing \(\delta(S)\) is available, take \(m=p\) and its full periodic optimizer as \(B\). The modular separation used above then holds directly. For \(pd<2(R-1)\) the lower bound becomes \((1-pd/[2(R-1)])\delta(S)\), without a boundary term.

This gives a finite comparison for the genuine extremal number. Write \(E=\bigcup_i q_i\{1,\ldots,H\}\), a union of dilated lists of roots, and let \(D_{\rm comp}(N)\) forbid precisely the positive squares whose roots are outside \(E\). Put \(\lambda=\inf_i q_{i+1}/q_i\ge4(H^2+1)\), \(m=\lfloor\lambda\rfloor\), and
\[
 \rho=(1-H^2/m)\bigl(1-mH^2/[2(\lambda^2-1)]\bigr).
\]
For every \(N\),
\[
       \rho\,\delta(S)D_{\rm comp}(N)\ \le\ D(N)\ \le\ D_{\rm comp}(N).
                                                                         \tag{2a}
\]
Indeed intersect any given complement-legal input with the rotation set, averaging \(\xi\) uniformly before fixing it: each of its points survives with probability \(|V|\ge\rho\delta(S)\). This imposes all the missing square tests at once. In particular \(\delta(S)\) on the left can be replaced by \(D(H^2)/(2H^2)\).

Conversely, imposing only the roots in \(E\) admits at least \(N\rho\delta(S)\) points, by the same phase average applied to the full interval. Let \(b=\limsup\log D(N)/\log N\) and take squares \(H^2\) tending to infinity with \(D(H^2)=(H^2)^{b+o(1)}\). Such a sequence exists by rounding peak lengths upwards to the next square. For fixed \(0<\theta<1\) choose \(N=\lceil(H^2)^{1/\theta}\rceil\). The relaxation that tests only \(E\) exceeds \(D(N)\) by a factor at least \(N^{(1-b)(1-\theta)-o(1)}\), uniformly over all these sequences of dilations. Under the known bound \(b<1\) this is a power loss. The two comparisons concern different relaxations: (2a) omits \(E\), whereas the last comparison omits its complement.

## Separated frequency blocks under positivity

Under the assumptions just given put \(E=\pi^2\sum_{s\in S}s^2/(R-1)^2\). When \(E<1\) one has, uniformly in the number of scales,
\[
   \frac{1-E}{1-E\gamma(S)}\,\gamma(S)
       \ \le\ \gamma(G)\ \le\ \gamma(S).                                  \tag{3}
\]
Write any witness as \(P(x)=a+\sum_iF_i(K_i x)\) over its finitely many nonzero blocks. The blocks are disjoint as \(R>d\). The \(F_i\) have zero mean. Put \(b_i=-\min F_i\); nonnegativity of \(F_i+b_i\) gives an absolute bound \(2b_i\) on each cosine coefficient. At a minimizing point the derivative is zero, so moving by at most \(1/[2(R-1)]\) raises \(F_i\) by at most \(E b_i\), by Taylor's theorem. Apply (2) with one minimizing point per block. Positivity forces \(a\ge(1-E)\sum_i b_i\). The single-block variational definition gives \(F_i(0)\le (\gamma(S)^{-1}-1)b_i\), by normalizing \(F_i+b_i\) when its value at zero is positive. Summing and using \(P(0)=1\) proves (3). A single dilated witness gives the upper bound. For different finite frequency sets \(S_i\) the same proof uses \(\min_i\gamma(S_i)\) and the largest Taylor error. For two blocks \(S\) and \(MT\), the last block is hit exactly, so only \(E=\pi^2\sum_{s\in S}s^2/M^2\) enters, provided \(M>\max S\).

Two frequencies give an exact check. Divide their frequencies by their gcd and denote the resulting pair by \(u<v\). When both are odd the common phase \(1/2\) forces \(\gamma=1/2\), attained by the one-frequency witness. Otherwise \(L=u+v\) is odd and
\[
                  \gamma(\{u,v\})=\frac{\cos(\pi/L)}{1+\cos(\pi/L)}.
\]
Indeed \(\gcd(u,L)=1\), so some multiple of \(2\pi/L\) gives both cosines the value \(-\cos(\pi/L)\). This proves the lower bound even for signed coefficients. The normalized weighted sum \(F(t)=(v\cos(ut)+u\cos(vt))/L\) has derivative proportional to \(\sin(ut)+\sin(vt)\). At a critical point either \(t=2\pi j/L\) or \((v-u)t=(2j+1)\pi\). In the second case \(F(t)\ge-(v-u)/L\ge-\cos(\pi/L)\), using concavity of the cosine on \([0,\pi/2]\). Adding \(\cos(\pi/L)\) and normalizing attains the bound. In particular the two square frequencies \(1,4\) give \(1/\sqrt5\), and \(1,9\) give \(1/2\); each constituent frequency alone gives \(1/2\).

There is an exact integer and spectral example with infinitely many tests. Take \(K=q^2>1\) and \(G=\{K^j:j\ge0\}\). If \(K\) is odd, the even integers attain density \(1/2\) and the common phase \(1/2\) gives \(\gamma(G)=1/2\). For even \(K\), put \(L=K+1\) and \(c=\cos(\pi/L)\). Then
\[
              \delta(G)=\frac{K}{2(K+1)},\qquad \gamma(G)=\frac{c}{1+c}.     \tag{4a}
\]
Indeed the distances 1 and \(K\) on any block of \(L\) consecutive integers form the cycle \(C_L\), so at most \(\lfloor L/2\rfloor\) points can occur. Repeating any maximum independent set of this cycle modulo \(L\) attains the bound for all powers because \(K^j\equiv\pm1\bmod L\). For the spectral lower bound, evaluate a normalized witness at \(x=(L-1)/(2L)\). Every nonconstant cosine takes the value \(-c\), so \(a_0\ge c/(1+c)\). The two-frequency witness attains equality. In particular forbidding \(1,4,16,\ldots\) has true density \(2/5\) and witness constant \(1/\sqrt5\), already reached with the first two tests.

## Multiplying scalar witnesses creates nonsquare frequencies

Let \(P_1,P_2\) be normalized witnesses supported on signed squares, with constant terms \(a_1,a_2\le1\). Let \(q^2>2\deg P_1\). In \(P_1(x)P_2(q^2 x)\) the sum of the absolute complex Fourier coefficients over all nonsquare frequencies in absolute value is at least
\[
                         \tfrac12(1-a_1)(1-a_2).                            \tag{4}
\]
Indeed every frequency \(h+q^2 k\) from the product determines its pair of input frequencies uniquely by reduction modulo \(q^2\). Fix two positive input square frequencies \(u^2,v^2\). The two positive frequencies \((qv)^2\pm u^2\) cannot both be squares. If they were \(z^2,w^2\), the right triangle with legs \(z-w,z+w\) and hypotenuse \(2qv\) would have square area \(u^2\), contrary to Fermat's square-area theorem. Of the four signed mixed coefficients at least two therefore lie outside the permitted support, and all four have the same absolute value. Sum over frequency pairs and use that the full nonconstant coefficient mass of each witness is at least \(1-a_i\). Thus any exact-square repair incurs at least the amount (4) in the sum of absolute coefficient changes. [Fermat's descent, in the historical edition of the Arithmetica](https://cs.uwaterloo.ca/~cbruni/CO480Resources/references/CO480MayAug2017/arithmetica.pdf)

## The phase in the prime-by-prime product

There is a separate obstruction in the cube paper's actual CRT product. For \(p=3,7\), the normalized unweighted square Gauss sums at numerator 1 are \(i/\sqrt p\). Choosing numerator \(10\) modulo \(21\) makes both local numerators 1. The normalized sum modulo 21 is therefore \(-1/\sqrt{21}\), although the individual real parts are both zero.

More generally fix primes \(p\equiv3\bmod4\), \(p\le Y\). Take independent root residues with probability \(\lambda_p\) at zero and equal weights on the \(p-1\) units. The local quadratic exponential sums at unit numerators have values
\[
        \frac{p\lambda_p-1}{p-1}\ \pm\
                 i\frac{(1-\lambda_p)\sqrt p}{p-1}.
\]
This follows from the quadratic Gauss sum, with the two signs interchanged by multiplying the numerator by a nonsquare. All complete product sums have nonnegative real part at every numerator for every subproduct of the primes if and only if \(\lambda_p\ge1/p\) for each \(p\) and \(\sum_p\theta_p\le\pi/2\), where \(\theta_p\) is the angle of the local factor with nonnegative imaginary part. Necessity of the individual bound follows from the single primes. If the angle sum exceeds \(\pi/2\), take the first partial sum crossing that value. It is at most \(\pi\), and independent positive signs are realizable by CRT, giving a negative real part. Sufficiency follows by bounding the absolute value of every signed partial sum.

In this model simultaneous divisibility by all the primes consequently has probability at least \(\exp(-C\sqrt Y)\), independently of their number. In fact
\[
 \lambda_p=\frac{1+\tan\theta_p/\sqrt p}{1+\sqrt p\,\tan\theta_p},
 \qquad -\log\lambda_p\ll \sqrt p\,\theta_p .
\]
Use \(\tan\theta\le2\theta\) below \(\pi/4\) and \(-\log\lambda_p\le\log p\) above it, with the endpoint interpreted by continuity. Sum and apply the angle bound. The conclusion uses independence and uniformity on the units. General signed witnesses in the original square problem can have other weights. Likewise (1) constructs integer sets for the specified root bands; the untested square roots still intervene in the growth exponent of \(D(N)\).
