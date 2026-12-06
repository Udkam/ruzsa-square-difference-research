# Strong square graph covers with edge and collision budgets

For an integer width \(N\) let \(G_N\) be the graph on \(I_N=[0,N)\cap\mathbb Z\) with edges at positive square distances, and let \(D(N)=\alpha(G_N)\). Consider source graphs \(H_1,\ldots,H_k\) and their strong product \(H\). Two different words are adjacent in this product when, at each coordinate, their entries are equal or adjacent. Here the direction of mapping is from partial domains of \(H\) into the large square graph. This differs from the [reverse cover for the disjunctive product](reverse-fractional-product-covers.md), where adjacency on just one coordinate is enough.

## A tensor bound for arbitrary maps

Suppose each source factor admits a real matrix \(K_i\succeq J\), with constant diagonal \(d_i\) and zero entries at distinct nonadjacent vertices. Then \(K=\bigotimes_i K_i\succeq J\), its diagonal is \(d=\prod_i d_i\), and its nonzero off-diagonal entries occur only on genuine source edges. This follows by expanding each factor as \(J+(K_i-J)\) or by direct tensor positivity.

By the square-frequency dual kernel, there is a real matrix \(L_N\) with diagonal 1, zero entries at positive square distances, and \(L_N\succeq\gamma_N J\), where \(\gamma_N=N^{-o(1)}\). The matrix is the restriction of the Fourier transform of a dual measure. Only the lower bound of Fan and Lott for the optimal constant coefficient is needed for the asymptotic stated here. [Kernel and normalization](square-graph-theta.md#固定截断的常数与同时适用的加权证书) · [Fan and Lott, Theorem 1.3 and Appendix B](https://arxiv.org/html/2610.07765v2#S1)

Let \(U\subset V(H)\) and let \(f:U\to I_N\) be arbitrary. Write \(n_y=|f^{-1}(y)|\), and let \(\mathcal E(f)\) be the sum of \(|K_{uv}|\) over unordered source edges in \(U\) whose images are distinct and form a nonedge. Then
\[
             \gamma_N |U|^2\le d\sum_y n_y^2+2\mathcal E(f).              \tag{1}
\]
Indeed, let \(P\) map each coordinate vector of \(U\) to the coordinate vector of its image. Then \(X=P K[U]P^{\mathsf T}\) is positive semidefinite and \(\langle J,X\rangle\ge |U|^2\). Consequently \(\langle L_N,X\rangle\ge\gamma_N|U|^2\). When an original pair has one image its contribution is at most \(d\) by Cauchy–Schwarz for \(K\). Pairs sent to distinct adjacent images contribute zero. Distinct nonadjacent images contribute at most \(|K_{uv}|\), since \(|(L_N)_{yz}|\le1\). Pairs outside the source support contribute zero. This gives (1).

For an exact graph homomorphism the first term in (1) improves to \(d|U|\). Distinct members of a common fibre are then nonadjacent in the source, so their matrix entries are zero. Thus every exact domain has size at most \(d/\gamma_N\). For a family of arbitrary charts \((U_j,f_j)\) of nonnegative weights \(\lambda_j\), assume each source vertex is covered to weight at least one. Write \(v=|V(H)|\) and \(L=\sum_j\lambda_j\). By Cauchy–Schwarz and (1),
\[
     \frac{\gamma_N v^2}{L}
       \le \sum_j\lambda_j\left(d\sum_y |f_j^{-1}(y)|^2+2\mathcal E(f_j)\right).
                                                                         \tag{2}
\]
This measures both contractions and square edges lost under a quotient map, in the same finite inequality. If all fibres have size at most \(s\) and \(2\mathcal E(f_j)\le\beta d|U_j|\), the cost is at least \(\gamma_Nv/[d(s+\beta)]\). A map may contract edges or omit edges outside the weighted kernel. Formula (2) charges contractions by actual fibre sizes and charges omitted edges only by their actual kernel weights.

One can use the dual optimal matrix for each \(\vartheta(H_i)\) as \(K_i\). It has diagonal \(\vartheta(H_i)\) and is supported on diagonal and edges. In particular the exact covering cost is at least
\[
       L\ge\gamma_N\prod_i \frac{|V(H_i)|}{\vartheta(H_i)}.               \tag{3}
\]
For interval square factors, the existing Fourier estimates supply such source matrices with diagonal at most \((n_i+r_i)\gamma_{n_i}\), where \(r_i\) is their largest square difference. Formula (3) then gives an exponential lower cost in the number of copies of a fixed sufficiently large factor. The exponent per coordinate can tend to zero when its width grows. The relaxed geometric bound (2) does not assert that a target colouring pulls back across lost edges.

## Complete cancellation for the fixed five-point base

The square graph \(G_5\) is the cycle \(C_5\). It admits \(K\succeq J\) with diagonal \(\sqrt5\) and support on diagonal and cycle edges. To verify this explicitly, start with the stochastic circulant matrix with diagonal \(1/\sqrt5\) and two neighbouring coefficients \((1-1/\sqrt5)/2\). Its eigenvalues are nonnegative because the least cycle cosine is \(-(1+\sqrt5)/4\). Multiplying by 5 gives the matrix claimed.

Let \(H=C_5^{\boxtimes k}\), so \(v=5^k\). Its tensor matrix has diagonal \(5^{k/2}\), and any independent set in it has size at most \(5^{k/2}\) by restricting \(K\succeq J\) to that set. Thus \(\chi_f(H)\ge5^{k/2}\). A pair of coordinates admits the proper five-colouring \((x,y)\mapsto x+2y\pmod5\), since the change is nonzero for any nonzero king move of the pair. Taking this on pairs and a three-colouring on a possible unpaired coordinate gives \(\chi_f(H)\le 3\cdot 5^{\lfloor k/2\rfloor}\). An exact cover by charts into \(G_{5^k}\) therefore costs at least \(5^{k/2}\gamma_{5^k}\) and at most \(3\cdot5^{\lfloor k/2\rfloor}\), the latter by independent sets with constant maps.

The fractional-colouring transfer for such a reverse cover is \(D(N)\le(2N-1)L/\chi_f(H)\) at \(N=5^k\), using the interval colouring estimate \(\chi_f(G_N)\le(2N-1)/D(N)\). Even the most economical chart cover gives a right-hand side of order \(N^{1-o(1)}\) in exponent. Thus this fixed base cannot produce a power-saving upper bound through any exact partial homomorphic charts. The argument allows completely nonlocal charts. More generally, the same conclusion holds whenever a source product has \(\chi_f(H)\le (v/d)v^{o(1)}\). The estimate does not settle products with a large gap between this theta density budget and the actual fractional chromatic number.

At \(k=2\) the exact minimum fractional cost is \(5/2\). The graph \(G_{25}\) maps to \(C_5\) by reduction modulo 5, since its differences \(1,4,9,16\) become \(\pm1\). The first five integers give the reverse inclusion. A domain admitting such a map must be triangle-free. On the five-by-five torus every product of two consecutive pairs is a four-clique, so at most two of its vertices occur in the domain. There are 1,250 domains of size 11 with this requirement and 25 of size 12. Exhaustive graph homomorphism checking rules out all of them. Counting the clique windows independently rules out larger domains. Two nonadjacent full coordinate rows give a domain of size ten and map into \(C_5\). The translates of this domain under the torus action cover each vertex exactly ten times, providing cost \(25/10\), and cardinality gives the lower bound.
