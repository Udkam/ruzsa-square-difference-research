# Branch capacities for a common ordered modulus

Let \(A\subset[0,N)\cap\mathbb Z\) satisfy \(x<y\Rightarrow y-x\notin S_m\) for \(x,y\in A\), with \(S_m\) the square residues including zero. Take \(\tau<s<1\), where \(\tau=\sup_T\tau_T\) over finite prime lists. Let \(S\) be an exceptional list from the [ordered period theorem](ordered-period-cost-outside-finitely-many-primes.md). Enlarge it by any fixed finite list if desired. Write \(m=uv\), with \(u\) the part supported in \(S\). Let \(u_T\) denote its part supported in \(T\subseteq S\). We assume \(m\le N^{1+o(1)}\) for the exponent conclusions.

## Bounds depending on the fixed primes

For each \(p\in S,\ p\equiv1\bmod4\), let \(r_p\) be the largest size of a subset of \(\mathbb F_p\) having only square differences. Set
\[
                K=\prod_{p\in S,\ p\equiv1\bmod4}
                      r_p^{\lceil v_p(u)/2\rceil}.
\]
We have the simultaneous bounds
\[
 \begin{split}
 |A| &\le u K^{-1} v^s \operatorname{sf}(v)^{s-1},\\
 |A| &\le N^{o(1)}(m/u_T)
                         \max(1,Nu_T/m)^{\tau_T},\qquad T\subseteq S .
 \end{split}                                                       \tag{1}
\]
For the first bound, construct a clique modulo \(u\) of \(K\) residues with all differences square in both directions. In each indicated \(p\)-coordinate fill the even-indexed digits from a maximizing set, fixing odd-indexed digits to zero (indexing from units). The first difference has even valuation and square unit, hence lifts to a square. Set all other components to zero. Filter \(A\) with a uniform translate of this clique. The selected points in their physical order give an admissible ordered list of residues modulo \(v\), by CRT. Apply the ordered period theorem and average.

For the second bound, fix a residue class modulo \(d=m/u_T\) and write its points as \(x=r+di\). The indices lie in an interval of length \(\lceil N/d\rceil\). Choose \(c\) positive and bounded in terms of \(S\), with \(c/d\) a unit square locally at every prime of \(u_T\). This is possible by matching \(d\bmod p\) for odd primes and \(d\bmod8\) when needed. The set of \(ci\) avoids positive differences that are squares in every \(\mathbb Q_p,\ p\in T\), since such a difference would make the original difference square modulo \(u_T\), and it is zero modulo \(d\). Use the [finite-prime theorem](finite-prime-square-difference-exponents.md) at this bounded multiple of the index width, then sum over the \(d\) residue classes. Its subpower error is uniform over all widths at most \(O_S(N)\) and the finitely many subsets of \(S\). For \(T=\varnothing\) the bound simply uses distinct residues modulo \(m\).

In particular write \(z=\log_N v\) and \(k=\log_N K\). The exponent is at most
\[
     1-\max\{(1-s)z+k,\ (1-\tau_S)(1-z)\}+o(1).                \tag{2}
\]
Positive \(k\) or a strict gap between \(\tau_S\) and \(s\) improves the symmetric conditioning bound \((1+s)/2\). If the mass of \(u\) is concentrated on a smaller \(T\) with \(u/u_T=N^{o(1)}\), replace \(\tau_S\) by \(\tau_T\). For example, if only the power of 3 in \(u\) can have polynomial size, the exponent is at most
\[
           1-\frac{(1-s)(1-\log_{18}6)}{(1-s)+(1-\log_{18}6)}+o(1).  \tag{3}
\]
Here \(\tau_{\{3\}}=\log_{18}6\) by the fixed-prime theorem. The limit \(s\downarrow\tau\) in (3) requires the stated concentration for exceptional lists at arbitrarily small fixed gaps. The formula follows by minimizing the maximum of two affine functions of \(z\). For arbitrary concentrations, the second bound of (1) can be used for every \(T\) separately.

## Cumulative capacities on a directional axis

Here are finite inequalities that do not require the exceptional-list hypothesis. Write \(m=p^e w\) with \(p\) an odd prime not dividing \(w\). For \(V\subset\mathbb Z/w\) let \(C(V)\) be the maximum size of a list from \(V\), in any chosen order, avoiding all forward square residues modulo \(w\). Put \(C=C(\mathbb Z/w)\). Translation averaging gives
\[
                        |V|\le w C(V)/C.                             \tag{4}
\]
Indeed a translate of a maximizing list retains on average \(C|V|/w\) entries in \(V\).

Fix \(H=p^{2j}\mid p^e\). For \(h\bmod H\) and a time interval \(I\subseteq[0,1)\), let \(V_h(I)\) consist of the residues modulo \(w\) represented by \(x\in A\) with \(x/N\in I,\ x=h\bmod H\). Put \(C_h(I)=C(V_h(I))\). Suppose distinct residues \(h_1,\ldots,h_R\bmod H\) in this order have every forward difference square modulo \(H\). Since these differences are nonzero modulo \(H\), they stay square under arbitrary lifts to \(p^e\). For any \(R\) pairwise disjoint chronological intervals \(I_1,\ldots,I_R\),
\[
                     \sum_{l=1}^R C_{h_l}(I_l)\le C.
\]
Indeed representatives in earlier intervals precede all representatives in later ones. Thus every forward cross comparison fails modulo \(w\), and one may concatenate arbitrary optimizing lists within the individual terms. Averaging over all translates of the ordered clique gives
\[
                       \sum_h\sum_{l=1}^R C_h(I_l)\le HC.             \tag{5}
\]
If \(r\) is the maximum ordered clique size modulo \(p\), one may take \(R=r^j\), using the ordered clique in the even positions, zero in odd positions, and ordering words lexicographically from the units.

This also controls more than \(R\) intervals when the full branch capacities are nearly saturated. Set \(F=\sum_h C_h([0,1))\). If \(R\ge3\), then for every partition into \(J\) chronological intervals
\[
                   \sum_h\sum_{l=1}^J C_h(I_l)
                      \le F+\lceil J/(R-2)\rceil(HC-F).               \tag{6}
\]
Group consecutive intervals into blocks of up to \(R-2\) each. In (5) use one interval covering the preceding prefix and one covering the subsequent suffix, allowing empty intervals or a shorter clique. By subadditivity of \(C\) on unions, the sum of suffix capacities is at least \(F\) minus the sum of prefix capacities through the present block. Thus the cost for this block is at most \(HC-F\) plus the increment in summed prefix capacities. Telescoping proves the claim. In particular if \(F=HC\), splitting at arbitrarily many positions costs nothing extra.

## Ternary branching and the remaining gap

For \(p=3,\ H=9^j,\ R=2^j\), there is a stronger bound on the *number of residues* in the branches. For any partition into \(J\) chronological intervals,
\[
                 \sum_h\sum_{l=1}^J |V_h(I_l)|
                             \le w\,3^j (2^j+J-1).                   \tag{7}
\]
Fix a residue modulo \(w\) and the \(j\) odd-position digits of \(h\). Any two occurring words in the even positions have exactly one direction in which their difference lifts to a square at 3. All representatives of those two words must occur in the other order. Their time hulls are disjoint. At any common prefix of even digits at most two of the next three symbols occur, since all three would give a strict cycle of required time orders. Thus there are at most \(2^j\) hulls. Each additional cut into intervals increases the total number of incidences by at most one. Sum over the fixed data.

Use \(J=2^j\) equal intervals when \(N/(18^j w)\) is bounded. Each fixed \((h,l,v')\) with \(v'\in V_h(I_l)\) holds \(O(1)\) points by CRT, since the physical spacing is \(9^jw\). Thus at this stopping depth the cost is \(O(w6^j)\). This illustrates the exponent \(\log_{18}6\) in (3) when the required depth is available. The more general proof in (1) does not need a stopping depth.

The factor \(w\) in (7) counts all possible residues, whereas (5) has the potentially much smaller \(C\). Substituting \(C\) for \(w\) in (7) has not been justified. In (6), very fine partitions can be expensive when \(HC-F\) is substantial. These inequalities do not prove an upper exponent of \(\tau\) for general mixed moduli, nor an upper transfer for actual integer optimizers without a common certificate.
