# Weighted exceptions for simultaneous unit-square tests

Consider two independent random labels in a product of finite fields of distinct odd prime orders. Bounds on every subproduct marginal can force a pair realizing prescribed quadratic characters at all but a small set of primes. The size estimate below controls the **product** of the exceptional primes. The empty exceptional set cannot in general be guaranteed, even when the two laws agree.

## Statement

Let \(P\) consist of \(k\ge1\) distinct odd primes, \(R=\prod_{p\in P}p\), and let \(X,Y\) have independent laws \(\mu,\nu\) on \(\prod_{p\in P}\mathbb F_p\). For \(q\mid R\), write \(\mu_q,\nu_q\) for the projections to the coordinates dividing \(q\), with counting measure used for norms. Assume
\[
 \|\mu_q\|_2\|\nu_q\|_2\le Cq^{-\sigma}
 \qquad(q\mid R),\qquad C\ge1,\qquad 1/2<\sigma\le1.
 \tag{1}
\]
For example, it suffices that both largest projected atoms be at most \(Cq^{-\sigma}\). Put \(\delta=\sigma-1/2\). Prescribe any signs \(\epsilon_p\in\{-1,1\}\). Write \(\chi_p\) for the Legendre symbol extended by zero. The failure set is
\[
 F=\{p\in P:\chi_p(Y_p-X_p)\ne\epsilon_p\}.
\]
The difference zero always fails. Define \(\ell_p=\lceil\log p\rceil\), \(w(J)=\sum_{p\in J}\ell_p\), and \(e_p=(\sqrt p+1)p^{-\sigma}\). All logarithms are natural.

For any \(r>1\), take
\[
 m=\left\lceil
 \frac{\log(2C)+\sum_{p\in P}\log(1+(1+r^{\ell_p})e_p)}
      {\log r}\right\rceil .
 \tag{2}
\]
Then
\[
 \Pr(w(F)\le m)\ge 2^{-k-1}e^{-m},\qquad
 \max_{J:\,w(J)\le m}\Pr(F=J)\ge 2^{-k-1}e^{-2m}.
 \tag{3}
\]
In particular the failed primes on the selected pairs have product at most \(e^m\).

For \(r=\exp(\delta/2)\) one has
\[
 m\ll_\delta 1+\log C+\sum_{p\in P}p^{-\delta/2}.
 \tag{4}
\]
Thus \(m=o(k)\) as \(k\to\infty\) with \(\delta>0\) fixed and \(\log C=o(k)\). If \(C\) is bounded, one can instead take \(r=\exp(1/\log k)\) for sufficiently large \(k\) to obtain
\[
 m\ll_{\delta,C} k^{1-\delta}\log k.
 \tag{5}
\]
Indeed \(r^{\ell_p}\le r p^{1/\log k}\). The \(i\)-th smallest prime in \(P\) is at least \(i+1\), so the sum of \(p^{-\delta+1/\log k}\) is \(O_\delta(k^{1-\delta})\) for large \(k\). The same ordering proves the assertion following (4).

## Directed discrepancy and coefficient extraction

Set \(h_p(d)=\epsilon_p\chi_p(d)-\mathbf1_{d=0}\). This takes value \(1\) for a successful test and \(-1\) for a failed test. With rows indexed by \(x\) and columns by \(y\), let \(T_p(x,y)=\chi_p(y-x)\). Then
\[
 T_pT_p^*=pI-\mathbf1\mathbf1^* .
\]
The diagonal entries are \(p-1\). For distinct \(x,x'\), the row inner product sums \(\chi_p((y-x)/(y-x'))\) over \(y\ne x'\). The ratio ranges bijectively over \(\mathbb F_p\setminus\{1\}\), giving \(-1\). In particular the operator \(\epsilon_p T_p-I\) has norm at most \(\sqrt p+1\), also for \(p\equiv3\bmod4\) when \(T_p\) is skew-symmetric. No reversal of \(Y-X\) is needed.

For any nonempty \(J\subseteq P\), the mixed moment of the \(h_p\) on \(J\) is a bilinear form between the two projected laws with matrix \(\bigotimes_{p\in J}(\epsilon_pT_p-I)\). Multiplicativity of the operator norm and (1) give
\[
 \left|\mathbb E\prod_{p\in J}h_p(Y_p-X_p)\right|
 \le C\prod_{p\in J}e_p .
 \tag{6}
\]
In particular, direct expansion gives
\[
 |2^k\Pr(F=\varnothing)-1|\le C\left(\prod_{p\in P}(1+e_p)-1\right).
 \tag{7}
\]
This already works for bounded \(k\), bounded \(C\) and \(\min P\to\infty\).

To allow a growing number of primes, form the polynomial
\[
 H(z)=\mathbb E\prod_{p\in P}[1+(1-z^{\ell_p})h_p(Y_p-X_p)]
     =\mathbb E\left[z^{w(F)}\prod_{p\notin F}(2-z^{\ell_p})\right].
 \tag{8}
\]
It satisfies \(H(1)=1\). Writing \(H(z)=\sum_j a_j z^j\), consider the norm \(\sum_j |a_j|r^j\), which is submultiplicative by the triangle inequality for convolution. Expanding the first expression in (8) over coordinate subsets and using (6) bounds this norm by \(M=C\prod_p[1+(1+r^{\ell_p})e_p]\). Hence
\[
 \sum_{j>m}|a_j|\le Mr^{-m-1}\le1/2.
\]
Thus \(\sum_{j\le m}|a_j|\ge1/2\). In the second expression in (8), a sampled pair with \(w(F)>m\) contributes nothing to these coefficients. For any other pair, expansion into monomials takes a subset \(J\) of the successful coordinates, and degree at most \(m\) requires \(w(F)+w(J)\le m\). The coefficient of each term has absolute value at most \(2^k\). There are at most \(e^m\) possible \(J\), since their distinct integer products are at most \(e^m\). The triangle inequality now gives the first bound in (3). There are at most \(e^m\) possible failure sets of weight at most \(m\), proving the second.

## Application to record sets in integer intervals

Let \(A\subset[0,N)\cap\mathbb Z\) attain \(D(N)\), and suppose
\[
 D(L)\le D(N)(L/N)^s\qquad(1\le L\le N),\qquad 3/4<s<1.
 \tag{9}
\]
Such records occur arbitrarily late for \(s<\limsup \log_N D(N)\). Let \(\eta\in(0,2s)\) and take **any** set \(P\) of distinct odd primes with \(R\le N^{2s-\eta}\). Choose subsets \(A_-,A_+\subseteq A\) of relative sizes at least \(\rho>0\), with every point of \(A_-\) to the left of every point of \(A_+\). They may be chosen macroscopically separated for large \(N\), for instance by taking the leftmost and rightmost quarters. Indeed the interval between the quarters contains at least half the points, so (9) bounds its length below by a constant times \(N\).

Draw \(x,y\) uniformly and independently from the respective sets and project them to give \(X,Y\). Then (1) holds with
\[
 \sigma=\min\{2s-1,\ s/(2s-\eta)\}>1/2,\qquad C=2/\rho .
 \tag{10}
\]
To see this, first use uniform probability on the whole of \(A\). For \(q\le\sqrt N\) split any residue class modulo \(q\) into \(q\) classes modulo \(q^2\). After translation and division by \(q^2\), each is square-difference-free on an interval of length at most \(\lceil N/q^2\rceil\). Hence its containing mod-\(q\) class has probability at most \(2^s q^{1-2s}\). For \(\sqrt N<q\le N\), count integer positions and use \(D(N)\ge N^s\) from (9) at \(L=1\). The bound is \(2N^{1-s}/q\le2q^{1-2s}\). For \(N<q\le R\), there is at most one position, giving probability at most \(N^{-s}\le q^{-s/(2s-\eta)}\). Restricting to either subset costs at most \(\rho^{-1}\). Each projected squared norm is at most the largest atom.

Take every sign positive. For fixed \(s,\eta,\rho\) and \(k\to\infty\), (3) produces a **single** set \(J\subseteq P\) of product \(\exp(o(k))\), and at least
\[
 |A_-|\,|A_+|\,2^{-k}\exp(-o(k))
\]
ordered pairs with exactly these failed tests. For every prime in \(P\setminus J\), the same positive difference is a nonzero square in \(\mathbb Q_p\), by lifting a nonzero root modulo the odd prime. An exceptional prime dividing the difference might also pass the local field test. Since \(R\ge(k+1)!\), one has \(k=O_{s,\eta}(\log N/\log\log N)\) here. In particular the fraction retained is \(N^{-o(1)}\).

The proof also applies when the two subsets are selected to enforce finitely many other conditions. For example, let \(S\) be fixed and let \(s>\tau_S\) in (9), with \(\tau_S\) the exponent of the [finite-prime problem](finite-prime-square-difference-exponents.md). Its box-measure theorem gives separated positive-mass subsets on which every cross difference is a nonzero local square at all primes in \(S\). Indeed along any sequence of records, take a weak limit in the product of the binary time space and the \(S\)-adic coordinates. By (9), every fixed prefix box has limiting mass at most its volume to power \(s\). Hence the support contains a strictly ordered simultaneously local-square pair. The relation is open and so holds throughout two positive-mass neighborhoods, which can be chosen to have strictly separated time ranges. By compactness the relative sizes and time separation can be bounded below uniformly over sufficiently large records for fixed \(s,S\). Taking \(P\) disjoint from \(S\) then leaves every prime in \(S\) unexceptional.

## Why the spread assumption alone cannot remove every exception

Fix \(1/2<\sigma<1\). Take a finite collection of arbitrarily large odd primes with \(\sum_{p\in P}p^{-\sigma}\ge1\) and \(2/(p-1)\le p^{-\sigma}\) at every coordinate. Such collections exist by divergence of the sum of reciprocals of the primes. Pick a random index \(p\) with probability proportional to \(p^{-\sigma}\), put zero there, and take independent uniform nonsquares at all other coordinates. Give both \(X\) and \(Y\) this law independently.

Every specified subproduct atom with two zeros has probability zero. With one zero, the cost of that specified index is at most \(p^{-\sigma}\), and every other specified coordinate costs at most its corresponding factor. With no zeros, the same bound follows by conditioning on the index. Thus (1) holds with \(C=1\). For each ordered pair, at the zero coordinate of \(X\) the difference is zero or a nonsquare. Hence there is no pair passing all positive unit-square tests. This is a counterexample for the abstract projection hypothesis. It supplies neither a counterexample to exponent convergence nor an integer record set with this distribution.

The product budget in (10), the possibility of exceptional primes, and the stronger requirement of an actual integer square all remain relevant to the original question.
