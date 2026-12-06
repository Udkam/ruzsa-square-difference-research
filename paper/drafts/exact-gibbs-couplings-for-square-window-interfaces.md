# Exact Gibbs marginals across square-difference windows

Let \(V_1,\ldots,V_K\) be disjoint finite sets of integers. For each \(i\), let
\(\mu_i(A)=z^{|A|}/Z_i(z)\) on the subsets of \(V_i\) with no nonzero square difference, where \(z>0\).
Put \(q=z/(1+z)\), \(m_i=\mathbb E_{\mu_i}|A|\), and \(L_i=\log Z_i(z)\).
Let \(H\) contain every genuine square-difference edge between distinct sets, and no within-set edge.
The window contact graph \(T\) has an edge \(ij\) when \(H[V_i,V_j]\) has at least one edge.
All logarithms are natural. We ask for a probability law \(\pi\) on a square-difference-free union with each whole-window marginal exactly \(\mu_i\). Write its total correlation as

\[
\mathcal I(\pi)=D_{\rm KL}\!\left(\pi\,\middle\|\,\bigotimes_i\mu_i\right).
\]

## A forest of matching interfaces

**Proposition 1.** Suppose \(T\) is a forest and each \(H[V_i,V_j]\) is a partial matching. For \(0<z\le1\) there is such a coupling, with

\[
\mathcal I(\pi)\le 4q\sum_{ij\in E(T)}\min\{m_i(ij),m_j(ij)\}
\le 4q\sum_i m_i.
\tag{1}
\]

Here \(m_i(ij)\) is the expected number of occupied vertices in \(V_i\) incident to that interface. The same vertex may take part in many separate interfaces.

**Two windows.** Order the matched pairs arbitrarily, and process both sites in each pair together. At a site in either window, the conditional probability of occupancy given all other sites of that window is either zero or \(q\). Its conditional probability given only the previously generated sites is therefore at most \(q\). For a matched pair let \(a,b\) be these two probabilities, computed under the prescribed separate block laws from the two respective local histories. Give the outcomes \((1,0),(0,1),(0,0)\) probabilities \(a,b,1-a-b\). These are nonnegative since \(q\le1/2\). Process the unmatched sites with their original conditional laws using private randomness. Sequentially this gives each prescribed marginal exactly and excludes every cross conflict.

Under the independent reference the pair update would use independent \({\rm Bern}(a)\) and \({\rm Bern}(b)\). The divergence for the coupled update is at most

\[
a\log\frac1{1-b}+b\log\frac1{1-a}\le 4ab.
\]

The omitted \((0,0)\) term is nonpositive. The bound includes boundary cases by continuity. The chain rule and \(ab\le q\min(a,b)\) give the single-interface bound in (1).

**Many windows.** Choose any root in each tree. Draw its marginal, then sample each child's full configuration conditionally on its parent's full configuration using the chosen pair coupling. Use independent private randomness at each transition. Induction gives the prescribed edge laws and all one-window marginals. Every cross edge belongs to a single interface, so the union is legal. The product of the root marginal and transition probabilities gives

\[
\mathcal I(\pi)=\sum_{ij\in E(T)} D_{\rm KL}(\pi_{ij}\|\mu_i\otimes\mu_j).
\tag{2}
\]

For the last inequality of (1) charge each edge to its child. More generally, for any pairwise contact restrictions on a forest, the infimum total correlation among legal couplings with fixed marginals equals the sum of the single-edge infima, with \(+\infty\) allowed. The upper direction follows by the same construction. For the lower direction, order parents before children and condition each next block on all earlier blocks in the entropy chain rule. Its conditional entropy is at most its entropy conditioned on the parent alone. Different components can be independent. Formula (2) bounds statistical dependence; the sampler may reveal an entire parent configuration to its children.

## A coupling for general contact graphs

**Proposition 2.** Let \(d\) be the maximum degree of \(H\). If \(q\le1/[8(d+1)]\) there is a legal coupling with the exact given marginals and

\[
\mathcal I(\pi)\le 6 e^{1/2} dq\sum_i m_i.
\tag{3}
\]

If \(d=0\) the product law suffices for all activities. To treat \(d>0\), use the independent-set polynomial at negative argument. The corresponding Shearer construction and its connection to the hard-core model are classical. [Scott and Sokal, *The repulsive lattice gas, the independent-set polynomial, and the Lovász local lemma*](https://arxiv.org/abs/cond-mat/0309352)

For \(W\subset V=\bigcup_iV_i\), write \(P(W)=\sum_{I\subset W,\ I\ {\rm independent\ in}\ H}(-q)^{|I|}\).
For \(v\in W\), deletion of \(v\) gives \(P(W)=P(W-v)-qP(W\setminus N[v])\), using the closed neighborhood in \(H\).
Inductively, \(P(W)>0\) and

\[
1-2q\le P(W)/P(W-v)\le1-q.
\tag{4}
\]

Indeed, in \(W-v\) remove the remaining neighbors one at a time. By induction the resulting polynomial divided by \(P(W-v)\) is between \(1\) and \((1-2q)^{-d}\le e^{4dq}\le e^{1/2}<2\), proving the assertion starting from \(P(\varnothing)=1\).

Define a random candidate set \(Y\) by setting \(\mathbb P(Y=I)=q^{|I|}P(V\setminus N[I])\) for independent \(I\) and zero otherwise. Here \(N[I]\) includes \(I\). By Boolean inclusion-exclusion these masses give the moments

\[
\mathbb P(S\subset Y)=q^{|S|}{\bf1}_{S\ \mathrm{independent\ in}\ H}.
\tag{5}
\]

In particular they sum to one. Every individual window restriction of \(Y\) consists of independent Bernoulli-\(q\) bits. Revealing \(Y\) on an arbitrary subset \(U\) with occupied part \(B\) has probability \(q^{|B|}P(U\setminus N[B])\) for independent \(B\), by the same inversion. If \(x\notin U\), its conditional candidate probability \(r_x\) is zero when it touches \(B\). Otherwise with \(W=U\setminus N[B]\) it equals \(qP(W\setminus N(x))/P(W)\). Thus in the latter case

\[
q\le r_x\le q e^{4dq}.
\tag{6}
\]

Fix a total order. At each site \(x\), compute its local target occupancy \(a_x\le q\) given the previous output from its own block, and keep the site if its candidate bit is one and an independent private coin accepts with probability \(a_x/q\). Within each block the fresh candidate bits are independent of its own preceding candidates and coins, giving its exact marginal. Every output lies inside \(Y\), excluding all cross edges.

For the entropy estimate expose all preceding candidates and private coins. Conditional on this enlarged history the output probability is \(a_x r_x/q\). Conditioning back down to the observed past and applying convexity bounds the chain-rule cost at \(x\) by the expected divergence of \({\rm Bern}(a_x r_x/q)\) from \({\rm Bern}(a_x)\). On an unblocked history the zero-output term is nonpositive and the cost is at most \(4e^{4dq}a_x dq\) by (6). On a blocked history the cost is \(-\log(1-a_x)\le2a_x\). Given just the previous candidates and coins of the block containing \(x\), the random variable \(a_x\) is fixed, and each previously exposed cross neighbor is a candidate with probability at most \(q e^{4dq}\) by (6), applied to the smaller revealed subset. A union bound gives
\(\mathbb E[a_x{\bf1}_{\rm blocked}]\le dq e^{4dq}\mathbb E a_x\).
Summing and using \(\sum_x\mathbb E a_x=\sum_i m_i\) proves (3).

## What the couplings imply at critical span

The independent product law gives a legal union with probability at least \(e^{-\mathcal I(\pi)}\), by the relative entropy inequality for an event supporting \(\pi\).
Also \(m_i\le L_i/\log2\): ordered pairs of legal sets cover every two-coloring of a legal set by its two disjoint color classes, giving \(Z_i(2z)\le Z_i(z)^2\), and log-convexity in \(\log z\) proves the bound. In the forest case, taking \(z\downarrow0\) makes the correlation \(o(\sum_i L_i)\). For general contact graphs \(dq\to0\) suffices under Proposition 2. For equal length-\(n\) intervals and \(d=n^{o(1)}\), one may take \(q=1/[8(d+1)\log(2n)]\). The pressure still has the capacity exponent, since

\[
D(n)\log(1+z)\le \log Z_n(z)\le D(n)\log(1+n\max(1,z)).
\tag{7}
\]

For the upper bound, list each set in increasing order and pad with a dummy symbol up to length \(D(n)\), with weight one for padding and weight \(z\) for each genuine site.

There is a genuine arithmetic obstruction to obtaining these hypotheses at every small scale ratio. Put \(B=\lfloor n^2/256\rfloor\) for sufficiently large \(n\). Two disjoint length-\(n\) intervals whose starts lie in the same length-\(B\) bin always have a true square edge. In fact fix any site of the earlier interval. Its positive differences to the later interval fill \(n\) consecutive integers with upper endpoint at most \(B+n\). The largest successive square spacing in that range, including the next square, is at most \(2\sqrt{B+n}+1<n\). Each earlier site therefore has a neighbor in each later window in the bin.

If all windows are contained in a single interval of length \(X\), they occupy at most \(\lceil X/B\rceil\) start bins. Each bin is a clique in the contact graph. For a forest, \(K\le2\lceil X/B\rceil\), hence \(X\gg K n^2\) for \(K\ge4\). For arbitrary \(H\), choose its most populated bin and the earliest window there; its individual sites have degree at least the number of remaining windows in that bin. Consequently

\[
d+1\ge K/\lceil X/B\rceil.
\tag{8}
\]

For a target \(X\le nK^{1/b+o(1)}\) with fixed \(0<b<1\) and \(K=n^{\kappa+o(1)}\), \(\kappa>0\), either the forest assumption or \(d=n^{o(1)}\) therefore requires \(\kappa\ge b/(1-b)\). Indeed (8) forces \(X\ge n^{2+\kappa-o(1)}\) for subpolynomial degree. At \(b=1\) this rules out every fixed positive \(\kappa\). The inequality only supplies a necessary scale ratio. Producing placements past this threshold, or finding a coupling tolerating dense groups of mutually contacting windows, remains open.

## One actual shared bit for equally long windows

Consider a star of windows in which every cross edge joins the same site \(x\) of the center window to a single site \(y_j\) in leaf window \(j\). Let \(p=\mu_0(x\in A_0)\) and \(a_j=\mu_j(y_j\notin A_j)\). An exact legal coupling exists precisely when \(p\le \min_j a_j\). Necessity follows from the exclusion of simultaneous occupancy. For sufficiency draw a single shared bit \(C\sim{\rm Bern}(p)\) and the center using its conditional law given its occupancy of \(x\). Independently at the leaves, conditional on that same bit, use

\[
\nu_{j,1}=\mu_j(\,\cdot\,\mid y_j\notin A_j),
\qquad
\nu_{j,0}=(\mu_j-p\nu_{j,1})/(1-p).
\tag{9}
\]

Here \(0<p<1\) for finite positive activity. The residual law is nonnegative by \(p\le a_j\). The shared seed entropy is exactly \(h(p)=-p\log p-(1-p)\log(1-p)\) for this sampler, independent of the number of leaves. This also works with several neighbors of \(x\) in a leaf by using the event of avoiding them all.

**Arithmetic realization.** Put the center at \([0,n)\). Set \(x=n-1\) and use leaf starts \(r^2+n-1\) with \(R\le r\le2R\), \(R\ge 2n\). For each leaf, only its first site forms a square difference with the center, and it does so only with \(x\). To keep leaves pairwise noncontacting, declare \(u<r\) bad together if \(|r^2-u^2-s^2|<n\) for some positive integer \(s\). For fixed \(u\) every bad larger root solves \((r-s)(r+s)=u^2+e\), \(|e|<n\). The right side is positive. For each \(e\) there are at most \(\tau(u^2+e)\) such pairs, where \(\tau\) counts positive divisors. The divisor bound \(\max_{m\le 5R^2}\tau(m)=R^{o(1)}\) gives \(O(nR^{o(1)})\) larger neighbors. The graph on roots thus has average degree \(O(nR^{o(1)})\), and Turán's bound supplies \(\gg R/(1+nR^{o(1)})\) pairwise compatible leaves. For any fixed \(\epsilon>0\), taking \(R=\lceil(nK)^{1+\epsilon}\rceil+2n\) gives at least \(K-1\) leaves for sufficiently large \(nK\) after choosing the exponent in the divisor bound sufficiently small. The total span can accordingly be taken \((nK)^{2+o(1)}\) in the sense of this family of bounds.

By interval reflection the center's last site and every leaf's first site have the same occupancy \(p_n=1-Z_{n-1}(z)/Z_n(z)\). Thus (9) works at every \(0<z\le1\) and has shared seed entropy at most \(\log 2\). For any fixed \(z>0\), the density theorem \(D(n)=o(n)\) also implies \(L_n=o(n)\), since
\(\sum_{j\le D(n)}\binom nj\max(1,z)^j=\exp(o(n))\).
As \(p_j\le L_j-L_{j-1}\), its dyadic mean is at most \(L_{2n}/n=o(1)\). Hence at a proportion \(1-o(1)\) of widths in \([n,2n]\), the endpoint probability is \(o(1)\) (for example use threshold \(\sqrt{L_{2n}/n}\)). On these widths (9) uses \(o(1)\) nats of common randomness for arbitrary \(K\). A stronger quantitative density bound appears in [Bloom and Maynard, *A new upper bound for sets with no square differences*](https://arxiv.org/abs/2011.13266).

**Unavoidable span loss.** Suppose all \(K-1\) leaves have an actual contact with the same center site \(x\), and there are no leaf-to-leaf contacts. Each leaf supplies a distinct signed-square neighbor of \(x\), so \(K-1\le2\sqrt X\). Combining this with the forest bound above gives, for \(K\ge4\),

\[
X\gg \max\{Kn^2,K^2\}.
\tag{10}
\]

For \(2/3<b\le1\), the ratio of the right side to \(nK^{1/b}\) is minimized at \(K=n^2\) and equals \(n^{3-2/b}\) there. Thus *no choice of \(K\ge4\)* achieves the critical span with this form of coupling. The conclusion also excludes \(nK^{1/b+o(1)}\) as \(n,K\to\infty\), by applying the bound at a fixed \(b'\in(2/3,b)\). The true lower exponent already exceeds \(2/3\). For example take base-25 numbers with digits in the ten classes \(a\in[0,25)\) satisfying \(a\bmod 5\in\{0,2\}\). After removing the common low digits of two numbers, their difference is either \(\pm2\bmod5\) or has 5-adic valuation one. In either case it cannot be square, even after restoring the discarded even power of 5. Therefore \(D(25^j)\ge10^j\), giving the lower exponent at least \(\log(10)/\log(25)>2/3\) by monotonicity. Exact low-common-randomness coupling and sufficiently short arithmetic placement impose distinct requirements.

## Exact finite instance

Take \(n=4\), starts \(0,25,89\), and \(z=1/3\). The two successive gaps are \(25\) and \(64\), producing the four equal-offset matching edges each. The outer gap \(89\) produces no square in \([86,92]\). Within each block the forbidden distances consist only of \(1\); there are eight configurations and \(Z_4(1/3)=8/3\).

Processing offsets in increasing order with the update of Proposition 1 gives 41 positive pair configurations. Gluing the two pair tables by \(\pi(a,b,c)=\pi_{01}(a,b)\pi_{12}(b,c)/\mu_1(b)\) gives 227 positive triples. Rational enumeration verifies total mass one, all 24 single-window configuration probabilities, and absence of every square conflict in each supported triple. The pair total correlation is about \(0.178946255573819\) nats; the three-window total correlation is about \(0.357892511147637\) nats, as in (2).

For the same \(n,z\) and starts \(0,28,84\), the two cross edges are \((3,28)\) and \((3,84)\). Here \(p=5/24\). Formula (9) gives 395 positive triples. Exact rational enumeration verifies all 24 marginal probabilities, total mass one, and legality for every supported union.
