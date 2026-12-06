# Prime powers and the cost of directional exceptions

The [tuple theorem](simultaneous-near-hits-on-private-prime-lists.md) allows arbitrary quadratic character demands at first precision. For a single pair and a square demand there is a stronger statement. It combines the [variable-depth sector kernels](variable-symmetric-depth-kernels-and-ordered-square-pairs.md) with [weighted Taylor truncation](weighted-taylor-bound-for-prime-cylinders.md).

## Statement

Suppose the uniform probability \(\mu\) on \(A\subset[0,N)\cap\mathbb Z\) gives every progression of positive square step and \(1\le L\le N\) positions mass \(\le C_N(L/N)^s\), where \(C_N=N^{o(1)}\), \(3/4<s_0<s<1\). Assign each point a private modulus \(m_x\ge1\). For fixed \(\delta>0\) assume
\[
             w_{s_0}(m_x)^{-1}=m_x^{s_0}\operatorname{sf}(m_x)^{s_0-1}
                                  \le N^{s-\delta}.
\]
The weight is the same as in the [ordered packing bound](ordered-period-cost-outside-finitely-many-primes.md). In particular every modulus \(m_x\le N^{1+o(1)}\) works for a suitable \(\delta\). Let \(k\ge1\) bound the number of distinct primes of the form \(4j+3\) in any one modulus, taking the effective maximum or 1 if larger.

There are \(|A|^2 N^{-o(1)}\) or more ordered pairs \(x<y\), of distance \(n=y-x\ge N^{1-o(1)}\), such that with \(g=\gcd(m_x,m_y)\),

* \(n\) is a square modulo the full \(2\)-part of \(g\) and the parts at every \(p=1\bmod4\).
* At each \(p=3\bmod4\) dividing \(g\), either \(p^{v_p(g)}\mid n\) or \(v_p(n)<v_p(g)\) is even. In the latter case the unit part is a square except possibly at a set of primes \(E\) of total cost \(\sum_{p\in E}\lceil\log p\rceil\le H=C_1 k^{1-c}\), for fixed \(c,C_1>0\).
* \(\gcd(n,g)=N^{o(1)}\). Thus the product over failed primes of the **minimal detecting powers** \(p^{v_p(n)+1}\) is \(N^{o(1)}\). The product of their full assigned powers need not be small.

An exhausted odd precision may hide an odd valuation. No assertion beyond the shared precision is intended. The exceptions are exclusively **unit signs**. Every actual modular failure at a prime in \(E\) reverses to a local square if the sign of the difference is reversed at that prime.

## Recursive kernels

Use the notation of the variable-depth sector proof. At an odd prime set \(c_p=\sqrt p\) for \(p=1\bmod4\), \(c_p=p^{2s_0-1}\) otherwise, and \(b_p=(p-c_p)/(p-1)\). At precision \(2e\) use a mean-one convolution kernel with value on units
\[
            b_p(1+t_p\chi_p(n)),\qquad
   t_p=1\ (p=1\bmod4),\quad t_p=1-z^{\lceil\log p\rceil}\ (p=3\bmod4).
\]
It is zero at valuation one. For \(p^2\mid n\) multiply the precision \(2e-2\) kernel at \(n/p^2\) by \(pc_p\), starting with kernel one at precision zero. Use the same dyadic kernel as in the sector proof. Take odd precisions by averaging the next even precision over its lifts. All kernels are consistent under lowering precision. For odd \(p\), at terminal precision one the zero residue has value \(c_p\). The corresponding dyadic value is \(\sqrt2\). A nonzero entry at 2 is supported on squares at the stated precision.

At \(z=1\) all odd-prime Fourier coefficients are nonnegative. At first conductor \(p\) they are
\[
              (c_p-1)/(p-1)\ +\ b_p t_p\,(\pm\tau_p)/p ,
\]
where \(\tau_p\) is the quadratic Gauss sum. At conductor \(p^2\) they are \(c_p/p\), and deeper conductors inherit coefficients two levels lower times \(c_p/p\). Thus for \(p=3\bmod4\), on \(|z|\le e^\eta\) each coefficient in absolute value is at most \(1+C p^{-c}\) times its value at 1, with \(0<\eta<2s_0-3/2\) and \(c=2s_0-3/2-\eta\). There is at most one such factor **per prime**, even at arbitrary depth. The coefficients at 2 are independent of \(z\) and lie in the sector of half-angle \(3\pi/8\).

At each ordered pair take the product \(P_z(x,y)\) of the kernels at the minimum of the two assigned precisions. A local matrix at varying precision is the all-ones matrix plus the successive precision increments, each restricted at both ends to points assigned at least that precision. Each increment introduces only the Fourier characters of that exact conductor. Thus each product term is a scalar times a positive semidefinite rank-one matrix (a character gated at the required depths). For a nonzero term all the involved primes occur at some one point. Consequently the absolute scalar at \(|z|\le e^\eta\) is at most \(\exp(O(k^{1-c}))\) times its absolute value at 1, by the sum of \(p^{-c}\) over at most \(k\) distinct primes.

## Real order and the Taylor estimate

Choose \(1-s<\alpha<1/4\). Let \(w_T\) be the positive half-line Gamma kernel \(t^{\alpha-1}e^{-\pi t}{\bf1}_{t>0}\), normalized to integral one and smoothed by the Gaussian \(T e^{-\pi T^2t^2}\). Its Fourier multiplier has absolute argument at most \(\alpha\pi/2\) and is bounded away from zero near frequency zero uniformly for \(T\ge1\). Put
\[
                  F(z)=\mathbb E_{\mu\otimes\mu}
                       P_z(x,y)w_T((y-x)/N).
\]
In Fourier inversion each gated character contributes a squared modulus of a modulated sum. At \(z=1\), the product of its scalar and the Gamma multiplier has real part at least a fixed positive fraction of its modulus, since \(3\pi/8+\alpha\pi/2<\pi/2\). The empty character near frequency zero alone gives \(F(1)\gg1\). Termwise domination gives
\[
               \max_{|z|\le e^\eta}|F(z)|\le \exp(O(k^{1-c})) F(1).
\]
Cauchy's estimate shows that the coefficients through degree \(H=\lceil C_1 k^{1-c}\rceil\) have absolute sum at least \(F(1)/2\) for sufficiently large \(C_1\). Every active asymmetric unit of nonsquare sign contributes a factor \(z^{\lceil\log p\rceil}\), so only pairs obeying the required sign budget can contribute at these degrees. An earlier failure of the valuation test annihilates the entire entry.

## Removing diagonal, short and highly divisible pairs

For \(d=\gcd(|y-x|,g)\) and \(R(d)=d\,\operatorname{sf}(d)\), the sum of absolute coefficients of \(P_z(x,y)\) is at most \(O(3^{\omega(m_x)})/w_{s_0}(d)\). This follows from the valuation recursion, the terminal factors at odd depths and the absolute coefficient sum at each unit. For 2 use a fixed constant factor. Both \(3^{\omega(m_x)}\) and the number of divisors of \(m_x\) are \(N^{o(1)}\) uniformly, because \(w_{s_0}(m_x)^{-1}\ge m_x^{2s_0-1}\).

For a fixed \(x\) and a divisor \(d\mid m_x\), the mass of \(y\ne x\) with \(d\mid y-x,\ |y-x|\le vN\), for \(0<v\le1\), is
\[
                    \ll C_N v^s w_s(d).
\]
When \(R(d)\le vN\) split into \(\operatorname{sf}(d)\) rows of square step \(R(d)\) in the two wings. Otherwise count at most \(2vN/d\) nonzero multiples, each of mass \(\le C_N N^{-s}\), and use \(vN<R(d)\). The ratio \(w_s(d)/w_{s_0}(d)=R(d)^{-(s-s_0)}\) gives summable savings after paying the subpower divisor count.

Use \(w_T(t)\ll_\alpha \min(T^{1-\alpha},|t|^{\alpha-1})\). On dyadic distance shells the **absolute coefficient sums** lost at \(0<|y-x|\le uN\) or \(R(d)>V,\ y\ne x\) are at most
\[
                      N^{o(1)}\big(u^{s+\alpha-1}+V^{-(s-s_0)}\big).
\]
Choose \(u=N^{-o(1)}\to0,\ V=N^{o(1)}\to\infty\) to make this \(o(1)\). Take \(T=u^{-1}\log N\). The diagonal costs at most \(N^{-\delta+o(1)} T^{1-\alpha}=o(1)\). Negative distances below \(-uN\) are negligible by the Gaussian tail. On the remaining pairs the full absolute coefficient sum times the real weight is at most \(N^{o(1)}\). The positive low-degree contribution now proves the count, the distance and the gcd bound. Since \(k=O(\log N/\log\log N)\), the cost of the minimal detecting powers follows.

## Paying for the detecting powers and all shared divisibility

There is a quantitative variant which replaces \(s_0\) in the period cost hypothesis by **\(3/4\)**. Now let \(k\) be the maximum number of distinct primes of *any* type in a list, or one if larger. Put \(L=1+\log(2C_N)+k^{1-c'}\) for a fixed \(c'>0\) selected below. For a pair meeting the valuation and symmetric sign requirements of the statement, put
\[
    d=\gcd(n,g),\qquad
    W=\sum_{p\mid d}2\lceil v_p(d)/2\rceil\lceil\log p\rceil
                    +\sum_{p\in E}\lceil\log p\rceil ,
\]
where \(E\) is exactly the set of sign failures. Write \(K=\omega(g)\). In an independent sample \(x,y\) from \(A\), let \(G\) mean that \(n=y-x\ge N e^{-C_5L}\), all the valuation and symmetric requirements hold, and \(W\le C_6 L\). For sufficiently large constants and all large \(N\),
\[
                    e^{-C_7L}\le\mathbb E[2^K{\bf1}_G]\le e^{C_7L}.       \tag{6}
\]
In particular for a common modulus with \(k\to\infty\) and \(\log C_N=o(k)\), the probability is \(2^{-k}\exp(o(k))\) and \(\log R(d)+\sum_{p\in E}\log p=o(k)\). Constants can depend on \(s,\delta\). This estimate pays for all prime types in \(k\), whereas the earlier sign-only estimate uses only deformed primes and is independent of \(C_N\).

### Mean-preserving deformation

Replace every \(c_p\) in the odd-prime kernels, including in \(b_p\), by \(\sqrt p\,z^{2l_p}\), \(l_p=\lceil\log p\rceil\). Keep \(t_p\) as above. At 2 replace the recursion multiplier \(2\sqrt2\) by \(2\sqrt2 z^{2l_2}\), and the dyadic unit parameter \(1-1/\sqrt2\) by \(1-z^{2l_2}/\sqrt2\), also at the initial depth. The kernels still have mean one and consistent projections. The product entry of a pair is zero for an inadmissible valuation or failed protected sign. Otherwise it contains \(z^W\) as a factor, including the final odd-depth zero class. At 1 the same sector and positivity proof applies.

Choose \(s_1\) strictly between \(3/4\) and \(s\), so close to \(3/4\) that \(w_{s_1}(m_x)^{-1}\le N^{s-\delta/2}\). This is possible since \(R(m_x)\le m_x^2\le N^{4s}\). Choose \(\eta>0\) sufficiently small that \(3\eta<s_1-3/4\). On \(|z|\le e^\eta\) the scalar of any gated frequency of reduced conductor \(f\) is at most
\[
                           C^{\omega(f)}R(f)^{s_1-1}
\]
in absolute value. Indeed each two-level recursion contributes at most \(p^{-1/2+6\eta}\), since \(l_p\le3\log p\). The first odd-prime conductor satisfies the same bound up to an absolute constant, by the displayed first-conductor formula, and the first few dyadic conductors have bounded coefficients. The common gate for exact conductor \(f\) is \(f\mid m_x\) at each end. There is no charge for omitted characters.

### Frequency estimate

Write \(\mu_f(x)=\mu(x){\bf1}_{f\mid m_x}\), \(a_f=\sum_x\mu_f(x)\). In estimating the smoothed Fourier integral in absolute value replace the Gamma multiplier by its real part times a fixed constant. Then extend the numerator sum at each \(f\) from primitive numerators to all numerators, since the integrands are now nonnegative squared moduli. Orthogonality and Fourier inversion bound the result before the conductor scalar by
\[
             O\big(f a_f C_N(w_s(f)+N^{-s}T^{1-\alpha})\big).
\]
Indeed orthogonality imposes \(f\mid y-x\), and the non-diagonal distance estimate in the preceding section applies to \(f\), summed over dyadic shells. For the Gaussian distance weight \(\exp(-\pi(t/v)^2)\), \(0<v\le1\), the same argument gives \(O(f a_f C_N(v^s w_s(f)+N^{-s}))\), using the exponential tail on shells larger than \(v\). It also applies to no real weight with \(v=1\), using just frequency zero in the real variable.

After multiplication by the scalar bound, the first term sums over \(f\) at cost
\[
 \sum_f a_f C^{\omega(f)} R(f)^{-(s-s_1)}
       \le \max_x\prod_{p\mid m_x}
           \left(1+2C\sum_{j\ge1}p^{-2j(s-s_1)}\right)
       \le \exp(O(k^{1-c'})),\qquad c'=2(s-s_1).
\]
This interchange simply averages the divisor sum over the private lists. In the second term use \(fR(f)^{s_1-1}=1/w_{s_1}(f)\le1/w_{s_1}(m_x)\) whenever \(f\mid m_x\), as is clear prime by prime. The divisor count and \(C^{\omega(f)}\) cost \(N^{o(1)}\). Thus for any \(T=N^{o(1)}\) we have \(\sup |F(z)|\le e^{O(L)}\) on the complex disk. At \(r=e^{-2}\) every entry is nonnegative. The weighted Gaussian estimate implies
\[
        \mathbb E[P_r(x,y){\bf1}_{|y-x|\le vN}]
                   \le e^{O(L)}v^s+ N^{-\delta/2+o(1)}.              \tag{7}
\]

### Controlling the truncation in real space

Cauchy's estimate with \(H=\lfloor C_6 L\rfloor\) leaves an absolute sum bounded below by a positive constant in degrees through \(H\). The sum of absolute coefficients of each entry through degree \(H\) is bounded by \(e^{2H+O(1)}P_r(x,y)\). To see this, evaluate the absolute majorant at \(r\). All monomials for shared divisibility keep their sign. At most one unit factor per prime changes \(p-\sqrt p\,r^{2l_p}\) to \(p+\sqrt p\,r^{2l_p}\), or \(2-r^{l_p}\) to \(2+r^{l_p}\) in bounding that factor. Their ratio costs \(1+O(p^{-2})\), with an absolute factor at 2. There is no contribution in the truncated degrees if \(W>H\).

By (7) and dyadic summation the short pairs \(|y-x|\le uN\) cost at most
\[
                e^{O(L)}u^{s+\alpha-1}
                      + e^{O(L)}N^{-\delta/2+o(1)} T^{1-\alpha}
\]
for \(T^{-1}\le u\), treating distances below \(1/T\) together. Take \(u=e^{-C_5L}\) for sufficiently large \(C_5\), after choosing \(C_6\), and \(T=u^{-1}\log N\). This costs less than half the fixed lower bound, even if \(L\) is bounded. The negative tail costs \(o(1)\) by the Gaussian tail and the unweighted bound on \(\mathbb E P_r\). It remains to translate from entries to \(2^K\). On admissible pairs of cost \(\le H\),
\[
                         2^K e^{-O(L)}\le P_r(x,y)\le 2^K e^{O(L)} .
\]
Indeed their monomial \(r^W\) costs \(e^{-2H}\), all divisibility factors other than this monomial are between 1 and \(e^{O(H)}\), and at most \(O(H)\) primes can contribute an exhausted depth or a failed sign in place of a factor 2. The remaining unit multipliers relative to 2 have product between \(e^{-O(1)}\) and \(\prod_{p\mid g}(1+O(1/p))=\exp(O(\log(2k)))\), up to an absolute dyadic factor. The real weight on retained pairs is \(\le e^{O(L)}\). These bounds prove the lower estimate in (6) and the upper estimate follows from (7) with \(v=1\).

## Consequences and limitation

In the sign-only version one can keep some odd asymmetric primes undeformed with the same kernel and angle \(\arctan((p-c_p)/(\sqrt p(c_p-1)))\). It suffices that their total angle on each list, plus \(3\pi/8\) if 2 is present, has fixed upper bound \(<s\pi/2\). Choose \(\alpha>1-s\) accordingly. The coefficient at 1 of a retained odd prime is then sectorial. Count only deformed primes in \(k\) for this version. Equation (6) still counts all primes. This also gives the exact all-tests conclusion when all directional primes are covered by the angle budget.

For a fully certified family meeting the mass hypothesis, every pair produced by the theorem must fail on at least one of the small-cost directional primes. Since there are only \(N^{o(1)}\) possible products of minimal detecting powers, a common such product can be fixed on \(|A|^2N^{-o(1)}\) pairs. This gives no single product valid on **all** pairs inside a large subfamily, and does not resolve the integer exponent problem.
