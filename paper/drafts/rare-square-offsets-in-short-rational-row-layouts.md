# Square offsets are rare in short rational row layouts

Let \(I_U=[0,U)\cap\mathbb Z\). For \(1\le V\le U\), consider copies of a single square-difference-free low seed \(A\subset I_U\) at row starts
\[
              c_b=\lfloor\lambda b\rfloor+s_b,\qquad b\in B\subset I_V .
\]
The slope \(\lambda=P/Q\ge U\) is rational in lowest terms, and the integral shifts \(s_b\) have span at most \(S\le U/8\). The starts are in the order of their row labels. In the main range \(\lambda=U^{1+o(1)}\), \(Q,S+1=U^{o(1)}\). The shift types and slope may depend on the complete input.
When \(B\) is square-difference-free, distinct high labels differ by at least two, so the length-\(U\) rows are disjoint.

## Counting high gaps that can use a square correction

For high gap \(h=b'-b>0\), let \(v=c_{b'}-c_b>0\) and choose \(r\) giving a nearest positive square to \(v\). Then
\[
          Qv=Ph+z,\qquad |z|\le Z:=Q(S+1),\qquad
          |r^2-v|\le\sqrt v+1 .
\]
Call \(h\) exceptional if some choice of row pair and shifts makes the nearest-square correction have positive square absolute value. Include either nearest square in a tie. Uniformly for each fixed allowable rational slope, the number of exceptional \(h<V\), allowing all shifts within the stated budget, is at most
\[
                         (\lambda V)^{1/4}U^{o(1)}.                 \tag{1}
\]
Thus the square-correction count uses the high width through a fourth root. It includes cancellations by any square offset and either sign.

Indeed an exception gives
\[
    Qr^2=Ph+z\pm Qe^2,\qquad
    1\le e\le E:=\lceil 3(\lambda V)^{1/4}\rceil,\qquad
    1\le r\ll\sqrt{\lambda V}.
\]
For fixed \(z\) and sign, write \(w=z\pm Qe^2\). As \((P,Q)=1\), each \(r\) is in a root class of \(Q^{-1}w\bmod P\). There are \(O(1)\) representatives of each class in the root range, since \(V\le U\le\lambda\le P\). For fixed \(z\), sign and each pair \((e,r)\), the linear equation gives at most one \(h\).

For \(z=0\) the prime-power root bound gives at most \(2^{\omega(P)+1}\gcd(e,P)\) root classes. Summing \(\gcd(e,P)\le\sum_{d\mid P,\,d\mid e}d\) over \(e\le E\) gives at most \(E\tau(P)\). For \(z\ne0\), \(w=0\) has at most one positive \(e\) per sign. Its roots are multiples of \(\prod_{p^i\parallel P}p^{\lceil i/2\rceil}\ge\sqrt P\). There are \(O(1+\sqrt{V/Q})=O(E)\) in range.

For the remaining \(w\ne0\) the root bound is \(2^{\omega(P)+1}\sqrt{\gcd(w,P)}\). Sum over divisors \(d\mid P\) contributing \(\sqrt d\) only when \(d\mid w\). Such a divisor satisfies \(d\le QE^2+Z\), and the congruence on \(e\) has at most \(P^{o(1)}\sqrt{\gcd(z,d)}\) classes modulo \(d\), since \(Q\) is invertible there. Each class contributes at most \(1+E/d\) values. Sum over \(z\) before summing over the divisors \(d\):
\[
 \sum_{1\le |z|\le Z}\sqrt{\gcd(z,d)}
       \le 2\sum_{\ell\mid d}\sqrt\ell\lfloor Z/\ell\rfloor
       \le 2Z\tau(d).
\]
The resulting bound, including the earlier cases, is
\[
        P^{o(1)}(Z+1)\bigl(E+\sqrt{QE^2+Z}\bigr).                \tag{4}
\]
This proves (1) with subpower denominator and shift span. Only the standard [prime-power root count](square-graph-divisor-mean.md) is used.

### Integer slope with no relative row shifts

If \(Q=1\) and \(s_b\) is constant, (1) improves to
\[
                         \sqrt V\,\lambda^{o(1)}.                  \tag{3}
\]
Put \(m=\lambda\), \(R_0=O(\sqrt{mV})\). In this case the witness satisfies either \(r^2-e^2=mh\) or \(r^2+e^2=mh\), with \(r\le R_0\) and \(e\le E=O((mV)^{1/4})\).

For the difference, allocate the prime-power factors of \(m\) between \(r-e\) and \(r+e\) to obtain \(d_1d_2=m\) with \(d_1\mid r-e\), \(d_2\mid r+e\). The factors \(r-e,r+e\) are positive. Let \(d_{\max},d_{\min}\) order the allocated factors. The coordinate belonging to \(d_{\max}\) has \(O(R_0/d_{\max})\) positive possibilities. For each one, the other belongs to an interval of length \(O(E)\) and has \(O(1+E/d_{\min})\) possibilities. Thus the count for a fixed allocation is
\[
 O\!\left(\frac{R_0}{\sqrt m}+\frac{R_0E}{m}\right)=O(\sqrt V)
\]
because \(V\le m\). There are at most \(\tau(m)\) allocations.

For the sum, factor \(r+ie\) in \(\mathbb Z[i]\). For each split prime power \(p^a\parallel m\), choose a divisor \(\pi^j\overline\pi^{\,a-j}\), where \(p=\pi\overline\pi\). Such a choice exists because the two exponents in \(r+ie\) sum to at least \(a\). For each inert prime \(p\), use \(p^{\lceil a/2\rceil}\), which divides \(r+ie\) because its norm is divisible by \(p^a\). For \(2^a\), use \((1+i)^a\). The product of these divisors is one of at most \(\tau(m)\) possible Gaussian integers, up to units, of absolute value at least \(\sqrt m\), and divides \(r+ie\). For each such divisor the multiples form a rotated square lattice of spacing at least \(\sqrt m\). Disks of radius \(\sqrt m/3\) about its points in the \(R_0\)-by-\(E\) rectangle are disjoint and contained in its enlargement by \(\sqrt m\). The area ratio is \(O((1+R_0/\sqrt m)(1+E/\sqrt m))=O(\sqrt V)\). Each \((r,e)\) fixes \(h\), proving (3).

## Consequence for actual low seeds and whole-row retention

Let \(A_0\) be any exact \(I_U\) extremizer. The [middle-difference matching construction](complete-nonsquare-differences.md) gives a single legal perturbation \(A\), within \(o(D(U))\) edits, with \(R=D(U)U^{-1/2-o(1)}\) disjoint witnesses for every nonsquare positive difference at most \(U/2\). Choose this perturbation once, before choosing any slope, high seed or shifts.

Divide the high interval into blocks of width at most \(\lfloor U^2/(64\lambda)\rfloor\). For two labels in one block, the nearest-square correction has absolute value at most \(U/2\) for large \(U\). If their gap is outside the exceptional set, that correction is zero or nonsquare. For a zero correction the same low point in each row gives a square edge, for every low point. For a nonsquare correction its \(R\) low witnesses give \(R\) disjoint square edges between those rows. In either case the two rows cannot both keep all but fewer than \(R/2\) of their low points.

In each block, all pairs of rows that keep all but fewer than \(R/2\) low points must have exceptional gaps. Fix one of their labels. Its gaps to the other labels are distinct in each direction and belong to the same exceptional gap set. It follows that any square-difference-free selected output has at most
\[
     O\!\left(1+\frac{\lambda V}{U^2}\right)
        (\lambda V)^{1/4}U^{o(1)}=(UV)^{1/4}U^{o(1)}           \tag{2}
\]
such lightly trimmed rows. For \(U^{1/2}\le V\le U\), this is at most \(V^{3/4+o(1)}\). Every near-extremal high seed has \(V^{\gamma-o(1)}\) points for the known \(\gamma>3/4\), so only a vanishing fraction of its rows can be this lightly trimmed. Equivalently, a maximal matching of nonexceptional row pairs inside each block pairs all but \(O((UV)^{1/4}U^{o(1)})\) labels. Each matched row pair supplies \(R\) disjoint genuine edges and different pairs share no row.

In the unshifted integer case (3) improves the light-row bound to \(\sqrt V\,U^{o(1)}\) for \(m=U^{1+o(1)}\). It excludes near-extremal light-row retention throughout \(U^\eta\le V\le U\) for every fixed \(\eta>0\), including widths below the square-root scale of \(U\).

For \(Q=U^{o(1)}\), \(\lambda=U^{1+o(1)}\), and \(S\le E^2\), retaining \(T_0\) lightly trimmed rows requires
\[
          S+1 \ \ge\ \frac{T_0}{(UV)^{1/4}}\,U^{-o(1)} .
\]
Indeed, the general bound (4) replaces (1) in the block argument, and costs a factor \(S+1\) after absorbing the denominator into \(U^{o(1)}\). For \(V=U\) and \(T_0=U^{\gamma-o(1)}\), this forces phase span at least \(U^{\gamma-1/2-o(1)}\).

Equation (2) controls retaining whole rows or deleting very few points per row. The floor of a single rational shear is included through the bounded rounding offset \(z\). Phase spans of a positive power of \(U\), such as the independently chosen phases in the [one-squareclass construction](pell-row-phases-below-square-width.md), can exceed this lower bound. For an individual unmodified exact low seed, the set of rows that can be used whole depends on its actual differences.

The [integer checker](../../work/check_rare_square_offsets_in_short_rows.py) enumerated 361 high-gap cases across seven fixtures. Direct nearest-square tests and the rational congruence agreed on all 344 triples consisting of a high gap, a feasible carry, and a signed positive-square correction. The [Lean lemma](../../MathlibResearch/AffineSquareStepMenu.lean) verifies the rational rounding error.
