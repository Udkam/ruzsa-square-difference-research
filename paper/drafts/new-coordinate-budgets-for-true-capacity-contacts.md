# New-coordinate budgets for genuine capacity contacts

Let $G_z$ be the real square-distance graph on $I_z=[0,z)$, with independence number $D(z)$. Fix a set of available coordinates $W\subset I_Y$, typically the union of an exact old and an exact later optimum. At width $z\le Y$, allow all available coordinates in $W\cap I_z$ to be rearranged. For a target size $t\le D(z)$ the exact minimum number of newly admitted coordinates is
$$
              k_W(z,t)=\min_{C\subset I_z\;\mathrm{legal},\ |C|=t}|C\setminus W|.
$$
This quantity charges the admitted coordinates, and permits global reoptimization after they are admitted.

## A one-contact penalty and a many-contact dual

Let $d_0=\alpha_\square(W\cap I_z)$ and $\kappa=k_W(z,D(z))$. For $0\le\lambda\le1$ define the actual weighted capacity
$$
      F_W(\lambda)=\max_{C\subset I_z\;\mathrm{legal}}
           \big(|C\cap W|+\lambda|C\setminus W|\big).
$$
Then $F_W(0)=d_0$ and $F_W(1)=D(z)$. If $1-\lambda<1/D(z)$, any maximum-size set has weight greater than $D(z)-1$, so an optimizer has full size and minimizes its outside count. Consequently
$$
     F_W(\lambda)=D(z)-(1-\lambda)\kappa
     \quad\text{in that last range},\qquad
     \kappa=\sup_{0\le\lambda<1}\frac{D(z)-F_W(\lambda)}{1-\lambda}.       \tag{1}
$$
Thus the initial capacity deficit $D(z)-d_0$ is only the first secant lower bound. The final slope is the full coordinate budget. There is also a monotonic exchange penalty: for $t>d_0$, every legal $t$-set has a point outside $W$, so removing one such point proves $k_W(z,t)\ge k_W(z,t-1)+1$. The excess $k_W(z,t)-(t-d_0)$ can grow with the target size.

For several widths $z_i$, let $\mathcal E_i$ denote the complete family of unrestricted exact optima in $I_{z_i}$. A shared new-coordinate set must contain $C_i\setminus W$ for some $C_i\in\mathcal E_i$ at every width. For weights $w_{i,v}\ge0$ with $\sum_i w_{i,v}\le1$ at each outside coordinate $v$, its size is at least
$$
                  \sum_i\min_{C\in\mathcal E_i}\sum_{v\in C\setminus W}w_{i,v}.       \tag{2}
$$
This counts a selected outside coordinate at most once across all widths. There is an exact dual interpretation. Allow a probability law $\mu_i$ on $\mathcal E_i$ independently for every width, and let $p_{i,v}$ be the appearance probability of $v\notin W$. The least fractional common budget is $\min_{\mu_i}\sum_v\max_i p_{i,v}$. Since $\max_i p_{i,v}$ is the maximum over a unit weight allocation at $v$, finite linear minimax gives precisely the supremum of (2). This establishes equality for the fractional budget without assuming that rounded choices of full optima are jointly realizable from an equally small deterministic set.

## An exact two-contact instance where no new coordinate is saved by sharing

Use the genuine complete optima
$$
\begin{aligned}
A={}&\{1,3,6,8,18,20,23,25,30,35,38,40\},\\
B={}&\{0,3,5,8,13,18,20,23,26,31,37,50,55,58,60,63,65,68,70\}
\end{aligned}
$$
at widths 42 and 71, and set $W=A\cup B$. The strict $7/10$-tilted envelope contacts from 42 through 71 are $42,43,68,71$. The intermediate exact capacities are $D(43)=13$ and $D(68)=18$. On the available support $W$ the capacities at those widths are 12 and 17, each with deficit one. Yet their individual exact new-coordinate costs are 5 and 8.

For the joint lower bound take
$$
                              J=\{10,27,32,34,39,42\}.
$$
Give the early contact unit weight on $J$ and the later contact unit weight on all other outside coordinates. Among all 12 genuine width-43 optima the former weight is at least 5, and among all 99 genuine width-68 optima the latter weight is at least 8. Thus (2) forces 13 new coordinates in any common palette. Equality is achieved using the two outside sets
$$
                    \{10,27,32,34,42\},\qquad \{2,15,28,33,47,52,57,67\},
$$
respectively. Both occur in full optimum sets with the remaining points in $W$. The same certificate proves fractional budget 13, since the deterministic upper bound and the dual lower bound meet. The fixed endpoints matter here: this example does not claim that choosing different endpoints cannot lower the joint budget.

The deficit-versus-coordinate distinction can also survive optimization of both endpoints. For widths $30,38,73$ at slopes between $3/4$ and $19/25$, even allowing all 47 old and 12 new endpoint optima, the minimum needed at 38 for target sizes 10, 11 and 12 is respectively 0, 1 and 3. Thus the maximum achievable capacity at new-coordinate budgets 0, 1, 2, 3 is $10,11,11,12$. In particular the coordinate-to-capacity curve has increasing marginal returns between the last two budgets. It can neither be recovered from the deficit 2 nor safely interpolated as a concave budget curve. A finite sweep over 168 eligible strict $3/4$ contact triples through width 76 found three with strictly larger minimum coordinate cost than support deficit. [Previous support-capacity comparison](endpoint-donors-and-missing-true-capacity-contacts.md)

## Handling incompatibilities between repairs by one weighted removal

There is a sufficient real repair condition when different donor choices have few incompatible coordinates. Take an exact old set $A\subset I_X$ and genuine repaired sets $C_i\subset I_Y$ of sizes $D(X)+g_i$. Put $Q_i=C_i\setminus A$, and assume the exterior parts $Q_i\setminus I_X$ are pairwise disjoint. On $\bigcup_iQ_i$ put all actual square edges, and give each vertex $v$ weight $m(v)=|\{i:v\in Q_i\}|$. If $K$ is any vertex cover of that graph, then
$$
                 D(Y)\ge D(X)+\sum_i g_i-\sum_{v\in K}m(v).                    \tag{3}
$$
Indeed the remaining $Q=(\bigcup_iQ_i)\setminus K$ is one genuine legal donor. For each $i$, the original repair with $K$ deleted gives at least $D(X)+g_i-|Q_i\cap K|$ points within $A\cup(Q\cap I_X)\cup(Q_i\setminus(I_X\cup K))$. The exterior choices are disjoint, so the common-donor supermodular gain bound combines their guarantees. The cost in (3) is the weighted cover of incompatibilities among new coordinates; the old interior choices can be reoptimized jointly. For two repairs the non-isolated conflict graph on the new coordinates is bipartite and the minimum weighted cover is a finite flow computation. Thus this gives a testable sufficient envelope repair whenever the remaining sum of gains exceeds the tilted threshold. No estimate here guarantees small weighted cover at widely separated scales.

This can produce a strict envelope gain that neither separate repair certifies. At widths $X=16,Y=23$, take the genuine old optimum $A=\{0,3,5,8,10,13,15\}$, and two legal repairs
$$
         C_1=\{0,2,5,7,10,12,15,17,22\},\qquad
         C_2=\{0,3,5,8,10,13,15,18,20\}.
$$
Their exterior parts are disjoint. The actual new-point conflict edges are precisely $(2,18),(17,18),(22,18)$, and the vertex cover $\{18\}$ costs one. Formula (3) gives $7+2+2-1=10$, which equals the entire interval capacity at 23. The strict comparisons $9<7(23/16)^{3/4}<10$ were verified by exact fourth powers. Each repair alone falls below the tilted threshold. The single true conflicting-coordinate removal and reoptimization give an actual gain above it.
