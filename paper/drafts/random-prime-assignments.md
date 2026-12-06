# Random assignments of a bipartite template to the prime product table

Use the primes \(P\) in \([10M,11M)\) and \(Q\) in \([13M,14M)\) that are 3 modulo 4. Write \(H=PQ,\ h=|P||Q|,\ L=\min(|P|,|Q|)\asymp M/\log M\). Distinct cells represent distinct integers. Two cells conflict if their products have positive square distance. Every cell's neighbours form a matching between the other rows and columns. Indeed fixing another row prime \(p\) prescribes the square of the root modulo \(p\) up to sign. Exactly one sign is a quadratic residue, and the root is less than \(\sqrt{24}M<p/2\), so both the sign and the root are unique. The same applies to a fixed column. [Prime table and root lemma](prime-product-square-graph.md)

Let a fixed simple \(r\)-regular bipartite template have \(m\le L\) vertices on each side and \(K=mr\) cells. Assign its two sides independently using uniform injections into \(P,Q\). Write \(X\) for its number of conflicting unordered pairs. The arithmetic estimates below imply a transition at \(K\asymp M\) for preserving a template after small deletions.

## Two estimates for the full table

Let \(f\) be the probability density of the product of two independent uniform real variables on \([10,11]\) and \([13,14]\). Set
\[
 J=\int_0^{\sqrt{24}}\int_{\mathbb R} f(u)f(u+t^2)\,du\,dt>0 .
\]
Let \(p_M\) be the conflict probability of a uniformly chosen **ordered** pair with distinct rows and distinct columns. Let \(D_H(x)\) be the number of neighbours of \(x\) in the full table. Then
\[
 p_M\sim 4J/M,\qquad
 \sum_{x\in H} D_H(x)^2\ll h\,(M/\log^2 M)^2.                       \tag{1}
\]
All implied constants in (1) are absolute. Here is a circle-method proof for these specific intervals. For \(e(t)=e^{2\pi i t}\) put
\[
 F(\alpha)=\sum_{x\in H}e(\alpha x),\quad
 W(\alpha)=\sum_{1\le t\le\sqrt{24}M}e(\alpha t^2).
\]
The number of unordered conflicts is \(\int_{\mathbb T}|F|^2\overline W\), since the positive difference admits exactly one positive root.

Take \(T=(\log M)^{40}\). Around each reduced \(a/q,\ q\le T\), use the same arc \(|\beta|=|\alpha-a/q|\le 2T/M^2\), on the circle. The arcs are disjoint for large \(M\). Outside them \(\sup |W|\ll M(\log M)^{-18}\). To see this, approximate \(2\alpha\) by \(u/v\) with coprime integers, \(1\le v\le D=\lfloor M^2/T\rfloor\), and error at most \(1/(vD)\). A minor arc requires \(v>T/2\). Squaring the sum and grouping by the difference of the two root variables bounds its square by a constant times \(M+\sum_{k\le\sqrt{24}M}\min(M,\|2k\alpha\|^{-1})\), with the minimum interpreted as \(M\) at integers. In each block of length \(\lfloor v/2\rfloor\) these phases are separated by \(1/(2v)\). The bound is \(O((1+M/v)(M+v\log(2v)))\). Since \(\int|F|^2=h\), the minor arcs contribute \(o(h^2/M)\).

Write \(\kappa_q(a)\) for the mean of \(e(az/q)\) when \(z\) is the product of two independent uniform units modulo \({\rm lcm}(q,4)\), each 3 modulo 4. Put
\[
 F_0(\beta)=\tfrac14\int_{10M}^{11M}\int_{13M}^{14M}
    \frac{e(\beta uv)}{\log u\log v}\,dv\,du,\quad
 W_0(\beta)=\int_0^{\sqrt{24}M}e(\beta t^2)\,dt,\quad
 G_q(a)=\sum_{v\bmod q}e(av^2/q).
\]
Uniformly on these arcs, for every fixed \(D_0>0\),
\[
 F(a/q+\beta)=\kappa_q(a)F_0(\beta)+O_{D_0}(M^2\log^{-D_0}M),\quad
 W(a/q+\beta)=G_q(a)W_0(\beta)/q+O(q(1+|\beta|M^2)).
\]
For the first formula split each prime into its class modulo \({\rm lcm}(4,q)\) and use Siegel–Walfisz with partial summation in each variable. There are only \(O(T^2)\) pairs of classes, and the total variations in the two integrations cost at most \(O((1+|\beta|M^2)^2)\); the arbitrary logarithmic saving absorbs both. For the second formula the root classes modulo \(q\) have counting error at most one. The arc lengths total \(O(T^3/M^2)\), so all replacements in the count have error \(o(h^2/M)\). [Siegel–Walfisz theorem, Proposition 4.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v161-n3-p11.pdf)

For odd \(q\) and primitive \(a\), the product residue is a uniform unit, whence \(\kappa_q(a)=\mu(q)/\varphi(q)\). At \(2^v\) the product is uniform among the allowed units congruent to 1 modulo \(\gcd(4,2^v)\). Its primitive Fourier coefficient vanishes for \(v\ge3\) and has modulus one for \(v=0,1,2\). The Chinese remainder theorem factors the complete sums with unit changes of the primitive numerators. As all arcs have the same width, the total coefficient of \(|F_0|^2\overline {W_0}\) is exactly 2 for \(T\ge4\). In detail, an odd square dividing \(q\) kills \(\kappa_q\). For every odd prime factor of a squarefree odd part, \(\sum_{a\bmod p}^{*}G_p(a)=\sum_{v\bmod p}c_p(v^2)=0\), where \(c_p(0)=p-1\) and \(c_p(u)=-1\) for units. The same sum is zero at \(q=2\); at \(q=4\) it is 4, so that \(q=1,4\) each contribute 1 after division by \(q\).

With \(z=M^2\beta\), \(F_0(z/M^2)/h\) tends pointwise to \(\widehat f(z)\) with the positive Fourier sign and is \(O((1+|z|)^{-1})\) by integration in one prime variable. Also \(W_0(z/M^2)/M=\int_0^{\sqrt{24}}e(zt^2)\,dt=O((1+|z|)^{-1/2})\), by splitting at \(1/\sqrt{|z|}\) and integrating by parts. Dominated convergence and Fourier inversion of the autocorrelation of \(f\) give \(2Jh^2/M\) unordered conflicts. Since the number of ordered eligible pairs is \((|P|)_2(|Q|)_2\sim h^2\), this proves the first part of (1); \((a)_k=a(a-1)\cdots(a-k+1)\).

For the second part, the Fourier coefficients of \(FW\) and \(F\overline W\) give the neighbour counts for the two orientations. The minor arc contribution to the sum of squared coefficients, even over all integers \(x\), is at most \(h\sup_{\rm minor}|W|^2=o(h(M/\log^2 M)^2)\). On the major arcs the pointwise coefficient error from the two approximations is \(O(M\log^{-4} M)\), using \(D_0\) sufficiently large. The main coefficient factors into an archimedean integral and a finite sum of residue terms. The integral has absolute value \(O(M/\log^2 M)\), uniformly in \(x\), by the two decays above. For \(x\in H\) the residue sum has the form
\[
 \sum_{\substack{d\le T\\d\ {\rm odd,\ squarefree}}}
       b_d\,\chi_d(x)/\varphi(d),\qquad |b_d|\ll1 ,
\]
where \(\chi_d\) is the Jacobi symbol, with \(\chi_1=1\). Indeed at an odd prime the local coefficient is
\[
  \frac{-1}{p-1}\sum_{a\bmod p}^{*}e(-ax/p)\,G_p(\pm a)/p
   =-\frac{\chi_p(\pm x)}{p-1}
\]
by orthogonality and counting the roots. The factors at \(1,2,4\) are bounded and depend only on \(x\bmod4=1\). For each odd \(d\) there are at most three choices of the 2-part. Averaged over \(x=pq\in H\), distinct \(\chi_d,\chi_{d'}\) have inner product \(O_D(\log^{-D}M)\) for every fixed \(D\), by Siegel–Walfisz in classes modulo \(4\,{\rm lcm}(d,d')\le4T^2\): the product character is nontrivial on the odd units even when \(d,d'\) share factors. Diagonal inner products are one. Now \(\sum_{d\ {\rm squarefree}}\varphi(d)^{-2}\le\prod_p(1+(p-1)^{-2})<\infty\), and there are only a fixed power of \(\log M\) off-diagonal terms. This bounds the mean square of the residue sum by an absolute constant and proves (1).

## Random conflicts, concentration and repair

If \(m\ge2\), each template cell has \(K-2r+1\) eligible partners. Thus
\[
     \mathbb E X=\tfrac12 K(K-2r+1)p_M.                              \tag{2}
\]
For \(m\to\infty\), uniformly in the template,
\[
  \frac{\operatorname{Var}X}{(\mathbb EX)^2}
    \ll L^{-1}+(mp_M L)^{-1}+(K^2p_M)^{-1}.                         \tag{3}
\]
To prove this, index indicators by unordered eligible template pairs. If their four labels (two rows and two columns) are disjoint, their joint probability is at most \((1+O(1/L))p_M^2\). Count the two choices independently while ignoring target label coincidences in the numerator, and use falling factorials in the denominator. If one to three labels coincide, expose the first event and all but one new label of the second. The remaining label has at most one successful value by the matching property; its conditional success probability is at most \(1/(L-3)\). For each first pair there are \(O(rK)\) second pairs sharing a label. Only \(O(1)\) second pairs use exactly the same four labels. These three bounds give (3).

If \(K=o(M)\), (2) and Markov's inequality allow deletion of \(o(K)\) cells with probability tending to one, by deleting an endpoint of each conflict. For \(K=O(M)\) some assignment has \(O(K)\) conflicts. The regular extraction theorem therefore preserves constant fractions of both \(m\) and \(r\), with constants depending only on the bound for \(K/M\). A deterministic elementary alternative when \(m+rK\le |Q|\) even embeds the full template: fix any row injection, assign columns in order, and forbid previous images and the at most \(rK\) labels that would cause a previously placed cell to clash with a new one. Cells in a single column do not clash. [Regular extraction from a bounded number of conflicts per cell](regular-prime-pairings.md)

Conversely, for every fixed \(c_0>0\), if \(K\ge c_0M\), with probability \(1-\exp(-c_1m)\) **every** repair deletes at least \(c_2 K\) cells, where \(c_1,c_2>0\) depend only on \(c_0\). Conditional on the image \(x\) of one cell, any eligible partner has probability \(D_H(x)/((|P|-1)(|Q|-1))\) to conflict. Two distinct partners sharing a row or column cannot both conflict with \(x\); two with disjoint labels have joint probability at most \(D_H(x)^2/((|P|-1)_2(|Q|-1)_2)\). Averaging over \(x\) by (1) bounds the expected sum of squared conflict degrees by \(C K(K/M+(K/M)^2)\). By (3), \(X\gg K^2/M\) with probability tending to one, since \(m\ge\sqrt K\). With positive absolute probability the degree-square sum is at most four times its expectation and the lower bound on \(X\) holds. Every vertex cover has size at least \(X^2/\sum_v\deg(v)^2\) by Cauchy–Schwarz. Hence the minimum cover size has expectation \(\gg_{c_0}K\). Expose the two injections one label at a time. Two choices at any exposure can be coupled in the remaining sample by transposing the two target labels. This changes the image of at most two source vertices on the same side: deleting their at most \(2r\) incident cells leaves the identical conflict graph. The minimum cover sizes consequently differ by at most \(2r\). The bounded-differences martingale inequality for the \(2m\) exposures gives the stated exponential tail.

In particular near-peak tensor templates with \(K=M^{2b-o_n(1)}\), \(2b>3/2\), cannot attain the linear conflict target by typical injections. Since (3) gives \(X\asymp K^2/M\) with probability tending to one, subtracting the deterministic \(O(M^{3/2+3\theta/2})=o(K)\) bound for short-coordinate conflicts in the range of the template criterion leaves the same order of long conflicts. [Long-coordinate criterion](regular-prime-pairings.md)

## Placing a constant fraction beyond the random threshold

Let \(B=205^2=42025,\ \mu=\log(2460)/\log B=0.733411\ldots\). For each integer \(j\ge1\) set \(Z=B^{j+1}\le M\). For sufficiently small absolute \(c>0\), every given regular template with
\[
 m\le c\,\frac{M Z^{\mu/2-1}}{\log M},\qquad
 K\le C\,\frac{M Z^{\mu-1/2}}{\log^5 M}                              \tag{4}
\]
has an assignment to the primes whose products admit a square-difference-free regular subtemplate of width \(\gg_C m\) and degree \(\gg_C r\). If \(K=o(MZ^{\mu-1/2}/\log^5 M)\), there is an assignment requiring only \(o(K)\) cell deletions to make it independent. This uses no information about \(D(M^2)\).

**Separating product residues.** There is a digit set of size 2460 modulo \(B\) with all distinct differences nonsquare in both orientations. In detail, use a separated set of 12 residues modulo 205 and allow its 205 lifts. Distinct lifts of one residue differ by 205 times an integer not divisible by 205. At either 5 or 41 this has valuation exactly one. Repeating these digits \(j\) times gives a separated additive code modulo \(B^j\): after removing the common square power of \(B\), the first differing digit obstructs either square congruence. [Explicit base code](../../MathlibResearch/Transfer205.lean)

Let \(g=1+B\) and \(G=\{v\bmod Z:v\equiv1\bmod B\}\). This is a multiplicative subgroup of units of order \(B^j\), generated by \(g\). For \(p=5,41\) and \(d\ge1\),
\[
 \frac{(1+B)^d-1}{Bd}
   =1+\sum_{k=2}^{d}\binom{d-1}{k-1}B^{k-1}/k\ \in 1+p\mathbb Z_p .
\]
Indeed \(2(k-1)-v_p(k)\ge1\) for \(k\ge2\). In particular \(v_p(g^d-1)=2+v_p(d)\), proving the order statement. The displayed quotient and every element of \(G\) are square units locally at both odd primes, since units reducing to 1 modulo \(p\) have square roots modulo every \(p^a\). Thus for \(x>y\), either signed difference \(g^x-g^y\) is square modulo \(Z\) exactly when the corresponding signed difference \(x-y\) is square modulo \(B^j\). This also covers a component in which the difference vanishes modulo the local prime power: removing \(B=205^2\) lowers the exponent there by two.

Split the \(j\) digit positions into two sets of sizes \(\lfloor j/2\rfloor,\lceil j/2\rceil\); in each set vary only those digits, with zero elsewhere. Call the two resulting exponent sets \(E_1,E_2\). Then \(R=\{g^x:x\in E_1\},\ C_0=\{g^y:y\in E_2\}\) have sizes \(\asymp Z^{\mu/2}\), and \(|R||C_0|=2460^j\asymp Z^\mu\). Their multiplication map is injective, by the digit split and the order of \(g\). All its different values are square-separated modulo \(Z\). Independent shifts of the two sets by group multiplication preserve injectivity and separation because the product of the two shifts is a square unit.

**Choosing prime pools.** Within each prime interval use primes that are also \(1\bmod B\). By the prime number theorem modulo the fixed integer \(4B\), each interval still supplies \(\asymp M/\log M\) primes. Choose independent uniform \(u,v\in G\) and retain rows in \(uR\) and columns in \(v C_0\), modulo \(Z\). A pool using \(t\) classes has expected size \(\gg tM/(Z\log M)\) and is always of size at most \(t(M/Z+1)\). Therefore its probability of having at least half this expectation is \(\gg1/\log M\); both pools are large simultaneously with probability \(\gg1/\log^2 M\).

Only conflicts with \(p\equiv l\bmod Z,\ q\equiv s\bmod Z\) can survive: separated product residues must coincide, and multiplication of the two codes is injective. The full original table has at most \(O(M^3/(Z^{3/2}\log M))\) such ordered conflicts. To see this, fix the row \(l\), of which there are \(O(M/\log M)\) choices. Write \(p=l+Zd\ne l\) with \(O(M/Z)\) possible nonzero \(d\) and \(q-s=Ze\). A positive absolute square difference must be \(Zk^2\), with \(1\le k<\sqrt{24}M/\sqrt Z\), since \(Z\) is square. Therefore
\[
              dq+le=\pm k^2 .
\]
For each \(l,d,k\) and sign the congruence modulo \(l\) gives at most one \(q\) in the full column interval, whose length is \(M<l\), since \(0<|d|<l\). Then \(s\) is determined. No equidistribution of primes for growing moduli is needed.

Every such collision inside the fixed prime classes survives the random group shifts with probability \(|R||C_0|/|G|^2\). Conditional on both pools being large, its expected total count is at most the unconditional expectation divided by the probability of that event. Hence some two large pools have at most
\[
                    O\!\left(M^3 |R||C_0|\log M/Z^{7/2}\right)
\]
ordered conflicts. Now assign the template uniformly inside these two pools. The denominator counting ordered pairs with distinct rows and columns is the product of their second falling factorials. By the bounds on the pool sizes it is \(\gg |R|^2|C_0|^2 M^4/(Z^4\log^4 M)\) whenever \(m\ge2\) and (4) holds. It follows that the conflict probability for any eligible template pair is \(O(\sqrt Z\log^5 M/(M|R||C_0|))\), proving (4) by (2) with this pool probability and the regular extraction lemma. For \(m=1\) there are no conflicts.

**A nearly full rectangle.** Choose \(j\) maximal with \(B^{j+1}\le M^{2/3}\), so \(Z\asymp M^{2/3}\). With
\[
 m=\left\lfloor M^{(1+\mu)/3}/\log^3 M\right\rfloor ,
\]
the full \(m\)-by-\(m\) template satisfies the little-oh condition of (4). Thus there are two prime sets of \(m=M^{0.5778039\ldots-o(1)}\) elements each, whose multiplication table becomes square-difference-free after deleting \(o(m^2)\) entries. It retains \(M^{2(1+\mu)/3-o(1)}=M^{1.1556078\ldots-o(1)}\) entries.

In this complete-template case the independent subtable even contains a spanning regular graph on \(m'=(1-o(1))m\) vertices per side of degree \((1-o(1))m\). If at most \(\epsilon m^2\) entries are deleted, remove the at most \(\sqrt\epsilon m\) vertices on each side with more than \(\sqrt\epsilon m\) missing entries, balancing by discarding extra vertices as needed. Let the sides now have \(n=m'\) vertices, and let \(h=\lceil\sqrt\epsilon m\rceil=o(n)\). At most \(h\) edges per remaining vertex are missing. The standard integral bipartite-flow test for an \((n-2h)\)-factor requires \(e(X,Y)\ge(n-2h)(x+y-n)\) when \(x=|X|,\ y=|Y|,\ x+y>n\). Assume \(x\le y\). We have \(e(X,Y)\ge xy-hx\). The excess of this bound over the requirement is \((n-x)(n-y)+h(x-2(n-y))\). It is nonnegative if \(n-x\ge2h\), and otherwise \(n-y\le n-x<2h,\ x>n-2h\ge4h\) for large \(n\). This verifies every cut.

**A complete rectangle with every product present.** For this conclusion use \(Z=B^{j+1}\asymp M^{4/(5-\mu)}\) rounded down on the same progression, and
\[
       m=\left\lfloor M^{(1+\mu)/(5-\mu)}/\log^3 M\right\rfloor .
\]
The pool width in (4) suffices and \(m^3\sqrt Z\log^5M/(M Z^\mu)=o(1)\). The expected number of conflicts of the full rectangle is consequently \(o(m)\). Take a placement with at most this many conflicts. For each one remove the row prime at one of its two products. At most \(o(m)\) row primes are removed, and all \(m\) column primes remain. Trim the column set to the surviving width if desired. This gives two sets of \(M^{(1+\mu)/(5-\mu)-o(1)}\) primes each such that their **entire** Cartesian product table has distinct entries and no square differences. For complete rectangles the separate prime-lift construction gives the larger side exponent \(\mu/(1+\mu)=0.4231\ldots\); the \(0.5778\ldots\) side exponent above concerns rectangles admitting \(o(m^2)\) deletions. [Complete prime rectangles](prime-pair-lifts.md)

## Using a known independent target support

Suppose instead there is a square-difference-free target support regular of degree \(r_0\) on \(m_0\ge m\) rows and columns. Assign both template sides uniformly into the corresponding supports. Independently for each side of the assignment, the neighbours of any fixed template vertex have a uniform set of \(r\) distinct target labels. Conditional on this vertex's image, its degree among correctly placed cells is hypergeometric of mean \(u=rr_0/m_0\). If \(u\ge C\log(2m)\), the standard hypergeometric Chernoff bound and a union bound put all \(2m\) degrees in \([u/2,2u]\) with positive probability. Regular extraction now gives a genuine regular subtemplate of width \(\gg m\) and degree \(\gg u\): while at least \(mu/4\) edges remain, apply the bounded-ratio regular subgraph theorem at one fixed degree \(\gg u\); removing all used vertices costs at most \(4u\) times the cumulative width. [Regular subgraph theorem 1.13](https://arxiv.org/html/2411.11785v1#S1.SS1) · [Sampling without replacement, Hoeffding, Section 6](https://doi.org/10.1080/01621459.1963.10500830)

For an explicit all-scale lower exponent \(\gamma=0.7580758318\), apply the regular prime representation to the known size \(\gg M^{2\gamma}\) at scale \(M^2\). It supplies \(m_0\gg M/\log^2 M,\ r_0\gg M^{2\gamma-1}/\log^2 M\). Thus an arbitrary source with \(m\le m_0\) and \(rM^{2\gamma-2}/\log^2 M\ge C'\log M\) has a placement with independent regular width \(\gg m\), degree \(\gg r M^{2\gamma-2}/\log^2M\) and size \(\gg KM^{2\gamma-2}/\log^2M\). For a fixed near-peak base \(n\) in (1) of the regular representation, take the \(j\)-fold template at \(M=n^j\). The width condition then holds for all sufficiently large \(j\), since the base uses \(O(n/\log n)<n\) labels. The degree condition holds when \(n\) is sufficiently near the upper exponent \(b\), because \(2b+2\gamma-3>0\). This retains \(M^{2b+2\gamma-2-o_n(1)}\) cells along every sufficiently deep tensor power. The construction uses a known target-scale independent set and loses a fixed power relative to the unthinned tensor, so it does not propagate the upper exponent to all scales. [Regular prime representation](regular-prime-pairings.md) · [Source of the unconditional exponent](repacked-interval-exponent.md)

## Finite checks of orientation and normalization

Direct enumeration of the two injections for \(M=46,\ m=3\) gives 12,600 equiprobable placements. A diagonal matching has exact mean \(3/70\), while the union of two consecutive cyclic matchings has mean \(9/70\), both as in (2). Summing the local Ramanujan factors over each individual denominator \(q\le100\) gives exactly 1 at \(q=1,4\) and 0 at every other denominator. Using the existing row-root enumerator, at \(M=180,400,800,1600\) the unordered edge counts are respectively \(26,211,1205,10700\), and \(Mp_M\) is respectively \(0.774,0.659,0.620,0.641\) to three decimals. For comparison, midpoint quadrature of \(J\) gives \(4J\approx0.640\), using \(f(u)=\max(0,\log(\min(11,u/13)/\max(10,u/14)))\) on \([130,154]\) and zero elsewhere. The limiting claims in (1) use the proofs above. [Exact row-root enumerator](../../research/check_prime_product_graph.py)

For the balanced residue construction, direct integer tests checked 4,952 pairs of local signed-square statuses at the primes 5 and 41, including differences with high valuation and zero components. The two tests compared \(\pm(g^{y+d}-g^y)\) modulo \(p^{2j+2}\) with \(\pm d\) modulo \(p^{2j}\) for \(j=1,2,3,5\). The final dense bipartite factor cut inequality was also checked for all \(n\le119,\ 0\le h\le n/6\).
