# Aligned and split roots across several square quotients

Write $D(N)$ for the square-difference-free capacity of $I_N=[0,N)\cap\mathbb Z$. Fix a square-difference-free $A\subset I_N$ of size $S$ and a positive difference $d=y-x$ of two of its old labels. For an integer $q$, a near-square witness in the $q$ quotient means
\[
 q^2\mid d,\qquad \left|\frac{d}{q^2}-r_q^2\right|<H_q,
 \qquad R_q=qr_q>0.
\]
The physical residual bound is $|d-R_q^2|<q^2H_q$. For coprime $q_i$ write $Q=\prod_iq_i$. The [near-square transport estimate](near-square-pair-transport-across-square-quotients.md) can be applied directly to this product. Its residual halfwidth in the product quotient for a common physical root is $\min_i(q_i^2 H_{q_i})/Q^2$. This scaling is necessary: if the roots agree, both $d$ and their square are multiples of $Q^2$, and the common physical residual is a nonzero multiple of $Q^2$. Here we use that $A$ has no square difference.

## Four true marginals whose long-pair intersection is empty

Let $b=\limsup\log D(N)/\log N>3/4$ and take peak scales with $S=D(N)=N^{b+o(1)}$. Let $A$ be any unmodified exact extremizer at these scales. Take four distinct primes $p_i\asymp N^{1/16}$ and use the same quotient parameters
\[
             H=\lfloor N^{1/3}\rfloor,\qquad K=\lfloor N^{13/16}\rfloor.
\]
For each individual prime, the transport estimate gives $\gg H S^2/(p_i\sqrt N)$ **distinct actual long pairs** at physical distance $d\gg N^{15/16}$ and within quotient halfwidth $H$ of a square. To check its hypotheses, the quotient has length $L\asymp N^{7/8}$, and $D(5K+1)\le N^{13b/16+o(1)}=o(S/p_i^2)$. Also $H^{3/2}/D(H)\ge N^{1/2-b/3-o(1)}\gg N/S$, and $H=o(\sqrt K)$ gives distinct pairs. The roots counted there satisfy $r_q\ge\sqrt K$, so a common lower bound on the physical distances, with one absolute constant, holds for all four marginals.

Nevertheless no old pair in this long range belongs to all four marginals. All physical residuals are $O(N^{11/24})=o(N^{15/32})$, which is smaller than the separation between any two successive squares near such a distance. Thus any four witnesses would have the same physical root and consequently a nonzero physical residual divisible by $Q^2\asymp N^{1/2}$. This is impossible since $N^{11/24}=o(Q^2)$. The joint impossibility applies to any square-difference-free host, while the genuine marginal lower bounds use the peak hypothesis. [Lean proof for a short band and a common square divisor](../../MathlibResearch/ExteriorSquareBands.lean#L28)

## A CRT upper bound allowing genuinely different physical roots

Let $p_1,p_2,p_3$ be distinct odd primes in $[P,2P]$ and $Q=p_1p_2p_3$. Consider integer distances $d\in[X,2X]$ with $Q^2\mid d$, $d$ nonsquare, and physical positive roots $R_i$ such that $p_i\mid R_i$ and $|d-R_i^2|\le W$ for every $i$. Assume $W<X/2$, $W<Q^2$, and put $J=\lfloor W/\sqrt{X-W}\rfloor<P$. Then the number of distinct such distances is at most a constant times
\[
 (J+1)^2\left(1+\frac{W}{P^4}\right)
         \left(1+\frac{\sqrt X}{P^5}\right).                 \tag{1}
\]
The aligned signature is already excluded. Any remaining triple of roots has at least one singleton root, so relabel so that $R=R_1$ differs from each of $R_2,R_3$. Write $R_i=R+e_i$. Subtracting the squared roots shows that $|e_i|\le W/\sqrt{X-W}$, and $e_2,e_3$ are nonzero. Their ordered values give $O((J+1)^2)$ possibilities. For each choice, the three root residue constraints give one class $R=R_0+Qz$ modulo $Q$.

Write $u=d-R^2$. The conditions $Q^2\mid d$ and $p_1\mid R$ force $u\equiv0\pmod{p_1^2}$. At the other two primes $u\equiv -R_0^2\pmod{p_i}$. Thus there are $O(1+W/(p_1^2p_2p_3))$ possibilities for $u$. For any one of them the congruence $R^2+u\equiv0\pmod{p_i^2}$, for $i=2,3$, becomes
\[
 (R_0^2+u)/p_i + 2R_0(Q/p_i)z\equiv0\pmod{p_i}.
\]
The coefficient of $z$ is a unit since $R_0\equiv-e_i\not\equiv0\pmod{p_i}$ and the primes are odd. Hence $z$ lies in one class modulo $p_2p_3$. The roots $R$ range in an interval of length $O(\sqrt X)$, so there are at most $O(1+\sqrt X/(Qp_2p_3))$ choices of $R$. Each $(R,u)$ determines one physical distance. These estimates prove (1).

For a power-scale example take $P=N^{17/200}$, $H=N^{1/3}$, $X=N/2$ and $W=4P^2H$. This includes the three actual quotient windows with $H_{p_i}=H$. Here $W$ is larger than the usual square gap, still $W<Q^2$, and $J<P$. The three factors in (1) give $O(N^{49/200})$ admissible distances. On any square-difference-free host each distance has at most $S$ ordered increasing pairs. In particular, using the lower bound $b>0.758$ from the [certified whole-scale construction](nested-interval-amplification.md), the number of macroscopic old pairs in the joint three-prime event is
\[
 O(SN^{49/200})=o(S^2/Q^2),
\]
since $S^2/Q^2\asymp S^2N^{-102/200}$ and $b>151/200$. The comparison is to the order of the total pair count guaranteed over all $Q$-fibres by Cauchy--Schwarz. It does not require or assert that macroscopically long pairs alone reach that total in the joint fibres.

The positive product-quotient transport estimate and the two upper results concern different residual widths. Using the unchanged marginal halfwidth when switching to a product modulus can claim an intersection that is actually empty. The three-prime count shows scarcity even in a width regime with room for split roots. Neither estimate compares the two growth exponents.

The [integer checker](../../work/check_aligned_and_split_quotient_roots.py) verifies the residue lifting and also tests real legal differences allowing both three distinct roots and a repeated root with a singleton. The finite examples use legal two-point sets and no finite extremal-capacity claim.
