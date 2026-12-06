# Packing several prescribed square-difference-free windows

Write $I_n=\{0,\ldots,n-1\}$ and $D(n)$ for its largest square-difference-free subset. Fix $K\ge2$. A layout $0=t_0<t_1<\cdots<t_{K-1}$ is universal if the windows $t_i+I_n$ are disjoint and any independently prescribed legal subset can be used on each shore with no cross-window square difference. In particular the input may consist of any $K$ actual full-interval maxima. The layout is chosen before seeing them.

## Sharp first-order constants

The minimum possible last start is
\[
                   (K-1)n^2+O_K(n).                                      \tag{1}
\]
If the starts must be an arithmetic progression with step $h$, its minimum step is
\[
 h=\frac{n^2}{4\lambda_m^2}+O_K(n),\qquad
 m=\lfloor\sqrt{K-1}\rfloor,\quad
 \lambda_m=\max_{0\le\theta\le1/2}\min_{1\le s\le m}s\|s\theta\|.        \tag{2}
\]
Here $\|x\|$ is distance to the nearest integer. Put $q_0=1$, $q_1=2$ and $q_{j+1}=3q_j-q_{j-1}$. The complete list of values is $\lambda_m=q_{j-1}/q_j$ for $q_{j-1}\le m<q_j$. The coefficient in (2) is 1 for $2\le K\le4$, $25/16$ for $5\le K\le25$, $169/100$ for $26\le K\le169$, and tends to $(7+3\sqrt5)/8=1.713525\ldots$ as $K\to\infty$. The error constants and the order of limits depend on fixing $K$.

For any pair of starts with difference $H$, universality is precisely $\min_{r\ge1}|H-r^2|\ge n$. All offsets of absolute value at most $n-1$ can occur between two independent singletons. The earliest possible centre is $n^2+n$, since a gap between $r^2,(r+1)^2$ has length $2r+1$. Summing over consecutive starts gives the lower bound $(K-1)(n^2+n)$ in (1). For repeated copies of the *same* seed the distinct condition gives the smaller two-window constant $1/16$. [Two-copy classification](universal-two-copy-shift.md)

### Achieving the optimal spacings simultaneously

Write $k=d s^2$ with $d$ square-free for every $1\le k<K$. Take $L=\operatorname{lcm}(1,\ldots,K)$, and on nonnegative integers define
\[
 f(v)=v/2+\sum_{e\ge1}2^{e-1}\lfloor v/4^e\rfloor.
\]
If $s$ is odd, $f(v+s^2)-f(v)$ is a half-integer. If $2^e\Vert s$ with $e\ge1$, it is an integer of exact 2-adic valuation $e-1$. Indeed, the initial term $s^2/2$ is divisible by $2^e$. In the sum, levels $l<e$ contribute $2^{l-1}s^2/4^l$, all divisible by $2^e$. The level $e$ contributes $2^{e-1}$ times an odd number. Every higher level is divisible by $2^e$. Thus this difference stays at distance at least $1/2$ from $s\mathbb Z$ for every $v,s$.

For each large integer $R$, choose $z_i=i/2+x_i$ with integers $x_i=O_K(1)$ and $z_0=0$. Arrange for all relevant square-free $d$ that
\[
 (iR+z_i)/\sqrt d\pmod L\quad\hbox{is within }1/32\hbox{ of }f(\lfloor i/d\rfloor)\pmod L.          \tag{3}
\]
For $d=1$ demand equality, which fixes an integer residue $x_i\bmod L$. On that progression, the coordinates for $d>1$, divided by $L$, form a dense torus rotation since 1 and the distinct $1/\sqrt d$ are rationally independent. This independence follows from the distinct sign characters of square-free radicals in the multiquadratic field, or the usual square-free radical basis. Kronecker's theorem and compactness give an initial finite segment that is a $1/(32L)$-net, so the bound on $x_i$ is uniform in $R$. For $i=0$ all target phases are zero.

Set $t_i=iR^2+2Rz_i$, which are integers and increase for large $R$. For $j-i=k=d s^2$, the root of the start difference is
\[
 \sqrt{t_j-t_i}=((j-i)R+z_j-z_i)/(s\sqrt d)+O_K(1/R).
\]
The two integer arguments of $f$ in (3) differ by $s^2$. For $d=1$ the distance of the leading term to an integer is at least $1/(2s)$. For $d\ge2$ the distance is at least $(1/2-1/16)/s>1/(2s\sqrt d)$. Multiplying the distance to the nearer root by the sum of the two roots shows that both neighboring squares lie at distance at least $R-O_K(1)$ from the start difference. Taking $R=n+C_K$ proves (1).

### The cost of equal gaps

For any integer $h\ge n^2+n$, write $u=\sqrt h$. For $k=s^2<K$, distance from $kh$ to the nearest square equals $2su\|su\|+O(1)$. Choosing a minimizing $s$ gives $n\le2u\lambda_m+O(1)$. Conversely choose an optimizing $\theta$ for (2). For positive square-free $d>1$ appearing among $k<K$, choose an integer $b$ so that $\sqrt d(b+\theta)\bmod1$ is within $\epsilon_K$ of $\theta\bmod1$, simultaneously. The same torus argument gives such a $b$ in every interval of a sufficiently large constant length. Take $b=n/(2\lambda_m)+O_K(1)$, choosing the constant offset on the upper side as large as necessary. Let $h$ be the nearest integer to $(b+\theta)^2$. For square $k=s^2$ we have $s\|s\sqrt h\|\ge\lambda_m-O_K(1/n)$. For $k=ds^2,d>1$, we have $s\sqrt d\|s\sqrt{dh}\|\ge\sqrt d(\lambda_m-s^2\epsilon_K-O_K(1/n))>\lambda_m$, with $\epsilon_K$ sufficiently small. All square gaps have margin $n$, proving (2).

For $m=2$ the maximum of $\min(\theta,2\|2\theta\|)$ is $2/5$. For the limiting value put $a=(3-\sqrt5)/2$, $a'=(3+\sqrt5)/2$. The nonzero integer $(p-qa)(p-qa')$, with $p$ nearest to $qa$, gives $q\|qa\|\ge1/(\sqrt5+1/(2q))>a$ for $q\ge2$, while $q=1$ gives equality. The upper approximants $1/2,2/5,5/13,13/34,\ldots$ decrease to $a$. Consecutive numerators and denominators each satisfy $w_{j+2}=3w_{j+1}-w_j$, which proves the limit from the characteristic roots, consecutive determinant one, and denominator ratio at least $5/2$. Open intervals of radius $a/q^2$ about these approximants overlap consecutively because $a(q'/q+q/q')>1$. They cover $\{a<\theta\le1/2\}$. Thus any $\theta>a$ has $q\|q\theta\|<a$ at some finite $q$. Compactness of the nested optimizing superlevel sets implies $\lambda_m\downarrow a$.

For the exact finite list, write $p=q_{j-1}$, $q=q_j$, $\lambda=p/q$. The recursion gives $p^2-3pq+q^2=-1$, hence $p^2\equiv-1\bmod q$ and $0<\lambda-a=1/[q^2(a'-\lambda)]<1/(2q^2)$. For every $s<q$, let $v=q\|s\lambda\|$. If $sv<p$, we may first replace $s$ by $\min(s,q-s)$ and then exchange $s,v$, since $q\|v\lambda\|=s$ for this reduced $s$. Thus it suffices to consider $s^2<p$. At $s=1$ the product is $p$. For $s\ge2$, $q\ge34$, the preceding norm bound gives
\[
 s\|s\lambda\|\ \ge\ \frac1{\sqrt5+1/4}-\frac1{4q}
 >\frac{13}{34}\ \ge\ \lambda .
\]
The last upper approximants decrease to $a$. For $q=2,5,13$, direct evaluation for $s^2<p$ gives the same lower bound $s\|s\lambda\|\ge\lambda$. Thus the single rational phase $\lambda$ is admissible for every $m<q$. If $m\ge p$ and $\theta>\lambda$, repeat the overlapping-interval argument above using radius $\lambda/Q^2$ at the preceding upper approximants of denominators $Q\le p$. The final left endpoint is exactly $\lambda$ because successive approximants differ by $1/(pq)$ and $\lambda/p^2=1/(pq)$. Consequently some denominator $Q\le m$ has $Q\|Q\theta\|<\lambda$. For $j=1$ the upper bound follows directly from $\theta\le1/2$. This proves the claimed finite formula.

## Genuine near-extremal obstructions for every pair of windows

For each fixed $K$, put $w=\log n/\log\log n$. There is a constant $c>0$ such that for every sufficiently large $n$ and every $K$ preassigned full-interval maxima $E_i\subset I_n$, one can choose legal $A_i\subset I_n$ with
\[
 |A_i\triangle E_i|\ll_K D(n)e^{-cw}.
\]
For each distinct $i,j$, every $d$ with $|d|<n-g$ occurs in $A_j-A_i$, and every integer from $g$ to $2n-2-g$ occurs in $A_i+A_j$, where $g=\lceil ne^{-cw}\rceil$. Each named target has at least $e^{cw}$ representations using disjoint physical endpoints on its two labeled shores. In particular, any layout permitting fewer than $e^{cw}$ deletions in total must be universal for width $n-g$, even if its order and any individual reflections were chosen after seeing all templates. Indeed a square within $n-g-1$ of a pair of starts gives that many disjoint cross edges. For a reflected shore the required difference becomes a sum centred at $n-1$. Consequently the same leading constants (1) and (2) are necessary for these concrete near-extrema.

We plant the two rows in different sets. Square edges between them during planting place no restriction on either set. [Single-set row construction](complete-nonsquare-differences.md)

Take two disjoint groups of $\lfloor w/1000\rfloor$ small odd primes, for example the first $2\lfloor w/1000\rfloor$ such primes, with products $Q_1,Q_2\le n^{1/50}$ for large $n$, by the elementary $j$-th prime bound $O(j\log(2j))$. Modulo $Q_i$ the union of square and negative-square residues, including zero, has relative size at most $\rho=2(2/3)^{\lfloor w/1000\rfloor}\le e^{-c_0w}$. Multiply each $Q_i$ by a distinct prime to obtain coprime square-free moduli $m_i\in(\sqrt n,8\sqrt n)$. Bertrand's theorem in two successive disjoint dyadic intervals provides a choice avoiding the other prime. A full residue row modulo $m_i$ is legal since its least positive square multiple is $m_i^2>n$.

Choose $0<\delta<c_0/12$. For each pair of shores and each requested operation of sum or difference, do $T=\lceil e^{4\delta w}\rceil$ trials. In a trial choose one independent uniform row of each modulus and assign one to each of the two shores. On either shore delete from the *new* row any point at square or zero distance from any previously kept point there. The successive sets of kept points are disjoint and their union on each shore remains legal. For a target with unrestricted representation length $\ell\ge g=\lceil ne^{-\delta w}\rceil$, the possible first endpoints form one interval, and the second endpoint is a translate or reflected translate of the first. Every earlier row forbids at most $2\rho\ell$ choices on each involved shore, since each full period $Q_i$ forbids at most $\rho Q_i$ residues and $\ell\ge Q_i$. There are $O_K(T)$ earlier rows. At least $\ell/2$ candidate positions survive, conditional on every history. Distinct candidates give distinct pairs of residues modulo $m_1,m_2$ because $m_1m_2>n$. Each trial thus succeeds for the given target with conditional probability at least $g/(128n)$. Every additional success gives fresh endpoints on both shores. Writing $X$ for the target's success count gives $\mathbb E[2^{-X}]\le (1-g/(256n))^T$. Therefore $X\ge e^{2\delta w}$ for all $O_K(n)$ targets with probability $1-o(1)$.

Finally delete from each prescribed $E_i$ the points at square or zero distance from planted points on its own shore. Each original point is hit by each raw row with probability at most $\rho$, as its phase modulo $Q_i$ is uniform without conditioning. Markov's inequality bounds the combined loss by $O_K(T\rho D(n))$ with probability at least $3/4$. The total number planted is $O_K(T\sqrt n)$, which is absorbed using $D(n)\gg n^{0.7}$, for example from the elementary ten-digit construction in base 25. Take a common successful outcome, and set $c=\delta$ if necessary. For the edited sets this proves near-maximality. The positive layout works for the unedited sets themselves. At quadratic span, retaining a fixed number of copies still leaves the Ruzsa exponent limit undecided.

### A polynomial lower bound on the required number of deletions

If only $o(D(n))$ edits per preassigned extremal are required, the unavoidable repair at every violating layout can be increased to
\[
                          D(n)n^{-1/2-o(1)}.                            \tag{4}
\]
Here a violating layout fails universality for width $n-g$, where $g=\lceil n\exp(-\sqrt{\log n})\rceil$. This is a second choice of perturbed templates. In particular (4) exceeds $n^{0.2580764-o(1)}$ using the project’s all-scale lower bound. [Uniform amplification](nested-interval-amplification.md)

Put $M=D(n)$ and $H=\exp(\sqrt{\log n})$. Let $Q$ be the product of the odd primes other than 5 up to $\sqrt{\log n}$. Then $Q=n^{o(1)}$ and the relative size of signed square residues modulo $Q$, including zero, is $o(1)$. Set $Z=(5Q)^2$, $l=\lfloor g/(2Z)\rfloor$ and $W=\lfloor Ml/(2n)\rfloor$. Partitioning $I_n$ into $\lceil n/l\rceil$ pieces gives $D(l)\ge W$. We have $W=Mn^{-o(1)}$ and $W=o(M)$.

On each shore put $W$ points in each of $[0,g)$ and $[n-g,n)$ by translating $Z$ times a legal set of width $l$. Both origins can be chosen equal to a freely specified $s\bmod Q$, with residues 0 and 2 modulo 5 respectively. The first $5Q$ positions of each end suffice for the origins, since $Zl\le g/2$. The two groups are internally legal and avoid each other modulo 5. Averaging $s$ on each shore allows removal of $o(M)$ points from its prescribed maximum to make the remaining points compatible with both anchor groups. Each resulting preliminary shore is legal and differs from its initial maximum in $o(M)$ places.

Mark positions independently on all shores with probability $\pi=1/(H\sqrt n)$. Keep the marks having no marked square neighbour on their shore, delete every preliminary point having a marked square neighbour there, and take the union. Previously occupied positions may themselves be marked. This gives legal sets. Every preliminary point has probability at most $2\pi\sqrt n$ of deletion. The expected total number of marks is $K\pi n=o(M)$. Markov's inequality simultaneously gives $o(M)$ edits and at least $W/2$ surviving original anchors in every end group with probability $1-o(1)$.

Fix two distinct shores and reveal only the marks on the first. Whenever its two end groups retain at least $W/2$ anchors, each target $|d|<n-g$ maps all surviving anchors of the appropriate end to $Y\subset I_n$ on the second shore by $x\mapsto x+d$. Choose the left end for $d\ge0$. For a sum $g\le s\le 2n-2-g$ use $x\mapsto s-x$, taking the left end for $s\le n-1$. The set $Y$ is legal and $|Y|\ge W/2$. On the second shore first expose the marks outside $Y$. A position $z$ there has at most $b=\lceil2\sqrt n\rceil$ neighbours in $Y$. Write $w_z$ for their number and $V=\sum_z w_z{\bf1}_{z\text{ marked}}$, so $\mathbb EV\le2\pi\sqrt n\,|Y|$. Convexity gives $2^{w_z/b}-1\le w_z/b$, hence $\mathbb E2^{V/b}\le\exp(\mathbb EV/b)$. Except with probability $\exp[-\Omega(|Y|/\sqrt n)]$, these outside marks spoil at most $|Y|/2$ candidates. The remaining candidates have independent marks and cannot block each other because $Y$ is legal. Except with probability $\exp[-\Omega(\pi |Y|)]$, at least $\pi |Y|/4$ become kept marks. These are disjoint witnesses to the target against the first shore's surviving anchors.

The estimate holds after fixing **only** the first shore. Sum it over all $O_K(n)$ named targets and ordered pairs for which that shore passed its anchor check, then intersect with the event that all shores passed and the total edits were $o(M)$. Both error exponents dominate $\log n$ since $M\gg n^{0.7}$. The number of disjoint witnesses to each target is $\gg\pi W=Mn^{-1/2-o(1)}$. The square-gap argument above now gives (4). The construction leaves open whether some unchanged system of actual maxima can always be packed at smaller span.

The [finite checker](../../work/check_prescribed_window_packing.py) computes the rational values in (2), checks the radical-phase constraints in the integer coordinate and tests integer layouts directly against all actual squares.
