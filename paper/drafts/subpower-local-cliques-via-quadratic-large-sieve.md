# Subpower bounds for simultaneous local-square cliques above quasipolynomial cutoffs

For a finite set \(S\) of primes, write \(J_S^-(N)\) for the maximum cardinality of a subset \(T\subset[0,N)\cap\mathbb Z\) avoiding positive integer square differences such that every positive difference \(y-x\) (\(x<y\) in \(T\)) is a nonzero square in \(\mathbb Q_p\) for every \(p\in S\). For fixed \(S\) consisting of \(2\) and primes congruent to \(3\bmod4\), the [directional clique theorem](sharp-size-of-directional-local-square-cliques.md) determines the exact polynomial growth exponent \(\gamma_S>0\) of \(J_S^-(N)\). When \(S\) also contains primes \(p\equiv1\bmod4\), the [weighted clique-or-independence note](local-square-clique-or-independence.md) observes the base-\(p^2\) upper bound \(\omega(\mathrm{Paley}_p)^{\lceil\log_{p^2}N\rceil}\).

Here we examine how \(J_{\{p\le Y\}}^-(N)\) behaves unconditionally as \(Y=Y(N)\) grows with \(N\), by combining [Heath-Brown's quadratic character large sieve](https://ora.ox.ac.uk/objects/uuid%3Ab63b8b4f-ad21-4de4-a86b-c82fdfc87997/files/m23439806c997d19e6ad333ac00b75a12) with the two-center common-kernel divisor bound.

## Pseudosquare kernels and the quadratic large sieve

For \(Y\ge2\) and \(N\ge4\), define the set of non-unit squarefree local-square kernels
\[
   \mathcal R_Y(N)=\bigl\{c\in[2,N)\cap\mathbb Z:\ c\text{ squarefree and }
                         c\in(\mathbb Q_p^\times)^2\text{ for all primes }p\le Y\bigr\}.
\]
Every \(c\in\mathcal R_Y(N)\) is coprime to all primes \(p\le Y\), satisfies \(c\equiv1\bmod8\) (since \(2\le Y\) and \(c\in(\mathbb Q_2^\times)^2\)), and has Legendre symbol \((c/p)=+1\) for every odd prime \(p\le Y\).

**Proposition.**

1. Fix \(B>1\). For every \(\varepsilon>0\) and \(N\ge4\),
   \[
      |\mathcal R_{(\log N)^B}(N)|\ \ll_{B,\varepsilon}\ N^{1/B+\varepsilon}.     \tag{1}
   \]
2. Let \(Y=Y(N)\ge2\) satisfy \(\log Y(N)/\log\log N\to\infty\) as \(N\to\infty\). Then unconditionally
   \[
                           |\mathcal R_{Y(N)}(N)|=N^{o(1)}.                        \tag{2}
   \]

**Proof.** Let \(Y_0\ge10\) satisfy \(\log Y_0\le\sqrt{\log N}\) and \((\log N)/\log Y_0\le Y_0/(4\log Y_0)\). Let \(\mathcal P=\{p\text{ prime}:Y_0/2<p\le Y_0\}\), all odd since \(Y_0\ge10\). By the prime number theorem, \(B_0=|\mathcal P|\ge Y_0/(2\log Y_0)\) for all sufficiently large \(Y_0\). Set
\[
                     k=\left\lfloor\frac{\log N}{\log Y_0}\right\rfloor\ge1,
\]
so \(1\le k\le B_0/2\), and let \(\mathcal N_k\) consist of all products \(n=p_1\cdots p_k\) of \(k\) distinct primes in \(\mathcal P\). Every \(n\in\mathcal N_k\) is positive, odd, squarefree, and satisfies \(n\le Y_0^k\le N\).

For every \(c\in\mathcal R_{Y_0}(N)\) and every \(n=p_1\cdots p_k\in\mathcal N_k\), multiplicativity of the Jacobi symbol gives \((c/n)=\prod_{i=1}^k(c/p_i)=1\). By Theorem 1 of Heath-Brown (1995) with both ranges equal to \(N\) and \(a_n=\mathbf 1_{n\in\mathcal N_k}\), for every \(\eta>0\),
\[
   |\mathcal R_{Y_0}(N)|\,|\mathcal N_k|^2
   \le \sum_{\substack{1\le c\le N\\c\text{ odd squarefree}}}
       \left|\sum_{n\in\mathcal N_k}\left(\frac{c}{n}\right)\right|^2
   \ll_\eta N^{1+\eta}|\mathcal N_k| .
\]
Since \(|\mathcal N_k|=\binom{B_0}{k}\ge(B_0/k)^k\) and \(B_0/k\ge Y_0/(2\log N)\), taking logarithms gives
\[
   \log|\mathcal N_k|
   \ge \left(\frac{\log N}{\log Y_0}-1\right)
       \bigl(\log Y_0-\log(2\log N)\bigr)
   =\log N-\frac{\log N\log(2\log N)}{\log Y_0}-\log Y_0+\log(2\log N).
\]
For \(Y_0=(\log N)^B\) with fixed \(B>1\) and large \(N\), the second term on the right is \((1/B)\log N+O(\log N/\log\log N)\), so \(|\mathcal N_k|\ge N^{1-1/B-o(1)}\); choosing \(\eta=\varepsilon/2\) yields (1). For arbitrary \(Y(N)\) with \(\log Y(N)/\log\log N\to\infty\), set \(Y_0=\min(Y(N),\exp(\sqrt{\log N}))\). Then \(\mathcal R_{Y(N)}(N)\subset\mathcal R_{Y_0}(N)\), \(\log Y_0\le\sqrt{\log N}=o(\log N)\), and \(\log(2\log N)/\log Y_0\to0\), so \(|\mathcal N_k|\ge N^{1-o(1)}\). Since \(\eta>0\) is arbitrary, (2) follows.

## Consequence for simultaneous local-square cliques

**Theorem.**

1. For every fixed \(B>1\) and \(\varepsilon>0\),
   \[
      J_{\{p\le(\log N)^B\}}^-(N)\ \ll_{B,\varepsilon}\ N^{2/B+\varepsilon}.      \tag{3}
   \]
   In particular, \(J_{\{p\le(\log N)^B\}}^-(N)\) has exponent strictly below \(1\) for every \(B>2\), and strictly below \(J_{\{2\}}^-(N)\asymp N^{1/5}\) for every \(B>10\).
2. For any cutoff \(Y(N)\) with \(\log Y(N)/\log\log N\to\infty\) (such as \(Y(N)=\exp((\log\log N)^2)\)), unconditionally
   \[
                          J_{\{p\le Y(N)\}}^-(N)=N^{o(1)}.                        \tag{4}
   \]

**Proof.** Let \(T\subset[0,N)\cap\mathbb Z\) be an integer-square-free set whose positive differences all pass the nonzero local square tests at \(p\le Y\). Write each positive gap \(y-x=c w^2\) with \(c\ge1\) squarefree and \(w\ge1\). Since \(y-x\) is not an integer square, \(c\ge2\). Because \(w^2\in(\mathbb Q_p^\times)^2\) for every prime \(p\), \(c\) itself lies in \((\mathbb Q_p^\times)^2\) for every \(p\le Y\), hence \(c\in\mathcal R_Y(N)\).

By the finite-kernel bound in the [homogeneous counterexample](homogeneous-counterexample.md), any subset \(T\subset[0,N)\) whose positive differences have squarefree kernels restricted to a list \(K\) of size \(t=|\mathcal R_Y(N)|\) satisfies
\[
                    |T|\le\max\bigl\{4t+1,\,4t^2\Delta(N)\bigr\},
\]
where \(\Delta(N)=\max_{1\le h\le N}\tau(h)=N^{o(1)}\). (The core uniqueness step—that for fixed \(x\ne y\), kernel \(c\), and root difference \(u-v\), at most one upper point \(z\) satisfies \(z-x=cu^2\) and \(z-y=cv^2\)—is formalized in [PermutationLiftedPackings.lean](../../MathlibResearch/PermutationLiftedPackings.lean).) Substituting (1) and (2) gives (3) and (4).

## Relation to the weighted clique-or-independence bound and GRH

Under the Generalized Riemann Hypothesis for quadratic Dirichlet L-functions, Ankeny's bound implies \(\mathcal R_{2(\log N)^2}(N)=\varnothing\) for large \(N\), so \(J_{\{p\le 2(\log N)^2\}}^-(N)=1\) and \(D(N)=F_{\{p\le 2(\log N)^2\}}(N)\) identically. Unconditionally, (4) already collapses the clique number \(K=J_{S_N}^-(N)\) to \(N^{o(1)}\) at \(S_N=\{p\le\exp((\log\log N)^2)\}\).

However, substituting \(K=N^{o(1)}\) directly into the unweighted [clique-or-independence estimate](local-square-clique-or-independence.md),
\[
          \log|A|\le(\tau_S+\epsilon)\log N+O_\epsilon\bigl(J+\log(2P)\log K\bigr),
\]
incurs \(\log(2P)\asymp Y\gg\log N\) whenever \(Y\gg\log N\). Indeed, the [permutation-lifted packing theorem](permutation-lifted-local-packings.md) shows that in the abstract digit space where that estimate holds, \(K=1\) is already compatible with \(|A|=N\) once \(Y\gg(\log N)\log\log N\). The [verification script](../../work/check_permutation_lifted_and_sign_cells.py) computes exact least pseudosquares \(L_p\) through \(p=19\) (\(L_{19}=53881\)) and exact finite values of \(J_{\{p\le Y\}}^-(N)\), confirming monotonic collapse to \(1\) once \(L_Y\ge N\). This note isolates the unconditional collapse of global local-square cliques and does not settle convergence of \(\log_N D(N)\).
