# Logarithmic conflict density for translates of an exact extremizer

Write \(I_N=[0,N)\cap\mathbb Z\). Let \(D(N)\) be the maximum size of a subset of \(I_N\) avoiding all positive square differences. Let \(A\subset I_N\) attain \(S=D(N)\), let \(L\subset I_U\) have size \(k\ge2\), and let \(q\) be a positive integer. Put
\[
B=N+q^2(U-1),\qquad g=D(B)/S,\qquad
m=\max\{|L'|:L'\subset L,\ L'\text{ avoids positive square differences}\},
\qquad K=1+6\max_{1\le d<B}\tau(d).
\]
For distinct \(i,j\in L\), let \(E_{ij}\) count the pairs \(a,b\in A\) for which the physical positions \(a+q^2i\) and \(b+q^2j\) either coincide or differ by a positive square in absolute value. Write \(\overline E=\binom{k}{2}^{-1}\sum_{i<j}E_{ij}\) and \(\log_+x=\max(0,\log x)\).

**Proposition.** With an absolute implied constant,
\[
1+\frac{(k-1)\overline E}{S}\gg
\frac{k}{g}\left(1+\log_+\frac{k}{gKm}\right).\tag{1}
\]
In particular \(m\le D(U)\), so the true small-scale capacity can replace \(m\) on the right. For an exact plateau \(g=1\), every pair \(i,j\) has a perfect conflict matching. Under the additional quantitative condition \(k/(Km)\ge B^\delta\), for fixed \(\delta>0\), the **average** pair has \(\overline E\gg_\delta S\log B\) conflicts. Thus representing every pair by one matching discards genuine constraints at logarithmic scale. The conclusion about average density also holds for \(g=O(1)\) if \(k/(Km)\ge B^\delta\).

## Proof

Use labelled vertices \(v=(a,i)\in A\times L\), with physical position \(x_v=a+q^2i\). Join two distinct labels when their positions coincide or differ in absolute value by a positive square. Retaining the labels allows cross-layer coincidences to be counted explicitly. Every layer is independent, and every independent set of labels projects injectively to a square-difference-free subset of \(I_B\). The graph \(G\) therefore satisfies \(S\le \alpha(G)\le gS\). It has no edges within one layer and its mean degree is \(d=(k-1)\overline E/S\). If \(g=1\), the independent set number of the graph on a pair of layers is exactly \(S\). Its minimum vertex cover has size \(S\), so Kőnig's theorem gives a matching of size \(S\).

The fibre over a physical position contains at most one vertex of each layer. If layer indices \(i,j\) in this fibre differed by a positive square in absolute value, the corresponding distinct elements of \(A\) would differ by \(q^2|i-j|\), also a square. The indices in each fibre are thus an independent subset of \(L\), so every fibre has size at most \(m\).

For \(x<y\) in \(I_B\), at most \(6\tau(y-x)\) positions are simultaneously at square distance, allowing zero, from \(x\) and \(y\). On each exterior side, the two square roots give a factorization of \(y-x\) as a difference of two squares, with at most \(\tau(y-x)\) choices. Interior points give a sum of two squares equal to \(y-x\). The usual two-square representation formula gives at most \(4\tau(y-x)\) ordered pairs, even when signs and zero roots are allowed. These bounds also cover the endpoint cases.

This bounds neighbourhood edge counts for every subgraph \(H\) of \(G\), allowing both vertex and edge deletions. For a vertex \(v\in H\), at most \(m-1\) neighbours have physical position \(x_v\), each with at most \(d_H(v)\) neighbours inside the neighbourhood. Every other neighbour \(u\) has at most \(6m\max_{d<B}\tau(d)\) neighbours inside it, by applying the physical-position bound to \(x_v\ne x_u\). Summing the internal degrees gives
\[
e\bigl(H[N_H(v)]\bigr)\le K m\,d_H(v).\tag{2}
\]

For a nonempty such \(H\), let \(d_H\) denote its mean degree. Keeping the vertices of degree at most \(2d_H\) retains at least half the vertices, and the resulting induced graph has maximum degree \(\Delta\le 2d_H\). In this graph (2) bounds every neighbourhood by \(Km\Delta\) edges. When \(\Delta\ge2Km\), apply [Alon–Krivelevich–Sudakov, Theorem 1.1](https://people.math.ethz.ch/~sudakovb/sparse.pdf#page=2) with \(f=\Delta/(Km)\). For smaller \(\Delta\), greedy colouring suffices. The function \(t/(1+\log_+(t/(Km)))\) is nondecreasing for \(t>0\), so selecting a largest colour class gives
\[
\alpha(H)\gg\frac{|V(H)|}{1+d_H}
  \left(1+\log_+\frac{1+d_H}{Km}\right).\tag{3}
\]
The random-order independent set, consisting of vertices that come before every neighbour, also gives \(\alpha(H)\ge |V(H)|/(1+d_H)\) by convexity. For \(H=G\), this implies \(1+d\ge k/g\). Substituting this in the logarithm of (3) and using \(\alpha(G)\le gS\) proves (1).

## What the collective bound can test

- **Partial retention of labels.** For any induced subgraph on at least \(\eta Sk\) labels, with mean degree \(d_\eta\), the same argument gives \(1+d_\eta\gg(\eta k/g)(1+\log_+(\eta k/(gKm)))\). This applies to arbitrary selections of the surviving labels, without a uniform-retention hypothesis on the individual layers.
- **Keeping only matchings.** If a graph on all \(Sk\) labels retains at most \(r\) matchings in each layer pair, its maximum degree is at most \(r(k-1)\). Equation (3) and monotonicity give an independent set of size \(\gg (S/r)(1+\log_+(rk/(Km)))\) for \(r\ge1\). In the polynomial regime \(k/(Km)\ge B^\delta\), this exceeds \(D(B)\) whenever \(g=O(1)\) and \(r=o(\log B)\). An independent set of this reduced graph may use physical positions that conflict in the full graph.
- **Actual positive differences.** For each nonzero shift, the equal-position edges alone form a matching, so there are at most \(S\) of them per pair. The logarithmic lower bound for the average in the polynomial regime therefore also holds for positive-square edges alone.
- **Many genuine layers.** For example, if \(k\gg U\), \(U\ge B^\lambda\) for fixed \(\lambda>0\), and \(D(U)\ll U^{1-\epsilon}\) for fixed \(\epsilon>0\), then \(k/(Km)\ge B^{\lambda\epsilon-o(1)}\) by the standard divisor bound. The power-saving hypothesis follows from [Naslund's upper bound](https://hexagonmath.org/pdf/2611.00293v1).

## A lower bound on the actual edge mass at comparable scales

Even without using extremality, the raw positive-square edge count can be much larger than the right side of (1) requires. Take \(q=1\) and \(L=I_U\), where \(C\sqrt N\le U\le N\) for a sufficiently large absolute \(C\). For every ordered \(a,b\in A\), put \(t=a-b\). As \(h\) runs from \(1\) to \(\lfloor U/2\rfloor\), the values \(|t-h|\) cover an integer interval of length \(\gg U\), inside \([0,2N]\). Consecutive positive squares there have gap \(O(\sqrt N)\), including the gaps from the first and last partial intervals. At least \(cU/\sqrt N\) of the distinct values are positive squares. Each matching \(h\) belongs to \(U-h\ge U/2\) distinct layer pairs. Summing over \(S^2\) ordered choices of \(a,b\) and averaging over the layer pairs gives
\[
\overline E_{\rm positive}\gg \frac{S^2}{\sqrt N}.
\]
If \(U\asymp N\), each ordered \(a,b\) has at most \(O(\sqrt N)\) values of \(h\) giving a square, each with at most \(U\) layer pairs. This gives the matching upper bound \(\overline E_{\rm positive}\ll S^2/\sqrt N\). For \(U=N\) and an exact \(A\), monotonicity and splitting into two intervals give \(1\le g\le2\). Accordingly, the genuine edge count already has polynomial slack over \(S\log N\) whenever \(D(N)\ge N^{1/2+\epsilon}\) for fixed \(\epsilon>0\).

Equation (1) supplies a logarithmic gain over individual Hall matchings. In the comparable-scale regime, the upper and lower bounds on the raw edge mass identify a limitation of using its first moment to compare growth exponents. The distribution of those edges among endpoints or shorter shifts is an additional input. The proof does not require an unbounded family of exact plateaus.

The finite checker evaluates four real plateaus and one subsample of a plateau, counts genuine conflicts and collisions separately, and verifies the duplicate-aware neighbourhood budget. It uses existing exact interval calculations. The Lean lemma `MathlibResearch.neighbourhood_pair_budget` formalizes the summation in (2), before forgetting the orientation of the counted neighbour pairs.
