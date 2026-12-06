# Contact-envelope certificates for cross-scale repair

Write $D(n)$ for the genuine square-difference-free capacity. Fix an available uniform relative exponent $\gamma>0$ and $0<c\le1$ such that
$$
                 D(v)\ge c(v/u)^\gamma D(u)\qquad(1\le u\le v).
$$
An inequality stated initially for integer quotients implies this form with an adjusted constant by taking $\lfloor v/u\rfloor$. Use the running envelope, localized to an arbitrary actual anchor $U$,
$$
  f(n)=\log D(n)-\gamma\log n,\qquad
  F_U(n)=\max_{U\le z\le n} f(z),\qquad B_U(n)=F_U(n)-f(n).
$$
Then $0\le B_U(n)\le C_0=\log(1/c)$. Call $n$ a contact when $B_U(n)=0$. [Uniform relative amplification](nested-interval-amplification.md)

## Finite certificates that can be aggregated without paying for each gap

A verified cross-scale repair window $(x,y]$, with $U\le x<y$, consists of an actual legal output in $I_y$ of size at least $K D(x)$, for a specified $K>0$. Only the cardinality relative to the true source capacity is relevant to the following certificate. Define
$$
                  w_U(x,y)=\left[\log K-\gamma\log(y/x)-B_U(x)\right]_+ .       \tag{1}
$$
Because $F_U(y)\ge f(y)$ and $F_U$ is nondecreasing, $F_U(y)-F_U(x)\ge w_U(x,y)$. At a contact there is no debit. This is a comparison of real capacities, so an explicitly exhibited target set can be used without solving its ambient extremal problem.

For any finite collection of such windows in $(X,Y]\subseteq(U,V]$, take nonnegative weights $\lambda_i$ with
$$
                    \sum_{i:x_i<n\le y_i}\lambda_i\le1
                    \quad\text{at every integer }n.
$$
Summing the nonnegative increments $F_U(n)-F_U(n-1)$ shows
$$
                    \sum_i\lambda_i w_U(x_i,y_i)\le F_U(Y)-F_U(X).             \tag{2}
$$
In particular disjoint certified windows add even when their intervening gaps are long. At every contact start the full observed excess over $(y/x)^\gamma$ adds. At other starts the exact current debit $B_U(x)$ measures how much of the local repair is needed to regain the previous tilted record.

## A growth test and its obstruction along real slow intervals

If $D(V)\le C(V/U)^\gamma D(U)$, then $F_U(V)-F_U(U)\le\log C+C_0$. Thus for any disjoint or fractionally packed certified windows in this real stretch, the sum of (1) is at most $\log C+C_0$. More generally a stretch with $f(V)-f(U)=o(\log(V/U))$ cannot contain a uniform positive rate of such certified increases relative to its logarithmic length. In particular a test based on a positive density of *raw* local gains $\log K-\gamma\log(y/x)$ cannot simply dispense with the debit at the source.

Conversely, suppose on every sufficiently long block $[U,V]$ in logarithmic scale there are certificates whose weighted sum in (2), localized to that $U$, is at least $\eta\log(V/U)-C_1$, with constants $\eta>0$ and $C_1$ independent of $U,V$. Then
$$
             D(V)\ge e^{-C_0-C_1}(V/U)^{\gamma+\eta}D(U)
$$
on those blocks, by returning from $F_U(V)$ to $f(V)$. Adjusting the multiplicative constant handles bounded ratios. This would improve the uniform amplification exponent. The condition only requires a collection of actual repairs on each block, and does not demand a comparable full-scale product repair at every origin.

There is also a one-sided test for the exponent limit itself. Write $b=\limsup_{n\to\infty}\log D(n)/\log n$. Suppose for each $\varepsilon>0$ and every sufficiently large terminal width $V$ one can choose $U\le V$ with $D(U)\ge U^{b-\varepsilon}$ and certificates in $(U,V]$ of aggregate weight at least
$$
              (b-\gamma-\varepsilon)\log(V/U)-o(\log V).
$$
The remainder must be uniform over the chosen anchors for that $\varepsilon$. Equations (1)–(2) then give $\log D(V)\ge(b-\varepsilon)\log V-o(\log V)-C_0$, and hence exponent equality. It suffices to check terminal widths in a sequence with consecutive logarithms of ratio tending to one, since the other widths follow by monotonicity of $D$.

An exact capacity plateau offers no envelope gain inside it: the tilted function decreases strictly while $D$ is constant. In particular if $D(n-h)=D(n)$, and $n-h\ge U$, then $B_U(n)=B_U(n-h)+\gamma\log(n/(n-h))$. There is a corresponding invariance of (1), which can be written $[\log(KD(x))-\gamma\log y-F_U(x)]_+$. One may move the nominal source anywhere on the same exact source plateau without changing this certificate when the actual output guarantee is unchanged. When independently verified plateau identities place a target capacity at a smaller width, the earlier target gives at least as much certified excess. Thus quotient-square rounding can be removed without artificially counting a rise inside a plateau. [Exact metric plateaus](metric-exact-plateaus-at-last-downcrossings.md)

## An exact finite warning against counting raw gains

Take $U=23$, $V=76$, $\gamma=3/4$. Exact clique enumeration gives $D(23)=10$, $D(76)=20$, and all strict capacity jumps after 23 occur at
$$
                         35,38,43,48,53,58,66,68,71,73.
$$
Yet $D(n)^4/n^3\le 10^4/23^3$ for every $23\le n\le76$. Thus the localized envelope is constant. At each jump $j$ the actual amplification $K=D(j)/D(j-1)$ has strictly positive raw excess over $(j/(j-1))^{3/4}$. All ten jump windows are disjoint. Their raw excesses sum to
$$
                     \log2-\frac34\sum_{j}\log\left(\frac j{j-1}\right)>0,
$$
although their contact-corrected sum is zero. Numerically the raw sum is about $0.547092$. This example uses only actual square-difference-free capacities. It separates frequency of positive local slopes from a cross-scale propagation certificate. For comparison, when the anchor is $U=8$, the strict envelope contacts through width 76 are $8,13,18,21,23$, and the same aggregate test detects their genuine increase. The finite envelope comparisons and contact lists were verified using exact rational comparisons of the fourth powers, including 7,726 localized interval comparisons.
