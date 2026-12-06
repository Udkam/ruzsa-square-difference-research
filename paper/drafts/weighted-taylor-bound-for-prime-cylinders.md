# A weighted Taylor estimate for prime cylinders with many witnesses

A row \(i\) prescribes one residue \(x_{ip}\) at each prime \(p\) dividing an odd squarefree integer \(q_i\). Other positions are unspecified. Consider a finite family of rows. Separation means that for every ordered pair of distinct rows some common prime sees a nonsquare unit difference \(x_{jp}-x_{ip}\). Equivalently neither sign of the difference is a square modulo \(\gcd(q_i,q_j)\), allowing zero as a square. A factor 2 at first precision would never separate two rows and can be omitted.

At primes \(p\equiv1\bmod4\) call such a witness symmetric. At \(p\equiv3\bmod4\) set \(l_p=\lceil\log p\rceil\), with natural logarithms. Let
\[
    h(i,j)=\sum_{\substack{p\equiv3\bmod4,\ p\mid(q_i,q_j)\\
                     \chi_p(x_{jp}-x_{ip})=-1}} l_p ,
\]
where \(\chi_p\) is the quadratic character, zero at zero. Only ordered pairs without symmetric witnesses will need a lower bound on \(h\).

## Packing with a robustness hypothesis

Fix \(0<\epsilon<1/2\), put \(c_p=\sqrt p\) at symmetric primes and \(c_p=p^{1/2+\epsilon}\) at asymmetric primes, and define
\[
      d_i=\prod_{p\mid q_i}c_p,\qquad
      A=\max_i\sum_{\substack{p\equiv3\bmod4\\p\mid q_i}}p^{-\epsilon/2}.
\]
If every ordered pair of distinct rows either has a symmetric witness or satisfies \(h(i,j)\ge H\), for an integer \(H\ge1\), then
\[
    \sum_i d_i^{-1}\le (1-\mathcal E)^{-1},\qquad
    \mathcal E=\frac{\exp(C_\epsilon A-\epsilon H/2)}
                       {1-\exp(-\epsilon/2)},                         \tag{1}
\]
provided \(\mathcal E<1\). The total number and product of the primes in the union of the lists are unrestricted. For \(L=\max_i\log q_i\to\infty\), one has \(A=o(L)\) by distinctness of the primes in each row. In particular \(H\ge\rho L\) for any fixed \(\rho>0\) gives \(\sum_i q_i^{-1/2-\epsilon}\le1+e^{-\Omega_{\rho,\epsilon}(L)}\). One can use sublinear \(H\) as long as \(\epsilon H/2-C_\epsilon A\to\infty\). With only symmetric witnesses the exact bound \(\sum_i d_i^{-1}\le1\) holds.

## The polynomial and its spectral bound

Let \(b_p=(p-c_p)/(p-1)\). On a common prime use the kernel taking value \(c_p\) at zero and
\[
             b_p\big(1+t_p(z)\chi_p(a)\big)
\]
at a nonzero difference \(a\), where \(t_p(z)=1\) at symmetric primes and \(1-z^{l_p}\) at asymmetric primes. At a prime not common to both rows use 1. Multiply over all primes to form \(K_{ij}(z)\). For any nonnegative weights \(m_i\) put \(F(z)=\sum_{ij}m_i m_j K_{ij}(z)\).

On a prime the constant Fourier coefficient is 1. Its nonconstant coefficients have the form
\[
        \frac{c_p-1}{p-1}+t_p(z)b_p\,\widehat\chi_p(a)
                    \qquad(a\ne0),
\]
where normalized character coefficients have magnitude \(1/\sqrt p\), and are real at symmetric primes. The magnitude follows by summing \(\chi_p(x)\chi_p(x+h)\), with sum \(-1\) for \(h\ne0\) and \(p-1\) for \(h=0\). At symmetric primes the coefficients are nonnegative, by \(c_p=\sqrt p\), and independent of \(z\). At asymmetric primes they are positive at \(z=1\), and for \(|z|\le e^{\epsilon/2}\) their absolute values are bounded by the corresponding \(z=1\) values times
\[
            1+C_\epsilon p^{-\epsilon/2}.
\]
Indeed \(|t_p(z)|\le1+e^{\epsilon/2}p^{\epsilon/2}\).

For a nonconstant Fourier mode the row factor is zero if that prime is unspecified. This implements the rule that the whole prime factor be 1 unless both rows specify it. Expanding the product, the contribution of each choice of nonconstant modes, on a list \(T\), is the product of their coefficients times
\[
              \left|\sum_{i:\ p\mid q_i\ (p\in T)}
               m_i\exp\left(2\pi\mathrm i\sum_{p\in T}a_p x_{ip}/p\right)
               \right|^2.
\]
A nonzero contribution thus uses primes contained in a single row. All contributions at 1 are nonnegative, so
\[
   F(1)\ge\Big(\sum_i m_i\Big)^2,\qquad
   \max_{|z|\le e^{\epsilon/2}} |F(z)|\le e^{C_\epsilon A} F(1).       \tag{2}
\]
Cauchy's formula bounds the sum of the absolute Taylor coefficients of degrees \(\ge H\) by \(\mathcal E F(1)\).

Any symmetric witness kills an entire entry. Otherwise the entry is divisible by \(z^{h(i,j)}\). Diagonal entries are the constants \(d_i\). Under the hypothesis in (1), the Taylor coefficients of degree \(<H\) therefore sum to \(\sum_i m_i^2 d_i\). Take \(m_i=d_i^{-1}\) and apply (2). When every off-diagonal pair has a symmetric witness there are no errors.

## What ordinary separation would have to exploit

Here is a consequence giving numerous pairs with few witnesses. Fix \(1/2<\beta<1\), \(\delta>0\), and suppose a sequence of separated families has
\[
                    W=\sum_i q_i^{-\beta}\ge1+\delta,\qquad
                    L=\max_i\log q_i\longrightarrow\infty .
\]
One can condition on common prescribed digits and then remove them. In the resulting family, with row probability proportional to the remaining \(q_i^{-\beta}\), a proportion at least \(\exp(-o(L))\) of independent ordered pairs consist of distinct rows with all of the following properties.

1. They have no symmetric witness.
2. Their asymmetric witnesses in the indicated order have total cost \(h(i,j)=o(L)\).
3. The common primes where their digits agree have total log product \(o(L)\).

Here \(L\) always refers to the original sequence. For a common modulus this forces all but \(o(L)\) of the remaining log product to pass by nonzero squares in the indicated direction. Common primes fixed and removed in the conditioning are excluded from the tie count. For variable moduli the result gives no lower bound on the overlap.

To prove the assertion, take a list \(T\) and one vector of residues there. Retain only rows specifying and matching all those residues. Remove \(T\) from those rows. Maximize the resulting \(W'\) over these choices including the empty list. Write \(q_i\) henceforth for remaining moduli and \(m_i=q_i^{-\beta}/W'\) for the row law. Separation persists and \(W'\ge W\). For any further list with prime product \(v\), the probability of prescribing and matching its digits is at most \(v^{-\beta}\), since otherwise deleting them would increase \(W'\).

Apply (2) with \(1/2+\epsilon<\beta\). The diagonal contribution is \(\le1/W'\), whereas \(F(1)\ge1\). Choose \(H=o(L)\) making \(\mathcal E=o(1)\). Thus off the diagonal the coefficients of degrees \(<H\) sum to at least a fixed positive constant. Only pairs satisfying the first two conditions contribute. For any pair write \(v=v(i,j)\) for the product of the common primes where digits agree. The sum of absolute coefficients of its entry is at most
\[
                          3^{D_L} v^{1/2+\epsilon},
\]
where \(D_L\) is the maximum number of distinct primes of any integer \(\le e^L\). Indeed nonzero asymmetric entries are \(b_p z^{l_p}\) or \(b_p(2-z^{l_p})\), and nonzero symmetric entries are at most 2. We have \(D_L=o(L)\) by the factorial bound.

For fixed \(i\), each possible exact tie product \(v\mid q_i\) has probability at most \(v^{-\beta}\) under the law of \(j\). Pairs with \(\log v\ge J\) therefore cost at most \(6^{D_L}\exp(-(\beta-1/2-\epsilon)J)\) in the absolute coefficient sum. Take \(J=o(L)\) making this tend to zero. All other pairs cost at most \(\exp(o(L))\) each. This proves the proportion claim.

The product estimate is a restriction on robust encodings. Ordinary separation only requires one witness in each order. Even very many pairs with a small positive witness cost need not include a pair with cost zero. The estimate supplies no uniform packing bound for ordinary separation and no conclusion on the convergence of the growth exponent of integer square-difference-free sets.
