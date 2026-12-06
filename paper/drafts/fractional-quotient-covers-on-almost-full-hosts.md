# Fractional quotient covers of exact optimizers on almost full intervals

Write \(G_N\) for the graph of nonzero square distances on \(I_N=[0,N)\cap\mathbb Z\), \(D(N)=\alpha(G_N)\), and \(b=\limsup\log_N D(N)\). A possible upper bound would cover an optimizer by pieces, each mapping injectively to an independent set on a shorter interval. Charging the capacity of the shorter interval for each piece bounds the optimizer's size from above. Here we test a stronger version of this approach that permits fractional covers and requires the method to work on arbitrary dense induced hosts.

Fix \(0<\kappa<1/4,\ 0<\epsilon<1\), and put \(X=(\log N)^{1-\epsilon}\). For all sufficiently large \(N\) there is a host \(V\subset I_N\) with
\[
      |I_N\setminus V|\ll N^{1-\kappa},\qquad
      \alpha(G_N[V])\ge (1-O(N^{-\kappa}))D(N).
\]
Every exact optimizer \(A\) on \(V\) is maximal on \(I_N\) and contains the same set \(S\) of \(\asymp N^{1/2-\kappa}\) points. Every replacement on the full interval keeping \(S\) has size at most \(|A|\). In particular, on any region disjoint from \(S\), \(A\) is exactly optimal subject to its exterior, even with all deleted host sites restored.

Delete at most \(|S|/2\) arbitrary points of \(A\), and fractionally cover the remaining points by pieces \(C_i\) of weights \(t_i\ge0\). Thus the sum of the weights at each remaining point is at least one. Suppose that piece \(i\)

* lies in an interval of \(w_i\) consecutive sites, \(N^{1/2+2\kappa}\le w_i\le N\),
* maps to an independent set by assigning each of its points \(x\) an integer within \(E_i\ge0\) of \(x/H_i+r_i\), where \(2\le H_i\le X\) is an integer and \(r_i\) is real.

Then with an absolute constant \(c>0\),
\[
                    \sum_i t_i\,\frac{w_i(E_i+1)}{N H_i}\ge c.          \tag{1}
\]
This allows all choices, including the origins and divisors, to depend on the optimizer and on the deleted points. Injectivity is unnecessary for (1). In particular a fractional cover at fixed \(H\) by ordinary rounded images costs \(\gg H\) in total weight.

For any fixed \(b<s<1\) there are arbitrarily large \(N\) with \(\log_N D(N)\to b\) along which
\[
          \sum_i t_i D(\lceil w_i/H_i\rceil)
           \gg D(N)\inf_i \frac{H_i^{1-s}}{E_i+1}.                     \tag{2}
\]
Hence, taking \(H_i\ge H_0\to\infty\) and \(E_i+1\le H_i^{o(1)}\) uniformly, the cost exceeds \(D(N)\) by a power of \(H_0\). The actual charge for an injective approximation might use a larger interval of length \(\lceil w_i/H_i\rceil+2\lceil E_i\rceil+2\), which preserves this lower bound.

## Dispersing the points that force the covering cost

Use (3) and the last two sections of the [simultaneous quotient extraction construction](simultaneous-quotient-extraction-obstruction.md) to obtain an independent set \(B\subset I_Q\), \(Q=N^{o(1)}\), satisfying its bound (2) for all slopes \(1/H,\ 2\le H\le X\). This is the finite product before replication. Write \(d=|B|\ge1\) and \(Y=\lfloor N^{1/2-\kappa}/d\rfloor\).

Partition \(I_N\) into \(Y\) consecutive bins differing in length by at most one. In each bin independently choose an integer translate of \(I_Q\) uniformly among those fitting inside it, carrying the corresponding copy of \(B\). There are \(\gg N/Y\) possible origins per bin. For each fixed \(u\in B\), the probability summed over bins that a specified site is the translated \(u\) is \(O(Y/N)\), since at most one bin contains that site.

Condition on one copy. Each of its \(d\) points has at most \(2\sqrt N\) neighbors in \(G_N\), so the expected number of edges to all other copies together is \(O(d^2 Y/\sqrt N)=o(1)\). Thus the expected number of bins incident to inter-bin edges is \(o(Y)\). Independently of the sampling, fix any exact optimizer \(P\) of \(G_N\). The expected number of its points neighboring at least one sampled point is \(O(|P|dY/\sqrt N)=O(D(N)N^{-\kappa})\) by the same origin bound. By Markov's inequality there is a choice losing at most half the bins to edges and meeting the latter bound with a fixed enlarged constant.

Discard every bin incident to such an edge and let \(S\) be the union of the copies left. Delete from \(I_N\) the open neighborhood of \(S\) to get \(V\). Independence makes \(S\) isolated in \(G_N[V]\). The degree bound controls the number of deleted sites, and \(|P\cap V|\) proves the capacity bound. Every optimizer on \(V\) must contain \(S\), and every independent set of \(G_N\) containing \(S\) lies in \(V\). This proves all the conditional optimality assertions.

An interval of length \(w_i\) meets \(O(1+w_iY/N)=O(w_iY/N)\) bins by the minimum length hypothesis and \(d=N^{o(1)}\). Each supported copy of \(B\) contributes at most \(16d(E_i+1)/H_i\) to \(C_i\), by the finite construction with the origin translated. As \(|S|\ge dY/2\), summing against the cover weights and using the surviving half of \(S\) proves (1).

## Choosing upper peaks with a lower bound at smaller widths

Start at integers \(J\to\infty\) with \(\log_J D(J)\to b\). Take \(\eta_J\to0\) positive and sufficiently slow that
\[
 \sup_{n\ge J}(\log_n D(n)-b)_+
     +|\log_J D(J)-b|+\log\log J/\log J=o(\eta_J).
\]
Minimize \(D(n)n^{-s}\) on the integers \(J\le n\le\lfloor J^{1+\eta_J}\rfloor\), writing \(N\) for a minimizer. At the right endpoint the ratio to \(D(J)J^{-s}\) is at most \(J^{-(s-b+o(1))\eta_J}\). Monotonicity therefore gives \(N/J\ge(\log J)^2\) eventually, and \(\log_N D(N)\to b\). For \(J\le u\le N\) we have \(D(u)/D(N)\ge (u/N)^s\). For \(1\le u<J\), partitioning \(I_J\) into intervals of length at most \(u\) gives
\[
             D(u)/D(N)\ge (u/(2N))(N/J)^{1-s}.
\]
At \(u=\lceil w_i/H_i\rceil\) either bound gives \(D(u)/D(N)\gg (w_i/(NH_i))H_i^{1-s}\), since \(N/J\ge X\) and \(w_i\le N\). Apply (1).

## Limits of the example

This is a weighted obstruction. The dual point weights are concentrated on \(S\). The proof does not obstruct extracting a single large subset measured by cardinality, setting aside all of \(S\) at its cardinality cost, or covering those points with much shorter pieces. The example allows rare exceptional regions in full-host exchange optimality. It does not exhibit a full-interval exact optimizer with the same property, disprove a capacity upper transfer, or settle the exponent problem.
