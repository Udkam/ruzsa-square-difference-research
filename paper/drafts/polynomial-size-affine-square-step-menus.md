# Polynomial-size affine square-step menus with a common residue filter

Write \(D(W)\) for the square-difference-free capacity of \(I_W=[0,W)\cap\mathbb Z\). Let \(R>1\) be a fixed odd square, and let \(\mathcal A\subset I_R\) be a set of \(s\ge2\) digits such that no ordered difference of distinct digits is square modulo \(R\). Put
\[
     \sigma=\frac{\log s}{\log R},\qquad t=R+1 .
\]
In particular \(t\equiv2\pmod4\). One choice is \(R=42025=205^2\) and \(s=2460\), giving \(\sigma/2=0.3667058985\ldots\) by the [certified modulus-205 alphabet](../../MathlibResearch/Transfer205.lean). A smaller example is \(R=25\) with the ten digits \(i+5j\) for \(i\in\{0,2\}\) and \(0\le j<5\).

**Theorem.** Fix \(C>1\). For \(U\le V\), take a prescribed menu of \(k=k(U)\) odd positive integers \(q_i\) such that \(U\le q_i^2\le CU\). Suppose \(1\le k=o(U^{\sigma/2})\). There are square-difference-free seeds \(A\subset I_U\) and \(B\subset I_V\), of sizes \((1-o(1))D(U)\) and \((1-o(1))D(V)\), giving the following property. For every menu entry, the actual integer image of \(A\times B\) under \(F_{q_i}(a,b)=a+q_i^2b\) has a matching of square edges of size at least
\[
             D(U)D(V)\,k^{-1/\sigma}U^{-o(1)} .             \tag{1}
\]
Moreover \(A,B\) may be obtained by \(o(D(U))\) and \(o(D(V))\) changes from any prescribed exact extremizers. The size and modification bounds hold with the first-width limit \(U\to\infty\) and uniformly for \(V\ge U\). The input parameter \(k\) is the number of affine maps, which may be of polynomial order in \(U\).

## Use different moduli for separating the templates and protecting old points

For separation, let \(h\) be the least nonnegative integer with \(s^h\ge k\), and put \(L=R^h\). Use \(k\) distinct length-\(h\) words over \(\mathcal A\), regarded as integers \(a_i\in[0,L)\). Two different words have no square difference modulo \(L\). Indeed, if the first differing digit is at position \(j\) starting at zero, the difference is divisible by \(R^j\). If \(w^2\) were congruent to this difference modulo \(L\), then \(R^j\mid w^2\). As \(R\) is square, \(\sqrt{R^j}\mid w\). After division by \(R^j\) and reduction modulo \(R\), the two differing digits would therefore have square difference. For \(h=0\) there is only one label.

For old-point protection, construct an infinite sequence of different odd primes \(\ell\) coprime to \(R\) at which \(t\) is a unit square. Given their current product \(J_0\), take a prime factor of \(t(2RJ_0)^2-1\). This prime divides none of \(2,R,J_0,t\), and \(t\) is a unit square modulo it because \(t(2RJ_0)^2\) is one modulo it. Start with \(J_0=1\) and iterate. Write \(H=\sqrt U/L\). The menu hypothesis gives \(H\to\infty\) because \(L\le R k^{1/\sigma}\). Let \(J\) be the largest initial product in this sequence at most
\[
          \min\bigl\{\sqrt H,\exp((\log U)^{1/3})\bigr\}.
\]
The number \(r\) of primes in \(J\) tends to infinity. We have \(J=U^{o(1)}\) and \(JL=o(\sqrt U)\).

The integer \(t=1+R\) is a unit square modulo \(L\). The root \(1\) modulo each prime dividing \(R\) lifts to every power of that prime, since the derivative \(2\) is a unit there. Together with the choice of primes for \(J\), this gives a root of \(t\) modulo \(JL\). For every \(i\), choose the first even integer \(z_i>\sqrt t\,q_i\) in the congruence \(z_i\equiv q_i\sqrt t\pmod{JL}\), where the root on the right is the chosen residue. Then
\[
 \delta_i=z_i^2-tq_i^2\in JL\mathbb Z,\qquad
 0<\delta_i\ll_{C,R}JL\sqrt U+(JL)^2=o(U),\qquad
 \delta_i\equiv2\pmod4.                                    \tag{2}
\]
Use the Chinese remainder theorem to choose \(0\le x_i<4JL\) with \(x_i\equiv0\pmod{4J}\) and \(x_i\equiv a_i\pmod L\). No generic selection of independent labels modulo \(J\) is needed. In particular all \(2k\) low layers have the same residue modulo \(J\).

## Embed the templates and count their disjoint output conflicts

Set \(P_A=4J^2L\), \(P_B=4J^2\). These are squares. Choose true extremizers \(A_0\subset I_{\lfloor U/(2P_A)\rfloor}\) and \(B_0\subset I_{\lfloor V/(2P_B)\rfloor}\), and form
\[
 A_{\mathrm{pl}}=\bigcup_i(P_AA_0+x_i+\{0,\delta_i\}),\qquad
 B_{\mathrm{pl}}=P_BB_0+\{0,t\}.
\]
Different \(i\) on the low side cannot have square differences, even across the two tracks, since their word labels are still distinct modulo \(L\). Within one \(i\), each track is legal by square dilation and their cross differences are two modulo four. The two tracks on the high side are legal for the same reasons. The templates fit inside their widths after an arbitrary shift from \(I_J\). The dilated extremizers use at most half of their width, and the corrections \(x_i,\delta_i,t,J\) are \(o(U)\).

All planted low points are in one residue modulo \(J\). All planted high points are in at most two. To keep a prescribed old exact extremizer, translate the corresponding template by a uniform shift modulo \(J\), and delete old points in a planted residue plus or minus a square modulo \(J\), including zero. Since \(J\) has \(r\) distinct odd prime factors, the union of both signed square sets has relative size at most \(2(2/3)^r\). Each side thus admits a shift deleting \(o(D(U))\) or \(o(D(V))\) old points, respectively. After adding its shifted template the set is legal, and the number of additions is at most the number deleted by exactness of the old input. This proves the claimed near-extremal and edit properties.

For any fixed \(i\), match each actual low pair \((a,a+\delta_i)\) from its two tracks with each actual high pair \((b,b+t)\) from the two high tracks. The two diagonal labels give a square difference because
\[
      F_{q_i}(a+\delta_i,b+t)-F_{q_i}(a,b)
                  =\delta_i+tq_i^2=z_i^2.
\]
Distinct chosen pairs do not share labels. The map itself is injective on the entire input box since \(q_i^2\ge U\), so all \(|A_0||B_0|\) pairs are vertex-disjoint in the actual image. Finally \(P_A=o(U)\), \(P_B=o(V)\), and ordinary interval partition gives
\[
 |A_0||B_0|\gg\frac{D(U)D(V)}{P_A P_B}
   =\frac{D(U)D(V)}{16J^4L}
   \gg_R D(U)D(V)k^{-1/\sigma}U^{-o(1)} .
\]
This proves (1). The method separates the modulus that stores \(k\) different labels from the small modulus that screens old points. The earlier [affine menu argument](affine-square-step-menus-and-deletion.md) uses its entire modulus for both tasks. At polynomial menu size this construction charges a polynomially small relative fraction of the image, rather than forcing that only a polynomially small fraction can remain. It does not imply a failure of approximate capacity multiplication.

If a single subset of the input labels \(A\times B\) must work for every menu entry, the \(k\) matching requirements add. Before applying any affine map they use disjoint low tracks. Thus common thinning must remove at least \(k|A_0||B_0|\) labels, which is \(\gg D(U)D(V)k^{1-1/\sigma}U^{-o(1)}\). If thinning can depend on the selected map, the individual bound (1) is the one obtained.

## Removing the odd-root restriction

The theorem also holds for arbitrary positive integer \(q_i\), including even ones, under the slightly smaller menu condition
\[
           k=o\!\left(\frac{U^{\sigma/2}}{(\log U)^\sigma}\right).   \tag{3}
\]
In this case use \(H=\sqrt U/(L\log U)\) when selecting \(J\), so that \(JL\log U=o(\sqrt U)\). For each \(i\), select an auxiliary prime \(p_i\equiv1\pmod4\) in \([10\log U,20\log U]\) that does not divide \(t q_i JL\). The prime number theorem for the fixed modulus four gives \((5+o(1))\log U/\log\log U\) primes in this interval. On the other hand, \(t q_i JL\le U^{1+o(1)}\), so it has at most \((1+o(1))\log U/\log\log U\) prime divisors of that size. [Prime number theorem in arithmetic progressions](https://kskedlaya.org/ant/chap-primes-in-ap.html#sec-pnt-ap)

For each such prime, let \(\chi\) be its quadratic character and \(a=tq_i^2\bmod p_i\ne0\). There are \(p_i-1\) pairs \((w,y)\) with \(y^2=w^2-a\), since \((w-y)(w+y)=a\) determines one pair for each nonzero \(w-y\). Counting first by \(w\) gives \(\sum_w\chi(w^2-a)=-1\). Some \(w_i\) therefore makes \(w_i^2-a\) a nonsquare modulo \(p_i\). Choose the least integer \(z_i>\sqrt t q_i\) with both \(z_i\equiv q_i\sqrt t\pmod{JL}\) and \(z_i\equiv w_i\pmod{p_i}\). This time \(0<\delta_i=z_i^2-tq_i^2=o(U)\) follows from \(JLp_i=o(\sqrt U)\). Its two signs are nonsquare modulo \(p_i\), since \(-1\) is square modulo \(p_i\).

Use the same word labels, but give the \(i\)-th low template its own square stride \(P_{A,i}=4J^2 Lp_i^2\) and its own exact input at width \(\lfloor U/(2P_{A,i})\rfloor\). Its opposite tracks are now protected modulo \(p_i\). Tracks from different labels are still all protected modulo \(L\), and every low point still has the same residue modulo \(J\). Thus the edit argument is unchanged. The individual strides are \(o(U)\) uniformly because \(P_{A,i}=4(JLp_i)^2/L\). Their multiplicative cost versus the odd-root construction is at most \(O((\log U)^2)\), so (1) retains exactly its stated form.

The [finite checker](../../work/check_affine_square_step_menus.py) tests 16 mixed-parity maps using a sample of modulus-205 words, actual guard primes and exact low-width templates. It enumerates the integer outputs and confirms 56 pairwise vertex-disjoint square edges for each formula. The [Lean proofs](../../MathlibResearch/AffineSquareStepMenu.lean) cover injectivity on the bounded box, the diagonal square identity, and preservation of modular separation when adjoining a square-radix digit. The [modulus-205 alphabet certificate](../../MathlibResearch/Transfer205.lean) supplies the 2,460 separated digits.
