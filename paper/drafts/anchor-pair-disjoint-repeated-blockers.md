# Distinct anchor pairs bound repeated third blockers without a shift menu

Let \(A\subset I_N=[0,N)\cap\mathbb Z\) have no positive square difference, and put \(b=D(N)-|A|\). Take disjoint old anchor pools \(P_0,P_1\subset A\) of sizes \(a_0,a_1\), and let \(C\subset A\setminus(P_0\cup P_1)\). Each exterior site in the fibre \(F_x\), for \(x\in C\), has exactly three old square neighbours: \(x\) and one point of each anchor pool. All conditions use actual square neighbours in \(A\). Suppose \(|F_x|\ge R\) for every \(x\in C\), and let \(K\ge1\) bound the number of common square neighbours of distinct sites in \(I_N\). Set
\[
m=\left\lfloor \frac{R}{K(3K+1)}\right\rfloor .
\]

**Claim.** For any \(t\) selected third points, if \(m\ge2\), one has
\[
t-\frac{2K}{m}t(t-1)-\frac{2^{3/2}K}{\sqrt m}t
 \ \le\ b+\sqrt{\frac2m}(a_0+a_1).
\tag{1}
\]
There is no condition on the spacings of candidate sites or on the number of pulled-back shifts. In particular, with sufficiently absolute constants, if
\[
 m\ge 512K^2,\qquad
 b+\sqrt{\frac2m}(a_0+a_1)<\frac12\left\lfloor\frac{m}{8K}\right\rfloor,
\tag{2}
\]
then
\[
|C|\le 2b+2\sqrt{\frac2m}(a_0+a_1).
\tag{3}
\]
If \(A\) is exact, the two anchor pools have combined size \(O(R)\), and \(R/K^8\to\infty\), this gives \(|C|=O(K\sqrt R)\). In particular \(a_i\) can be replaced by \(D(U_i)\) for anchor pools in windows of widths \(U_i\). Thus the upper bound works even if the cross graph realizes very many shifts, provided the repeat size is large relative to the anchor pools.

## Select globally distinct anchor pairs

In each fibre greedily retain an independent set of leaves with pairwise disjoint anchor pairs. A chosen leaf excludes at most \(K\) conflicts in its fibre: each conflicting leaf is a common square neighbour of it and the fixed third point. It excludes at most \(K\) other witnesses for either one of its anchor points, by the common-neighbour bound for the third point and that anchor. Counting the leaf itself, the cost per selected leaf is at most \(3K+1\).

For each selected third point keep a list of at least \(Km\) such leaves. Regard a third point as incident to each ordered anchor pair in its list. Every exact anchor pair occurs at most \(K\) times across the lists, because all its occurrences are distinct common square neighbours of its two specified old points. For a subset \(S\) of third points, its incident anchor pairs therefore number at least \(m|S|\). Hall's matching theorem applied with \(m\) copies of each third point assigns \(m\) different anchor pairs to each point, with no pair repeated anywhere. Indeed any subset of copies has size at most \(m|S|\) for its set \(S\) of original points. Retain the corresponding independent lists of size \(m\).

The lists have the following two kinds of sparsity. Internally no two leaves conflict or overlap in their anchor labels. Globally any two leaves share at most one anchor. Two leaves in *different* fibres can still conflict, and can share one anchor.

## Charge cross edges by their actual overlap

For arbitrary \(0\le p_0,p_1\le1\), sample each point of \(P_j\) independently at rate \(p_j\). A leaf is retained if both its anchors are sampled. In each fibre the retained count \(Z_x\) has the binomial law with parameters \(m,\theta=p_0p_1\), because the selected anchor pairs inside that fibre are disjoint. Discard singleton fibres. If necessary delete one endpoint of every cross edge, then keep the square-difference-free exterior set and remove its remaining old blockers. The surplus before charging sampled anchors is at least the sum of \((Z_x-1)_+\) minus the number of cross edges with both endpoints retained. Each deletion reduces this surplus by at most one, as removal of the last leaf also saves its third blocker.

Write \(E_\varnothing,E_0,E_1\) for the actual numbers of cross edges sharing no anchor, only an anchor in \(P_0\), and only an anchor in \(P_1\). The edge survival probabilities are respectively \(\theta^2,\theta p_1,\theta p_0\). Thus the following stronger, instance-specific inequality holds:
\[
t\bigl(m\theta-1+(1-\theta)^m\bigr)
 -\theta^2 E_\varnothing-\theta p_1E_0-\theta p_0E_1
\le b+p_0a_0+p_1a_1 .
\tag{4}
\]
A leaf has at most \(K\) neighbours in any other fibre, since those neighbours are common square neighbours of that leaf and the other third point. Hence the total number of cross edges is at most \(Kmt(t-1)/2\). A leaf has at most \(K\) conflicting exterior leaves sharing either one fixed anchor, again by the common-neighbour bound, so \(E_0+E_1\le Kmt\). Choosing \(p_0=p_1=\sqrt{2/m}\) gives \(\theta=2/m\) and expected surplus at least one per fibre. Inserting the two counts yields (1).

For \(t\le T=\lfloor m/(8K)\rfloor\), the quadratic term in (1) is at most \(t/4\). With \(m\ge512K^2\) the remaining correction is at most \(t/8\); in particular the left side is at least \(t/2\). If \(|C|\ge T\), take exactly \(T\) of them and contradict (2). Now take \(t=|C|<T\) to obtain (3). The statement for comparable anchor sizes follows from \(m\asymp R/K^2\). For unequal pools, (4) can instead use unequal rates, provided both shared-anchor terms remain controlled.

The argument removes a dependence on the number of cross-shift values. It still requires genuine many-candidate fibres with complete rank-three blocker sets. An occupied third window alone does not supply any such fibre. Moreover if the anchor pools are much larger than the repeat size, (2) need not apply.

The [finite checker](../../work/check_anchor_pair_disjoint_replacements.py) enumerates the anchor samples for the exact width-40 host from the earlier anchor-thinning proof. It also verifies a genuine, nonextremal width-80 example with a cross edge that shares one anchor: the old set is \(\{0,3,5,11,17,24,31,58,61\}\), the anchor pools are \(\{0,3\}\) and \(\{5,11,24,31\}\), and the fibres for \(58,61\) are respectively \(\{9,67\}\) and \(\{25,12\}\). Unequal rates and interchanging the two anchor pools check both one-overlap survival factors in (4). The [Lean allocation theorem](../../MathlibResearch/AnchorPairAllocation.lean) verifies the capacity form of the Hall step.
