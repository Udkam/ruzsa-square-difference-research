# A three-quarter threshold for increasing corners under square projections

For \(C\subset[1,N]^2\cap\mathbb Z^2\) write \(X,Y\) for its two coordinate projections. Suppose that for every \(1\le U,V\le\sqrt N\) with \((U,V)=1\), the image
\[
                   \{U^2 x+V^2 y:(x,y)\in C\}
\]
has no positive square difference. Then
\[
                   |C|\le (|X|+|Y|)\,N^{3/4+o(1)}.                    \tag{1}
\]
In fact it is enough that at each corner \((x_2,y_1)\in C\), none of these projections sends the points \((x_1,y_1),(x_2,y_2)\in C\), \(x_1<x_2,\ y_1<y_2\), to a pair at positive square distance. No assumption on the one-dimensional rows and columns is needed even for this version.

In particular if \(X,Y\) are square-difference-free the increasing-corner bound is \(2D(N)N^{3/4+o(1)}\). Since the known uniform lower exponent for \(D\) exceeds \(3/4\), the bound is polynomially smaller than \(D(N)^2\) at every sufficiently large scale. Without restrictions on \(X,Y\) the bound is \(2N^{7/4+o(1)}\). The [peak theorem](mutual-quadratic-residues-and-square-grid-projections.md) counts many distinct pairs and projections at a peak. Here we extend the existence argument to arbitrary scales and give a multiplicity estimate below.

**If decreasing pairs are also forbidden**, there is a simpler bound \(O(\sqrt N D(N))\). By the \((1,1)\) projection there are at most \(D(2N)\le2D(N)\) occupied lines of constant \(x+y\). Two points on one line separated horizontally by \(2\le d<\lfloor\sqrt N\rfloor\) give a square difference
\[
              d((d+1)^2-(d-1)^2)=4d^2 .
\]
Removing a common coefficient factor preserves the square. Gap \(d=1\) is handled by \((5,3)\) for \(N\ge25\). Hence there are \(O(\sqrt N)\) points per line. This argument does not apply to the hypothesis about increasing corners alone. Conversely, prescribing just \((1,1)\) cannot imply (1). Take a square-difference-free set \(A\subset[\lceil N/2\rceil,N]\) of size \(N^{3/4+\Omega(1)}\) and take all grid points with \(x+y\in A\). There are \(\gg N|A|\) points and every projected difference is safe. See [Krachun's lower bound](https://arxiv.org/abs/2608.01325) for the exponent.

## Unequal sizes in the mutual residue lemma

Use the independent-law lemma of the peak theorem with two scales \(L_1,L_2\in[N^\nu,N]\) for any fixed \(\nu>0\). Each of the two laws satisfies the hypotheses there at its own scale with the same \(s>3/4\) and \(c>0\). For instance \(e\) lies in \([L_1^{1-o(1)},L_1]\), is squarefree, is \(1\bmod4\), has primes above \(L_1^c\), maximum atom \(\le L_1^{-s+o(1)}\), and \(\Pr[d\mid e]\le L_1^{o(1)}d^{-(2s-1)}\). Then the same positive lower bound for the mutual residue probability holds.

As before condition on prime counts and their ordered residues modulo 4. The common-prime error is power-small also at these scales. Each nonconstant test becomes \((f_2/e_1)(e_2/f_1)\) up to a fixed sign. Work in dyadic size boxes with the original subprobabilities. Interchange the two laws to have \(L=L_1\ge L_2=L^z,\ \nu\le z\le1\). Complement both sets of selected primes if necessary so, writing sizes of \(e_1,f_1\) as \(L^x,L^y\), we have
\[
           0\le x\le1/2+o(1),\qquad 0\le y\le z+o(1).
\]
Use actual dyadic lower bounds for the sizes, with the class \(1\) isolated. Positive \(x,y\) are bounded away from zero in terms of \(c,\nu\). The exponents of \(e_2,f_2\) are at most \(1-x,z-y\). In all estimates any fixed-order powers of such boxes and dyadic constants cost \(L^{o(1)}\). Write \(\sigma=2s-1\).

We describe the three moment bounds. In taking powers of a character polynomial, one retains tuples with pairwise coprime full contributing labels on the powered side. The pointwise error is power-small by the marginal bounds on each large prime, as in the peak theorem. In a marginal polynomial one may instead discard collisions of just the selected divisors. Coefficients after multiplication have squared norm bounded by a constant times the original squared norm raised to the power \(k\), since the product or pair of products allows boundedly many assignments of primes to the \(k\) variables. All orders below are bounded in terms of \(c,\nu\). Bounds for a \(2k\)-th moment with a negative exponent and a power-small error imply a power saving in the mean by Hölder.

1. Suppose \(y>0\) and \(y\le1-2x\). For fixed \(e_1\) average over \(f_2\) with weight \((f_2/e_1)\) and retain \(f_1\) as label. Its squared norm is at most \(L^{-\sigma y+o(1)}\). Apply the small selected divisor argument of the peak theorem with \(k=\lceil1/(2y)\rceil\). The two exponents controlling the moment over \(e\) are
   \[
             1-s-\sigma ky,\qquad x-s+(1-\sigma)ky .
   \]
   Both are nonpositive at \(s=3/4\), since \(1/2\le ky\le1/2+y\le3/2-2x\). Both gain a uniform power for \(s>3/4\).

2. Suppose \(y>0\) and \(y>1-2x\). Choose \(k=\lceil1/(3z)\rceil\), so \(1/3\le t=kz\le1\). At fixed \(e_1,e_2\) raise the **full** average over \(f_1,f_2\) to this power. The two products of labels have sizes at most \(O_k(L^{ky})\) and \(O_k(L^{k(z-y)})\). Their coefficient array has squared norm \(\le L^{-skz+o(1)}\) by the atom bound on \(f\). Apply the tensor product of two Heath-Brown quadratic large sieves and multiply by the maximum \(e\)-atom. The moment exponent is at most
   \[
   \begin{aligned}
     &\max(1-x,ky)+\max(x,t-ky)-s(1+t)\\
     &\hspace{10pt}=\max(1,t,x+ky,1+t-x-ky)-s(1+t).
   \end{aligned}
   \]
   Here \(x+ky\ge1/2\) and \(x+ky\le1/2+t+o(1)\). Each entry of the last maximum is at most \(3(1+t)/4+o(1)\). This again saves a power.

3. If \(y=0\), then \(x>0\) and the test is just \((f/e_1)\). The marginal of \(e_1\) has maximum atom \(\le L^{-\sigma x+o(1)}\) and the other law has maximum atom \(\le L^{-sz+o(1)}\). If \(x\le z\), power the marginal \(k=\lceil z/(2x)\rceil\) times. The moment exponent is \(\max(kx,z)-\sigma kx-sz\), negative with uniform margin since \(1/2\le kx/z\le3/2\). If \(x>z\), power the \(f\)-law \(k=\lceil x/z\rceil\) times. The exponent \(\max(x,kz)-\sigma x-skz\) is likewise negative as \(1\le kz/x\le2\). Both estimates use the single quadratic large sieve and the opposite maximum atom.

After summation over size boxes, only the full and empty terms remain in the limit. This proves the unequal-scale lemma.

## Finding useful neighbours at almost every coordinate

Fix \(3/4<s<t<1\). For every \(S\subset[1,N]\cap\mathbb Z\) of size at least \(N^t\), maximize \(|S\cap J|/l^s\) over all square-step progressions \(J\) of length \(l\le N\). The maximum is at least \(N^{t-s}\) and at most \(l^{1-s}\), so
\[
                        l\ge N^{(t-s)/(1-s)} .
\]
After dividing by the square step \(j^2\), the \(M\) occupied positions in \([1,l]\) obey the normalized square-step cap \((l'/l)^s\) on shorter progressions, by maximality. Also \(M\ge l^s\).

Apply the capped-set stage of [the sector sieve](sector-square-tests-on-rough-squarefree-cores.md) just with the prime 2. Its proof uses only the progression cap and size. The fixed parameters can be chosen with \(3/4<s_0<s,\ \Theta=3\pi/8\). We get \(\ge M^2 l^{-o(1)}\) increasing pairs with divided difference \(v^2 e\), \(v\le l^{o(1)}\), and \(e\) satisfying the support conditions of the unequal-scale lemma at scale \(l\). All losses here are uniform, since the capped-set proof gives bounds for each fixed loss exponent. Take one common function \(\eta(l)\to0\) bounding these exponents from above.

Some point has at least \(M l^{-\eta(l)}\) such neighbours to its left. At that point the uniform law on these neighbours induces a law of \(e\) satisfying the unequal-scale lemma. Indeed a fixed \(e\) costs at most \(l^{\eta(l)}\) choices of \(v\). Divisibility by \(d\) requires the divided difference to be a multiple of \(d\). For \(d\le\sqrt l\) split into \(d\) classes modulo \(d^2\) and use the cap. For \(d>\sqrt l\) count at most \(l/d\) nonzero left shifts. Both arguments give a probability at most \(O(l^{\eta(l)}d^{1-2s})\). In original coordinates the difference is \((jv)^2e\), with the same \(e\).

Call a point usable on the left if such a law on its left neighbours exists, at any scale \(l\in[N^{(t-s)/(1-s)},N]\), with the above uniform bounds and a single common \(j\) in differences \((jv)^2e\), \(v\le l^{\eta(l)}\). This property persists when adding points. Thus in **any** set in the interval fewer than \(N^t\) points are unusable on the left, by applying the argument to those points alone. The identical bound holds separately on the right.

## Combining two scales at one corner

At most \(|Y|N^t\) points of \(C\) are unusable on the left in their own row. At most \(|X|N^t\) are unusable upwards in their own column. If any corner survives, sample a left and an upper neighbour independently from its two laws. Their original gaps \(d=w_1^2e,\ h=w_2^2f\) are at most \(N\), regardless of how large the extracted square steps are. The unequal-scale lemma gives coprime mutually square residues. Holzer's theorem as used in the peak theorem gives
\[
 U^2d+V^2h=R^2,\qquad 1\le U\le\sqrt h,\quad1\le V\le\sqrt d.
\]
Remove any common factor of \(U,V\). This contradicts the hypothesis. Let \(t\) approach \(3/4\) through fixed constants to prove (1).

## Number of different failing projections at a corner

Fix \(3/4<t<1\). In an arbitrary grid set \(C\), apart from at most \((|X|+|Y|)N^t\) corners, each corner admits at least \(N^{2t-3/2-o(1)}\) different primitive projections exhibiting an increasing-pair conflict there.

For fixed \(3/4<s<t\), let the two usable laws have scales \(L_1\ge L_2\), interchanging coordinates for counting if needed. Pigeonhole on their two small factors \(v\) to retain probability mass at least \(L_1^{-o(1)}\) among conic-soluble pairs. This fixes both original multipliers \(w_i=j_i v_i\). Continue using the unconditional laws to bound the probability cost of each primitive conic solution ratio \(u:v\) with \(u\le\sqrt{L_2},v\le\sqrt{L_1}\). The original ratio \(w_2u:w_1v\) is injective in \(u:v\).

Write \(H=\max(u/\sqrt{L_2},v/\sqrt{L_1})\). If the first term attains the maximum, fix \(f\) and solve \(r^2\equiv f v^2\bmod u^2\). Squarefreeness and coprimality give at most \(4^{\omega(u)}\) roots, and \(r\le\sqrt{2L_1L_2}H\). Each root in the range specifies \(e\), so the cost is at most \(L_1^{-s+o(1)}(1+H^{-1}\sqrt{L_1/L_2})\). In the other case it is at most \(L_1^{o(1)}L_2^{-s}(1+H^{-1}\sqrt{L_2/L_1})\). Since the count at \(H\le h\) is at most \(h^2\sqrt{L_1L_2}\), any \(J\) projections have \(\sum H^{-1}\ll\sqrt J(L_1L_2)^{1/4}\) by ordering by height. Both costs summed over them are bounded by
\[
              L_1^{o(1)}(J L_2^{-s}+\sqrt J L_2^{1/2-s}).
\]
Here \(s>3/4\) absorbs the scale imbalance. Thus \(J\ge L_2^{2s-1-o(1)}\ge N^{(2s-1)(t-s)/(1-s)-o(1)}\). Let \(s\downarrow3/4\) sufficiently slowly, with \(t\) fixed, to get the stated bound.

This controls a common template required to work for all the indicated projections. A construction allowed to choose just one projection, or to change its retained set with the projection, is outside this argument. The original growth exponent remains undetermined.
