# Pairing leaves with the same three square blockers

Let \(A\) be a square-difference-free set in an interval \(I\) of length \(B\ge2\), with deficit \(b=D(B)-|A|\). For each exterior site \(y\in I\setminus A\), write \(B_y\) for its full square neighbourhood in \(A\). Given \(X\subseteq A\) with \(t=|X|\), consider a set \(F\) of distinct exterior sites with \(|B_y|=3\) and \(B_y\subseteq X\). Put \(K=1+6\max_{1\le d<B}\tau(d)\), so two distinct sites have at most \(K-1\) common square neighbours.

## Disjoint pairs with a common blocker triple

Let \(\mathcal P\) be any collection of disjoint pairs \(\{y,z\}\subset F\) with \(B_y=B_z\) and with \(|y-z|\) nonsquare. Then
\[
 |\mathcal P|\ll tK^2(b+3)(\log(2+t))^6.\tag{1}
\]
For each pair, project its blocker triple to any two of its old labels and retain one representative pair per projected edge. Each projected edge has at most \(K\) pairs over it, since all their leaves neighbour both endpoints. Declare two graph edges incompatible when their pairs of leaves have a square conflict, and include equality. Fix an edge with leaves \(y,z\) and an old vertex \(u\). Both leaves of every pair incident to \(u\) have a square difference from \(u\). Those conflicting with \(y\) or \(z\) belong to the union of two common-neighbour sets, of size at most \(2(K-1)\). Disjointness of the pairs therefore gives a local incompatibility bound of \(2K-1\).

If (1) fails, the [graph lemma for short walk bridges](two-blocker-square-replacements-via-random-walks.md#a-graph-lemma-with-a-local-restriction-on-incompatible-edges) gives \(r=b+3\) paths with common endpoints and disjoint interiors, all their edges distinct and compatible. If their union has \(e\) edges and \(v\) vertices, then \(e-v=r-2=b+1\). The pairs on these edges supply \(2e\) mutually independent leaves. Their actual old-blocker union comprises at most the \(v\) projected vertices and one additional old blocker per edge. Replacing these at most \(v+e\) old sites with the \(2e\) leaves gives an increase of at least \(e-v=b+1\), contradicting the definition of \(b\).

Greedily pairing within each identical blocker triple leaves a clique in every remaining fibre. Thus when \(b=0\), all but \(O(tK^2(\log(2+t))^6)\) leaves can be retained so that every blocker triple has a square clique as its fibre. Within a single signed translate, all the leaves are independent. If the leaves are divided into disjoint signed translate layers, pair separately within each layer and triple, then apply (1) to the union of the pairs. The same bound applies to the number discarded to leave at most one site per triple in each layer.

The reduction also applies to disjoint independent groups of at most \(s_0\) leaves. Each group must have two common blockers and at most one more total blocker than its number of leaves. Project it to the two common blockers. A compatible selection of graph edges still costs at most its projected vertices plus the sum of group sizes minus the number of edges. The local incompatibility factor grows at most to \(s_0K\). In particular, for a fixed blocker count \(j\ge3\), the argument bounds disjoint groups of \(j-1\) independent leaves with the same blocker set of size \(j\).

## Exact data for the pairing reduction

The exact host
\[
 A=\{0,5,10,18,20,23,28,31,33,38,50,52,55,57,60,62\}\subset I_{63}
\]
has size \(D(63)=D(65)=16\). At shift 2, a perfect labelled conflict matching between \(A\) and \(A+2\) can include the old-label arcs \(18\to0\) and \(38\to20\). Their negative-translate leaves are 16 and 36, both inside \(I_{63}\). They are private in the signed translates and each has the full old-neighbour set \(\{0,20,52\}\). Their difference is 20. They therefore form a genuine pair under the theorem for the exact interval \(I_{63}\).

## A clean projected theta with no actual gain

For the same capacity, use the different unedited exact host
\[
 A=\{0,3,5,8,10,13,15,27,32,45,47,50,53,55,58,60\}\subset I_{61},
 \qquad D(61)=D(65)=16.
\]
At shift 2 a perfect labelled matching yields the following private leaves, all in \(A+2\), with their complete blocker lists and a choice of projection.

| Leaf | Actual blockers | Projected old pair |
| --- | --- | --- |
| \(7\) | \(3,8,32\) | \(3,8\) |
| \(12\) | \(3,8,13\) | \(3,13\) |
| \(17\) | \(8,13,53\) | \(8,13\) |
| \(52\) | \(3,27,53\) | \(3,53\) |
| \(62\) | \(13,53,58\) | \(13,53\) |

The projected edges are three paths from 3 to 13, a direct edge and two paths through 8 and 53. The five leaves are independent because they belong to a single signed translate. Their seven actual blockers include 27, 32 and 58 outside the four projected old vertices. The projected surplus of one is therefore insufficient for an actual replacement. This example uses freely chosen projected pairs. A rule retaining all matched owners would produce at least five distinct projected old vertices because the matched owners are distinct within one translate.

The bound for repeated compatible triples leaves the case of largely distinct blocker triples open. In that case the independent pairs used in the reduction are absent. The exact shadow example identifies the extra old labels that can invalidate a rank-two counting argument applied directly to one leaf per triple.
