# Endpoint squareclass menus on real peak sets

For a positive integer $d$, let $[d]$ denote its squareclass, represented by its positive squarefree kernel. Multiplication of classes includes removing square factors. Consider any $A\subset I_N=[0,N)$ of size $S$, and assign to each $x\in A$ an arbitrary finite menu $\mathcal L_x$ of positive rational squareclasses. A pair $x,y$ is calibrated if
$$
              [|x-y|]=uv\quad\text{for some }u\in\mathcal L_x,\ v\in\mathcal L_y.     \tag{1}
$$
This models a multiplicative adjustment of the squareclass of a gap by two endpoint labels. The labels can be chosen after seeing the full set and can have arbitrary height. The following bound is on actual integer differences, including when $A$ is any unrestricted extremizer attaining $D(N)$.

## Uniform real integer bound for a prescribed product of two gaps

For fixed distinct $x,z\in I_N$ and any positive squarefree $s$, the number of integers $y\in I_N\setminus\{x,z\}$ with
$$
                        [\,|(y-x)(y-z)|\,]=s
$$
is at most $C\tau(|z-x|^2)\log(2N)$ for an absolute constant $C$. To see this, put $d=z-x>0$ after ordering the anchors, write $n=y-x$, and fix the sign $\sigma$ in $n(n-d)=\sigma s u^2$. Then
$$
                          (2n-d)^2-\sigma s(2u)^2=d^2.            \tag{2}
$$
If $\sigma s=1$, (2) factors over the integers and a signed divisor of $d^2$ determines a solution. Otherwise its solutions give algebraic integers $2n-d+2u\sqrt{\sigma s}$ of norm $d^2$ in a quadratic field. The number of ideals of norm $d^2$ is at most $\tau(d^2)$ by unique factorization of ideals and the splitting possibilities at a rational prime. Generators of each principal ideal differ by units. In an imaginary quadratic field there are at most six units. In the real quadratic case both embeddings have absolute values $O(N)$, because $|n|,|n-d|<N$. The nonzero norm puts the first embedding's absolute value above $(CN)^{-1}$. Distinct absolute values of the same ideal's generators in that range are multiplicatively separated by the golden ratio or more. Indeed a positive unit greater than one has integral trace $u+u^{-1}$ or $u-u^{-1}$ according to its norm, which gives this uniform separation. Thus there are $O(\log(2N))$ generators per ideal in range. The bound is uniform even when $s$ varies with the two anchors. [Quadratic ideal and unit background](https://www.maths.dur.ac.uk/users/jack.g.shotton/Teaching/number-theory/notes.html)

The logarithm in this pointwise counting mechanism can occur even when each resulting triple is a genuine square-difference-free set. Fix anchors 0 and 3. Write $(1+\sqrt2)^j=a_j+b_j\sqrt2$ and $A_j=a_j^2+2b_j^2$. Then $y_j=3(A_j+1)/2$ is an integer and $[y_j(y_j-3)]=2$. The numbers $(A_j+1)/2$ and $(A_j-1)/2$ are $a_j^2$ and $2b_j^2$ in some order because $a_j^2-2b_j^2=(-1)^j$. Thus both gaps from $y_j$ have nonsquare kernel 3 or 6, and the anchor gap 3 is also nonsquare. There are $\gg\log N$ such witnesses below $N$. The separate triples are not asserted to be jointly compatible.

## Calibrated pair capacity, with nonuniform and shared menus

Put
$$
        L=\sum_{x\in A}|\mathcal L_x|,\quad
        P=\sum_{\{x,z\}\subset A}|\mathcal L_x\mathcal L_z|,\quad
        B_N=C\log(2N)\max_{1\le d<N}\tau(d^2).
$$
For $N=1$ there are no pairs. The number $E$ of calibrated pairs satisfies
$$
                          E\ll L+\sqrt{L P B_N}.                 \tag{3}
$$
Choose one witness $(u,v)$ per edge of (1). At vertex $y$, group the incident edges by their chosen label at $y$. If the group sizes are $d_{y,v}$, then $\sum_{y,v}d_{y,v}=2E$. By Cauchy–Schwarz, the total number of unordered two-edge wedges with the same chosen centre label is at least $2E^2/L-E$ when $L>0$. For a fixed pair of other endpoints $x,z$, that common centre label cancels in the product of the two gap classes. Thus every counted centre $y$ satisfies $[|(y-x)(y-z)|]\in\mathcal L_x\mathcal L_z$. Because all witnesses were fixed, each such $y$ contributes at most one wedge to this pair. Apply the bound from (2) for each *distinct product*, sum over pairs and solve the quadratic inequality for $E$. If $L=0$, then $E=0$.

In particular, if each menu has size at most $K\ge1$, then
$$
                        E\ll K S+K^{3/2}\sqrt{B_N}\,S^{3/2} .     \tag{4}
$$
If all menus lie in one common multiplicative squareclass subgroup of order $K$, the last coefficient can be improved from $K^{3/2}$ to $K$. The reason is that each product set then has at most $K$ classes. Since $B_N=N^{o(1)}$, a positive calibrated fraction of the pairs of any true exact peak would require $K\ge D(N)^{1/3-o(1)}$ in (4), and $K\ge D(N)^{1/2-o(1)}$ for the common-subgroup model. The bound permits adaptive choices of the endpoint labels on every edge. It is therefore an obstruction to amplifying an arbitrary peak while calibrating a positive fraction of its high gaps by subpolynomial endpoint squareclass menus. The restriction (1) is essential to the cancellation. The theorem does not address affine or more general phase changes whose arithmetic depends on the pair in other ways.

In the single-label case every such calibration graph on any actual $A$ has pairwise common-neighbour counts at most $B_N$. Thus the sparse graph conclusion also applies without a prescribed peak, or after restricting to any actual large subset of one. This is genuinely different from limiting how many squarefree kernels can be handled at a single fixed centre. [Anchored square-part bounds](square-parts-and-dilations.md)

The integer verifier checked 124,992 signed norm identities and 15 genuine Pell witness triples. It also checked 420 arbitrary or common-subgroup menus on seven complete-interval exact hosts, comprising 17,600 calibrated pairs and 34,274 same-label wedges. [Verifier](../../work/check_endpoint_squareclass_menus.py)
