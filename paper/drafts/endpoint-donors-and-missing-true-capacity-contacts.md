# Endpoint donors can miss genuine intermediate capacity contacts

Let $A\subset I_X=[0,X)$ attain the unrestricted capacity $D(X)$. Let $B\subset I_Y$ be a genuine legal set with $Y>X$. It can be any actual donor, including an unrestricted optimum. Define
$$
    P=(B\cap I_X)\setminus A,\qquad E=B\setminus I_X,\qquad V=A\setminus B.
$$
Use the true square edges between $P\cup E$ and $V$. Common points of $A$ and $B$ are isolated in the union. If $r(W)$ denotes maximum matching size from $W\subseteq P\cup E$ into $V$, then for any exterior availability $T\subseteq E$ the completely reoptimized gain is
$$
 \begin{aligned}
 G(T)&=\alpha_\square(A\cup P\cup T)-D(X)\\
     &=|T|-\big(r(P\cup T)-r(P)\big).                           \tag{1}
 \end{aligned}
$$
Indeed, the only non-isolated graph is bipartite and its maximum independent set has its total size minus the maximum matching size. Since the entire old interval has capacity $D(X)$, $G(\varnothing)=0$ and hence $r(P)=|P|$. As $r$ is the rank of the transversal matroid on the left labels, (1) is the nullity of its contraction by $P$. In particular every exterior label changes gain by at most one. If $B$ itself attains $D(Y)$, the endpoint $G(E)=D(Y)-D(X)$ is exact.

## A positive aggregation criterion within one real donor

The gain $G$ is supermodular. One can see this directly from the alternative formula
$$
                    G(T)=\max_{W\subseteq P\cup T}\big(|W|-|N(W)|\big),
$$
where the neighbourhood is in the fixed old side $V$. The function on the right is supermodular in $W$. Take maximizing subsets for two exterior sets and use their union and intersection as candidates for the corresponding union and intersection optimizations. Thus if disjoint exterior sets $T_i\subseteq E\cap I_z$ each have a real repair of size $D(X)+g_i$ within $A\cup P\cup T_i$, then there is a real legal set of size at least $D(X)+\sum_i g_i$ within $A\cup P\cup\bigcup_iT_i$. The interior choices for the separate repairs are allowed to differ arbitrarily. No separate assumption about their joint interior compatibility enters this inequality.

In the contact-envelope notation, this gives the verified certificate
$$
     \left[\log\left(1+\frac{\sum_i g_i}{D(X)}\right)
                    -\gamma\log(z/X)-B_U(X)\right]_+              \tag{2}
$$
at width $z$, for any anchor $U\le X$. The important restriction is that the exterior points and common interior reservoir come from one genuinely legal donor $B$. A collection of mutually incompatible donors need not satisfy the supermodular comparison. [Contact-envelope certificates](contact-envelope-certificates-for-cross-scale-repair.md)

Equivalently one may expose the exterior labels of $B$ in physical order. A greedy matching basis in the contracted matroid determines exactly which label arrivals augment the capacity of the donor-supported reoptimization. This supplies a checkable prefix profile, with the actual complete interval capacities as upper bounds. It does not imply that the profile equals those capacities in the middle.

## All endpoint choices miss a genuine contact in the full square graph

Take widths $X=30,z=38,Y=73$. Exact clique enumeration gives
$$
                          D(30)=10,\qquad D(38)=12,\qquad D(73)=20.
$$
Both 38 and 73 are strict contacts of $\max_{30\le u\le n}(\log D(u)-\gamma\log u)$ at $\gamma=3/4$, and remain strict at $\gamma=19/25$. Hence the same two widths are strict contacts for every $\gamma$ between these values, including the available uniform lower amplification exponents in that range.

There are exactly 47 unrestricted optima in $I_{30}$ and 12 unrestricted optima in $I_{73}$. For **every** one of their 564 pairings,
$$
                            \alpha_\square(A\cup(B\cap I_{38}))=10.            \tag{3}
$$
In particular no choice of the complete endpoint optima, and no amount of reorganization on their combined prefix support, sees either increment at the genuine middle contact. Every 12-point middle optimum needs at least two points outside that support. Equation (3) concerns genuine optima on the entire intervals. No admissible support was prescribed while optimizing either endpoint.

There is also a nonmonotonicity in the choice of the later donor. At $X=40$ and $z=43$, the capacities are 12 and 13. From $Y=71$, 282 of the $66\cdot72$ complete endpoint pairs allow a donor-supported set of size 13 at $z$. From the strictly later contact $Y=73$, all $66\cdot12$ pairs have donor-supported capacity exactly 12 at $z$. Both later widths are strict $3/4$-tilted contacts above the anchor 40, as is $z=43$. The stronger endpoint cardinality has therefore failed to preserve an available genuine intermediate gain.

The aggregation can also be strict on those same unrestricted endpoint widths. Take
$$
\begin{aligned}
A={}&\{1,7,9,12,14,19,22,24,27,29\},\\
B={}&\{0,2,5,7,10,15,20,22,28,33,50,52,55,57,60,62,65,67,70,72\}.
\end{aligned}
$$
Both are exact for $I_{30}$ and $I_{73}$ respectively. Split $E$ at coordinate 51, so $T_1=\{33,50\}$ and $T_2=E\setminus T_1$. In (1) their gains are 1 and 8, while the union has gain 10. At the common target width 73, a certified output of size 19 does not beat $10(73/30)^{3/4}$, and a size-20 output does. Thus the strict joint gain makes a real envelope difference beyond the sum of the separate certified gains in this finite example.

The finite tests used integer clique branching to enumerate complete optima and count capacities. Equation (3), the donor-width comparison, and the strict joint gains were checked independently with augmented matching ranks as in (1). Contact assertions used exact integer comparisons of $D(n)^4/n^3$ and $D(n)^{25}/n^{19}$. A broader search checked 180 strict contact triples through width 76 for which the endpoint pair count was at most 20,000, and found 20 with an intermediate deficit even after choosing both optima freely.

The criterion (2) is therefore applicable when a genuinely common donor has been constructed. The existence of unrestricted exact endpoints, even with strict envelope contacts between them, cannot replace that hypothesis.
