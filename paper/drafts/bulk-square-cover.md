# An efficient partition with small recoverable mass

Write \(I_W=\{0,\ldots,W-1\}\). A square-difference-free set contains no pair whose positive difference is an integer square. Write \(D(W)\) for its maximum size in \(I_W\) and \(b=\limsup_{W\to\infty}\log_W D(W)\). We use the published power saving \(D(W)\ll W^{1-\kappa}\) for some fixed \(\kappa>0\). A tree reads an integer from the least significant digit upwards. At each node the entire set of allowed next digits must be square-difference-free. The last digit can be restricted to its actual remaining interval. A *table* below means a set of integers which is itself square-difference-free. [Power-saving theorem and scope of verification](https://github.com/openai/math/blob/main/lean/docs/182.md)

## A disjoint partition of the whole interval

Let \(K(Q)\ge1\) and \(F(Q)\to\infty\) be any prescribed \(Q^{o(1)}\) functions. For all sufficiently large \(Q\) there is a partition \(\mathcal P_Q\) of **all** of \(I_Q\) into \(Q^{1-b+o(1)}\) nonempty trees. Every internal radix is square, and the minimum internal radix tends to infinity. Give its cells arbitrary nonnegative integral budgets \(k_U\) with \(\sum_U k_U\le K(Q)|\mathcal P_Q|\). In each cell retain its intersection with any \(k_U\) tables. The fraction of \(I_Q\) retained is \(o(1/F(Q))\). The partition is allowed to depend on the prescribed functions. A table used in several cells counts once in each of those cells.

Choose an integer \(L=Q^{o(1)}\) growing so that \(K D(L)/L=o(1/F)\), for instance the ceiling of \(((K+1)(F+1)\log(2Q))^{1/\kappa}\). Take a prime \(8L\le p\le16L\) and put
\[
 t=(p-1)/2,\qquad P=t^2,\qquad g=t+1,\qquad
 R=\lfloor\sqrt L\rfloor^2,\qquad H=PR.
\]
Then \(g^2=P+p,\ pL<P,\ R\asymp L,\ H\asymp L^3\). In each residue class modulo \(g^2\) list the members of \(I_H\) in order. Each list has at most \(R\) terms. Its digits modulo \(P\) increase by \(p\) until a wrap, and there is at most one wrap. Split there. The resulting disjoint pieces \(C_i\) partition \(I_H\); their number \(m\le 2g^2\ll H/L\). In one piece, the distinct low digits form an arithmetic progression of step \(p\) and length at most \(L\); each positive difference has \(p\)-adic valuation one. Given this low digit there is just one high digit in \(I_R\). Thus the whole piece is a legal two-digit tree, even though as an integer set it is an arithmetic progression of **square** step \(g^2\).

Put \(Y=\lceil Q/H\rceil\). Choose a square integer \(r\to\infty\) so slowly that \(\log r=o(\log Y)\) and \(\log_r D(r)\to b\). This diagonal choice exists: round an increasing sequence attaining the upper limit up to squares, then wait until \(Y\) exceeds each selected square to an arbitrarily large power. The interval \(I_r\) partitions into at most \(C(r/D(r))\log(2r)\) genuine tables. Indeed, intersect a translate of an extremizer with \(I_r\), choosing the translation uniformly in \(I_{2r-1}-(r-1)\). Every integer is hit with probability \(D(r)/(2r-1)\); sufficiently many independent translates cover the interval with positive probability. Assign each integer to the first translate that hits it.

Use these colors independently in each of \(h=\lceil\log_rY\rceil\) digit positions and intersect the color profile cells with \(I_Y\). The \(J\) nonempty high trees each have at most \(D(r)^h\) leaves and \(J\le [C(r/D(r))\log(2r)]^h=Y^{1-b+o(1)}\). Split each one into pieces of size at most \(s=\lceil Y/J\rceil\). There are now \(J'\le 2J\) high trees \(T_j\) and \(sJ'\le4Y\). An arbitrary subset of leaves remains a legal tree after pruning. If the remaining width at a node is at most \(r\), the last digit is read directly on that interval.

Take all nonempty cells \((C_i+H T_j)\cap I_Q\). Uniqueness of division gives a partition. The first two radices are \(P,R\); each further internal radix is \(r\). Where \(I_Q\) cuts a final block the description is simply pruned. Its number \(n_Q\le mJ'=Q^{1-b+o(1)}\), in the sense of an upper bound. Each cell has at most \(L D(r)^h\le Q^{b+o(1)}\) points, so \(n_Q=Q^{1-b+o(1)}\). This is also the least possible exponent over partitions with minimum internal radix tending to infinity, by the leaf-weight bound for variable radices (apply it at every fixed minimum threshold first). [Leaf-weight argument](carry-language-normalization.md)

Fix a cell and a high value \(v\in T_j\). Each table meets \(C_i+Hv\) in at most \(D(L)\) points: pull the selected points back along the square-step progression. There are at most \(s\) high values in a cell. Summing over all budgets, including highly unequal ones, bounds the total by
\[
      sD(L) K n_Q\le s J' m K D(L)\ll Q\, K D(L)/L .
\]
This proves the assertion. For an extremizer in a larger interval, if the projected distribution \(\mu\) on \(I_Q\) satisfies \(\Delta=Q\sum_c(\mu(c)-1/Q)^2\le Q^{-\delta}\) for fixed \(\delta>0\), the same retained positions have \(\mu\)-mass \(o(1/F)\), since a region of density \(w\) has mass at most \(w+\sqrt{w\Delta}\). This applies to the typical balanced prime squares in the earlier large-sieve argument. [Balanced outer scales](carry-language-normalization.md) · [Finite slice counting in Lean](../../MathlibResearch/ProgressionCover.lean)

## The cost of removing the low block

There is a converse for this particular obstruction. On a full rectangle \(I_{HY}\) let \(\mathcal C\) and \(\mathcal T\) be arbitrary partitions of \(I_H,I_Y\), with \(H\) square, and let \(s_C=\max_{C\in\mathcal C}|C|\). For a partition \(\mathcal A\) write \(R_k(\mathcal A)\) for the greatest fraction of its interval recoverable using at most \(k\) tables in **each** cell. Then
\[
 R_{\lfloor k/s_C\rfloor}(\mathcal T)
 \ \le\ R_k(\{C+HT:C\in\mathcal C,\ T\in\mathcal T\})
 \ \le\ \min\{R_k(\mathcal C),R_k(\mathcal T)\}.
\]
For the first inequality use one copy of each chosen high table for each fixed \(c\in C\); translating and multiplying by the square \(H\) preserves the property. For the upper bounds slice at a fixed low value and then at a fixed high value. In the former slice the differences are multiplied by \(H\); in the latter the slice is a translate of the low interval. Each slice therefore induces at most \(k\) genuine tables per cell of the relevant marginal partition. Average over slices.

In our construction \(s_C\le L=Q^{o(1)}\). Thus one can remove the planted obstruction at a partition-dependent subpower cost and return to the high partition. The theorem rules out inferring a prescribed repair budget from the number of cells and their total mass. It leaves open the possibility of choosing a favorable partition for each extremizer and of sharing tables globally without charging them per cell.
