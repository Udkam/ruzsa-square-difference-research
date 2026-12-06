# Simultaneous near hits on private prime lists

This argument extends the [Taylor method for robust prime certificates](weighted-taylor-bound-for-prime-cylinders.md) to the **actual increasing order** of integer points, and to any fixed number of simultaneous comparisons. The error counts even zero residues as failures. We do not assume that the integer points admit any certificate.

## Statement for integer sets

Let \(3/4<s<1\), \(0<\epsilon<2s\). Suppose the uniform law on \(A\subset[0,N)\cap\mathbb Z\) assigns at most \(C(L/N)^s\) to each progression with a square step and \(1\le L\le N\) positions. This holds with \(C=1\) for exact optimizers on left records of \(D(N)/N^s\). By [uniform amplification](nested-interval-amplification.md), for some \(s>3/4\) and a fixed \(C\) it holds at **every** scale on sets of size at least a fixed positive fraction of \(D(N)\) with no square differences. Indeed a square-step progression holds at most \(D(L)\) elements of such a set.

Give each point an arbitrary list of odd primes of product \(\le N^{2s-\epsilon}\) and with at most \(k\) members, \(k\ge1\). Take a fixed number \(h\ge2\) of disjoint, chronologically ordered subsets of \(A\), each of size \(\ge\rho |A|\) for fixed \(\rho>0\). Sample one point independently and uniformly in each, obtaining \(x_1<\cdots<x_h\). Pick any simple graph on these roles with \(m\ge1\) edges. On each edge \(ij,\ i<j\), and each prime in both endpoint lists, ask if
\[
                \chi_p(x_j-x_i-a_{ijp})=\epsilon_{ijp}
\]
for a prescribed residue \(a_{ijp}\) and sign \(\epsilon_{ijp}=\pm1\). The quadratic character is zero on zero. The demands can vary arbitrarily by edge and prime but are fixed before sampling. Let \(K\) count all common tests and let \(W\) be the sum of \(\lceil\log p\rceil\) over failed tests, counting multiplicity across edges.

There are \(c>0,\ C_1,C_2<\infty\) depending only on the fixed parameters such that, with \(H=\lceil C_1 k^{1-c}\rceil\),
\[
             e^{-C_2 H}\le
               \mathbb E[2^K{\bf1}_{W\le H}]\le e^{C_2 H}.            \tag{1}
\]
In particular the probability of such a tuple is at least \(2^{-mk}\exp(-C_2H)\). For a common list of exactly \(k\) primes the matching upper bound is \(2^{-mk}\exp(C_2H)\). Both describe the event with the allowed failures. In the all-square, unshifted problem one can delete primes of product at most \(e^H\) and get simultaneous **unit squares** in the prescribed direction at all remaining shared primes on every edge. Unit squares at odd primes lift to arbitrary precision. The deleted primes can depend on the tuple. For a common list, by pigeonholing their squarefree product, a single deletion works for at least \(2^{-mk}\exp(-O(H))\) of the tuples. This also holds for private lists with the same worst-case probability.

Since the maximum possible \(k\) under the product bound is \(O(\log N/\log\log N)\), this is a fraction \(N^{-o(1)}\). If there are many points, choose separated quantile blocks for the roles. The progression bound with step one shows the gaps between these blocks can be chosen \(\gg_{h,C,s}N\).

## Reduction to a mass bound

For each normalized law \(\mu_i\) used in the theorem, each residue modulo \(1\le v\le N^{2s-\epsilon}\) has probability \(\le C_0 v^{-1/2-\delta}\) for some fixed \(\delta>0\). If \(v\le\sqrt N\), split the residue into \(v\) classes modulo \(v^2\) and use the progression bound to get \(O(v^{1-2s})\). If \(\sqrt N<v\le N\), at most \(2N/v\) points occur, each of mass \(O(N^{-s})\), and \(N^{1-s}/v\le v^{1-2s}\). For \(v>N\) at most one occurs. Take any \(0<\delta<\min(2s-3/2,\ s/(2s-\epsilon)-1/2)\). The constant absorbs \(1/\rho\). The rest of the proof needs just this mass bound, including at divisors of individual lists, and independence.

## A generating polynomial

Write \(l_p=\lceil\log p\rceil\). At each common test let \(B=\epsilon_{ijp}\chi_p(x_j-x_i-a_{ijp})-{\bf1}_{x_j-x_i=a_{ijp}\bmod p}\). Thus \(B=1\) on a pass and \(-1\) on every failure. Define
\[
                       F(z)=\mathbb E\prod(1+(1-z^{l_p})B).
\]
The product uses the actual common tests. We have \(F(1)=1\). We prove
\[
              \max_{|z|\le e^\eta}|F(z)|\le\exp(C_3 k^{1-c})           \tag{2}
\]
for some fixed \(\eta,c>0\).

Expand by selecting a squarefree product \(v_e\) of primes at every edge \(e\), with divisibility of both endpoint lists imposed. Use 1 for the empty choice. Group the nonempty terms by an edge with maximal \(v=v_e>1\), resolving ties in a fixed order. Freeze all samples except those at the two ends \(i,j\) of this edge. Every other edge has at least one frozen endpoint since the graph is simple. Its packet therefore ranges over divisors of a frozen list product. Once these packets are fixed, their divisibility indicators and \(B\)-factors separate as a product of a function at \(i\), a function at \(j\) and a constant, each bounded by one in modulus.

Let \(\alpha_{i,v}\) be the probability that role \(i\) has all primes dividing \(v\) on its list. The signed marginal vector at \(i\) modulo \(v\), including this requirement and any separated bounded factors, has squared Euclidean norm at most \(C_0 v^{-1/2-\delta}\alpha_{i,v}\). The operator norm of the maximal edge's convolution matrix is at most \(\prod_{p\mid v}(\sqrt p+1)\) by CRT. At a prime this follows by the Fourier bound \(\sqrt p\) for the character and the norm one of a translated point mass. The Fourier bound follows by permuting the nonzero frequencies under unit scaling and using Parseval. Thus before the scalar polynomial factors the term is bounded by
\[
                 C_0\,2^{\omega(v)}v^{-\delta}
                              \sqrt{\alpha_{i,v}\alpha_{j,v}} .
\]
Use \(v^{-\delta}\le\prod_e v_e^{-\delta/m}\) and \(|1-z^{l_p}|\le(1+e^\eta)p^\eta\). Choose \(0<\eta<\delta/m\) and \(0<c\le\delta/m-\eta,\ c<1\). The product bound now has an edge factor \(b(w)=C_4^{\omega(w)}w^{-c}\) for each packet \(w\), in addition to the outside constant and the square root of the two probabilities.

For every list product \(q\),
\[
            \sum_{w\mid q}b(w)=\prod_{p\mid q}(1+C_4p^{-c})
                                  \le\exp(O(k^{1-c})),
\]
by ordering the distinct primes and summing \(j^{-c}\). This sums each nonmaximal edge after freezing. For the maximal edge use
\[
   \sum_v b(v)\sqrt{\alpha_{i,v}\alpha_{j,v}}
      \le\left(\sum_v b(v)\alpha_{i,v}\sum_v b(v)\alpha_{j,v}\right)^{1/2}
      \le\exp(O(k^{1-c})).
\]
Here each individual sum is an average of the same divisor bound. After distributing the saving we only sum nonnegative upper bounds, so we can drop the ordering of packet sizes in these sums. Average over the frozen samples, sum over the \(m\) possible maximal edges and add the empty term. This proves (2) even if the overall union of primes is enormous.

## Extracting the two bounds

By Cauchy's coefficient estimate and (2), the sum of absolute coefficients of \(F\) above degree \(H\) is at most \(1/2\) for \(C_1\) sufficiently large. Degrees up to \(H\) must then contribute at least \(1/2\) in absolute sum. Each individual sample polynomial has the form \(z^W\prod_{\rm passes}(2-z^{l_p})\), so contributes nothing in these degrees unless \(W\le H\). The sum of its absolute coefficients through degree \(H\) is at most
\[
              e^{2H}\,2^K\prod_{\rm passes}(1+e^{-2l_p}/2)
                         \le e^{2H+O(m)}2^K,
\]
by evaluating its absolute majorant at \(e^{-2}\) and using \(\sum_p p^{-2}<\infty\). This proves the lower bound. At \(z=e^{-2}\) every sample polynomial is positive. For \(W\le H\) its value is at least \(2^K e^{-(2+\log2)H-O(m)}\), by the analogous product with minus signs and the bound \(H\) on the number of failures. Apply (2) again for the upper bound.

In the sparse regime \(\max_x\sum_{p\text{ on list of }x}p^{-c}=o(1)\), the nonempty terms in (2) actually have absolute sum \(o(1)\), by deleting the empty packet from the maximal-edge sum. Then \(F(0)=\mathbb E[2^K{\bf1}_{W=0}]=1+o(1)\). The general estimate (1) allows even one small prime to be indispensable on every tuple. It does not imply an integer square difference or equality of the growth exponents.
