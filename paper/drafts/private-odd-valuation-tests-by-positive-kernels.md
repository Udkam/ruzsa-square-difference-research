# Many differences survive private prime-divisibility tests

This argument needs neither nonconvergence nor the exclusion of squares. It limits one approach to the [either-endpoint criterion](either-endpoint-private-square-tests.md). The symmetric-difference condition below is stronger than even valuations there.

## Statement

Let \(1/2<s<1\), \(\sigma=2s-1\), \(A\subset[1,N]\cap\mathbb Z\), \(M=|A|\ge N^{s-o(1)}\). Assume each arithmetic progression of length \(l\le N\) and positive square step contains at most \(C_N M(l/N)^s\) points of \(A\), where \(C_N=N^{o(1)}\). Give each \(x\in A\) a prime list \(S_x\) of size at most \((\log N)^D\), where \(0\le D<1/(1-\sigma)\).

At least \(M^2N^{-o(1)}\) pairs \(x<y\) have even valuations of \(y-x\) throughout \(S_x\cup S_y\). Moreover no prime of \(S_x\triangle S_y\) divides \(y-x\) on the counted pairs. Primes above \(N\) can be ignored. More generally it suffices that for some fixed \(0<\theta<\sigma\)
\[
\max_x\sum_{p\in S_x,\ p\le N}p^{-\theta}=o(\log N).
\]
The size hypothesis implies this by taking \(D(1-\theta)<1\) and summing over the first \(\lfloor(\log N)^D\rfloor\) positive integers.

For legal sets of size \(N^{b-o(1)}\) where \(b=\limsup \log D(N)/\log N\), the progression hypothesis follows for every \(1/2<s<b\). Indeed the count is at most \(D(l)\le N^{o(1)}l^b\) uniformly for \(l\le N\), by dividing the step out and using the definition of the upper limit.

## Positive matrices with a specified off-diagonal support

Choose \(0<\xi<\alpha<1\) with \(\alpha+2\xi<\sigma-\theta\). For each prime \(p\le N\) put \(c=p^\alpha\) and
\[
a_{2h}=(c/p)^h,\qquad a_{2h+1}=(c/p)^h(c-1)/(p-1),\qquad f=-1/(p-1).
\]
For \(j=1\) use the coefficient matrix on the two labels (listed, unlisted)
\[
B_1=\begin{pmatrix}a_1& f\\ f& f^2/a_1\end{pmatrix}.
\]
For \(j\ge2\) use \(B_j=\operatorname{diag}(a_j,0)\). All are positive semidefinite. Their indices on \(A\) are the membership indicators of \(p\) in the two lists, with the listed label first. Write \(B_{p,j}(x,y)\) for the resulting entry. The Ramanujan sum
\[
C_{p^j}(d)=p^j{\bf1}_{p^j\mid d}-p^{j-1}{\bf1}_{p^{j-1}\mid d}
\]
is also a positive semidefinite matrix in \(d=y-x\), being a sum of primitive-character Gram matrices. For \(q\) with prime factors at most \(N\) define
\[
K_q(x,y)=\prod_{p^j\parallel q} B_{p,j}(x,y) C_{p^j}(y-x).
\]
Other \(q\) contribute zero. Entrywise products preserve positivity. Thus \(K_{\le R}=\sum_{q\le R}K_q\) dominates the all-ones matrix in positive semidefinite order. Its entries are \(O_\alpha(R^3)\), since the absolute value of each summand is at most \(q C_\alpha^{\omega(q)}\ll_\alpha q^2\).

For \(d\ne0\) the untruncated sum is finite and factors over primes. At a prime listed twice the factor equals
\[
\sum_{j=0}^{v_p(d)}p^j(a_j-a_{j+1})
=\begin{cases}(pc)^h(p-c)/(p-1)&v_p(d)=2h,\\0&v_p(d)=2h+1.\end{cases}
\]
This follows by cancellation of each consecutive even-odd pair. At a prime listed once it is \(p{\bf1}_{p\nmid d}/(p-1)\). The factor at a prime listed zero times may be signed. Only the zeros of the full product are needed.

## Absolute tail in the pair average

Write \(\operatorname{sf}(e)=\prod_{v_p(e)\ {\rm odd}}p\). For fixed \(x\) and uniform \(y\in A\),
\[
\Pr[0\ne y-x\equiv0\bmod e]\ll C_N e^{-s}\operatorname{sf}(e)^{1-s}.
\]
If \(e\operatorname{sf}(e)\le N\), split into \(\operatorname{sf}(e)\) square-step classes. Otherwise there are at most \(2N/e\) possible nonzero shifts, and \(1/M\le C_N N^{-s}\) by the length-one hypothesis. This bound costs just one factor \(O(C_N)\) for the whole divisor.

For \(d\ne0\) put
\[
W_x(d)=\prod_{p\le N}\left(1+\sum_{j\ge1}p^{j\xi}B_{p,j}(x,x)|C_{p^j}(d)|\right).
\]
By Cauchy–Schwarz on the positive coefficient matrices and then on \(q\),
\[
\sum_q q^\xi |K_q(x,y)|\le\sqrt{W_x(d)W_y(d)}.
\]
Unlisted primes contribute at most
\[
\prod_{p\nmid d}(1+O_\alpha(p^{-1-\alpha+\xi}))
\prod_{p\mid d}(1+O_\alpha(p^{-\alpha+\xi}))=N^{o(1)}
\]
uniformly, using \(\omega(|d|)=o(\log N)\). For listed primes majorize the absolute Ramanujan sum by the sum of its two divisibility terms. Expand across primes and apply the composite-divisor bound once. The resulting local cost at level \(j\) is
\[
p^{j\xi}a_j\sum_{i=j-1}^j p^{(1-s)(i+(i\bmod2))}.
\]
For \(j=2h\ge2\) this is \(2p^{-(\sigma-\alpha-2\xi)h}\). For \(j=2h+1\) it is \(O(p^{-(\sigma-\alpha-2\xi)h-\sigma+\alpha+\xi})\). Summing gives a factor \(1+O(p^{-\theta})\) at each listed prime. Consequently \(\mathbb E_y{\bf1}_{d\ne0} W_x(d)\le N^{o(1)}\) uniformly. Symmetry and the arithmetic-geometric mean inequality bound the off-diagonal average of the absolute tail above \(R\) by \(N^{o(1)}R^{-\xi}\).

For any fixed sufficiently small \(r>0\), take \(R=N^r\). The total normalized pair average of \(K_{\le R}\) is at least one. Its diagonal costs \(O(R^3/M)=o(1)\). On failing distinct pairs it equals the negative of the tail, with total absolute cost \(o(1)\). The remaining pairs have mass \(\gg R^{-3}\) by the entry bound. Halve for order and let \(r\) be arbitrarily small.

Odd valuations detect every positive nonsquare when all prime factors are available. Under this theorem's budget, assigning such certificates to one or both endpoints cannot reject all but a power-small fraction of pairs. A nonsquare unit at a listed prime can still reject a pair. The argument leaves the growth-exponent question unresolved.
