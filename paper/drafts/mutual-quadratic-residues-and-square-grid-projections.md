# Forced square differences under small square projections

Let \(b=\limsup \log D(N)/\log N>3/4\). Suppose that \(A,B\subset[1,N]\) are square-difference-free and have \(N^{b-o(1)}\) points each, along a sequence of scales. Let \(C\subset A\times B\) have size \(N^{2b-o(1)}\), with arbitrary deletions allowed.

At least \(N^{4b-o(1)}\) distinct pairs \((x_1,y_1),(x_2,y_2)\in C\) with \(x_1<x_2,\ y_1<y_2\) admit integers
\[
 1\le U,V\le\sqrt N,\qquad 1\le R\le N,\qquad
 U^2(x_2-x_1)+V^2(y_2-y_1)=R^2.                              \tag{1}
\]
One can require \((x_2,y_1)\in C\) and \((U,V)=1\). Thus one projection \((x,y)\mapsto U^2x+V^2y\) has at least \(N^{4b-1-o(1)}\) conflicting input pairs. We count input pairs even when the map is not injective. The coefficient pair can depend on \(C\).

More generally suppose just that \(C\subset[1,N]^2\) has square-difference-free rows and columns. If at least \(|C|N^{-o(1)}\) corners in \(C\) have both their row and their column of size \(N^{b-o(1)}\), the pair count is at least \(|C|N^{2b-o(1)}\). In particular this applies at \(|C|=N^{1+b-o(1)}\). There is no assumption of exponent oscillation.

## Two independent laws

Fix \(3/4<s<b\), \(\sigma=2s-1\), \(\delta=1-s\), and a constant \(c>0\). Suppose \(e,f\) are independent random odd squarefree numbers in \([N^{1-o(1)},N]\), congruent to \(1\bmod4\), all their primes exceeding \(N^c\). Assume both laws satisfy
\[
  \max_n\Pr[e=n]\le N^{-s+o(1)},\qquad
  \Pr[d\mid e]\le N^{o(1)}d^{-\sigma}\quad(1\le d\le N).       \tag{2}
\]
Then with probability bounded below in terms of \(c\), they are coprime, with \(e\) a square modulo \(f\) and \(f\) a square modulo \(e\).

To prove this fix the number of prime factors and the residue of each prime modulo 4 in increasing order in each law. One may choose classes of probability bounded below since there are only boundedly many, and conditioning preserves (2). Write the counts as \(l,j\). The probability of a common factor is power-small by (2), conditioning on \(e\). On coprime inputs the required indicator is
\[
 2^{-l-j}\prod_{p\mid e}(1+(f/p))\prod_{r\mid f}(1+(e/r)),
\]
where parentheses denote Legendre symbols. The empty and full terms in the expansion both equal 1 by quadratic reciprocity. We show that every other term has power-small mean. We can ignore noncoprime inputs throughout with power-small error.

A pair of subsets of the indexed primes gives \(e=e_1e_2,\ f=f_1f_2\), with subscript 1 for the selected primes. By reciprocity the term equals, up to a fixed sign,
\[
                           (f_2/e_1)(e_2/f_1) .                \tag{3}
\]
Use Jacobi symbols with denominator 1 interpreted as 1. Complementing both subsets leaves the term unchanged on coprime inputs. Split the factors into dyadic size intervals, retaining the original probabilities as subprobabilities in each interval. Use \(N^x,N^y\) for the upper size bounds of \(e_1,f_1\) (1 for singleton unit ranges). By complementing and interchanging the two laws where necessary we have \(x+y\le1+o(1)\), \(x\le y\), and \(y\ge c\) since the term is neither empty nor full. The upper bounds for \(e_2,f_2\) are \(O(N^{1-x}),O(N^{1-y})\).

We use [Heath-Brown's quadratic large sieve, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf). For positive odd squarefree indices \(m\le X,n\le Y\) the matrix \(((n/m))\) has Euclidean operator norm \(\ll_\varepsilon (XY)^\varepsilon (X+Y)^{1/2}\) for each \(\varepsilon>0\). Here and below a subpower notation for this bound uses only fixed polynomial ranges. View (3) as the tensor product of two such matrices, permuting indices. The two probability arrays have Euclidean norms at most \(N^{-s/2+o(1)}\), by the atom bounds and uniqueness of the chosen split. The mean in this box is at most
\[
                  N^{1-(x+y)/2-s+o(1)}.
\]
This saves a power if \(x+y\ge2\delta+\eta\) for a small fixed \(\eta>0\).

## Small selected divisors

Suppose \(x+y<2\delta+\eta\). For fixed \(e_1\) sum the \(f\)-weights against \((f_2/e_1)\), retaining \(f_1\) as index. The resulting array \(a_n=a_n(e_1)\) satisfies
\[
 \sum_n|a_n|\le1,\quad
 \max_n|a_n|\le N^{-\sigma y+o(1)},\quad
 \sum_{p\mid n}|a_n|\le N^{-c\sigma+o(1)}\quad(p>N^c).
\]
The last sum ranges over \(n\) divisible by a fixed \(p\). These follow by dominance by the corresponding marginal of the original \(f\)-law. Put \(F(m)=\sum_n a_n(m/n)\). Choose the least integer \(k\ge1\) with \(ky\ge\delta/\sigma+\eta\). It is bounded in terms of \(c,s,\eta\).

In \(F(m)^k\) keep only tuples of pairwise coprime denominators \(n_i\). The omitted terms have total absolute weight \(O_{k,c}(N^{-c\sigma+o(1)})\) uniformly in \(m,e_1\). Indeed for each possible collision, fix one denominator, sum over its at most \(1/c\) primes and apply the last marginal bound to the other denominator. The retained polynomial has denominator products \(n_1\cdots n_k\le N^{ky}\), odd and squarefree. Its coefficients have total squared modulus at most
\[
            O_{k,c}(1)(\sum_n |a_n|^2)^k\le N^{-\sigma ky+o(1)}
\]
by Cauchy–Schwarz, as each product has at most \(k^{k/c}\) assignments of its primes. Apply the quadratic large sieve at \(m=e_2\), then multiply by the maximum atom of the \(e\)-law and sum over \(e_1\). The integral of \(|F(e_2)|^{2k}\) in the \(e\)-law is thus at most a power-small error plus
\[
                  N^{-s+x-\sigma ky+o(1)}
                        (N^{1-x}+N^{ky}).
\]
The first exponent is at most \(-\sigma\eta+o(1)\). The second one is at most
\[
 -s+2\delta+2\delta^2/\sigma+(1+2\delta)\eta+o(1),
\]
using \(ky\le\delta/\sigma+\eta+y\), \(x+2\delta y\le x+y\). At \(\eta=0\) the bound is negative for \(s>3/4\), as \(s-2\delta-2\delta^2/\sigma=s(4s-3)/(2s-1)>0\). Take \(\eta\) small enough. Hölder now gives a power saving for (3). There are only polylogarithmically many size boxes and boundedly many terms. In the conditioned laws the mutual residue probability therefore tends to \(2^{1-l-j}\). This proves the claim.

## Rich corners and actual integer squares

Use the [rough part theorem with the prime 2](sector-square-tests-on-rough-squarefree-cores.md) to fix \(c>0\). For every sequence of legal one-dimensional sets of size \(N^{b-o(1)}\), at least \(N^{2b-o(1)}\) ordered increasing pairs have gap \(w^2e\) with \(w=N^{o(1)}\), \(e=N^{1-o(1)}\) squarefree, \(e\equiv1\bmod8\) and all primes of \(e\) above \(N^c\).

In fact for each fixed \(\varepsilon>0\), all but at most \(N^{b-\kappa}\) points of **any** legal set in \([1,N]\) have at least \(N^{b-\varepsilon}\) such neighbours on the left, allowing \(w\le N^\varepsilon,\ e\ge N^{1-\varepsilon}\). Here \(\kappa=\kappa(\varepsilon)>0\), for sufficiently large \(N\). Otherwise take a sequence on which the exceptional subset itself has size \(N^{b-o(1)}\), and apply the pair estimate internally. The identical assertion holds for neighbours on the right.

Keep the corners having both degrees \(N^{b-o(1)}\) as in the hypothesis. The rows and columns containing them each number at most \(|C|N^{-b+o(1)}\). The preceding exceptions therefore cost \(o(1)\) of the retained corners for each fixed \(\varepsilon\). Let it decrease sufficiently slowly to zero. At each remaining \((x_2,y_1)\in C\), choose independently and uniformly among the \(N^{b-o(1)}\) good left neighbours \(x_1\) on the row and the \(N^{b-o(1)}\) good upper neighbours \(y_2\) on the column. Write the corresponding gaps as \(d=w_1^2 e,\ h=w_2^2 f\).

For a fixed corner each possible \(e\) occurs at most \(N^{o(1)}\) times by the number of \(w_1\)'s. If \(u\mid e\), then \(u\mid d\). For \(u\le\sqrt N\) there are at most \(uD(\lceil N/u^2\rceil)\le N^{b+o(1)}u^{1-2b}\) possible neighbours in a legal row, by the definition of the upper limit. For larger \(u\) the count is \(\le N/u\le N^b u^{1-2b}\). The column argument is the same. This verifies (2) uniformly.

On a positive proportion of these choices, [Holzer's theorem on minimal solutions](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7016D74F58D7A99CB28679798A61AD2B/S0008414X00025797a.pdf/div-class-title-minimal-solutions-of-diophantine-equations-div.pdf) applied to \(e,f,1\) supplies integers \(u,v,r\) with
\[
 e u^2+f v^2=r^2,\qquad 0<u\le\sqrt f,\quad 0<v\le\sqrt e,\quad 0<r\le\sqrt{ef}.
\]
The side conditions are exactly coprimality, squarefreeness and the two residue tests. Both coefficients are nonzero since \(e,f>1\) are nonsquares, and signs can be chosen positive. Put \(U=w_2u,\ V=w_1v,\ R=w_1w_2r\). Then \(U\le\sqrt h,\ V\le\sqrt d,\ R\le\sqrt{dh}\), giving (1). Divide out \(\gcd(U,V)\) which also divides \(R\). The opposite corner is determined by the two counted endpoints, so counting across corners gives the claimed number of distinct input pairs.

For a subpower-density subset of \(A\times B\), low-degree rows together contain at most \(|B|N^{b-\varepsilon}\) corners for each fixed \(\varepsilon>0\), and columns obey the analogous bound. For \(|C|=N^{1+b-o(1)}\) in the full grid use \(N\) for both projection sizes. This proves the assertions about the hypothesis.

## Distinct projections and the scope of the obstruction

In either application at least \(N^{2b-1-o(1)}\) distinct coprime coefficient pairs are needed to cover the conflicts found above. Fix a retained corner and a projection of height \(H=\max(U,V)\le\sqrt N\). If \(V=H\), choose the left neighbour in at most \(D(N)\) ways. Then \(R^2\equiv U^2 d\bmod H^2\) has at most \(4^{\omega(H)}w_1=N^{o(1)}\) roots modulo \(H^2\). Indeed \(U\) is a unit there. At a prime power \(p^{2j}\parallel H^2\), a zero right-hand side gives \(p^j\) roots with \(p^j\mid w_1\). Otherwise the valuation must be even, say \(2i\), and there are at most \(4p^i\) roots with \(p^i\mid w_1\), by the unit root bound. Since \(R\le\sqrt{2N}H\), there are at most \(N^{1/2+o(1)}/H\) choices of \(R\), each specifying the upper neighbour. For \(U=H\) interchange the two coordinates. The number of primitive projections at height \(H\) is \(O(H)\). Consequently any \(J\ge1\) projections cover at most \(|C|N^{b+1/2+o(1)}\sqrt J\) of the selected pairs by splitting at \(H=\sqrt J\). This also gives the asserted projection count at an individual retained corner.

In particular the largest common subset of two upper-peak seeds working for **every** projection in (1) loses a fixed power in size. Otherwise a sequence of exceptions of size \(N^{2b-o(1)}\) would contradict the theorem. None of this prescribes which projections fail. Even the existence of a successful projection for a single scale would require a further argument for repeated amplification. No convergence or nonconvergence conclusion is obtained.
