# Arithmetic limits on low-lag menus for locally shifted products

Write \(D(N)\) for the square-difference-free capacity of \(I_N=[0,N)\cap\mathbb Z\). Take a legal high set \(B\subset I_N\) with \(|B|\ge D(N)N^{-o(1)}\). Consider the shifted-row map
\[
         F(a,b)=a+Pb+s_b,\qquad
         N\le P=N^{1+o(1)},\quad
         H=\max_{b\in B}s_b-\min_{b\in B}s_b\le N/8 ,
\]
with all shifts integral and arbitrary after the seed sets are known. The base \(P\) need not be square. The row intervals of length \(N\) are disjoint since different \(b\)'s in \(B\) differ by at least two. After overall translation, the entire image has width \(N^{2+o(1)}\).

Define the **dangerous low-lag menu** \(W\) as the set of signed nonzero integers \(d\) with \(|d|<N\), \(|d|\) nonsquare, for which \(P(b'-b)+s_{b'}-s_b+d\) is a positive square for some \(b<b'\) in \(B\). Including only nonsquare absolute values matters. Square lags are absent from every legal low seed.

The following bounds are uniform in the chosen shifts.
\[
\boxed{\quad
 |W+W|\ge D(N)N^{-o(1)},\qquad
 |W|\ge N^{-o(1)}
   \max\!\left\{D(N)^{1/2},\,\frac{D(N)^2}{N(H+1)}\right\}.\quad}    \tag{1}
\]
The first bound comes from a three-row consistency condition and is independent of \(H\) in the whole range specified above.

The first bound and its square-root consequence also hold if the shifts have any span \(N^{1+o(1)}\). Partition their set of values into \(N^{o(1)}\) intervals of length at most \(N/8\) and use the heaviest group of high labels. Its dangerous lags belong to the original menu. The same reduction preserves the later deletion-matching bound up to \(N^{o(1)}\), since the row intervals in the chosen group stay disjoint.

## Choose one short root for every pair in a dense high window

Partition \(I_N\) into ordinary intervals of length at most \(L=\lfloor N^2/(2^{14}P)\rfloor\). Some interval contains \(K\ge D(N)N^{-o(1)}\) points of \(B\), since the number of parts is \(O(P/N)=N^{o(1)}\). Enumerate those high labels in increasing order and put \(c_i=Pb_i+s_{b_i}\). For \(i<j\),
\[
        N-H \le c_j-c_i\le N^2/2^{14}+H .
\]
For each such pair choose a positive root \(r_{ij}\) within 2 of \(\sqrt{c_j-c_i}\) for which \(|r_{ij}^2-(c_j-c_i)|\) is a nonsquare. This is possible directly modulo four. For \(c_j-c_i\equiv0\pmod4\) take an odd root from below. For residue 1 take an even root from above. For residue 2 take an even root from below. For residue 3 also take an even root from below. In each case the absolute remainder is 2 or 3 modulo four and is nonzero. The bound \(4\sqrt{c_j-c_i}+4\) is less than \(N/8\) for sufficiently large \(N\). Thus all the chosen
\[
               d_{ij}=r_{ij}^2-(c_j-c_i)
\]
belong to \(W\) and have \(|d_{ij}|<N/8\).

For fixed \(i\), the roots \(r_{ij}\) for different \(j>i\) are distinct. Indeed
\[
         r_{ij}^2=P(b_j-b_i)+(s_{b_j}-s_{b_i})+d_{ij}.
\]
The correction has absolute value less than \(H+N/8\le N/4\), so equal squares would force equal \(b_j\)'s.

## A consistency bound from three distinct rows

Fix the first and last labels, denoted by \(i,k\). The chosen roots for every middle \(j\) satisfy
\[
      r_{ij}^2+r_{jk}^2=r_{ik}^2-d_{ik}+d_{ij}+d_{jk}.        \tag{2}
\]
All actual shifts cancel. For fixed \(d_{ij}+d_{jk}\), the right side is fixed and, when represented, positive and at most \(O(N^2)\). The number of positive integer pairs representing it as the sum of two squares is \(N^{o(1)}\), by the sum-of-two-squares divisor bound. The first root identifies \(j\), so the \(K-2\) middle rows force \(|W+W|\ge KN^{-o(1)}\). Since \(|W+W|\le |W|^2\), this proves the first term in the maximum in (1). It also rules out menus with small additive doubling and small cardinality, even when the shift span is a fixed fraction of the seed width.

## A separate bound from the base modulus

Fix the first label \(i\) alone. For each \(j>i\) its root satisfies
\[
     r_{ij}^2\equiv w_{ij}\pmod P,\qquad
     w_{ij}=d_{ij}+s_{b_j}-s_{b_i}.
\]
The distinct \(w_{ij}\)'s form a set \(W'\subset[-N/4,N/4]\) of size at most \((2H+1)|W|\), and all the distinct roots lie in an interval of length \(O(N)\). Let \(\rho_P(w)\) count roots modulo \(P\). Each root residue has \(O(1)\) positive representatives in this interval, so \(K-1\ll\sum_{w\in W'}\rho_P(w)\).

Prime-power root counting gives \(\rho_P(w)\le 2^{\omega(P)+1}\sqrt{\gcd(w,P)}\), including \(w=0\). With \(J_0=|W'|\) one therefore has
\[
\begin{aligned}
 \sum_{w\in W'}\rho_P(w)
 &\le P^{o(1)}
       \sum_{h\mid P}\sqrt h\,|\{w\in W':h\mid w\}|\\
 &\le N^{o(1)}\sqrt{NJ_0}.
\end{aligned}
\]
For \(h\le N\), use \(|\{w:h\mid w\}|\ll\min(J_0,N/h)\) and optimize the two bounds. For \(h>N\) only zero can occur, so the term is at most \(\sqrt P=N^{1/2+o(1)}\). This proves the second term in (1).

## Consequences for two possible thinning arguments

One sufficient approach to a high-retention product is to choose a low subset with none of these dangerous differences, starting from an arrangement whose row starts themselves have no positive square difference. The latter condition rules out equal low coordinates as a source of cross-row conflict. For a particular legal low input \(A\), write \(r_A(d)\) for its number of ordered pairs of difference \(d\). If \(\sum_{d\in W} r_A(d)\le |A|N^{o(1)}\), the degree bound for graph independence gives a low subset with \(|A|N^{-o(1)}\) points. Its entire product with \(B\) is legal. In particular a menu of cardinality \(N^{o(1)}\) would have been sufficient. The bounds in (1) exclude that simpler route on every near-exact high seed under the stated shifts.

The weak edge-count condition can itself fail on low inputs arbitrarily close to a specified exact extremizer. By the [middle-difference completion result](complete-nonsquare-differences.md), one can choose such an \(A\) with \(D(N)N^{-1/2-o(1)}\) disjoint witnesses for every nonsquare positive difference below \(N/2\). Retain only the chosen lags \(|d_{ij}|<N/8\) in the two counts above. For \(H=N^{o(1)}\) they already number at least \(D(N)^2N^{-1-o(1)}\). Hence
\[
          \sum_{d\in W} r_A(d)
                  \ge D(N)^3 N^{-3/2-o(1)}.                \tag{3}
\]
The ratio of (3) to \(|A|\) grows as a positive power using the known \(D(N)\gg N^\gamma\) for \(\gamma>3/4\). This does not bound the true independence number of the low-lag graph, since many edges may still be covered by a comparatively small subset.

For the same completed low seed one can also infer actual deletion cost in the product for *every* allowable shift assignment. Pair the high labels inside each short window, leaving at most one label per part. This makes \(\gg|B|\) disjoint high pairs. The chosen root for each pair, combined with the low witnesses for its lag, gives \(D(N)N^{-1/2-o(1)}\) disjoint output square edges. The high pairs occupy disjoint rows, so the full certificate is a matching of size \(\gg |B|D(N)N^{-1/2-o(1)}\). Its fraction of the whole product tends to zero. Neither this matching nor the menu counts decide near-product retention.

Integer recomputation at \(N=2^{22}\) used 40 labels from two modulus-25 digits, bases \(N,N+3\), and shift spans bounded by \(0,16,N/8\). Across the six layouts it checked 4,680 root lags and 228 three-row identities. For the two largest-span layouts the selected menus had 775 and 773 distinct lags, respectively.
