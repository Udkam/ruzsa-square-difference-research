# Thinning two anchor windows to preserve repeated third blockers

Let \(A\subset I_N=[0,N)\cap\mathbb Z\) have no positive square difference, and put \(b=D(N)-|A|\). In two disjoint old windows of lengths \(U_0,U_1\) take old pools \(P_0,P_1\subset A\), with \(a_i=|P_i|\le D(U_i)\). Let \(C\subset A\setminus(P_0\cup P_1)\) be a set of third blockers. For each \(x\in C\) take a set \(F_x\) of distinct exterior candidates. Each candidate in \(F_x\) has exactly three actual old blockers, namely \(x\) and one point of each anchor pool. Use all square neighbours in \(A\) when checking this hypothesis. In particular the fibres for different \(x\) are disjoint. Let \(K\ge1\) bound the number of common square neighbours of any two distinct sites in \(I_N\).

## A sufficient condition from the actual fibre sizes

For each \(x\) one can choose an independent list \(L_x\subseteq F_x\) of length \(m_x\ge |F_x|/(3K+1)\), such that the pairs of anchor blockers for different leaves in \(L_x\) are disjoint. To choose it greedily, keep a leaf, then remove that leaf and every candidate conflicting with it or sharing one of its two other blockers. At most \(K\) candidates conflict with the chosen leaf, since they are common square neighbours of that leaf and \(x\). At most \(K\) candidates can share either specified anchor blocker, since they then neighbour both that blocker and \(x\). Thus each step costs at most \(3K+1\) candidates.

Let \(H\) be any fixed graph on \(C\) containing all cross conflicts of the lists, so an edge of \(H\) is required whenever some pair of leaves selected from different lists has a square difference. Extra edges are allowed. For rates \(0\le q_0,q_1\le1\), put \(\theta=q_0q_1\). Then
\[
 \sum_{x\in C}
 \frac{m_x\theta-1+(1-\theta)^{m_x}}{1+\deg_H(x)}
 \le b+q_0a_0+q_1a_1.\tag{1}
\]
Sample every old point of \(P_i\) independently at rate \(q_i\). Retain a leaf of \(L_x\) only when both its other blockers are sampled. The number \(Z_x\) of retained leaves in each fixed list has the binomial law with parameters \(m_x,\theta\), since its blocker pairs are disjoint. Distinct lists may reuse anchor labels and their retention counts can be dependent.

For any realization of the sampled anchors and any independent set of \(H\), insert all retained leaves at its vertices where \(Z_x\ge2\), deleting their third labels and the sampled anchors. The gain before paying those anchors is the sum of the weights \((Z_x-1)_+\). In a uniform random ordering of \(H\), keeping vertices earlier than all of their neighbours selects a vertex \(x\) with probability \((1+\deg_H(x))^{-1}\) and gives an independent set. Therefore the weighted sum with these denominators is bounded by \(b\) plus the number of sampled anchors for every realization. Taking expectations and using \(\mathbb E[(Z_x-1)_+]=m_x\theta-1+(1-\theta)^{m_x}\) gives (1).

Suppose all \(t=|C|\) fibres have size at least \(R\), and \(m=\lceil R/(3K+1)\rceil\ge2\). Taking \(\theta=2/m\) makes each numerator in (1) at least one. For unequal anchor sizes, choose the two rates to minimize their combined expected cost. For \(a_0\le a_1\) and \(a_1/a_0\le m/2\), the choice \(q_0=\sqrt{2a_1/(ma_0)},q_1=\sqrt{2a_0/(ma_1)}\) costs \(2\sqrt{2a_0a_1/m}\). Otherwise take \(q_0=1,q_1=2/m\), costing at most \(4a_1/m\). If an anchor pool is empty the supposed nonempty fibres cannot exist. Consequently, if the maximum degree of \(H\) is at most \(L\),
\[
 t\ll (1+L)\left[b+\sqrt{\frac{D(U_0)D(U_1)K}{R}}+
                  \frac{(D(U_0)+D(U_1))K}{R}\right].\tag{2}
\]
The same bound holds with actual \(a_i\) in place of \(D(U_i)\). The stronger form (1) allows different list sizes \(m_x\) and actual graph degrees. Repeated compatible candidates let the old anchor selection be thinned while still preserving enough third labels with at least two available leaves.

## Incorporating fixed square offsets

If the leaf windows have fixed signed offsets \(d_j\) from their leaves to the respective old third labels, then a cross-window square \(s^2\) induces the forbidden third-point difference \(s^2+d_k-d_j\) for windows \(j<k\). Let \(Q\) count the distinct nonzero nonsquare absolute values of these differences. The graph \(H\) may be taken to join exactly those old third points whose distances belong to this set, with \(L\le 2Q\). Values corresponding to absent pairs of actual third points can be removed. This gives a sufficient quantitative condition on the actual repeated-fibre density, the true anchor capacities, and the number of distinct cross shifts. The requirement on shifts is the same as in the [unthinned replacement bound](joint-replacement-with-distinct-third-blockers.md#a-sharper-bound-when-square-offsets-to-the-third-points-are-fixed), with a smaller anchor budget when \(R\) grows relative to \(K\).

## Exact disjoint anchor pairs at two third points

Take the unedited exact host
\[
 A=\{0,2,5,8,10,15,22,29,32,34,37,39\}\subset I_{40},\qquad D(40)=12.
\]
Use old anchor pools \(\{0,2,5\}\) and \(\{22,29,32\}\) and four exterior sites with their complete blocker lists.

| Third point | Candidate | Other actual blockers |
| --- | --- | --- |
| \(34\) | \(18\) | \(2,22\) |
| \(34\) | \(25\) | \(0,29\) |
| \(37\) | \(21\) | \(5,22\) |
| \(37\) | \(36\) | \(0,32\) |

The candidate pairs are internally independent and have disjoint anchor blockers within each fibre. The sole cross edge is \(21,25\) of square difference 4. The three leaf windows \([18,22)\), \([25,26)\), \([36,37)\) have respective fixed signed offsets \(16,9,1\) to the indicated third points. The only nonzero nonsquare forbidden shift is 3 in absolute value. With \(q_0=q_1=1/2\), the two repeat events have probabilities \(1/16\) each and joint probability \(1/64\), since the two events share anchor labels \(0,22\). The expected maximum simultaneous surplus over third points is \(7/64\) before paying anchor deletions. This small fixture verifies the within-fibre independence and the cross-fibre dependence on a single exact extremizer.

The argument uses actual repeated candidates with their full old blockers. It leaves open a lower bound on how many occupied third cells contain such candidates and how few forbidden shifts they induce on the same exact host. These conditions are needed before (2) can control the growth exponent.
