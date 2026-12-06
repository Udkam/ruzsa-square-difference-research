# Disjoint square conflicts in quadratic Cartesian recoding menus

Write \(I_N=[0,N)\cap\mathbb Z\), and let \(D(N)\) be its square-difference-free capacity. The [one-witness obstruction](quadratic-cartesian-recoding-menus.md) excludes preservation of the whole Cartesian product. The following estimates count disjoint pairs of actual integer output values. Consequently they still charge for deleting output points, even if multiple input labels originally hit the same output.

## Polynomially many forced deletions for every formula in a menu

Fix \(C>0\), \(\varepsilon>0\), and \(\sigma=\log_{25}10\). Let a prescribed menu contain \(1\le K\le N^{\sigma/3-\varepsilon}\) integer-coefficient polynomials of total degree two, each of image diameter at most \(CN^2\) on \(I_N^2\). Put \(Q=25^r\) where \(r\) is the smallest nonnegative integer with \(10^r\ge K\). Then there are two genuine square-difference-free sets \(A,B\subset I_N\), both of size \((1-o(1))D(N)\), on which every formula's image contains a matching of positive-square edges of size at least
\[
             N^{-o(1)}\sqrt N\,Q^{-3/2}
             \gg N^{-o(1)}\sqrt N\,K^{-3/(2\sigma)}.             \tag{1}
\]
The loss in (1) is uniform over the indicated menu, for fixed \(C,\varepsilon\). A matching means that no two selected edges share an integer image value.

### Uniform thinning for a quadratic list

Suppose a list of distinct integers has the form \(w_j=c_0+c_1 z_j^2\) with increasing positive integers \(z_j\), and \(c_1\) is rational and nonzero. Write \(|c_1|=U/V\) with positive integer numerator and denominator. If \(j>i\) and \(|w_j-w_i|=t^2\), then
\[
                 (Uz_j)^2=(Uz_i)^2+UVt^2.
\]
For positive integers \(H,m\), the equation \(u^2+Hv^2=m\) has at most \(6\tau(m)\) integer representations. Indeed, \(u+v\sqrt{-H}\) is an algebraic integer of norm \(m\) in the full imaginary quadratic field. The number of ideals of norm \(m\) is at most \(\tau(m)\), by unique prime ideal factorization. Over each prime, a pair of split ideals gives at most one more choice than its exponent, and a ramified or inert prime gives at most one choice. Each principal ideal has at most six generators of the same norm, by the unit bound in an imaginary quadratic field. This argument is uniform in \(H\), including when \(H\) is not squarefree. [Quadratic prime decomposition and units](https://www.maths.dur.ac.uk/users/jack.g.shotton/Teaching/number-theory/notes.html)

In our applications \(Uz_j\le N^{O(1)}\). The divisor bound makes the number of earlier square neighbours of each list position \(N^{o(1)}\). Sequentially colouring in increasing \(z_j\) gives a legal sublist of relative size \(N^{-o(1)}\).

### Arithmetic construction in the assigned fibres

Give every formula its own residue word on both input axes using the [ten square-safe base-25 digits](square-parts-and-dilations.md). Such words have nonsquare cross differences under all lifts. For a formula with word pair \((u,v)\), pull back to \((u+Qx,v+Qy)\), subtract the constant value, and divide by the square \(Q\). As in the [one-witness argument](quadratic-cartesian-recoding-menus.md), the normalized polynomial is
\[
       ax^2+cy^2+e xy+b x+h y,
\qquad  a,c,e\in Q\mathbb Z,\quad |a|+|c|+|e|\ll_C Q,\quad |b|+|h|\ll_C N.
\]
Its quotient input width is \(M=\lfloor N/Q\rfloor\). The menu bound gives \(Q=o(N^{1/3})\) with a fixed power margin. Pick a fixed prime \(p_0\equiv1\pmod4\), larger than five and the bound on the absolute values of the original quadratic coefficients. Fix a nonzero nonsquare \(\nu\bmod p_0\). In particular \(p_0\) is coprime to each nonzero normalized quadratic coefficient.

First assume \(e=0\). One pure coefficient is nonzero. Swap axes and reflect the output if needed to take \(a>0\), and fix \(y=0\). On a fixed-length-fraction subinterval of \([M/4,3M/4]\), the affine function \(b+2ax\) has a constant sign \(s\) and magnitude comparable to \(N\). This follows by comparing its two endpoints and then staying within a small fixed fraction of the interval of the endpoint with greater absolute value. Take \(z_0\bmod2a\) coprime to \(a\) with parity opposite that of \(a\). Choose \(d\asymp_C Q\) satisfying
\[
 (s z_0^2-a)d\equiv b\pmod{2a}, \qquad d\equiv \nu\pmod{p_0}.
\]
The first coefficient is a unit and CRT allows a representative of order \(Q\). For \(z\equiv z_0\pmod{2a}\) and \(z\equiv0\pmod{p_0}\), define
\[
             x(z)=\frac{d(s z^2-a)-b}{2a}.
\]
Imposing that \(x(z)\) lie in the indicated subinterval gives an interval of positive roots of length \(\asymp_C\sqrt{N/Q}\). In fact \(s(b+2ax+ad)\asymp_C N\) throughout the subinterval, since \(ad=O_C(Q^2)=o(N)\), and it varies there by \(\asymp_C N\). The whole root progression has step \(2ap_0\asymp_C Q\), so there are \(\gg_C\sqrt N\,Q^{-3/2}\) roots. For each one, the inputs \(x(z),x(z)+d\) fit in \(I_M\), and their outputs differ by \(s(dz)^2\). Thin the list of \(x(z)\) by the preceding argument. It is now legal, and its translate by \(d\) is legal as well. Across the two lists every difference is \(\pm d\bmod p_0\), which is a nonsquare in either sign. This uses the common residue of all \(x(z)\) modulo \(p_0\) and \(-1\) square modulo \(p_0\). Both lists are disjoint.

Now suppose \(e\ne0\). On a fixed-length-fraction subinterval of \([M/4,3M/4]\), the affine function \(b+ey\) has sign \(s\) and magnitude comparable to \(N\). Choose \(z_0\bmod |e|\) such that \(s z_0^2-a\) is a unit. For each prime dividing \(e\), take \(z_0=1\) modulo that prime if it divides \(a\), or take \(z_0=0\) otherwise. Choose \(d\asymp_C Q\) by CRT, with \((s z_0^2-a)d\equiv b\pmod{|e|}\) and \(d\equiv\nu\pmod{p_0}\). Let \(l=|e|/\gcd(2a,|e|)=O_C(1)\). Among \(x=0,l,2l\), choose one so that the two output polynomials in \(y\), at \(x\) and at \(x+d\), are both nonconstant. If \(c\ne0\) there is no restriction. If \(c=0\), their two slopes can vanish for at most two choices of \(x\). All three choices satisfy \(2ax\equiv0\pmod{|e|}\).

For roots \(z\equiv z_0\pmod{|e|}\), now use
\[
             y(z)=\frac{d(s z^2-a)-b-2ax}{e}.
\]
This is integral. On the indicated \(y\)-subinterval, the sign condition survives adding \(ad+2ax=O_C(Q^2)\). The corresponding positive-root interval again has length \(\asymp_C\sqrt{N/Q}\), so it has \(\gg_C\sqrt N\,Q^{-3/2}\) members of the residue progression. Thin the quadratic list of \(y(z)\) to a legal set. The now fixed pair \(x,x+d\) is also legal, and for each retained \(z\) the outputs on that row differ by \(s(dz)^2\).

### Distinct outputs and near-extremal extension

In the pure case the selected input labels use one nonconstant quadratic output polynomial, so any given output value meets at most two of the label pairs. In the mixed case they use two nonconstant output polynomials of degree at most two, so at most four label pairs can meet any output value. In both cases every edge has two distinct endpoints and every input label is used once. Interpreting the pairs as a multigraph on distinct integer outputs, greedily selecting one edge removes at most seven edges including itself. Thus a fixed fraction of the pairs survive in a genuine matching. Multiplication by the square \(Q\) preserves these edges in the original output.

If necessary, trim the lists to at most \(\lfloor\sqrt N\,Q^{-3/2}/\log^2 N\rfloor\) pairs per formula at the planting stage. This does not change (1). Because \(K\le Q^\sigma\), the number of planted points on each axis is \(O(\sqrt N/\log^2 N)=o(\sqrt N)\). Legal cross differences between word cells hold under all lifts. Apply [fixed-pattern extension](fixed-pattern-extension.md) separately to the two planted supports. Their extension to near-extremizers leaves every matching in place, as required.

## A fixed example forcing half the output to be removed

Let \(M=1+\lfloor(N-9)/16\rfloor\), choose an exact extremizer \(S\subset I_M\), and set \(X=4S+2\), \(A=X\cup4X\). The two parts are internally legal by square dilation and their cross differences are two modulo four. Both fit inside \(I_N\), and \(|A|=2D(M)\gg D(N)\) by ordinary subadditivity. Let \(p\) be prime with \(2N<p<4N\), and take \(P(x,y)=15x^2+py\). For all sufficiently large \(N\) this map is injective on \(I_N^2\): equality modulo \(p\) implies \(x=x'\) or \(p\mid x+x'\), and the latter forces both to be zero. For every legal \(B\subset I_N\), pair \(P(x,y)\) with \(P(4x,y)\) for \(x\in X,y\in B\). These pairs are a perfect matching on the image, with difference \((15x)^2\). It follows that at least half the image must be deleted. This example has input size a fixed fraction of \(D(N)\) on the first axis and permits a genuinely exact second axis.

There is also a witness using any actual exact first axis, at a smaller deletion scale and with an adaptive coefficient. For \(A\subset I_N\) of size \(S\), distribute all ordered pairs \((x,x')\) with distinct endpoints by \(z=4x-x'\). For some \(z\), at least \(S(S-1)/(5N)\) pairs have that label. The map \(x\mapsto4x-z\) is injective so these pairs contain a matching of at least one third their size. Write \(P_z(x,y)=15x^2-10zx+py\). For each such pair and any second coordinate \(y\), the resulting difference is \((15x-5z)^2>0\). For \(p>2N\) a fixed output lies over at most two input labels by the quadratic congruence modulo \(p\). The output edges again contain a matching of at least a third of their labelled count. For an arbitrary legal second axis \(B\) this forces \(\gg |A|^2|B|/N\) deletions when \(|A|\ge2\). In particular the scale is \(D(N)^3/N\) for two exact seeds. This estimate is an absolute charge and does not imply a constant fraction of the exact-seed Cartesian product.

[Integer verification](../../work/check_disjoint_square_conflicts_in_quadratic_menus.py) checks 948 square edges from thinned quadratic lists, a perfect matching on 108 distinct structured outputs, and an adaptive matching of 20 edges using exact width-26 seeds on both axes.
