# Avoiding prescribed squareclass ratios in a two-coordinate projection

Let \(X=N_1N_2\), \(N_i\ge2\), and write \(\operatorname{sf}\) for the squarefree part of a positive integer. Prescribe any list of positive squarefree numbers, deleting duplicates and numbers exceeding \(X\). Let \(L\) be the larger of 1 and the remaining list size. There are distinct primes
\[
 s\asymp T\sqrt{N_2},\qquad t\asymp T\sqrt{N_1},\qquad T=L\log^{12}(2X),
\]
such that \(s^2x+t^2y\) injects the \(N_1\)-by-\(N_2\) grid into an interval of length \(O(XT^2)\). For all nonzero signed coordinate differences \(d,e\) with \(\operatorname{sf}(|de|)\) on the list, \(|s^2d+t^2e|\) is not a square. This label specifies the rational squareclass of \(|d/e|\). In particular one can prescribe ordered coprime squarefree numerator and denominator labels \(b,c\) by listing their products.

## Counting bad prime pairs

Take the primes between the indicated scales and twice those scales. Injectivity follows from coprimality and \(t^2>N_1,\ s^2>N_2\). Fix a listed \(r\). Write \(|d|=fbu^2,\ |e|=fcv^2\) with \(f,b,c\) squarefree pairwise coprime and \(bc=r\). Group by dyadic \(H\) with
\[
 H/2<\max(\sqrt b\,u/\sqrt{N_1},\sqrt c\,v/\sqrt{N_2})\le H .
\]
There are \(O(\log(2X))\) groups. A square would imply
\[
 n=|b(su)^2\pm c(tv)^2|=fz^2>0,\qquad f\le4/H^2,\quad n\ll T^2XH^2.
\]
The sum of \(\tau(n)\) over possible \(n\) is \(O(T\sqrt X\log^3(2X))\). Indeed sum \(\tau(f)\tau(z^2)\) over \(z\ll T\sqrt X H/\sqrt f\), using \(\tau(z^2)\le d_3(z)\), the ordered triple divisor count, then sum \(\tau(f)/\sqrt f\) by partial summation. The standard divisor mean bounds follow by summing the harmonic series over the first one or two factors. All sizes here are polynomial in \(X\) since \(L\le X\).

For fixed \(n\) and signs, multiply by \(b\) to get a norm equation for \(bsu+tv\sqrt{\mp r}\) of signed norm \(\pm bn\). In the split case use the difference-of-squares factorization directly (\(r=b=c=1\)). Otherwise work in the full ring of integers of the quadratic field. Every prime dividing \(r\) ramifies. Hence the generated ideal is \(J_b I\), where \(J_b\) is the product of the ramified prime ideals above \(p\mid b\), and \(I\) has norm \(n\). There are at most \(\tau(n)\) possibilities for \(I\), by prime ideal factorization.

For each \(I\) at most eight \(b\) can give a principal ideal. Indeed \(b\mapsto[J_b]\) is a homomorphism from subsets of the primes dividing \(r\) under symmetric difference. In its kernel write \(J_b=(\alpha)\). Then \(\alpha^2/b\) is a unit. By the quadratic unit theorem there are at most four unit classes modulo squares. Two \(b\)'s giving the same class have ratio a square in the field, which allows at most two rational squareclasses by expanding the square in the quadratic basis.

Per principal ideal there are \(O(\log(2X))\) eligible generators. Both conjugates have polynomial size and absolute value at least an inverse polynomial by the norm equation. In a real quadratic field positive norm-one units greater than one are at least \((3+\sqrt5)/2\) by their integral trace. In an imaginary quadratic field there are at most six units. Extracting prime divisors \(s,t\) from \(su,tv\) costs at most \(O(\log^2(2X))\). Thus all labels and groups exclude \(O(LT\sqrt X\log^7(2X))\) pairs. The prime number theorem provides \(\gg T^2\sqrt X/\log^2(2X)\) distinct-prime pairs, enough for large \(X\). Enlarging the scale by an absolute constant handles the finitely many smaller widths.

## Scope

One label removes all opposite slopes of negative rational-square ratio, which are always soluble as rational conics. A polylogarithmic list costs only a polylogarithmic width factor. The [mutual-residue theorem](mutual-quadratic-residues-and-square-grid-projections.md) forces many soluble pairs on dense products of peaks. It does not force conflicts at the particular larger prime dilations selected here. To transfer growth one would still need to handle the other soluble ratios together at a single chosen projection and repeat with controlled loss. No such conclusion is proved.
