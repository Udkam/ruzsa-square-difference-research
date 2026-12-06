# Many squarefree parts with many square dilations at a common center

Fix \(3/4<s<1\), and suppose
\[
 M=D(N),\qquad M/N^s=\max_{1\le X\le N}D(X)/X^s .
\]
Take an extremal set \(A\subset[1,N]\). Write \(\rho=M/N,\ \delta=1-s,\ r=(1+\delta)/4,\ J=\lfloor N^r\rfloor,\ H=\lceil N/J^2\rceil\). All intervals of counting variables below are integer intervals. Write \(\operatorname{sf}(d)\) for \(d\) divided by its largest square divisor.

For all but \(o(M)\) centers \(x\in A\), the following conclusions hold on both sides. Form the list of pairs
\[
 J\le j<2J,\qquad 1\le d\le H,\qquad x\pm j^2d\in A .
\]
Discard all \(d\) occurring with fewer than \(\rho J/\log^2 N\) choices of \(j\). At least \(c\rho JH/\log N\) pairs remain. Under the uniform law on these pairs, the distribution \(\mu\) of \(e=\operatorname{sf}(d)\) satisfies
\[
              \sum_e\mu(e)^2\le H^{-1}N^{(2\delta-r)_++o(1)}
                              \le H^{-1/2}N^{-\eta+o(1)},\qquad
 \eta=\min\{(1-2r)/2,\ 1/2-2\delta\}>0.                    \tag{1}
\]
In particular at least \(H^{1/2}N^{\eta-o(1)}\) squarefree parts occur. Each has at least \(\rho J/\log^2 N\ge N^{(1-3\delta)/4-o(1)}\) distinct multipliers \(k\) with \(x\pm k^2 e\in A\), by using a single retained \(d=u^2e\) and taking \(k=ju\). None of these parts equals 1. For \(s>4/5\) the lower bound on their number exceeds \(H^{3/4}\) by a power.

## Restricting a thickened set of rational frequencies

Use unitary Fourier transformation from \(\ell^2(\mathbb Z)\) to \(L^2(\mathbb R/\mathbb Z)\). Write \(P_B\) for orthogonal projection to frequencies in \(B\), and \(R\) for multiplication in physical space by \(1_A\). Put \(\sigma=4\delta/(1+\delta)\). For \(Q,T\ge1,\ QT\le J\), suppose \(B\) is contained in the union of arcs of radius \(2T/N\) about reduced fractions of denominator \(\le 2Q\). Then
\[
             \|P_B R\|^2=\|R P_B\|^2
                    \le N^{o(1)}\rho\, T^\delta Q^\sigma.              \tag{2}
\]
Indeed take \(X=\lceil N/T\rceil\) and split the input supported on \(A\) into consecutive blocks of length \(X\). Majorize the indicator of the union by a constant times the sum of translates of the periodization of
\[
       \left(\frac{\sin(\pi N t/(8T))}{\pi N t/(8T)}\right)^2 .
\]
Each translate has integral \(8T/N\) and Fourier coefficients zero at all integer indices of absolute value \(>N/(8T)\), by the triangle Fourier transform. Thus nonadjacent blocks have zero interaction in the weighted integral of the squared transform. Cauchy–Schwarz bounds this integral by three times the sum of block integrals.

For each common shift \(t\), apply the [record Farey restriction estimate](record-farey-restriction-by-gcd-slicing.md), equation (1) with distinct prime factors, to the sum of squared transforms over the rational centers in each block. Here \(2Q\le\sqrt X\) for large \(N\), since \(4Q^2 T\le4J^2=o(N)\). The bound is \(N^{o(1)} M(X/N)^s Q^\sigma\) times the squared input norm on that block. Indeed all denominators have at most \(k=O(\log N/\log\log N)\) distinct primes by the factorial bound, and one can take \(k\) of this order so that \([C\max(1,(1+\log N)/k)]^k=N^{o(1)}\). Integrating against the periodized weight proves (2).

## Averaging the square shifts at all larger multipliers

Let \(U\) run over powers of two up to \(\sqrt H\), put \(L=JU,\ K=\lfloor H/U^2\rfloor\), and define
\[
 T_b f(x)= L^{-1}\sum_{L\le j<4L} f(x\pm j^2 b),\qquad 1\le b\le K.
\]
Here \(KL^2\asymp N\), even for \(K=1\). We claim
\[
   \frac1K\sum_{b\le K}\|R T_b R f\|_2^2
         \le N^{o(1)}\rho^2 N^{(2\delta-r)_+}\|f\|_2^2 .              \tag{3}
\]

Write \(m_b(\theta)\) for the multiplier of \(T_b\). Expanding the squared sum by the difference \(h\) of the two indices and summing the inner geometric progression gives
\[
 \frac1K\sum_{b\le K}|m_b(\theta)|^2
 \ll \frac1L + \frac{N^{o(1)}}{KL^2}
        \sum_{1\le l\le 6LK}\min(L,\|l\theta\|^{-1}).
\]
Here \(\|\cdot\|\) denotes distance to the nearest integer. Each \(l=2hb\) occurs at most \(N^{o(1)}\) times by the divisor bound. By Dirichlet approximation choose a reduced \(a/q\) with \(q\le12LK\) and \(|\beta|=|\theta-a/q|\le1/(12qLK)\), using circular distance. A fixed ordering breaks ties measurably. For \(q\nmid l\), the distance to the nearest integer is at least \(\|la/q\|/2\), so those terms sum to \(O((LK/q+1)q\log(2q))\). For multiples of \(q\) the sum is at most
\[
       \min\left(6KL^2/q,\ O(\log(2N)/(q|\beta|))\right),
\]
with the second bound omitted at zero. Consequently the average squared multiplier is at most
\[
           N^{o(1)}\left(\frac1L+\frac{1}{q(1+N|\beta|)}\right).
\]

On frequencies with \(q(1+N|\beta|)>J\), Plancherel and contraction bound the contribution in (3) by \(N^{o(1)}J^{-1}\|f\|_2^2\) before recombination. Else partition by dyadic ranges \([Q,2Q), [T,2T)\) for \(q,1+N|\beta|\). On each piece \(B\), insert \(R P_B T_b P_B R\). Apply (2) on the output, then the averaged multiplier bound by Plancherel, then (2) on the input. The cost for the squared norm is
\[
              N^{o(1)}\rho^2 Q^{2\sigma-1}T^{2\delta-1}.
\]
The power of \(T\) is negative, \(Q\le J\), and \(r\sigma=\delta\). Also \(J^{-1}\ll\rho^2 N^{2\delta-r}\) by \(\rho\ge N^{-\delta}\). Cauchy–Schwarz over the logarithmically many scales (at most \(O(\log^2 N)\) pieces) proves (3).

## Counting and merging the gaps

For each fixed \(j\) in the original range, all but \(O(M/\log N+j^2)\) centers have at least \(M/(j^2\log N)\) other elements on each side in their class modulo \(j^2\), by discarding the first and last ranks in each class. Since \(J^2=o(M)\), all but \(o(M)\) centers meet this bound for at least half the \(j\)'s. This gives \(\gg \rho JH/\log N\) pairs on each side before discarding sparse \(d\), which costs at most \(\rho JH/\log^2 N\).

Let \(B_x(e)\) count the pairs before discarding, with squarefree part \(e\). For \(d=u^2e,\ U\le u<2U\) one has \(e\le K\) and \(L\le ju<4L\). Each value of \(ju\) has \(N^{o(1)}\) possible factorizations. The contribution to \(B_x(e)\) from this scale is therefore at most \(N^{o(1)} L T_e 1_A(x)\) for \(e\le K\), and zero otherwise. By (3), \(KL^2\asymp J^2H\), and Cauchy–Schwarz over scales,
\[
 \frac1M\sum_{x\in A}\sum_e B_x(e)^2
       \le N^{o(1)}\rho^2 J^2 H N^{(2\delta-r)_+}.
\]
Markov with a factor \(\log N\), applied separately to both sides, and the lower bound on the retained counts give (1).

## A balanced Jacobi symbol after dividing the common factor

Independently draw \(e,f\) from any two of the above laws at good centers, including opposite sides of the same center. Write \(e',f'\) for their odd parts, \(g=(e',f')\), \(a=e'/g,\ b=f'/g\). The Jacobi symbol \((a/b)\) takes values \(+1,-1\) with probabilities \(1/2+O(N^{-\eta+o(1)})\) each, with symbol 1 at denominator 1. More generally its signed expectation multiplied by any weight \(u_g(e)v_g(f)\) with both factors of modulus at most 1 is \(O(N^{-\eta+o(1)})\).

Indeed condition the sum by \(g\), using unnormalized weights. For each fixed \(g\), allow all \(e',f'\) divisible by \(g\). The symbol vanishes when the actual gcd is larger. The [Heath-Brown quadratic large sieve](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf) on odd squarefree labels at most \(H/g\) bounds the absolute value by
\[
           N^{o(1)}(H/g)^{1/2}\|\mu'(g\,\cdot)\|_2
                                      \|\nu'(g\,\cdot)\|_2 ,
\]
where primes on laws denote projection to odd parts. This projection increases squared norms by at most a factor two. Sum in \(g\) by Cauchy–Schwarz and the divisor bound, then apply (1). In particular the balance error can be summed in absolute value over gcd classes and any fixed number of congruence classes on each side.

The estimate controls a product of local quadratic symbols. It does not impose each prime's condition separately. Even if two parts admit a conic solution \(k^2 e+l^2 f=w^2\), the multipliers in that solution must occur among the retained neighbors to contradict square avoidance. The estimates here do not prove that intersection or settle exponent convergence.
