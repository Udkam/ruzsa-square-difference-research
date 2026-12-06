# Affine square-step menus can force deletion on near-extremal seeds

Write \(I_W=[0,W)\cap\mathbb Z\) and let \(D(W)\) be its square-difference-free capacity. Fix \(C>1\). Take \(U\le V\) and a prescribed menu of \(k\) odd positive integers \(q_i\) with \(U\le q_i^2\le CU\). For \(q\) in the menu, consider the affine product map
\[
F_q(a,b)=a+q^2b,\qquad (a,b)\in I_U\times I_V.
\]
Its width is at most \(CUV+U\), and its outputs are distinct: two labels with different second coordinates differ in their second term by at least \(q^2\ge U\), while their first terms differ by at most \(U-1\).

**Theorem.** If \(\log(2+k)=o(\sqrt{\log U})\), for all sufficiently large \(U\) there are legal seeds \(A\subset I_U\), \(B\subset I_V\), of sizes \((1-o(1))D(U)\) and \((1-o(1))D(V)\), for which every menu map has a matching of at least \(D(U)D(V)U^{-o(1)}\) actual square-conflict edges in its output. The seeds can be obtained by modifying arbitrary specified exact extremizers by \(o(D(U))\) and \(o(D(V))\) points, respectively.

For a single \(q\), a simpler construction has \(|A|\gg D(U)\), \(|B|\gg D(V)\), and forces removal of at least one quarter of the full image. It works for every odd \(q\) in the same scale range, without taking a prime modulus.

## A uniform nonsquare diagonal for every odd step

For each \(q_i\), choose the smallest even integer \(z_i>\sqrt2\,q_i\) and set
\[
\delta_i=z_i^2-2q_i^2.
\]
Then \(0<\delta_i\ll_C\sqrt U\) and \(\delta_i\equiv2\pmod4\). For any actual inner pair \(a,a+\delta_i\) and outer pair \(b,b+2\), their two diagonal product labels satisfy
\[
F_{q_i}(a+\delta_i,b+2)-F_{q_i}(a,b)=z_i^2.
\tag{1}
\]
For one \(q\), take inner pairs \(4A_0+\{0,\delta_1\}\) and outer pairs \(4B_0+\{0,2\}\), where \(A_0,B_0\) are exact extremizers in intervals of widths \(\lfloor U/8\rfloor,\lfloor V/8\rfloor\). Within either layer the scaling is a square, and differences between layers are \(2\bmod4\) in both directions. These seeds fit the required widths for large \(U\), and subadditivity gives the required constant fractions of \(D(U)\) and \(D(V)\). Equation (1) gives \(|A_0||B_0|\) disjoint edges on the \(4|A_0||B_0|\) outputs.

## A common near-exact seed pair for the whole menu

Let \(J\) be the product of the first \(r\) odd primes, with \(r=\lceil 10\log(2+k)+(\log U)^{1/4}\rceil\), and set \(P=4J^2\). Bertrand's postulate gives \(\log J=O(r^2)=o(\log U)\). Write \(\mathcal Q_J\) for the set of squares modulo \(J\), including zero. The Chinese remainder theorem and the prime square count give \(|\mathcal Q_J|/J\le(2/3)^r\).

Choose independent uniform residues \(\xi_i\) modulo \(J\) and let \(x_i\in[0,4J)\) be their unique lifts divisible by four. For any pair \(i\ne j\), each of the two differences \(x_i-x_j\) and \(x_i+\delta_i-x_j-\delta_j\) is uniform modulo \(J\). The probability that at least one of their two signs is a square is at most \(4(2/3)^r\). A union bound over all pairs shows that the lifts can be chosen so that all these differences avoid signed squares modulo \(J\).

Choose exact extremizers \(A_0\subset I_{\lfloor U/(2P)\rfloor}\), \(B_0\subset I_{\lfloor V/(2P)\rfloor}\). The low and high planted templates are
\[
Y_A=\bigcup_{i=1}^k\left(PA_0+x_i+\{0,\delta_i\}\right),
\qquad
Y_B=PB_0+\{0,2\}.
\]
Within a fixed layer, square dilation preserves legality. Across low layers of opposite type the difference is \(2\bmod4\). Across low layers of the same type with \(i\ne j\), the difference is excluded by the chosen residues modulo \(J\). These checks also ensure disjoint layers. The two high layers are legal by the same parity check. The templates fit in their respective intervals even after an arbitrary shift from \(I_J\): the central dilated copies occupy at most half the width, and the greatest correction to a low site is \(O_C(\sqrt U+J)=o(U)\).

Let \(E_A,E_B\) be the specified original exact extremizers in \(I_U,I_V\). Independently translate each planted template by a uniform shift from \(I_J\). From \(E_A\) delete all sites whose residues lie in a planted residue plus \(\mathcal Q_J\cup(-\mathcal Q_J)\). The expected count deleted is at most \(4k(2/3)^rD(U)=o(D(U))\), since \(Y_A\) has at most \(2k\) residues modulo \(J\). For \(E_B\) use the two planted residues, giving likewise \(o(D(V))\) deletions. Choose a shift on each side attaining at most its expectation. Add the corresponding planted template to the undeleted old set. The residue filters excluded coincidences and every cross square, so the resulting seeds are legal, still near exact, and their symmetric differences from the originals are \(o(D(U)),o(D(V))\). For the last assertion exactness implies that the number planted is at most the number deleted.

For each \(i\), its own planted inner layer and the planted high pairs give \(|A_0||B_0|\) disjoint square-conflict edges by (1). They remain disjoint as actual outputs because the whole affine map is injective. Finally subadditivity gives
\[
|A_0||B_0|\gg \frac{D(U)D(V)}{P^2}
=D(U)D(V)U^{-o(1)}.
\]
The same two seeds and the same near-exact guarantee serve every prescribed formula. The bound allows the required relative deletion to tend to zero. By the [iterated retention budget](retention-budgets-for-iterated-quadratic-recoding.md), controlling only these matching conflicts does not give the power loss needed to rule out exponent transfer under an adaptive map.

The [polynomial-size extension](polynomial-size-affine-square-step-menus.md) separates the modular alphabet from the old-point filter and allows much larger menus. The [integer checker](../../work/check_affine_square_step_menus.py) tests both versions at finite parameters, and [AffineSquareStepMenu.lean](../../MathlibResearch/AffineSquareStepMenu.lean) proves injectivity on the bounded box, the odd-step residue calculation, and the output diagonal identity.
