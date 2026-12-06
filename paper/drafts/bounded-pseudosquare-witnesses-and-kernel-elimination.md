# Bounded pseudosquare exceptions and exact kernel elimination

Let \(D(N)\) denote the maximum cardinality of a square-difference-free subset of \(I_N=\{0,\ldots,N-1\}\), and for any set of primes \(S\) let \(F_S(N)\) denote the maximum cardinality of \(A\subseteq I_N\) such that for every \(x<y\) in \(A\), there exists \(p\in S\) with \(y-x\notin(\mathbb{Q}_p^\times)^2\). Write
\[
  \mathcal{R}_Y(N):=\bigl\{c\in[2,N)\cap\mathbb{Z} : c\text{ squarefree and }c\in(\mathbb{Q}_p^\times)^2\text{ for all primes }p\le Y\bigr\}.
\]
In [Subpower local cliques via the quadratic large sieve](subpower-local-cliques-via-quadratic-large-sieve.md), Heath-Brown's quadratic character large sieve gave \(|\mathcal{R}_{(\log N)^B}(N)|\ll_{B,\varepsilon}N^{1/B+\varepsilon}\) for \(B>1\) and \(|\mathcal{R}_{Y(N)}(N)|=N^{o(1)}\) whenever \(\log Y(N)/\log\log N\to\infty\). Here we establish what happens at small polynomial prime cutoffs \(Y=N^\varepsilon\) (\(\varepsilon>0\) arbitrarily small) and quantify the exact cost of eliminating exceptional pseudosquare kernels inside an arbitrary square-difference-free set.

## Theorem 1 (Unconditional \(O_\varepsilon(1)\) witness reduction via smooth large sieve)

1. **Non-asymptotic smooth large-sieve inequality.** For every integer \(N\ge 2\), real \(Y\ge 2\), and real \(X\ge 1\), writing \(\Psi(X,Y):=|\{1\le n\le X : p\mid n\Rightarrow p\le Y\}|\),
   \[
     \sum_{c\in\mathcal{R}_Y(N)}\frac{c}{\varphi(c)}\,\Psi(X,Y)\le X-1+N^2,
   \]
   and in particular, setting \(X=N^2+1\),
   \[
     |\mathcal{R}_Y(N)|<\frac{2N^2}{\Psi(N^2+1,Y)}.
   \]
2. **Bounded exception count at arbitrary power cutoffs.** For every fixed \(\varepsilon>0\) and all sufficiently large \(N\),
   \[
     |\mathcal{R}_{N^\varepsilon}(N)|\le\left\lceil\frac{2}{\rho(2/\varepsilon)}\right\rceil<\infty,
   \]
   where \(\rho\) denotes the Dickman--de Bruijn function (\(\Psi(x,x^{1/u})=(\rho(u)+o_u(1))x\)). Consequently, for every \(\varepsilon>0\) and every \(N\ge 2\), choosing one prime divisor \(q_c\mid c\) for each \(c\in\mathcal{R}_{N^\varepsilon}(N)\) defines a finite set \(T_\varepsilon(N)\subseteq(N^\varepsilon,N)\) of at most \(|\mathcal{R}_{N^\varepsilon}(N)|=O_\varepsilon(1)\) primes such that a subset \(A\subseteq I_N\) is square-difference-free in \(\mathbb{Z}\) if and only if \(A\) is locally square-avoiding on \(\{p\le N^\varepsilon\}\cup T_\varepsilon(N)\). In particular, unconditionally in \(\mathrm{ZFC}\),
   \[
     D(N)=F_{\{p\le N^\varepsilon\}\cup T_\varepsilon(N)}(N)\qquad\bigl(|T_\varepsilon(N)|\le\lceil 2/\rho(2/\varepsilon)\rceil\text{ for large }N\bigr).
   \]
3. **Zero-exception regimes.** Unconditionally, by Burgess's character bound, \(\mathcal{R}_{N^\varepsilon}(N)=\varnothing\) and \(D(N)=F_{\{p\le N^\varepsilon\}}(N)\) for every fixed \(\varepsilon>\frac{1}{4\sqrt{e}}\approx 0.151633\) and sufficiently large \(N\). Conditionally under the Generalized Riemann Hypothesis (Ankeny's bound), there is an absolute constant \(c_0>0\) such that \(\mathcal{R}_{c_0(\log N)^2}(N)=\varnothing\) and \(D(N)=F_{\{p\le c_0(\log N)^2\}}(N)\) for all large \(N\).

### Proof of Theorem 1

Let \(c\in\mathcal{R}_Y(N)\) with \(Y\ge 2\). Since \(c\ge 2\) is squarefree and \(c\in(\mathbb{Q}_2^\times)^2\), its \(2\)-adic valuation is \(0\) and \(c\equiv 1\pmod 8\). Similarly, for every odd prime \(p\le Y\), \(c\in(\mathbb{Q}_p^\times)^2\) and squarefreeness give \(p\nmid c\) and Legendre symbol \((c/p)=+1\). Because \(c>1\) is a product of distinct odd primes, the Jacobi symbol \(\chi_c(n):=(n/c)\) is a primitive real Dirichlet character of conductor \(c\le N\). Since \(c\equiv 1\pmod 8\) (and in particular \(c\equiv 1\pmod 4\)), the second supplement to quadratic reciprocity gives \(\chi_c(2)=(2/c)=+1\), while quadratic reciprocity gives \(\chi_c(p)=(p/c)=(c/p)=+1\) for every odd prime \(p\le Y\).

By complete multiplicativity of \(\chi_c\), we have \(\chi_c(n)=+1\) for every \(Y\)-smooth integer \(1\le n\le X\). Distinct \(c\in\mathcal{R}_Y(N)\) have distinct conductors, hence define distinct primitive Dirichlet characters modulo \(c\le N\). Applying the multiplicative large sieve inequality (Gallagher; Montgomery--Vaughan, Theorem 7.13) with \(a_n=\mathbf{1}_{\{p\mid n\Rightarrow p\le Y\}}\) gives
\[
  \sum_{c\in\mathcal{R}_Y(N)}\frac{c}{\varphi(c)}\,\Psi(X,Y)^2
  \le\sum_{q\le N}\frac{q}{\varphi(q)}\sideset{}{^*}\sum_{\chi\bmod q}\left|\sum_{1\le n\le X}a_n\chi(n)\right|^2
  \le(X-1+N^2)\Psi(X,Y).
\]
Dividing by \(\Psi(X,Y)\ge 1\) proves (1), and substituting \(X=N^2+1\) with \(c/\varphi(c)>1\) yields \(|\mathcal{R}_Y(N)|<2N^2/\Psi(N^2+1,Y)\).

For \(Y=N^\varepsilon\), de Bruijn's asymptotic \(\Psi(N^2+1,N^\varepsilon)=(\rho(2/\varepsilon)+o_\varepsilon(1))N^2\) gives \(|\mathcal{R}_{N^\varepsilon}(N)|<2/\rho(2/\varepsilon)+\delta\) for every \(\delta>0\) and large \(N\), hence \(|\mathcal{R}_{N^\varepsilon}(N)|\le\lceil 2/\rho(2/\varepsilon)\rceil\) for all sufficiently large \(N\) (since \(|\mathcal{R}_{N^\varepsilon}(N)|\) is an integer).

Now fix any non-square positive gap \(d=y-x\in[1,N)\) and write \(d=cw^2\) with \(c\ge 2\) squarefree and \(w\ge 1\). Either \(c\notin(\mathbb{Q}_p^\times)^2\) for some \(p\le N^\varepsilon\) (so \(d\notin(\mathbb{Q}_p^\times)^2\)), or \(c\in\mathcal{R}_{N^\varepsilon}(N)\). In the latter case, \(q_c\mid c\) and squarefreeness of \(c\) imply \(v_{q_c}(cw^2)=1+2v_{q_c}(w)\) is odd, so \(d\notin(\mathbb{Q}_{q_c}^\times)^2\) with \(q_c\in T_\varepsilon(N)\). Conversely, nonzero integer squares lie in \((\mathbb{Q}_p^\times)^2\) for every prime \(p\). This proves equivalence on all subsets \(A\subseteq I_N\).

Finally, for (3), every \(c\in\mathcal{R}_Y(N)\) satisfies \(n_1(\chi_c)>Y\), where \(n_1(\chi_c)\) is the least positive integer \(n\) with \(\chi_c(n)\ne 1\). Since \(c\) is squarefree (hence cubefree), Burgess's theorem gives \(n_1(\chi_c)\ll_\delta c^{\frac{1}{4\sqrt e}+\delta}<N^{\frac{1}{4\sqrt e}+\delta}\), which forces \(\mathcal{R}_{N^\varepsilon}(N)=\varnothing\) once \(\varepsilon>\frac{1}{4\sqrt e}\). Under GRH, Ankeny's theorem gives \(n_1(\chi_c)\ll(\log c)^2\le(\log N)^2\), forcing \(\mathcal{R}_{c_0(\log N)^2}(N)=\varnothing\). \(\square\)

---

## Theorem 2 (Sharp simultaneous quotient-shift kernel elimination)

For \(c\in\mathbb{Z}_{>0}\), say that \(A\subseteq\mathbb{Z}\) *avoids \(c\)-scaled squares* if \(x-y=ck^2\) (\(x,y\in A,\ k\in\mathbb{Z}\)) implies \(x=y\).

1. **Fiber characterization.** For any \(c\ge 1\) and \(A\subseteq\mathbb{Z}\), \(A\) avoids \(c\)-scaled squares if and only if for every residue \(0\le r<c\), the quotient fiber \(\{q\in\mathbb{Z}:r+cq\in A\}\) is square-difference-free.
2. **Sharp single-kernel elimination.** Let \(c,M\ge 1\) be integers and let \(A\subseteq I_{cM}\) be any finite set. There exists a subset \(A'\subseteq A\) that avoids \(c\)-scaled squares (while inheriting every difference-avoidance property of \(A\)) such that
   \[
     (2M-1)|A'|\ge |A|\,D(M).
   \]
   Notice that at \(M=1\) (i.e. \(c\ge N\)), \(2M-1=1\) and \(D(1)=1\), giving the exact equality \(|A'|=|A|\).
3. **Iterated multi-kernel elimination.** Given \(N\ge 1\), any list \((c_1,M_1),\ldots,(c_r,M_r)\) of positive integer pairs with \(N\le c_i M_i\), and any \(A\subseteq I_N\), there exists \(A'\subseteq A\) simultaneously avoiding \(c_i\)-scaled squares for all \(1\le i\le r\) (and avoiding integer squares whenever \(A\) does) such that
   \[
     |A'|\ge |A|\prod_{i=1}^r\frac{D(M_i)}{2M_i-1}.
   \]
   In particular, combining Theorem 1(2) with Theorem 2(3), for any fixed \(\varepsilon>0\) and \(\delta\in(0,1)\), every square-difference-free optimizer \(A\subseteq I_N\) of size \(D(N)\) contains a subset \(A'\subseteq A\) of cardinality
   \[
     |A'|\ge D(N)\,N^{-O_\varepsilon(\delta(1-a))-o(1)}
   \]
   whose positive differences passing all primes \(p\le N^\varepsilon\) can only have squarefree kernels \(c\in\mathcal{R}_{N^\varepsilon}(N)\cap(N^\varepsilon,N^{1-\delta})\).

### Proof of Theorem 2 and Lean 4 formalization

All algebraic and combinatorial parts of Theorem 2, together with the odd \(p\)-adic valuation witness lemma used in Theorem 1(2), are formalized using only Lean's standard axioms (`propext`, `Classical.choice`, `Quot.sound`) in [`MathlibResearch/KernelElimination.lean`](../../MathlibResearch/KernelElimination.lean):

- `avoidsKernelSquares_iff_quotient_fibers`: proves Theorem 2(1).
- `exists_subset_avoidsKernelSquares`: proves Theorem 2(2) by choosing an extremizer \(B\subseteq I_M\) of size \(D(M)\), ranging \(t\) over the \(2M-1\) shifts \([-(M-1),M-1]\), setting \(A_t=\{x\in A:\lfloor x/c\rfloor-t\in B\}\), verifying \(\sum_{t=-(M-1)}^{M-1}|A_t|=|A|\,D(M)\) via the exact shift bijection \(b\mapsto\lfloor x/c\rfloor-b\), and selecting a maximizing shift \(t_0\).
- `exists_subset_avoidsKernelList`: proves Theorem 2(3) by induction on the kernel list.
- `odd_multiplicity_mul_sq_of_squarefree`: proves that for squarefree \(c\), prime \(p\mid c\), and \(w\ne 0\), \(v_p(cw^2)=1+2v_p(w)\) (`multiplicity p (c * w ^ 2)`) is odd.
