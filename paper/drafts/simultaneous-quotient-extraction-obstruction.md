# Limits of extracting an independent set by dividing and rounding

Write \(I_N=[0,N)\cap\mathbb Z\), and \(D(N)\) for the largest cardinality avoiding nonzero square distances there. Let \(a,b\) be its lower and upper growth exponents. Consider the proposed upper transfer
\[
                    D(N)\ \le\ D(H)D(\lceil N/H\rceil) H^{o(1)} .
\]
One approach would select at least \(1/(D(H)H^{o(1)})\) of the points of an optimal set, with injective square-difference-free images under division by \(H\) and rounding. A bound uniform in \(N\) along valley widths \(H\) would permit iteration. We show that **exponent proximity to optimality alone does not guarantee such an extraction**, even for an adaptive choice of origin, divisor, and bounded rounding errors.

## Finite estimate

Fix \(m\ge1\) positive rational slopes \(\beta_i=a_i/b_i\le1/2\) in reduced form. Put \(M_i=\lfloor1/\beta_i\rfloor\). Suppose \(L\) is an integer with
\[
                       D(L)\max_i M_i\le L.
\]
Let \(Z=\max(10,L,m,b_1,\dots,b_m)\). There is an integer square \(Q\) with
\[
                   \log Q\ll m\log^2 Z+\log^3 Z                       \tag{1}
\]
such that for every \(N\ge Q\) there is a square-difference-free \(A\subset I_N\) of size at least \(D(N)/(2Q)\) with the following property.

For each \(i\), each \(t\in\mathbb R,\ E\ge0\), and every \(C\subset A\) admitting a map \(v:C\to\mathbb Z\) with
\[
              |v(x)-(\beta_i x+t)|\le E,\qquad
              v(C)\text{ square-difference-free},
\]
one has
\[
                          |C|\le 16(E+1)\beta_i |A| .                 \tag{2}
\]
The map can make a different rounding choice at each point and need not be injective. For exact floor quotients with \(\beta_i=1/H\) the bound improves to \(8|A|/H\), uniformly in the origin. For square \(H\) this has the right order, since a largest residue class modulo \(H\) in any independent set permits extraction of at least \(1/H\) of its points.

## A colored set of indices for each slope

Write \(c_i=a_i b_i\). On \(I_L\) join distinct \(u,w\) if \(c_i|u-w|\) is a square. Writing \(c_i=h_i d_i^2\) with \(h_i\) squarefree, this means \(|u-w|=h_i k^2\). In each class modulo \(h_i\), quotient coordinates identify the graph with the ordinary square graph on an interval of length at most \(L\).

In these quotient coordinates take the intersection with a translate of a fixed optimal set in \(I_L\), using a shift uniform on \(\{1-L,\ldots,L-1\}\). An individual index has inclusion probability \(D(L)/(2L-1)\). Unite the results over residue classes. Repeat this procedure \(M_i\) times independently, and assign each covered index the number of its first covering trial, starting from 0. The expected number covered is at least \(M_iD(L)/4\), by \(1-(1-p)^M\ge Mp/2\) when \(Mp\le1\). Thus there is a set \(J_i\subset I_L\) of this size or larger with colors \(z_i(u)\in I_{M_i}\) differing across every edge.

## Placing the product of the colored sets

We choose positive integers \(T_i\) and a modulus \(D_0\) so that the following images of different tuples have differences that are nonsquares modulo \(D_0\) **in both directions**.
\[
             B=\left\{\sum_{i=1}^m \big(c_i T_i^2 u_i+z_i(u_i)\big)
                                      \ \middle|\ u_i\in J_i\right\}.   \tag{3}
\]
In particular the images are distinct. An ordered difference has the form
\[
           F(T)=\sum_i n_i T_i^2+z,\quad
           n_i=c_i(u_i-w_i),\qquad z=\sum_i(z_i(u_i)-z_i(w_i)).
\]
Here \(|n_i|\le Z^3,\ |z|\le Z^2\). Some \(n_i\) is nonzero.

First handle the case of just one nonzero \(n_i\) with \(z=0\). The coloring guarantees \(|n_i|\) is not a square. There is a modulus \(D_1\) with \(\log D_1\ll\log^3 Z\) such that every signed integer \(n\) with \(1\le |n|\le Z^3\) and \(|n|\) nonsquare fails to be a square modulo \(D_1\). To see this, sample \(O(\log^2 Z)\) independent odd integers \(d\) uniformly in \([1,Z^6]\). By quadratic reciprocity the Jacobi symbol \((n/d)\) on the units modulo \(8|n|\) is a nonprincipal real character. Indeed an odd prime of odd valuation in \(|n|\) gives a nontrivial Legendre factor, and in the remaining case the factor from 2, possibly multiplied by the one from \(-1\), is nontrivial modulo 8. Half the units give value \(-1\). The unit proportion modulo \(l=8|n|\) is at least \(1/(1+\log_2 l)\), since the \(j\)-th distinct prime dividing \(l\) is at least \(j+1\). Counting complete periods gives probability \(\gg1/\log Z\) of value \(-1\). A union bound over the signed integers proves the assertion on taking the product \(D_1\) of a successful sample. Require \(T_i\equiv1\bmod D_1\) for all \(i\).

For all other ordered differences, take \(k=\lceil C m\log Z\rceil\) distinct primes \(p>Z^6\) of size \(Z^{O(1)}\), available by the elementary Chebyshev bound for prime counts. They are coprime to \(D_1\). Choose all \(T_i\bmod p\) independently and uniformly, independently between primes. At each prime the probability that \(F(T)\) is a nonsquare is at least \(1/3\). Indeed isolate one nonzero term \(n_iT_i^2\). The rest \(u\) is a nonzero constant, or vanishes with probability at most \(2/p\) on varying another active variable. For \(u\ne0\) the Legendre-symbol sum of \(n_i t^2+u\) over \(t\bmod p\) equals \(- (n_i/p)\), by counting factorizations of a nonzero difference of two squares. There are at most two zeros. This proves the stated probability. A union bound over at most \(L^{2m}\) ordered pairs gives simultaneous success for sufficiently large absolute \(C\).

Use the Chinese remainder theorem with \(D_0=D_1\prod p\), taking \(1\le T_i\le D_0\). Then \(\log D_0\ll m\log^2 Z+\log^3 Z\). Since every member of \(B\) lies between 0 and \(2Z^4D_0^2\), the square \(Q=(2Z^2D_0)^2\) satisfies (1) and \(B\subset I_Q\). The property of (3) now holds modulo \(Q\) as well.

## Replication and extraction

Take an optimal \(P\subset I_{\lfloor N/Q\rfloor}\) and let \(A=QP+B\). Between different tuples the modular test forbids square distances. With the tuple fixed, dividing by the square \(Q\) gives the test in \(P\). The representations are unique. By partitioning \(I_N\) into at most \(2Q\) intervals of length at most \(\lfloor N/Q\rfloor\), one gets \(|P|\ge D(N)/(2Q)\).

Fix \(i\), the point of \(P\), and all coordinates except \(u_i\). Along this fiber the target \(\beta_i x+t\) has the form
\[
                  t' + (a_i T_i)^2 u_i+\beta_i z_i(u_i)
\]
with a constant \(t'\) and \(0\le\beta_i z_i(u_i)<1\). Hence \(v(x)-(a_iT_i)^2u_i\) has at most \(2E+2\) integer values. At each value the retained indices form an ordinary square-difference-free set, of size at most \(D(L)\). There were at least \(M_i D(L)/4\) points on the fiber, and \(M_i\ge1/(2\beta_i)\). Summing proves (2). For the floor map only two offsets occur, and \(M_i=H\) when \(\beta_i=1/H\).

## How large a menu can be excluded

For any fixed \(0<\epsilon<1\), all integer divisors \(2\le H\le X=(\log N)^{1-\epsilon}\) can be covered simultaneously, with \(|A|\ge D(N)N^{-o(1)}\), at all sufficiently large \(N\). Indeed the [Bloom–Maynard bound](https://arxiv.org/abs/2011.13266) gives \(D(L)/L\ll_B(\log L)^{-B}\) for every fixed \(B\). Take \(\log L\sim(\log N)^{\epsilon/4}\) and \(B>4/\epsilon\). Now \(XD(L)\le L\) and (1) gives \(\log Q=o(\log N)\).

Without using a density theorem, \(a<1\) suffices for a slowly growing choice \(X(N)\to\infty\). For each finite menu some \(L\) then meets the size requirement. Increase the menu to \(2,\ldots,j\) only after \(\log(2Q_j)\le(\log N)/j\). If \(b<1\), any \(X(N)\to\infty\) satisfying \(X\log^2 X=o(\log N)\) works. Indeed \(L\) can then be polynomial in \(X\) by the definition of \(b\).

In particular after retaining even \(H^{-o(1)}\) of \(A\), every further selection with independent quotient, allowing errors \(E=H^{o(1)}\), still takes at most an \(H^{-1+o(1)}\) fraction of the retained points. This is polynomially below \(1/D(H)\) on a valley sequence with \(a<1\). The conclusion holds on upper peaks of \(D\) as well. The small loss measured in powers of \(N\) can be large when measured in powers of \(H\). The construction gives no such obstruction for exact maximizers, for sets of size \(D(N)H^{-o(1)}\), or for arguments that build a new independent set without a map close to affine compression. It does not disprove the proposed capacity inequality or decide convergence.
