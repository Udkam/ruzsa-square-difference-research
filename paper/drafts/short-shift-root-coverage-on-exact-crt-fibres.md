# Short shifts reach few real roots in exact square fibres

Let $A\subseteq I_N=[0,N)$ be square-difference-free with size $S=D(N)$. Let $m$ be a positive square, let $0\le H\le N$, and write $A_i=A\cap(i+m\mathbb Z)$ and $a_i=|A_i|$. Call a pair $x\in A_i,y\in A_j$ reachable if $|y-x+h|=u^2$ for some integer $|h|\le H$ and some positive integer $u$. The shift may be chosen separately for every pair. In particular the definition bounds what any one common phase can realize across a family of fibres.

## Exact count in a pair of fibres

For any $i,j$, the number of reachable pairs is at most
$$
             2\sqrt{N+H}\,D\!\left(\left\lfloor 2H/m\right\rfloor+1\right)
                       \min(a_i,a_j).                             \tag{1}
$$
For fixed $x$ and a root $u$, the possible $y$ lie in two intervals of diameter $2H$ centered at $x\pm u^2$. In each interval the points of $A_j$, after dividing by the square step $m$, form a legal set in a window of at most $\lfloor2H/m\rfloor+1$ consecutive quotient positions. Sum over $u\le\sqrt{N+H}$. The same proof fixing $y$ gives the minimum in (1). If $i=j$ and $h$ is required to be a multiple of $m$, then $u$ is divisible by $\sqrt m$, so one may replace $\sqrt{N+H}$ in (1) by $\sqrt{(N+H)/m}$.

The bound holds regardless of whether the label difference $j-i$ is a square locally. In particular one can select only pairs of fibres with the same specified admissible difference modulo either or both square factors of $m$. All pairs between two fixed fibres have that same local difference.

## Consequences for genuine extremizers and nearly full fibres

For $m=o(S)$, there are at least $S^2/m-S$ ordered, distinct, same-fibre pairs in the true set. This is Cauchy–Schwarz applied to the fibre sizes. Every such pair has local difference zero modulo $m$. Summing (1) for $i=j$ bounds the fraction that are physically reachable by
$$
                  O\!\left(\frac{m\sqrt N\,D(\lfloor 2H/m\rfloor+1)}{D(N)}\right).    \tag{2}
$$
Fix a uniform amplification exponent $\gamma>3/4$, so $D(tL)\ge c_\gamma t^\gamma D(L)$ for all positive integers $t,L$. For $1\le L\le N$, take $t=\lfloor N/L\rfloor$ to get $D(L)/D(N)\ll_\gamma(L/N)^\gamma$. Substitution in (2) bounds the fraction by
$$
                  O_\gamma\!\left(N^{1/2-\gamma}m^{1-\gamma}(H+m)^\gamma\right).      \tag{3}
$$
In particular it is $O_\gamma(N^{3/2-2\gamma})$ uniformly for $H,m\le N^{1-\gamma}$. If the shifts must preserve their fibre, one gains $m^{-1/2}$ in (3), and the resulting uniform bound is $O_\gamma(N^{1/2-\gamma^2})$. [Uniform amplification](nested-interval-amplification.md)

There is also a stronger conclusion for a fixed pair of fibres when at least one is nearly full. If $\max(a_i,a_j)\ge\kappa D(\lceil N/m\rceil)$, then (1), divided by $a_i a_j$ when both are positive, gives the bound
$$
            O_\gamma\!\left(\kappa^{-1}N^{1/2-\gamma}(H+m)^\gamma\right)               \tag{4}
$$
for the reachable fraction. To see this, apply the amplification ratio at $\lceil N/m\rceil$ and $L=\lfloor2H/m\rfloor+1$ when $L\le\lceil N/m\rceil$. Otherwise the bound already exceeds one up to the absolute constant. For $H,m\le N^{1-\gamma}$ it becomes $O_\gamma(\kappa^{-1}N^{1/2-\gamma^2})$. It allows different high-coordinate sets in the two fibres. If an endpoint set is empty, there are no candidate pairs.

At the generic exact crossings, write $b=\limsup\log D(N)/\log N$ and use the plateau radius $H=\lfloor X^\delta\rfloor$ with $\delta<1-b$ on $[X,2X)$. For $q,r$ coprime with $qr\le X^\tau$ and $2\tau<\delta$, take $m=(qr)^2$. Since $b\ge\gamma$, the ranges in (3) and (4) hold, and the two possible full lengths of the quotient fibres have precisely the same capacity. Thus (4) applies to every adaptively chosen pair of nearly full fibres at the true crossing. It applies also after enlarging the host by up to half the plateau radius, since all unconditioned fibre capacities still agree by the quotient-square grid. [Exact quotient-square plateaus](metric-exact-plateaus-at-last-downcrossings.md)

## A count for fixed phases directly from the root congruences

For a fixed shift $h$, define $\rho_m(z)$ to be the number of roots modulo $m$ of $u^2\equiv z\pmod m$. With $z=j-i+h$, the number of corresponding physical pairs is at most
$$
             \bigl(\rho_m(z)+\rho_m(-z)\bigr)
                \left(1+\frac{\sqrt{N+H}}m\right)\min(a_i,a_j).      \tag{5}
$$
Here each allowed root residue gives at most $1+\sqrt{N+H}/m$ positive roots, and for each root, sign and fixed endpoint there is at most one opposite endpoint. If $m=p^{2e}l^{2f}$ for distinct odd primes and $z$ is a unit, then $\rho_m(\pm z)\le4$. For $m\le\sqrt N$ and two nonempty fibres, if one fibre has occupancy at least $\kappa D(\lceil N/m\rceil)$, a collection of fixed phases whose shifted label difference is always a unit needs $\gg\kappa mD(\lceil N/m\rceil)/\sqrt N$ phases to reach a fixed positive fraction of its local Cartesian pairs. The statement puts no restriction on how the phases are chosen from the host.

Even when all pairwise phase choices are allowed, (3) and (4) exclude dense completion of purely local candidate pairs on actual extremizers. A perfect Hall matching uses only linearly many pairs in the fibre masses, so the estimates do not rule out a sparse supply of precisely the square edges a matching needs.

**Finite checks.** Direct enumeration with one exact host per short plateau through width 76 verified 44,004 arbitrary-phase fibre-pair bounds, 4,804 fibre-preserving bounds, and 176,016 fixed-phase root congruence bounds. At $D(56)=D(57)=15$, an enumerated exact host was $\{3,8,11,13,16,18,21,35,40,42,45,48,50,53,55\}$. It has 42 ordered distinct same-fibre pairs modulo 4, of which precisely 20 can be converted to a positive square by choosing an individual shift in $\{-1,0,1\}$ for each pair.
