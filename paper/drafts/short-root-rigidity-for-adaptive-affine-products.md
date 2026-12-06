# Short roots and true capacity bounds for adaptive affine products

Write \(D(n)\) for the ordinary square-difference-free capacity of \(I_n=[0,n)\cap\mathbb Z\), and let
\[
     a=\liminf_{n\to\infty}\frac{\log D(n)}{\log n},
     \qquad G(m)=\inf_{\ell\ge1}\frac{D(m\ell)}{D(\ell)} .
\]
The purpose of \(G\) is to express a modular obstruction in terms of the actual integer capacities at every larger width. The conclusions below apply to a single chosen affine step, even when it is chosen after both inputs are known. They constrain sufficiently light row-by-row deletion. They do not constrain arbitrary constant-fraction thinning.

## Every low modular edge has a genuine root in a short uniform range

Let \(m=q^2\ge4\), and suppose \(0<|d|<m\) and \(d\) is square modulo \(m\). Let \(j\) be the lesser of the two positive complementary representatives of a root and its negative, so \(1\le j\le m/2\). Put \(r=m-j\). Then \(r>m/2\). When \(m\) is odd this is immediate, and when \(m\) is an even square the equality \(j=m/2\) would make \(j^2\) zero modulo \(m\), contradicting the hypothesis on \(d\). Consequently
\[
                  e=\frac{r^2-d}{m}
           \quad\text{is a positive nonsquare integer with } e\le m-1.    \tag{1}
\]
Positivity follows from \(r^2>|d|\). The upper bound uses \(r\le m-1\) and \(|d|\le m-1\). If \(e=s^2\), the distinct squares \(r^2\) and \((qs)^2\) are separated by at least \(2r-1\ge m>|d|\), a contradiction.

This bound is sharp in its order and can be sharp at the final position. Take \(m=p^2\) for an odd prime \(p\equiv3\pmod4\) and \(d=1-m\). Its modular roots are \(\pm1\), the first positive root gives quotient \(1\), and the next gives quotient \(m-1\), which is nonsquare. The opposite signed difference is a nonsquare already modulo \(p\).

## A capacity constraint on all lightly trimmed rows

Fix \(C>1\), \(U\le V\), and a legal low set \(A\subset I_U\). Suppose a legal high set \(B\subset I_V\) represents every nonsquare \(1\le e\le \lceil CU\rceil\) by at least \(R\) disjoint pairs. Let \(U\le m=q^2\le CU\), without an oddness assumption on \(q\). The map \((x,y)\mapsto x+my\) is injective on the input box.

Take any square-difference-free subset of its image, and let \(\ell_x\) count the omitted labels in the row with low coordinate \(x\). If two rows satisfy \(\ell_x,\ell_{x'}<R/2\), neither sign of their difference can be square modulo \(m\). Otherwise (1) produces a nonsquare high difference \(e\le m-1\). Its \(R\) disjoint high pairs produce \(R\) disjoint output edges between the two rows, and the two omissions cannot hit all those edges.

Write \(r(m)\) for the maximum size of a set whose differences between distinct points are nonsquare in both directions modulo \(m\). There are therefore at most \(r(m)\) lightly trimmed rows. Any safe mod-\(m\) alphabet can be filled by an arbitrary legal \(\ell\)-set independently in each row, because \(m\) is square. In particular \(D(m\ell)\ge r(m)D(\ell)\) for every \(\ell\), so \(r(m)\le G(m)\). Iterating \(D(m\ell)\ge G(m)D(\ell)\) gives \(D(m^j)\ge G(m)^j\). Monotonicity between successive powers of the fixed \(m\) gives \(G(m)\le m^a\). Thus for every adaptively chosen \(q\),
\[
\boxed{\quad
  \sum_{x\in A}\ell_x\ \ge\ \frac R2\bigl(|A|-G(q^2)\bigr)_+
             \ \ge\ \frac R2\bigl(|A|-(CU)^a\bigr)_+ .\quad}             \tag{2}
\]
The proof uses the real high pair supports and their matching capacities. It tests all admissible \(q\) on the same two inputs. The [whole-seed rigidity](whole-seed-square-dilations.md) and [whole-copy transfer](scale-transfer-from-whole-copies.md) provide related modular row restrictions for more general layouts under longer spacing assumptions. Here the affine restriction \(|d|<q^2\) makes the elementary short-root argument possible.

## Available near-exact high sets and width regimes

If \(V\ge 2\lceil CU\rceil\), choose \(B\) by the [simultaneous middle-difference multiplicity construction](complete-nonsquare-differences.md) applied to an arbitrary specified exact \(V\)-extremizer. It gives \(B\) at symmetric-difference distance \(o(D(V))\), with
\[
                        R\gg \frac{D(V)}{\sqrt V}\,V^{-o(1)} .
\]
Only a fixed factor of separation between the widths is required. In particular, if \(a<b=\limsup\log_nD(n)\), take exact low inputs along widths with \(D(U)=U^{b-o(1)}\). For every \(q\) in the full range and all such \(V\), (2) forces \(\gg D(U)D(V)V^{-1/2-o(1)}\) deletions. It is an absolute obstruction, not a constant relative deletion lower bound.

At the exact balanced square \(U=V=m=q^2\) one may instead use the full-difference part of the same construction. Fix \(0<\delta<1/2\), put \(H=\lfloor m^\delta\rfloor\), and discard the final \(H^2\) positions from the low width. At most \(D(H^2)=o(D(m))\) low points are lost, by the known uniform amplification of \(D\). Now every modular square arrow has \(j\ge H\) in the notation of (1). If \(j<H\), the only possible representatives \(d\) in \((-m,m)\) are \(j^2\) and \(j^2-m\). The former cannot occur in a legal low set and the latter is larger in absolute value than the allowed low span. Equation (1) also yields \(m-e\ge 3j/2-1\), since \(j\le m/2\). Thus every relevant high difference has at least \(\exp(c\log H/\log\log H)\) disjoint witnesses in the completed near-exact high extremizer. Applying the same row bound works on the truncated low set. The example after (1) explains the endpoint loss in this balanced argument.

When \(V\) is much larger than \(U\), the preceding \(R\) can be replaced with one that depends on \(U\) through a fixed auxiliary stride. Let \(W=\lceil CU\rceil\) and let \(J\) be the product of the first \(\lceil 12\log(2W)\rceil\) odd primes. For each nonsquare \(e\le W\), choose a prime \(p_e\) with \(v_{p_e}(e)\) odd, and put
\[
               P_e=4J^2p_e^{v_{p_e}(e)+1}\le4J^2W^2.
\]
This is a square. Choose independent uniform offsets \(x_e\) modulo \(J\). Four differences compare the two tracks \(\{x_e,x_e+e\}\) with the two tracks of another \(e'\). Each is uniform modulo \(J\), and the union bound over both signs and all pairs is \(O(W^2(2/3)^{12\log(2W)})=o(1)\). Choose offsets avoiding all those signed-square coincidences.

If \(V\ge16J^2W^2\), use the templates \(P_e B_e+x_e+\{0,e\}\), where each \(B_e\) is an exact input of width \(\lfloor V/(2P_e)\rfloor\). Across distinct \(e\) they are protected modulo \(J\). Within one \(e\), differences between the two tracks have the odd valuation \(v_{p_e}(e)\), and each track is internally legal by square dilation. All fit inside \(I_V\) after a common shift from \(I_J\). As in the [menu planting argument](affine-square-step-menus-and-deletion.md), a choice of the common shift clears conflicts with any prescribed exact old high set at cost \(O(W(2/3)^{12\log(2W)}D(V))=o(D(V))\). This leaves an \(o(D(V))\)-edited near-exact high set. The \(e\)-template gives at least \(|B_e|\gg D(V)/(J^2W^2)\) disjoint pairs of difference \(e\). The same \(B\) therefore gives (2) with \(R\gg D(V)/(J^2W^2)\), which is \(D(V)U^{-O(\log\log U)}\) by the standard bound on the sizes of the first \(O(\log U)\) primes. This improves the \(V^{-1/2-o(1)}\) normalization once the second width is sufficiently large compared with the first. It still permits a vanishing loss relative to the entire product.

Direct integer recomputation checked all 8,118 signed short-root inequalities for \(2\le q\le36\), including the sharp endpoint at \(q=7\). On the exact low seed \(\{1,3,6,8\}\subset I_9\), the legal high fixture
\[
\{1,3,6,8,27,30,41,47,49,54,62,64,69,75,86,93,99,104,
107,112,114,117,119\}
\]
gave actual disjoint cross-row matchings of sizes \(4,3,6,3,4\) for the five signed modular arrows.
