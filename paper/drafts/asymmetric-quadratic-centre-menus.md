# Sparse-deletion obstructions across many asymmetric quadratic centres

Let \(D(X)\) be the square-difference-free capacity of \(I_X=[0,X)\cap\mathbb Z\), and let \(Y\ge X\). Choosing a prime \(7X<\ell<14X\) by Bertrand's postulate, consider the jointly quadratic maps
\[
               P_z(x,y)=15x^2-10zx+\ell y .                  \tag{1}
\]
For \(|z|=O(X)\) they have image diameter \(O(XY)\) on \(I_X\times I_Y\), even without an upper bound on \(Y/X\). The centre identity is
\[
    x'=4x-z\ne x \quad\Longrightarrow\quad
    P_z(x',y)-P_z(x,y)=(15x-5z)^2>0.                         \tag{2}
\]
The balanced version of this identity gives an adaptive matching for an individual centre. Here many different centres on the same two seeds are considered together. [Balanced deletion estimates](disjoint-square-conflicts-in-quadratic-recoding-menus.md)

## One common low seed and many fixed-fraction obstructions

Choose any prime \(5\le p\le\sqrt X/8\), let \(M=\lfloor X/(32p^2)\rfloor\), and take an exact \(M\)-extremizer \(S\). Use the same low seed for every centre:
\[
 A=\{pi+p^2(4s+2):0\le i<p,\ s\in S\}
   \ \cup\ \{pi+p^2(16s+8):0\le i<p,\ s\in S\}.            \tag{3}
\]
This seed lies in \(I_X\). Within one \(i\)-fibre the two parts are individually legal by square dilation and their cross differences, after dividing by \(p^2\), are two modulo four. Differences between two distinct \(i\)-fibres have \(p\)-adic valuation one. Consequently \(A\) is genuinely legal and has size \(2pD(M)\gg D(X)/p\), the latter by partitioning the length-\(X\) interval into intervals of length at most \(M\).

For each centre \(z=pj\) with \(0\le j<p\), choose all \(i\) with \(0\le4i-j<p\). There are at least \(\lfloor p/4\rfloor\) such \(i\), and for every \(s\in S\) one has
\[
   4\bigl(pi+p^2(4s+2)\bigr)-z=p(4i-j)+p^2(16s+8)\in A.
\]
The pairs are disjoint and obey (2). For these centres (1) is injective on \(A\times I_Y\). Indeed, equality modulo \(\ell\) implies \(\ell\mid (x-x')(3(x+x')-2z)\), since \(\ell\nmid5\). The second factor is strictly positive and below \(\ell\): every \(x\in A\) is at least \(2p^2\), \(z<p^2\), and \(x<X\). The first factor can be zero modulo \(\ell\) only when \(x=x'\). Equality of the full outputs then also forces equality of the second coordinates.

For any legal \(B\subset I_Y\), repeat all these pairs for every \(y\in B\). Each of the \(p\) formulas on this **same** pair of inputs therefore needs at least
\[
 \lfloor p/4\rfloor D(M)|B|
\]
deletions, a fraction at least \(\lfloor p/4\rfloor/(2p)\ge1/16\) of its actual image. No duplicate labels enter this count. Taking \(B\) exact makes its size \(D(Y)\). If the number \(p\) of centres is subpolynomial in \(X\), then (3) still has \(D(X)X^{-o(1)}\) points. Hence choosing among an unbounded, subpolynomial-size progression of centres after seeing the seeds cannot achieve vanishing deletion proportions for this family, even with arbitrarily asymmetric widths.

## Many adaptive centres for an arbitrary exact low seed

Let \(A\subset I_X\) now be arbitrary legal of size \(S\ge2\). For each integer \(z\in[-(X-1),4(X-1)]\), let \(m_z\) count ordered distinct pairs \((x,x')\in A^2\) with \(x'=4x-z\). Then \(\sum_z m_z=S(S-1)\) and \(m_z\le S\). At least \((S-1)/2\) centres have \(m_z\ge S(S-1)/(10X)\): smaller terms can account for at most half the sum. For every one of these centres the pairs contain a matching of size at least \(m_z/3\), since \(x\mapsto4x-z\) is injective and the graph of the ordered pairs has maximum degree at most two.

Repeat this matching for the whole of \(B\subset I_Y\). The polynomial congruence for a given output modulo \(\ell\) has at most two possible values of \(x\), since it is quadratic with nonzero leading coefficient and \(X<\ell\). Each such \(x\) allows at most one \(y\) for that output value. Hence the resulting actual edge multigraph has maximum degree at most two, and a further factor of at most three extracts disjoint output edges. At least \(m_z|B|/9\) integer deletions are necessary for each of those centres. For exact inputs this is \(\gg D(X)^2D(Y)/X\). It is an absolute deletion lower bound for a large set of centres, while the fixed-fraction result above uses the structured low seed. Neither statement puts a lower bound on the cost for all quadratic recodings or rules out a constant-factor multiplication estimate for \(D\).

A direct integer check at \(X=20{,}000\), \(Y=90{,}000\), and \(p=7\) gave matching sizes \(168,84,168,154,154,98,168\) on the same structured low seed and a 14-point high seed. At exact low width 26, there were 59 centres above the adaptive count threshold. These finite checks use the interval capacities and matching routines from the linked balanced study.
