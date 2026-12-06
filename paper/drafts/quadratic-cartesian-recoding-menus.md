# A common pair of near-extremizers for quadratic Cartesian recoding menus

Write \(I_N=[0,N)\cap\mathbb Z\) and let \(D(N)\) be its square-difference-free capacity. Consider two balanced seeds of width \(N\), and suppose one tries to keep their entire Cartesian product under a jointly quadratic integer-valued rule. The following obstruction concerns integer-coefficient polynomials of total degree exactly two. They can be chosen separately at every scale, and their constant terms may be arbitrary.

**Theorem.** Fix \(C>0\), \(\varepsilon>0\), and \(\sigma=\log_{25}10\). For every sufficiently large \(N\), let \(P_1,\ldots,P_K\in\mathbb Z[X,Y]\) have total degree two and each satisfy \(\operatorname{diam}P_j(I_N^2)\le CN^2\). If \(1\le K\le N^{\sigma/3-\varepsilon}\), there are square-difference-free sets \(A,B\subset I_N\), each of size \((1-o(1))D(N)\), for which **every** \(P_j(A\times B)\) contains two distinct values at a positive square distance. The same pair \(A,B\) works for the whole prescribed menu. The failure for each formula already occurs with one coordinate held fixed.

## Square witnesses inside a prescribed pair of fibres

Write a formula as \(P(x,y)=A_2x^2+C_2y^2+E_2xy+A_1x+C_1y+A_0\). With \(h=\lfloor (N-1)/2\rfloor\), the second differences at \((0,0),(h,0),(2h,0)\) and at their vertical analogues bound \(|A_2|,|C_2|\ll_C1\). The four corners of a square of side \(h\) give \(|E_2|\ll_C1\). First differences then give \(|A_1|,|C_1|\ll_C N\). These estimates use the diameter bound and are independent of \(A_0\).

For a square \(Q=25^r=o(N^{1/3})\), choose any two residues \(u,v\in[0,Q)\). On \(x=u+Qx',y=v+Qy'\), subtract the value at \((u,v)\) and divide by \(Q\). The resulting integer polynomial has quadratic coefficients \(Q A_2,Q C_2,Q E_2\) and linear coefficients \(O_C(N)\). The quotient box \(I_M^2\), where \(M=\lfloor N/Q\rfloor\), stays inside the original box. Since \(Q\) is square, exhibiting a square difference in this normalized polynomial exhibits one in the original image. Input differences within a fibre are square-free in the required sense exactly when the quotient differences are.

### A nonzero pure quadratic coefficient

Fix the other coordinate at zero, reflect the output sign if needed, and write the resulting nonconstant part as \(ax^2+bx\) with \(1\le a\ll_C Q\), \(|b|\ll_C N\). Choose a fixed odd prime \(p_0\ne5\) larger than the bound on the original pure quadratic coefficients. Then \(p_0\nmid 2a\). Choose a root residue \(z_0\bmod 2a\) coprime to \(a\) and of parity opposite to \(a\), for example the class of \(1\) if \(a\) is even and that of \(a+1\) if \(a\) is odd. For either sign \(s\in\{-1,1\}\), the number \(sz_0^2-a\) is a unit modulo \(2a\). By CRT choose a positive \(d_s\le2ap_0\) with
\[
 (sz_0^2-a)d_s\equiv b\pmod{2a},\qquad d_s\equiv \nu\pmod{p_0},
\]
where \(\nu\) is any nonzero quadratic nonresidue. In particular \(d_s\) is nonsquare. For any positive \(z\equiv z_0\pmod{2a}\),
\[
 x=\frac{d_s(sz^2-a)-b}{2a}
 \quad\Longrightarrow\quad
 a(x+d_s)^2+b(x+d_s)-(ax^2+bx)=s(d_sz)^2.                    \tag{1}
\]

We can arrange \(0\le x<x+d_s\ll_{p_0} a^2+\sqrt{a|b|}\). If \(b\ge0\), choose \(s=1\) and take the first positive residue-class root at or above \(\sqrt{a+b/d_+}\). Its distance above that target is less than \(2a\), giving \(x\ll d_+a+\sqrt{d_+b}\). If \(b<0\) and \(-a-b/d_-\ge(2a)^2\), choose \(s=-1\) and the last positive residue-class root at most \(\sqrt{-a-b/d_-}\). The same neighbouring-root bound gives \(x\ll\sqrt{d_-|b|}\). In the remaining case \(|b|\ll_{p_0}a^3\). Choose \(s=1\) and take the first positive root at or above \(\sqrt{\max(0,a+b/d_+)}\). It is \(O(a)\), yields \(x\ge0\), and (1) gives \(x\ll_{p_0}a^2\). Thus both axes used in this witness fit in the quotient box, since \(Q^2+\sqrt{QN}=o(M)\).

### A mixed term with no pure quadratic term

In this case the normalized slope in the \(x'\)-coordinate is \(eQy'+b'\), where \(e=E_2\ne0\) and \(|b'|\ll_C N\). Take an integer \(s\asymp_C\sqrt Q\) with \(s\equiv1\pmod{10|e|}\), using a large enough implied lower constant so that \(|b'|/s^2\le N/(100Q)\). Such an \(s\) exists by rounding along the indicated progression. It is coprime to \(eQ\). Pick \(0\le y_0<s^2\) with \(s^2\mid eQy_0+b'\). In the progression \(y'=y_0+s^2k\), the normalized slope divided by \(s^2\) is \(m_0+eQk\), with \(|m_0|\le |e|Q+N/(100Q)\).

For a nonzero integer step \(eQ\), one can find \(k=O(1+|e|Q)\), \(k\ge0\), for which \(|m_0+eQk|\) is positive and nonsquare. If \(|m_0|\ge4(eQ)^2\), the first two terms have the same sign, and their absolute values differ by \(|e|Q\), less than the square spacing there. Otherwise make \(O(1+|e|Q)\) steps to a term of size at least \(4(eQ)^2\) and thereafter apply the same two-term observation. Hence \(y'=O_C(Q^2)\) and \(0<|m_0+eQk|\le N/(100Q)+O_C(Q^2)<M\). Take \(x'\) at zero and at the squarefree part of \(|m_0+eQk|\). That difference is nonsquare, whereas the two outputs differ in absolute value by \(s^2|m_0+eQk|\) times its squarefree part, a positive square.

## Put the whole menu into the same two legal seeds

Use the ten base-25 digits \(i+5j\), \(i\in\{0,2\}\), \(0\le j<5\). At the first differing position, the difference either has odd 5-adic valuation or has a unit part which is nonsquare modulo five in both signs. Consequently points with different such length-\(r\) residue words remain separated by a nonsquare difference under all lifts modulo \(25^r\). This is the [ten-digit square-safe alphabet](square-parts-and-dilations.md).

Choose the least \(r\ge0\) with \(10^r\ge K\), and take \(Q=25^r\). The bound on \(K\) gives \(Q\le25 K^{1/\sigma}=o(N^{1/3})\), with a fixed power margin. Assign each formula a different word on each input axis. Use its two fibres to produce the preceding witness. On each axis separately, the union of all the witness points is legal. Within a fibre the chosen set is legal, and points from different words have nonsquare differences. Each union has at most \(2K=o(\sqrt N)\) points. The [fixed-pattern extension](fixed-pattern-extension.md) extends each union, in place, to a legal set of size \((1-o(1))D(N)\). Neither extension affects the witnesses. The proof allows selection from the prescribed menu after the two seed sets are known. It makes no claim about formulas chosen from an unrestricted family, affine formulas, or a method that can delete points from the Cartesian product. In particular, the argument does not prove a fixed relative loss in the output cardinality or settle the multiplication bound for \(D\).

[Integer verification](../../work/check_quadratic_cartesian_recoding_menus.py) recomputes 180 exact witnesses, including both signs of the pure and mixed coefficients, and checks 36,630 differences in the shared seed supports before extension.
