# A truncated even-valuation sieve for long private prime lists

Fix \(3/4<s<1\), put \(\delta=1-s,\ \sigma=2s-1\), and let \(A\subset[0,N)\cap\mathbb Z\) have size \(M\ge N^s\) and uniform measure \(\mu\). Suppose every progression \(J\) of square step and length \(1\le l\le N\) satisfies
\[
                         \mu(J)\le C(l/N)^s                             \tag{1}
\]
with \(C\) fixed. Put \(L=\log N\). Give every point \(x\) its own list \(P_x\) of at most \(L^D\) primes for any fixed \(D>0\), with no product budget. Then there are at least
\[
                              M^2 N^{-o(1)}                              \tag{2}
\]
pairs \(x<y\) whose difference has even valuation at **every** prime on either list. One can require even valuation also at every prime \(\le L^D\). The estimate is uniform in the lists. It applies to square-difference-free records and, by progression extraction, to sets of size \(N^{b-o(1)}\) approaching the true upper exponent \(b>3/4\).

The small primes are treated by a common sieve. A first-crossing remainder has small positive Fourier energy on every suitably long square-step fibre. This permits multiplication by a separate positive semidefinite kernel for the private large primes. Throughout, \(c_q(t)=\sum_{a\bmod q,\,(a,q)=1}e(at/q)\) denotes the Ramanujan sum.

## The common sieve and its first crossing

Take \(Y=L^E,\ E>D\) fixed and sufficiently large as chosen below. Write \(\mathcal S\) for the positive integers with all prime factors \(\le Y\), including 1. For \(U=N^\gamma\), with \(\gamma>0\) a sufficiently small fixed number, define on \(d\ne0\)
\[
 S(d)=\sum_{b\in\mathcal S,\ b\le U,\ b^2\mid d}
           b\prod_{p\le Y}(1-\mathbf1_{p\mid d/b^2}).
\]
At most one summand is nonzero. Thus \(0\le S\le U\), and positivity implies even valuation at all these primes. We have
\[
 |S(d)-F(d)|\le G(d),\qquad
 F(d)=\sum_{\substack{u\in\mathcal S\\u\le U}} c_{u^2}(d)/u,\qquad
 G(d)=\sum_{\substack{u\in\mathcal S\\ U<u\le UY}}
                    \sum_{b\mid u} b\,\mathbf1_{bu\mid d}.                \tag{3}
\]
For each \(b\) expand the sieve product in ascending prime order, stopping a branch when \(u=b a>U\), where \(a\) is the product of the primes whose negative term was selected. A stopped branch has \(u\le UY\), its remaining unexpanded factors are in \([0,1]\), and it requires \(bu\mid d\). For fixed \(b,u\) there is at most one such branch. The completed terms at \(u\le U\) sum to
\[
 \sum_{a\mid u}\mu_{\rm Mob}(a)\,(u/a)\,\mathbf1_{u^2/a\mid d}
 =c_{u^2}(d)/u .
\]
In particular \(F\) is positive semidefinite and contains the constant 1 with coefficient 1. Also \(|F|,G\le N^{2\gamma+o(1)}\) by the divisor bound.

## Fourier control of the crossing on square-step fibres

For every \(j\le N^{1/4}\) coprime to the primes \(\le Y\) and every class \(a\bmod j^2\), the operator with kernel \(G(y-x)\) on \(A\cap D_{j^2}(a)\), where \(D_q(a)=a+q\mathbb Z\), has \(L^2(\mu)\) norm
\[
                           \ll j^{-2s}N^{-\kappa}                         \tag{4}
\]
for some \(\kappa=\kappa(s,E,\gamma)>0\). The measure here is a restriction, without renormalization.

Choose \(0<\eta<\min(1/E,1-4\delta)\). Every reduced frequency of denominator \(q\) in \(G\) has nonnegative coefficient
\[
 W(q)=\sum_{\substack{u\in\mathcal S\\ U<u\le UY}}\frac1u
                           \sum_{\substack{b\mid u\\q\mid bu}}1
       \le N^{o(1)}U^{-\eta}q^{-(1-\eta)/2}.                             \tag{5}
\]
Indeed \(m(q)=\prod_{p^h\parallel q}p^{\lceil h/2\rceil}\mid u\), and there are at most \(N^{o(1)}\) choices of \(b\) per \(u\). Rankin's bound for the count of possible \(u/m(q)\) is
\[
 (UY/m(q))^{1-\eta}\prod_{p\le Y}(1-p^{-1+\eta})^{-1}
 \le (U/m(q))^{1-\eta} N^{o(1)}
\]
since the product's logarithm is \(O_\eta(Y^\eta)=o(L)\). Use \(m(q)\ge\sqrt q\). Every occurring \(q\le(UY)^2\) is coprime to \(j\). On division of the fibre by \(j^2\) after translation, multiplication of frequencies by \(j^2\) therefore permutes the reduced fractions separately at each denominator.

Here is the needed short-band consequence of the [ordinary-progression descent](ordinary-progression-descent-for-farey-moments.md). Let \(X=\lceil N/j^2\rceil\ge\sqrt N\), \(m_l=CM(l/N)^s\). The divided fibre has this same count bound \(m_l\) on square-step progressions by composition. For any fixed \(\varepsilon_0>0\), take \(\gamma\) small enough. Then for any \(1\le Q\le (UY)^2\), the squared synthesis norm over reduced denominators \(\le Q\) with counting measure on this fibre is bounded by
\[
                        m_X N^{o(1)} Q^{2\delta+\varepsilon_0}.           \tag{6}
\]
In fact the descent there, formula (3) with no fixed labels, uses only the progression caps \(m_l\) and \(m_l\ge l^s\), taking \(C\ge1\). At step \(v\le Q\), the contribution after normalization by \(m_X\) is bounded up to subpower factors by
\[
 v^{2\delta}\min\left\{H^2,\min_{1\le k\le K}
         \left(\frac{Z+H^{2k}}{v\,m_{\lceil X/v^2\rceil}}\right)^{1/k}\right\},
 \qquad H=Q/v,\quad Z=\lceil X/v\rceil .
\]
For \(H>1\) put \(k_0=\lfloor\log Z/(2\log H)\rfloor\). By taking \(\gamma\) sufficiently small, uniformly \(Q\le\sqrt X\) and \(2\delta/k_0\le\varepsilon_0\). Indeed \(Q\le N^{3\gamma}\) and \(Z\ge N^{1/2-3\gamma}\) for large \(N\). If \(k_0\le K\), that order gives \(O(v^{2\delta}H^{2\delta(1+1/k_0)})\), using \(v\,m_{\lceil X/v^2\rceil}\gg Z^s\). Otherwise \(H^2\le N^{1/K}\). Choose fixed \(K\) arbitrarily large to obtain (6). The case \(H=1\) is immediate.

Take \(2\delta+\varepsilon_0<(1-\eta)/2\). Apply (6) by duality to the positive Fourier sum in (5) on dyadic bands. Their bounds sum geometrically, including \(q=1\), to \(m_X N^{o(1)}U^{-\eta}\) in counting measure. Since \(m_X/M\ll j^{-2s}\), this proves (4), for example with \(\kappa=\gamma\eta/2\).

## Private primes above the common cutoff

We include details of the [positive kernels for private lists](private-odd-valuation-tests-by-positive-kernels.md). Drop list entries \(p>N\), whose valuations on the differences are zero. Work with the union of the remaining lists above \(Y\). Call a prime active at a point if it belongs to the point's list. Fix \(0<\xi<\epsilon\) small enough that \(2(\epsilon+2\xi)<\sigma\) and \(\epsilon+2\xi<1\). At each such \(p\) put
\[
     c=p^\epsilon,\quad A_p=(c-1)/(p-1),\quad B_p=-1/(p-1).
\]
All four kernel entries indexed by the two endpoints' statuses have constant term 1. The coefficient matrix multiplying \(c_p(d)\), with active first, is
\[
                \begin{pmatrix} A_p&B_p\\ B_p&B_p^2/A_p\end{pmatrix}.
\]
For higher frequencies only the active-active entry is nonzero. The coefficient multiplying \(c_{p^{2h}}(d)\) is \((c/p)^h\) for \(1\le h\le l_p\), and that of \(c_{p^{2h+1}}(d)\) is \((c/p)^h A_p\) for \(1\le h<l_p\). Choose \(l_p\) with \(p^{2l_p}>N\).

The active-active kernel can equivalently be constructed by starting with \(K_0=1\) and taking \(l_p\) iterations of
\[
 K_j(d)=\frac{p-c}{p-1}\mathbf1_{p\nmid d}
              +pc\,\mathbf1_{p^2\mid d} K_{j-1}(d/p^2).
\]
Indeed the second term lifts the Fourier expansion at higher conductors with multiplier \(c/p\), and the lifted constant supplies \(c/p\) at the trivial and first two levels. Adding the first term gives the stated coefficients. On a nonzero interval difference this kernel vanishes at odd valuations, and at valuation \(2h\) is at most \(p^{h(1+\epsilon)}\). With just one active endpoint the value is \(p\mathbf1_{p\nmid d}/(p-1)\). With neither active it is nonnegative for large \(N\), bounded above by 1 off multiples of \(p\), and by \(1+1/(c-1)\) on multiples.

Take the product \(K(x,y)\) of these local kernels, with \(d=y-x\). Truncate its frequency expansion to total conductor \(\le N^\nu\) for fixed \(0<\nu<s/4\), writing \(K_{\rm cut}\). This kernel minus the constant 1 is positive semidefinite. Indeed each conductor component is a product of Ramanujan kernels and positive semidefinite status matrices pulled back to the points. The Schur product theorem applies. Its diagonal is \(O(N^{2\nu})\), since the local coefficients are bounded by 1 for large \(N\) and the number of reduced frequencies through this cutoff is \(O(N^{2\nu})\).

We give the absolute tail estimate
\[
             \int_{x\ne y}|K-K_{\rm cut}|\,d\mu(x)d\mu(y)
                           \le N^{-\nu\xi+o(1)}.                         \tag{7}
\]
Take absolute values by conductor after summing its frequencies, and weight each component by its conductor to power \(\xi\). Positive semidefiniteness of each status matrix bounds the absolute two-status coefficient by the geometric mean of the corresponding same-status coefficients. By the arithmetic-geometric mean bound, for the full product it suffices to bound the integrated weighted absolute expansion with both statuses taken from \(x\), and the same bound with \(y\). Use the factors at each endpoint's statuses even though the arguments remain \(y-x\).

At inactive primes the weighted nonconstant term is \(O(p^{-1-\epsilon+\xi})\) off multiples of \(p\), and \(O(p^{-\epsilon+\xi})\) otherwise. Thus the inactive factors with the constant included cost \(N^{o(1)}\) pointwise off the diagonal, by convergence of the first sum over all primes and by at most \(O(L)\) prime factors of a nonzero difference, all \(>Y\).

At an active prime, putting \(e=\epsilon+2\xi\), the weighted absolute sum including the constant is bounded by
\[
   1+O(p^{-1+e})+
        O(1)\sum_{a\ge1}p^{\lfloor a/2\rfloor+ae}\mathbf1_{p^a\mid d}.
\]
This follows termwise from
\(\lvert c_{p^k}(d)\rvert\le p^k\mathbf1_{p^k\mid d}+p^{k-1}\mathbf1_{p^{k-1}\mid d}\).
In expanding over active primes at \(x\), a joint divisor \(b^2 w\), with \(w\) squarefree, has off-diagonal mass at most
\[
                         O_C(b^{-2s} w^{-\sigma})
\]
in the other variable. For \(bw\le\sqrt N\), split into \(w\) classes modulo \((bw)^2\) and use (1). Otherwise the off-diagonal count is at most \(2N/(b^2w)\), and \(N^\delta\le (bw)^{2\delta}\). After including the coefficients, the local penalty from exponent \(a\) is at most a constant times \(p^{-\sigma\lceil a/2\rceil+ae}\). Consequently the integrated expansion is bounded by
\[
            N^{o(1)}\prod_{p\in P_x,\ p>Y}
                 (1+O(p^{-1+e}+p^{-\sigma+2e}))=N^{o(1)}
\]
uniformly in \(x\), on taking \(E\) sufficiently large in terms of \(D,s,\epsilon,\xi\). Applying the conductor penalty \(N^{-\nu\xi}\) proves (7).

## Combining the two truncations

At any off-diagonal pair with \(K>0\), define \(j\) by
\[
          j=\prod_{p>Y\ {\rm active\ at\ both}}p^{v_p(y-x)/2}.
\]
All exponents are integers and \(j^2\mid y-x\). The local kernel bounds give \(K\le N^{o(1)} j^{1+\epsilon}\). Indeed the one-active factors cost at most \(\exp(O(L^D/Y))\), and the inactive factors cost \(N^{o(1)}\) as above. Write \(A_j\) for the points whose list contains every prime dividing \(j\), using only \(j\) with all factors above \(Y\). For any fixed \(0<a<\sigma-\epsilon\), enlarge \(E\) if necessary so that
\[
 \sum_j \mu(A_j) j^{-a}
 =\int\prod_{p\in P_x,\ Y<p\le N}(1-p^{-a})^{-1}d\mu(x)
 \le\exp(O_a(L^D Y^{-a}))=N^{o(1)}.                                     \tag{8}
\]
Here the sum may include arbitrary powers. For \(j\le\sqrt N\), conditioning on \(x\) gives \(\mu(y\equiv x\bmod j^2)\ll_C j^{-2s}\).

It follows that
\[
                       \int_{x\ne y} G K\,d(\mu\otimes\mu)=o(1).
\]
For \(j\le N^{1/4}\), apply (4) to the indicator of \(A_j\) on each fibre of step \(j^2\). The resulting quadratic forms sum to at most \(O(j^{-2s} N^{-\kappa}\mu(A_j))\). This dominates the integral of \(G\) at the relevant pairs since \(G\ge0\), both endpoints belong to \(A_j\), and they share a fibre. Multiply by \(N^{o(1)}j^{1+\epsilon}\) and sum using (8). For larger \(j\) use the pointwise bound on \(G\) and the preceding progression bound, obtaining in total at most \(N^{2\gamma-(\sigma-\epsilon-a)/4+o(1)}\). Choose \(\gamma\) small enough to make this negligible.

The product \(F K_{\rm cut}\) minus the constant kernel 1 is positive semidefinite. Its integral is at least 1 and the diagonal contributes at most \(N^{2\gamma+2\nu-s+o(1)}=o(1)\). By (7), replacing \(K_{\rm cut}\) by \(K\) off the diagonal costs at most \(N^{2\gamma-\nu\xi+o(1)}=o(1)\) if \(\gamma\) is small enough. Replacing \(F\) by \(S\) costs at most the preceding integral of \(G K\). Hence the off-diagonal integral of \(S K\) is at least \(1-o(1)\).

For any fixed \(0<\beta<1/4\), the contribution with \(j>N^\beta\) is at most \(N^{\gamma-\beta(\sigma-\epsilon-a)+o(1)}\), by \(S\le U\), (8) and the progression bound. Choose \(\gamma\) still smaller after fixing \(\beta\). On the remaining pairs \(SK\le N^{\gamma+\beta(1+\epsilon)+o(1)}\). Its positive support implies the required even valuations at both ends and at all primes \(\le Y\). Taking \(\beta,\gamma\) arbitrarily small and using symmetry proves (2).

The order of choices is \(s,D\), then \(\epsilon,\xi,\nu,a\), then \(E,\eta,\varepsilon_0\), and finally \(\beta\) and sufficiently small \(\gamma\) for any desired loss exponent. All of these are fixed before sending \(N\) to infinity. In particular no quantitative uniformity in growing Farey moment orders is needed.

## Upper peaks and the remaining gap

For \(A\) square-difference-free with \(M=N^{b-o(1)}\) and \(3/4<s<b\), maximize its occupancy on a square-step progression divided by the progression length to power \(s\), considering lengths \(\le N\). The maximum is at least \(N^{b-s-o(1)}\). At maximizing length \(n\) the occupancy is at most \(D(n)\le n^{b+o(1)}\), forcing \(n=N^{1-o(1)}\) and occupancy \(M N^{-o(1)}\). After translation and division by the square step, this subset has (1) by maximality, and size at least \(n^s\). Apply (2), increasing the fixed list and small-prime exponent if needed to accommodate the change from \(\log N\) to \(\log n\). Returning to the original coordinates preserves valuation parity. The same proof works internally on any relative \(N^{-o(1)}\) subset.

Even valuations can coexist with nonsquare units at the tested primes. Odd valuation can also occur at an unlisted prime. The argument does not imply an integer square difference or convergence of the extremal exponent.
