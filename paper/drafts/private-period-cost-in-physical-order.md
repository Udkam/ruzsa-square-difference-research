# A physical-order bound for point-dependent periods

Write \(\tau_S\) for the [fixed-prime exponent](finite-prime-square-difference-exponents.md), \(\tau=\sup_{S\ {\rm finite}}\tau_S\), and \(a\) for the lower growth exponent of the integer square-difference problem. Thus \(\tau\le a\). Write \(d(t)\) for the number of divisors of \(t\).

Suppose \(A\) is a set of distinct integers in \([0,N)\). Assign a positive integer \(m_x\) to each \(x\in A\), requiring
\[
   x<y,\quad x,y\in A\quad\Longrightarrow\quad
   y-x\text{ is not a square modulo }\gcd(m_x,m_y).                       \tag{1}
\]
Zero and nonunit squares count as squares. If \(\max_x m_x\le N^{1+o(1)}\), then
\[
                            |A|\le N^{(1+\tau)/2+o(1)}.                     \tag{2}
\]
This extends the common-period conclusion of the [ordered period bound](ordered-period-cost-outside-finitely-many-primes.md) to periods chosen separately at every point. The physical order matters. All points must use the same integer coordinate for the order and the residue comparisons. Negative or shifted intervals cause no problem after a common translation.

## Sparse sets in the compact product

Use the product of binary time and base-\(p^2\) digit sequences for \(p\in S\), with prefix boxes of volume \(v=1/(BQ)\) for \(B\) a power of 2 and \(Q\) a square supported on \(S\). An avoiding set has no pair with strictly increasing real times and a nonzero square difference in \(\mathbb Q_p\) at every \(p\in S\). The [compact product lemma](finite-prime-square-difference-exponents.md) says an avoiding probability with masses of all boxes bounded by \(C v^r\) has \(r\le\tau_S\).

For any fixed \(r>\tau_S\), \(S\) finite, and any real \(L\ge1\), a finite avoiding set \(Y\) satisfying
\[
              |Y\cap R|\le1\qquad (v(R)\le 1/L)                             \tag{3}
\]
has \(|Y|\ll_{S,r} L^r\). This does not require that the points come from a short integer interval.

Indeed, if there were examples with \(|Y|/L^r\to\infty\), maximize \(|Y\cap R|/v(R)^r\) over boxes of volume at least \(1/L\). This is a finite choice. Write \(v_*\) for the maximizing volume. The maximum is at least \(|Y|\) by the whole box. Also \(|Y\cap R_*|\le2Lv_*\) by successive time bisections to the threshold in (3). Hence \(Lv_*\to\infty\), since if \(Lv_*\) stayed bounded the maximum would be \(O(L^r)\). Put uniform probability on the points of \(Y\) in \(R_*\), erasing the specified prefixes. They remain avoiding by the positive affine rescaling of time and division of prime differences by square factors. For each fixed box \(H\) the mass is eventually at most \(v(H)^r\), by maximality since \(Lv_*v(H)\ge1\) eventually. A weak limit exists along a subsequence. Prefix boxes are clopen and the forbidden relation is open, so the limit satisfies all these bounds and is avoiding. This contradicts the lemma.

## Random filtering outside fixed primes

Fix any finite \(S\), and write \(m_x=u_x t_x\) with \(u_x\) supported on \(S\) and \(t_x\) coprime to all of \(S\). Work on one band \(A_T=\{x:T\le t_x<2T\}\), \(1\le T\le N\), and put \(L=N/T\). We claim
\[
              |A_T|\ll_{S,r} T L^r (1+\log L)^{|S|+1}
                                     \max_{x\in A_T}d(t_x)                  \tag{4}
\]
for every \(r>\tau_S\). The estimate imposes no upper bound on the old periods \(u_x\).

Map \(x\) to time \(x/N\), using terminating expansions at dyadic rationals, and to the prime coordinates of \(x\). Choose a uniform integer \(z\) modulo the lcm of all \(t_x\) in this band. Retain \(x\) if \(x=z\bmod t_x\). For any retained pair the difference is zero modulo \(\gcd(t_x,t_y)\). If the positive difference were a square in every \(\mathbb Q_p\) for \(p\in S\), it would be a square modulo \(\gcd(u_x,u_y)\) since the local roots of an integer are integral. This contradicts (1) by CRT. Hence the retained digit points are avoiding.

Make a graph on them by joining points in a common box of volume at most \(1/L\). Only shapes with
\[
                 L\le BQ\le C_S L,\qquad C_S=\max(\{2\}\cup\{p^2:p\in S\})
\]
need be checked. Indeed from the whole box successively specify prefixes from the given box and stop upon first reaching the threshold. There are \(O_S((1+\log L)^{|S|+1})\) such shapes. For a given shape, the box containing \(x\) puts \(y\) in an interval of length \(N/B\) and fixes \(y=x\bmod Q\).

Conditional on \(x\) retained, the probability of retaining \(y\) is zero unless \(g=\gcd(t_x,t_y)\) divides \(y-x\), and otherwise equals \(g/t_y\), by CRT. For each \(g\mid t_x\) the potentially contributing \(y\)'s in this box lie in the one class \(x\bmod Qg\), since \((Q,g)=1\). Their number is at most
\[
                             N/(BQ g)+1\le T/g+1 .
\]
Thus the conditional expected number retained in this box is at most \(3d(t_x)\), using \(g<2T\). Here we use distinctness and actual integer spacing. Summing over shapes bounds the conditional expected degree by
\[
                   H_x=C'_S(1+\log L)^{|S|+1}d(t_x)
\]
for a constant \(C'_S\).

Give the retained points independent continuous uniform priorities and keep those highest in their closed neighborhoods. The survivors satisfy (3), so their number is \(O_{S,r}(L^r)\) for every choice. By conditional Jensen the probability of keeping \(x\) is at least \(1/[t_x(1+H_x)]\). Summing proves (4).

If (1) has exceptions, add all violating pairs to the graph and apply the same argument to the survivors. Writing
\[
   E_x=\sum_{\substack{y\in A_T,\ y\ne x,\ xy\ {\rm violates}\ (1)\\
                         \gcd(t_x,t_y)\mid y-x}}
                    \frac{\gcd(t_x,t_y)}{t_y},
\]
one obtains the weighted variant
\[
                      \sum_{x\in A_T}\frac1{t_x(1+H_x+E_x)}
                              \ll_{S,r} L^r.                                \tag{5}
\]
In this variant the avoiding property is needed only after the final graph selection.

## Combining the two bounds

For \(\tau<1\), fix \(\tau<s<1\) and use the exceptional set \(S(s)\) in the [ordered period bound](ordered-period-cost-outside-finitely-many-primes.md). Under (1) it gives \(\sum_x u_x^{-1}t_x^{-s}\le1\), since the squarefree-part factor of the weight is at least one. Hence
\[
             |A_T|\le N^{1+o(1)} T^{s-1}
\]
for all dyadic \(T\), including \(T>N\). For \(T\le N\), (4) with \(r=s\) gives also \(|A_T|\le N^{s+o(1)}T^{1-s}\), since divisor counts and fixed powers of logarithms are \(N^{o(1)}\) uniformly. Take the geometric mean. For \(T>N\) the first bound alone is enough. Sum over \(O(\log N)\) bands and let \(s\downarrow\tau\) to prove (2). The case \(\tau=1\) follows from \(|A|\le N\).

For a fixed choice of \(S(s)\) one can use \(r\) tending down to \(\tau_{S(s)}\) in (4) instead. Optimizing the minimum of the two powers over \(T=N^\alpha\) gives upper exponent
\[
                 1-\frac{(1-s)(1-\tau_{S(s)})}{2-s-\tau_{S(s)}} .
\]
If \(|A|=N^{b-o(1)}\) with \(b>s\), all but \(o(|A|)\) points have both \(u_x\) and \(t_x\) above \(N^\gamma\) for each fixed \(0\le\gamma<(b-s)/(1-s)\). For \(t_x\) use (4) summed up to the threshold, and for \(u_x\) use the ordered weight bound and \(m_x\le N^{1+o(1)}\).

The claims about the upper exponent extend to \(N^{o(1)}\) pieces with uniform size bounds, by summing. They also extend to \(N^{o(1)}\) average degree of violations of (1), by first extracting a conflict-free sublist of size \(|A|N^{-o(1)}\) with the same priority argument. Equation (5) and its old-prime counterpart from the ordered bound allow more individual violations when few survive the filters.

## Unbounded periods with limited overlap

For any fixed \(S\) there is a simpler bound with **no size limit** on any of the periods. Suppose \(\gcd(t_x,t_y)\le H\) for distinct points, where \(H\ge1\). Then
\[
                          |A|\le H^2+H F_S(N),                              \tag{6}
\]
where \(F_S(N)\) is the integer capacity for avoiding simultaneous local squares at \(S\).

Replace each \(t_x\) by the lcm of \(\gcd(t_x,t_y)\) over all other points, taking the empty lcm to be one. This preserves every pairwise gcd, since both new periods are divisible by the original gcd and each divides its original period. All prime factors are now at most \(H\). Each new period above \(H\) has a divisor in \((H,H^2]\), by multiplying prime factors one at a time with multiplicity until crossing \(H\). No two points can use the same such divisor. This accounts for at most \(H^2\) points. On the rest, random filtering by a common exterior residue retains each point with probability at least \(1/H\) and leaves an integer set legal for \(F_S(N)\). This proves (6).

More generally, put an edge on a pair if it violates (1) or has \(\gcd(t_x,t_y)>H\). If its vertex degrees are \(e_x\), then
\[
                   \sum_{x\in A}\frac1{1+e_x}\le H^2+H F_S(N)
\]
by applying (6) on a random priority independent set. In particular, \(H=N^{o(1)}\) and average degree \(N^{o(1)}\) give upper exponent \(\tau_S\) even for arbitrarily large private periods.

There is a complementary structural statement under (1) alone. If the original periods have no prime factor outside \(S\) exceeding \(H\), all but at most \(H F_S(N)\) labels can be grouped into at most \(H^2\) classes such that throughout each class some common exterior divisor exceeds \(H\). Indeed the same stopping argument applies, now allowing repeated divisors. For periods bounded by \(N^{O(1)}\) without the prime restriction, a large-degree vertex in the overlap graph also yields a large common-divisor class by pigeonholing among its \(N^{o(1)}\) divisors. For example, if \(|A|=N^{c-o(1)}\), \(c>\tau_S\), and \(H=N^\eta\) with \(0<\eta<\min(c/2,c-\tau_S)\), some exterior divisor \(>H\) divides the periods of at least
\[
                    N^{c-\max(2\eta,\eta+\tau_S)-o(1)}
\]
points. Use the preceding degree bound and the fixed-prime exponent theorem. This conclusion does not require \(S\) to contain the exceptional primes of the ordered theorem.

The largest permitted exponent in the geometric-mean argument arises near \(T=\sqrt N\). The method has no joint estimate improving both filters there when the exterior periods overlap heavily. Furthermore, there is no proof that actual integer optimizers admit either the restricted period sizes or the limited overlaps, even on a suitable upper-peak sequence. Thus this does not prove existence of the original growth exponent.
