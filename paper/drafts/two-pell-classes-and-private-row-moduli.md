# Two protected Pell classes and private row moduli

Let \(D(U)\) denote the maximal size of a square-difference-free subset of \(I_U=[0,U)\cap\mathbb Z\). The first result combines two high squareclasses at a single ordinary integer slope without modifying the low rows. The second limits a certificate that combines safe high classes with congruences chosen separately for each row.

## Two classes can share an ordinary integer slope

Fix different positive squarefree integers \(s_1,s_2>1\). There are infinitely many positive integers \(m\), with successive ratios bounded in terms of \(s_1,s_2\), for which
\[
                    r_i^2-s_im=1,\qquad i=1,2                         \tag{1}
\]
has positive integer solutions. To see this, start at \(X=s_2,Y=1\) in
\[
             X^2-s_1s_2Y^2=s_2(s_2-s_1).
\]
The radicand is nonsquare. Multiply \(X+Y\sqrt{s_1s_2}\) by successive powers of a positive Pell unit of norm one, chosen congruent to 1 in the ring modulo \(s_1s_2\). Such a power exists because the unit has finite order in that finite quotient. The congruences ensure \(X/s_2\equiv1\pmod {s_1}\) and \(Y\equiv1\pmod{s_2}\). The norm now gives (1) with \(r_1=X/s_2\), \(r_2=Y\). The positive solutions grow geometrically, so the same holds for their associated \(m\).

Consider full identical low rows \(A\subset I_U\) at centres \(mb\), with \(A\) itself square-difference-free. If a high gap is \(h=s_it^2\), a cross difference is \((r_it)^2-t^2+d\), with \(|d|<U\). Whenever \(2r_it-1>U-1+t^2\), the only integer square it can equal is \((r_it)^2\), which would require the forbidden low difference \(d=t^2\). Taking \(m\asymp_{s_1,s_2} UL^2\) from (1), with \(L\to\infty\), therefore protects both bands \(4U/L^2\le h\le U\). The output width is \(U^{2+o(1)}\) when \(L=U^{o(1)}\) and the high label width is at most \(U\). This simultaneous protection uses an ordinary integer slope and thus does not require the two simultaneous square-slope units excluded in the [one-class square-slope construction](pell-protected-high-gap-bands.md).

Three different fixed squarefree classes cannot have indefinitely many ordinary slopes with fixed nonzero square corrections. In fact for \(r_i^2-s_i m=e_i^2\), eliminate \(m\) using the first equation. With \(X=s_1r_2\), \(Y=s_1r_3\), and \(Z=r_1\), the two new equations have coefficients \(s_1s_2,s_1s_3\) and nonzero right sides \(s_1(s_1e_2^2-s_2e_1^2),s_1(s_1e_3^2-s_3e_1^2)\). The determinant condition on these right sides and coefficients is nonzero, since distinct squarefree coefficients cannot have equal ratios to nonzero squares. Bennett's bound for simultaneous Pell equations applies. In particular it gives finitely many slopes for fixed corrections, and only \(U^{o(1)}\) candidates for three fixed classes if all corrections are positive integers of size \(U^{o(1)}\). [Bennett, Theorem 1.2](https://personal.math.ubc.ca/~bennett/paper10.pdf#page=4)

## Private row moduli and the overlap graph

Let the high labels be distinct integers \(B\subset I_V\). A row consists of some actual square-difference-free low points \(A_b\subset I_U\) translated to any integer origin. Assign to each nonempty row an arbitrary positive modulus \(M_b\), and let \(R_b\subset\mathbb Z/M_b\mathbb Z\) be its set of actual physical residues. Let \(H\) be a graph on the retained rows. A pair of rows in \(H\) is permitted to use an integer safety argument outside the congruence certificate. For every pair of rows outside \(H\), assume every cross pair of retained points is certified nonsquare by some modulus dividing both row moduli. The certifying modulus may vary with the pair of points. In particular the result allows each row to choose its own primes and powers, and each cross pair to use a different common subcollection.

Put \(P=\operatorname{lcm}_b M_b\). The residues modulo \(P\) reducing into \(R_b\) form a set of relative size \(\mu_b=|R_b|/M_b\). If two such sets intersect, there are two actual retained points, one in each row, which are congruent modulo \(\gcd(M_b,M_c)\). Their difference is zero, hence square, modulo every shared certifying modulus. The row pair must therefore belong to \(H\). At any fixed residue modulo \(P\), the rows whose sets contain it form a clique of \(H\). Averaging proves
\[
                     \sum_b\frac{|R_b|}{M_b}\le\omega(H).              \tag{2}
\]
This bound has no dependence on the actual size of the common least common multiple.

For arbitrary residue sets, each row satisfies \(|A_b|\le (U+M_b)\mu_b\). Thus
\[
                  \sum_b\frac{|A_b|}{U+M_b}\le\omega(H).               \tag{3}
\]
An alternative is useful even for huge moduli if there are few occupied residues per row. Let \(\gamma>1/2\) be an exponent in the [uniform capacity amplification](nested-interval-amplification.md), and set \(\delta=2\gamma-1\in(0,1)\). When \(M_b\le\sqrt U\), split each occupied residue into \(M_b\) classes modulo \(M_b^2\), then divide by the square. This gives
\[
 |A_b|\ll D(U)|R_b|M_b^{-\delta}
          =D(U)|R_b|^{1-\delta}\mu_b^\delta.
\]
For \(M_b>\sqrt U\), ordinary occupancy gives \(|A_b|\le 2\sqrt U |R_b|\). Summing, applying Hölder and using (2),
\[
 \sum_b |A_b|\ll D(U)\left(\sum_b|R_b|\right)^{1-\delta}\omega(H)^\delta
                                 +\sqrt U\sum_b|R_b|.                 \tag{4}
\]
These are bounds for this certificate. Actual integer square edges can be absent even when no shared modulus certifies their absence.

## Using a menu of safe high classes

Suppose \(H\) permits exceptions only for gaps in a menu of \(K\) squarefree classes. Then
\[
                         \omega(H)\le 2+K^2V^{o(1)}.                  \tag{5}
\]
Fix two distinct high points of a clique. Every other point has distances of classes \(s,t\) in the menu to these two points. For fixed classes and fixed signs relative to the two points, its positive roots solve a sum or a difference of two weighted squares equal to the nonzero difference of the fixed points. Multiplying by one coefficient gives \(X^2\pm kY^2=n\), with \(k\) squarefree and \(n\ne0\) of polynomial size in \(V\). The indefinite case has \(V^{o(1)}\) solutions by the uniform primitive residue and norm-unit argument for [affine slope wedges](affine-slope-wedges-and-common-deletion.md#a-fixed-wedge-with-nonproportional-gaps-uses-few-coefficients). The definite case uses the same primitive residue count with \(-k\) in place of \(k\). Quotients of solutions in one class are integral of norm one in \(\mathbb Z[\sqrt{-k}]\), with at most four such units. Each solution gives at most one high point for the chosen signs. Summing over both classes and the signs gives (5).

For comparable \(U,V\), polynomially many retained high labels, and a subpower-size safe-class menu, equations (3)–(5) impose a power loss in either of two regimes. If each private modulus is at most \(U^{1+o(1)}\), the total retention is at most \(U^{1+o(1)}\) even with arbitrary occupied residue sets. For two near-optimal inputs this is a fixed power smaller than the untrimmed product. If instead each row occupies only a subpower number of residues, (4) gives a power loss relative to the product without a bound on modulus sizes. The result includes the two safe Pell classes of (1). It leaves open how to combine more numerous integer safety relations or how to replace this type of congruence certificate with direct control of all actual cross edges.

## Exact examples

For \((s_1,s_2)=(2,3)\), the unit \(5+2\sqrt6\) sends \(3+\sqrt6\) to \(27+11\sqrt6\). Thus \(m=40\), \(r_1=9\), and \(r_2=11\). The exact low and high seeds
\[
 A=\{0,2,5,8,10,13,15\}\subset I_{16},\qquad B=\{0,2,5,7\}\subset I_8
\]
have sizes \(D(16)=7\) and \(D(8)=4\). For their four high gaps \(2,3,5,7\), the only square offsets from \(40h\) within low difference range \([-15,15]\) are \(1,1,-4,9\), respectively. All four absolute values are squares, so the full 28-point output is legal. Only the first two gap classes are needed for the simultaneous Pell argument.

The same actual labels give a small mixed certificate when only gaps in classes 2 and 3 are exempt. Keep low labels \(\{0,15\}\), \(\{8,15\}\), \(\{2,8,13\}\), and \(\{10\}\) in rows \(0,2,5,7\), and use private moduli \(15,7,5,21\), respectively. The three nonexempt row pairs are protected modulo 5, 3, and 7, on pairs \((0,5),(0,7),(2,7)\) in that order. Their cylinder intersections are empty, while each of the three exempt row pairs has an intersection. The four cylinder masses sum to \(23/35\), and their overlap graph is exactly the three-edge path on the four rows.
