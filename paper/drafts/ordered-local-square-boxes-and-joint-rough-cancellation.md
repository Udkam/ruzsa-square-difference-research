# Ordered families of large sets with simultaneous local square differences

Let \(a,b\) be the lower and upper growth exponents of \(D\). Suppose \(a<s<b\) and \(s>3/4\). Take all sufficiently large left records of \(D(N)/N^s\), and let \(A\subset[0,N)\cap\mathbb Z\) be any maximizing set of size \(M\). The records are unbounded since \(s<b\). Let \(S\) be a possibly varying finite prime set and put
\[
 P=\prod_{p\in S}p,\qquad d=1+|S|,\qquad J=\log(2P)\log(2d).
\]
Choose \(H\to\infty\) with \(J=o(H)\) and \(H=o(\log N)\). For each fixed \(\eta>0\) there are disjoint nonempty sets \(X_1<\cdots<X_m\) in \(A\) such that
\[
 m\ge \exp(c_{s-a}H/\log(2P)),\qquad |X_i|\ge M e^{-(1+\eta)H}.
 \tag{1}
\]
Here the order means that every point of an earlier set precedes every point of a later set. For all \(i<j\), all \(h=y-x\) with \(x\in X_i,\ y\in X_j\) satisfy
\[
 h\ge N e^{-3H},\qquad h\in(\mathbb Q_p^\times)^2\quad(p\in S),\qquad
 \prod_{p\in S}p^{v_p(h)}\le e^H.
 \tag{2}
\]
The vector of these valuations is constant on each ordered pair of sets.

Write \(R_q(h)=\sum_{v\mid q}\mu(q/v)\#\{z\bmod v:z^2\equiv h\bmod v\}\).
Fix \(2(1-s)<\nu\le1/2\) and \(0<c<\min(s-3/4,s-1+\nu/2)\).
On the disjoint union of the \(X_i\) form a matrix with blocks
\[
 T_{ij}(x,y)=\frac{\sum_{q\le N^\nu,\ (q,P)=1} R_q(y-x)}
                         {\sqrt{|X_i||X_j|}}\quad(i<j),
 \qquad T_{ij}=0\quad(i\ge j).
\]
With counting measure on coordinates,
\[
                          \|T\|_{2\to2}\le N^{-c}.                     \tag{3}
\]
In particular the sum over \(q>1\) of the cross averages equals \(-1+O(N^{-c})\) for every \(i<j\) simultaneously. The matrix conclusion permits arbitrary test vectors on the parts.

## A clique of ambient boxes

Use the digit axes, even prime prefix lengths, costs, masses and notation in the [weighted clique estimate](local-square-clique-or-independence.md). Put \(D_0=\log(8P^2)\). At budget \(0\le U\le L\), let \(K\) be the maximum number of occupied boxes of individual cost at most \(U+D_0\) that admit an ordering such that **all ambient cross pairs** are forward edges of cost at most \(U\). This quantifies over the full product of digit strings in each box. It allows different shapes. The root alone is permitted for a nonempty packing. For two boxes satisfying the condition, their prefixes must be incomparable on every axis. Otherwise a pair could have an identical coordinate. Their cross positions are therefore fixed.

The weighted clique estimate (2) of that note holds with this \(K\). We give the changes to the induction to take account of nonuniform shapes. Write \(g=s-\tau_S-\epsilon>0\), choose \(t=C_\epsilon\log(2P)\), \(\beta=C_1 t\), and aim for
\[
 \mu(A)\le C e^{-gU} K^\beta,\qquad C=4 e^{t+D_0} A_\epsilon(S).
\]
For \(U\le t+D_0\) this holds by the root mass bound. Induct on \(\lfloor U/\log 2\rfloor\). In an occupied box of cost \(0<q\le U\) erase the prefixes and normalize mass by \(e^{sq}\). The budgets are now \(L-q,U-q\), the mass hypothesis is preserved, and every ordered family in the new problem lifts to one of cost at most \(U+D_0\) per box and cross cost at most \(U\). This uses the even prime depths. Call the new maximum \(K_B\), and use \(K_B=K\) for the root.

Remove all occupied boxes of cost \(q\le t+D_0\) with \(K_B\le K/2\). Each has positive cost and the induction gives mass at most \(Ce^{-gU}(K/2)^\beta e^{-(\tau_S+\epsilon)q}\). There are \(\exp(O(t))\) candidate boxes as in the weighted estimate, so the total costs at most one quarter of the target for large enough \(C_1\). A remaining edge of cost \(\le t\) would resolve into two boxes of cost \(\le t+D_0\) whose entire ambient cross product passes with the original first positions. Each contains a refining family larger than \(K/2\) in the original packing. Their ordered union contradicts the definition of \(K\).

On the remaining points use the minimum incoming forward edge and the single-predecessor layout proof of the weighted estimate. Points with no incoming edge cost at most \(A_\epsilon(S)e^{-gL}\) in mass. For a predecessor profile \(e\) of cost \(h_e>t\), each of \(O(P^2)\) digit classes occupies at most \(e^{\tau_S q}\) boxes of cost \(q\in[h_e,h_e+D_0]\). If \(q\le U\), induction after erasure uses \(K_B\le K\). If \(q>U\), use the original mass bound \(e^{-s\min(q,L)}\), allowing the extra factor \(e^{D_0}\) since \(q\le L+D_0\). In both cases the mass per box is at most \(e^{D_0}Ce^{-gU}K^\beta e^{-(\tau_S+\epsilon)q}\). The ratio to the target after summing is bounded by
\[
 O(P^2)e^{D_0}e^{-\epsilon t/2}\prod_i(1-b_i^{-\epsilon/2})^{-1}\le 1/2
\]
for sufficiently large \(C_\epsilon\). This proves the extension. The only input on independent packings is \(\log A_\epsilon(S)=O_\epsilon(J)\).

## Filling the boxes

Use time \(x/N\) with terminating expansions at dyadic rationals, and the actual prime digits. The pair cost is at most \(L=\log N\) by divisibility and the bound for the length of the shared time interval. A box of cost \(q\le L\) selects one progression of square step intersected with an interval, of normalized integer length at most \(\lceil Ne^{-q}\rceil\). The record bound applies after dividing by the square step. Boxes of larger cost contain at most one point. Thus mass \(1/(2M)\) per point satisfies the weighted hypothesis, since \(M\ge N^s\).

Set \(U=H\). Remove points within \(e^{-3H}\) in normalized time of any time boundary through depth \(\lfloor(H+D_0)/\log 2\rfloor\). The relative cost is \(O(e^{H+D_0-3sH})=o(1)\) by the record bound on intervals and \(Ne^{-3H}\to\infty\). Call the retained set \(A'\). For each shape of cost at most \(H+D_0\) there are at most \(e^{H+D_0}\) boxes. The number of shapes is at most \((1+(H+D_0)/\log2)^d=e^{o(H)}\). Indeed distinct primes give \(\log(2P)\gg d\log(2d)\), and \(d\log H=o(H)\) follows by splitting at \(d=\sqrt H\). Delete from \(A'\) every point in a box of these shapes containing fewer than \(Me^{-(1+\eta)H}\) points of \(A'\). This deletes \(o(M)\) more points.

Apply the ambient-box estimate to the surviving packing with \(\epsilon=(s-a)/2\), using \(\tau_S\le a\). Its mass is bounded below, \(g\ge(s-a)/2\), and \(\log C=O_\epsilon(J)=o(H)\). This gives the required number of boxes. Fill each with **all** its points in \(A'\), including points deleted in the second step. Incomparability on time gives disjoint intervals with a tested boundary between each pair. The ambient cross condition and the first deletion give (2). Disjointness and the mass lower bound give \(m\le e^{(1+\eta)H}\).

## Uniformity of the coprime kernel

We detail the modifications to the [two-box Farey estimate](rough-denominator-cancellation-on-compatible-boxes.md). Fix \(i<j\) and complex vectors on the two sets of counting \(\ell^2\) norm one. In its proof replace the uniform probability sums by the corresponding exponential sums with those vectors as coefficients. The large sieve at common offset and Cauchy–Schwarz now give \(O(N)\) per dyadic band, since all denominators are at most \(\lceil16\sqrt N\rceil\). The original square integral is still zero for all such vectors.

Take the smooth root weight \(w(z)=2z\chi(e^{3H/2}z)\psi(z)\) on \(z>0\), extended by zero on \(z\le0\), where \(\chi\) vanishes for arguments \(\le1/2\) and equals one for arguments \(\ge1\). Take \(\psi\) smooth, equal to one on \([0,1]\) and supported in \((-2,2)\). The real inversion weight is one on all cross distances divided by \(N\). Each fixed order derivative of \(w\) or of the induced real weight \(w(\sqrt z)/(2\sqrt z)\) on \(z>0\) costs at most \(e^{O(H)}\) with constant depending on the order. Thus the three integrations by parts in the Farey proof give the full denominator sum operator norm at most \(N^{3/4+o(1)}\). For any subset of a band \([Q,2Q)\), the sum of absolute bilinear forms at fixed unit vectors is \(O(N Q^{-1/2})\), by the Gauss bound and the large sieve at offset zero. This allows truncation at \(N^\nu\) at cost \(O(N^{1-\nu/2})\).

For each \(S\)-supported \(u\) the factor \(R_u(h)\) is constant and nonnegative on the block. Indeed cumulative root counts at a prime are nondecreasing for a nonzero local square of fixed valuation. Their increments vanish beyond \(v_p(h)+1\) for odd primes and beyond \(v_2(h)+3\) for 2. Thus all nonzero \(u\) are at most \(4Pe^H=N^{o(1)}\) and their coefficients sum to some \(B_{ij}\ge1\). In the decomposition \(q=uv,\ (v,P)=1\), extend each \(v\)-cutoff from \(N^\nu/u\) to \(N^\nu\). The error after division by \(B_{ij}\) is at most \(N^{1-\nu/2+o(1)}\) by the band bound and positivity. This yields the asserted block estimate after normalization, since \(\sqrt{|X_i||X_j|}\ge N^{s-o(1)}\). The full operator norm costs at most \(m=N^{o(1)}\) times the largest block norm, which proves (3).

## Covering almost the entire record

There is a constant \(\rho>0\), depending on \(s-a,\eta\), such that the conclusions about a family hold inside **any** subset of \(A\) of size \(\ge M e^{-\rho H}\), with the same \(M\) in (1) and a possibly smaller \(c_{s-a}>0\). Indeed run the two deletions on that subset. In units of \(M\) their costs are at most \(\exp(-(3s-1)H+o(H))\) and \(\exp(-\eta H+o(H))\). Choose \(\rho<\min(3s-1,\eta,(s-a)/4)\). The loss \(\rho H+O(1)\) in the logarithm of the surviving mass still leaves a positive multiple of \((s-a)H\) in the lower bound for \(\beta\log K\).

Hence take exactly \(\lceil\exp(c_{s-a}H/\log(2P))\rceil\) groups per family and exactly \(\lceil Me^{-(1+\eta)H}\rceil\) points per group, reducing the constant if needed. Iteratively extract such disjoint families until fewer than \(Me^{-\rho H}\) points are left. The operator proof applies directly after truncating the groups. Equation (3) holds for the direct sum over families, without any loss for their number. It imposes no condition between families. The [simultaneous certificates](ordered-rough-frequency-certificates.md) can thus be used on parts covering a proportion tending to one, with equal masses for all the parts.

## Why the existence of one family is insufficient

Here is a construction, independent of oscillation, matching the orders of magnitude in (1)–(2) within a legal set of size at least a fixed positive fraction of \(D(N)\). When \(D(N)\ge N^s,\ s>3/4\), it also satisfies (3) with the indicated parameters. No layout estimate is needed for this example.

Use the branch \(25z\) in \([0,N)\) for a rescaled optimizer of size \(D(\lceil N/25\rceil)\ge M/25\), by covering the original interval with 25 shorter intervals. Reserve the branch \(2+25z\) for the ordered family. Cross differences between these two branches are nonsquares modulo 5 in both directions.

Take any prime \(\ell\mid (10P)^2+1\). It is outside \(S\cup\{2,5\}\), is \(1\bmod 4\), and \(\log\ell=O(\log(2P))\). Fix a nonresidue \(u\bmod\ell\). Put \(k=\lfloor c_0 H/\log(2P)\rfloor,\ m=2^k\) with small absolute \(c_0>0\). Label the groups by binary words \((b_0,\ldots,b_{k-1})\) in lexicographic order. In the \(z\) variable require
\[
 z\equiv \sum_{j<k} b_j p^{2j}\pmod{p^{2k}}\quad(p\in S,\ p\ne2),\qquad
 z\equiv \sum_{j<k} b_j 2^{4j}\pmod{2^{4k}}\quad(2\in S),
 \qquad
 z\equiv u\sum_{j<k} b_j\ell^{2j}\pmod{\ell^{2k}}.
\]
The CRT period \(W\) is a square, and \(\log(mW)\le H/4\) for small enough \(c_0\). Use the middle half of each of \(m\) consecutive equal subintervals of the available \(z\)-interval, in word order. Each prescribed residue then offers an arithmetic progression of length \(n\ge N/(100mW)\) for large \(N\). Fill it with a rescaled optimizer of size \(D(n)\ge M/\lceil N/n\rceil\), then truncate to the above prescribed size. Its integer step is \(25W\).

At the first differing word position the signed digit difference from earlier to later is \(+1\). This gives a square unit at each odd prime of \(S\), and unit \(1\bmod8\) at 2 if present. The factor 25 is itself a square. The valuation product is at most \(25 W\), and time gaps exceed \(Ne^{-3H}\). At \(\ell\) the positive difference has even valuation but nonsquare unit, so there are no integer square differences between groups. The proof of (3) needs only legality, sizes and (2). Thus one ordered family with all its Fourier cancellations can be created using just one additional prime. The construction gives no robust extraction claim on the reserved large branch.

## Missing implication

The result imposes one common rough denominator system on an entire ordered family. The sets depend on \(S\) and \(N\). The coefficients of that system have signs, and (3) leaves the within-part blocks unconstrained. No bound here rules out all the required negative cross averages. Hence these necessary conditions for oscillation do not settle the limit question.
