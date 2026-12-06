# Target-wise root diversity under adaptive phase filtering

Let $A\subset I_N$ be an exact square-difference-free set, $S=D(N)$, and let $\mathcal H\subseteq[0,H]\cap\mathbb Z$ be a nonempty common phase menu. Put $T=|\mathcal H|$, $P=\alpha_\square(\mathcal H)$ and $\Delta=D(N+H)-S$. In phase $h$ compare the actual sets $A+h$ and $A$, using equality or positive square difference as edges. By Hall each phase has a matching of at least $S-\Delta$ edges. Write $R=\lfloor\sqrt{N+H}\rfloor$.

## Every old target needs many distinct actual roots

Choose any such matching in each phase, and let $u_y$ be the number of phases in which a specified old target $y\in A$ is not matched. Then $\sum_y u_y\le T\Delta$. For a given positive root $r$, a match into $y$ with root $r$ has one of the two physical source positions $y+r^2,y-r^2$. For a fixed sign and physical position $z$, all eligible phases satisfy $z-h\in A$. Those phases form a genuine legal set in $\mathcal H$, of size at most $P$. Thus root $r$ can serve $y$ in at most $2P$ phases, and equality can serve it in at most $P$.

In particular, on any subfamily $\mathcal T_y\subseteq\mathcal H$ of phases, the number of distinct positive roots actually used into $y$ is at least
$$
                  \max\left\{0,\frac{|\mathcal T_y|-u_y-P}{2P}\right\}.        \tag{1}
$$
The subfamily may depend on $y$, on the old host and on all the matchings. On an exact plateau the same assertion holds for **every** old target with $u_y=0$. Off the plateau, at most $\Delta/\eta$ old targets have $u_y>\eta T$, for any $\eta>0$. A selection of phases cannot concentrate the roots on a small menu unless it also reduces the number of retained phase slots accordingly.

## A robust deletion estimate for target-dependent root filters

Assign to each $y\in A$ an arbitrary set $\mathcal R_y\subseteq I_{R+1}\setminus\{0\}$ of positive roots to be excluded at that target. For any phase $h$ let $B_h$ be the set of old targets having **some** excluded-root edge in the full graph in that phase, and also count a target if it has an equality edge. The same fixed-position argument, which did not require use of an edge in a particular matching, gives
$$
       \frac1T\sum_h |B_h|\le \frac{P}{T}\sum_{y\in A}(1+2|\mathcal R_y|).   \tag{2}
$$
When the right-hand side is at most $\epsilon S$, all but a proportion $\sqrt\epsilon$ of the phases retain a matching of size at least $S-\Delta-\sqrt\epsilon S$ after removing every excluded edge and every equality edge. Indeed, removing them from **any** original matching removes at most $|B_h|$ edges. The choices of excluded menus may depend on the real host and may vary with the old target. The exceptional phase set need not be the same for different menu assignments.

One useful filter is a designated square quotient $q_y^2$ at each old target. Require that an edge leave that physical fibre, which rules out equality and positive roots divisible by $q_y$. There are at most $R/q_y$ excluded roots. Thus if $q_y\ge Q$ for all old targets, one can use
$$
                        \epsilon=\frac{P}{T}(1+2R/Q).                       \tag{3}
$$
The designated modulus can be prime, or the least common multiple of smaller prescribed roots when simultaneous agreement at several moduli is required to keep an edge. Absolute root residue classes work too: for each target an excluded list of $k_y$ root classes mod $q_y$ has at most $k_y(1+R/q_y)$ elements. No residue test is substituted for an actual square edge. The filtering deletes precisely the indicated genuine edges.

For the full phase interval $P/T=D(H+1)/(H+1)$. With a strict power-saving exponent $\kappa>0$, $H=\lfloor N^\delta\rfloor$ on a true metric plateau and $Q=N^{1/2-\omega}$ for $0<\omega<\delta\kappa$, (3) gives $\epsilon=o(1)$ uniformly in all the target-dependent choices. Hence for almost every phase one can match almost all old labels using genuine square edges that depart their respective designated large square fibres. This holds even if the fibres were assigned after inspecting the old host, and it controls all existing matchings before pruning for that assignment. It gives an obstruction to any argument confining those departures to a fixed old pool of size $o(S)$ in the same setting. It leaves the case of small individual moduli with $Q\ll R P/T$ open. [Strict power saving](https://hexagonmath.org/2611.00293v1) · [True metric plateaus](metric-exact-plateaus-at-last-downcrossings.md)

## Small quotients with separate escape pools cannot always share one matching

Fix roots $q_1,\ldots,q_k$ and, for each root, a proposed common old escape pool $E_j\subseteq A$. A match at $y$ must stay in the physical $q_j^2$ fibre of $y$ when $y\notin E_j$. For a single actual matching in phase $h$, let $F_h$ be the old targets that violate at least one of these requirements. The membership in $F_h$ counts a target once, even if its edge violates several requirements. Put $Q_y=\operatorname{lcm}\{q_j:y\notin E_j\}$, with the empty least common multiple equal to one. Outside $F_h$, a positive square root serving $y$ must be divisible by $Q_y$.

At most $P(1+2\lfloor R/Q_y\rfloor)$ phases can serve $y$ by equality or an admissible root. All other phases leave $y$ unmatched or put it in $F_h$. Applying the nonnegative part to each target before summing gives
$$
     \Delta+\frac1T\sum_h |F_h|
         \ \ge\ \sum_{y\in A}\left[1-\frac PT\big(1+2\lfloor R/Q_y\rfloor\big)\right]_+ .   \tag{4}
$$
This inequality requires one shared actual matching per phase. It permits arbitrary overlaps between the exception pools and is compatible with the existence of different good matchings for individual quotients.

In particular, take distinct primes $q_j\ge p_0>1$, put $\ell=\lfloor\log R/\log p_0\rfloor$, and suppose $k>\ell$ and every $|E_j|\le\rho S$. At least $S[k(1-\rho)-\ell]_+/(k-\ell)$ old labels are outside more than $\ell$ pools. Indeed the sum over old labels of the number of pools omitting them is at least $k(1-\rho)S$, while every label omitted by at most $\ell$ pools contributes at most $\ell$. For each of the counted labels, $Q_y>R$, so (4) charges at least $1-P/T$ per label. In the range $p_0=N^\tau$ and $H\le N$, $\ell$ is bounded in terms of $\tau$. Thus a finite batch of polynomially small primes with small separate pools can already force a macroscopic number of departures in one matching, even when each individual quotient is too small for (3) to apply.

## A single signed root can saturate the phase budget on an exact plateau

Take the exact host $A=\{0,2,5,7,10,12,15,17,20,22\}$ with $D(23)=D(34)=10$ and the full phase interval $0\le h\le11$. Then $P=D(12)=5$. For old target $y=22$, the signed root $z-y=-9$ can occur inside a perfect matching at each phase $1,3,6,8,11$. The common physical source position is $z=13$, with original points $12,10,7,5,2$ respectively. For reproducibility, the columns below are the targets of the original source labels in the displayed order of $A$:

| Phase | Ordered target labels of a perfect matching |
| ---: | --- |
| 1 | $10,2,5,12,15,22,0,17,20,7$ |
| 3 | $2,5,12,10,22,15,17,20,7,0$ |
| 6 | $5,17,15,22,0,2,20,7,10,12$ |
| 8 | $17,10,22,15,2,20,7,0,12,5$ |
| 11 | $20,22,0,2,5,7,10,12,15,17$ |

Every table edge is an equality or positive square, and in each row every target is used once. Thus the bound $P$ for a fixed signed root can already be an equality even among perfect integer matchings on one exact plateau. Any stronger exponent argument from this route must use interactions between different targets or improved control over the geometry of the root menus.

In the same example, let $q_1=2,q_2=3$ and choose separate pools $E_1=\{0,2\}$ and $E_2=\{20,22\}$. The six old labels outside both pools have $Q_y=6>R=5$. Optimizing over all perfect matchings independently in phases $0,1,\dots,11$, the minimum distinct violation counts are $0,8,3,5,6,2,10,5,7,8,4,10$. These values were computed by enumerating the allowed actual square and equality edges and dynamic programming over target subsets. In sum the 68 violations exceed both the bound from (4) and the bound 45 obtained by using the exact phase counts of available equality edges at those six labels.

Direct enumeration on exact hosts through width 42 confirmed 1,020 filtered-graph bounds and 9,150 target-wise phase-root bounds with varying phase menus and target moduli.
