# Joint high differences in affine row deletion

Let \(A\subset I_U\) and \(B\subset I_V\) be square-difference-free, and take \(m=q^2\ge U\). The output coordinates \(x+mb\), with \(x\in A,b\in B\), are distinct. A legal output is obtained by deleting a vertex cover of the actual square-edge graph on these coordinates. This note concerns proportional deletion and actual common support across row pairs. It complements the [short-root obstruction for lightly trimmed rows](short-root-rigidity-for-adaptive-affine-products.md).

## A joint high-difference moment

For a nonzero signed high difference \(h\), let \(u_h(x)\) count the low neighbours \(z\in A\) for which \(|mh+z-x|\) is a positive square. One may restrict to any chosen range of square roots. Put \(B_h=\{b\in B:b+h\in B\}\). Give each retained true square edge of high-difference magnitude \(|h|\) a nonnegative weight \(w_{|h|}\). Use the same root condition in both orientations. There are no square edges of high difference zero. The weighted degree is then
\[
 d_w(x,b)=\sum_{h\ne0}w_{|h|}u_h(x)1_{B_h}(b).
\]
In particular, the second degree moment is exactly
\[
 \sum_{x,b}d_w(x,b)^2=
 \sum_{h,k\ne0}w_{|h|}w_{|k|}
 \left(\sum_x u_h(x)u_k(x)\right)|B_h\cap B_k|.\tag{1}
\]
The term \(|B_h\cap B_k|\) is a count of actual triples \((b,b+h,b+k)\), with their common original label retained. Pairwise high representation counts cannot determine these terms.

Let \(W\) be the total weight of the chosen square edges and write \(w(e)\) for the weight of an edge. If \(W>0\), every deletion has size at least the following matching bound:
\[
 \nu\ge \frac{W^2}{\sum_{x,b}d_w(x,b)^2-\sum_e w(e)^2}.\tag{2}
\]
For a proof, independently give each positive-weight edge an exponential clock with its weight as rate, and keep it if its clock rings before every incident edge. These edges form a matching. An edge \(uv\) survives with probability \(w(uv)/(d_w(u)+d_w(v)-w(uv))\), since the exponential rates add on the competing edges. Weighted Cauchy–Schwarz gives (2) after summing these probabilities. Also, for any actual deletion set the sum of weighted degrees on the deleted vertices is at least \(W\), so the decreasingly sorted degrees give a separate bound via their top partial sums.

There is an arithmetic specialization. Take only high shifts \(h=\pm2s^2\) with \(2s^2\le H\), and roots greater than \(m/2\). For a fixed \(x,h\), at most one low coordinate gives such an edge, since the available low span is less than \(m\) and the square gaps in that root range exceed \(m\). Thus \(u_h\) is an indicator, say of \(A_h\). For a fixed magnitude \(h>0\), an old high point cannot have both \(b+h,b-h\in B\), since those two points would be separated by the square \(2h\). Consequently each magnitude by itself gives a matching of actual square edges. If \(E\) is their total number of edges and \(J\) counts unordered pairs of chosen edges sharing an output endpoint, (2) becomes
\[
                         \nu\ge E^2/(E+2J).\tag{3}
\]
For distinct signed shifts \(h,k\) of this form, the contribution to \(J\) is \(|A_h\cap A_k||B_h\cap B_k|\). For each fixed positive difference \(d\le2H\), there are \(O(\tau(d))\) pairs of signed shifts with that difference, by factoring a difference of squares or counting representations by a sum of two squares. Each pair of actual high targets at distance \(d\) determines the common old point once the shifts are given. Since \(B\) has at most \(|B|D(2H+1)\) pairs at separation at most \(2H\), we obtain
\[
 J\ll \Lambda |B|D(2H+1)\max_{d\le2H}\tau(d),
 \qquad \Lambda=\max_{h\ne k}|A_h\cap A_k|.\tag{4}
\]
Thus sufficiently many genuine edge matchings with bounded joint endpoint overlap force proportional deletion even when no individual high difference carries a positive fraction of the output. In terms of the output size \(n=|A||B|\), the measured condition for (3) is \(E^2\gg n(E+J)\), with (4) available if the exact joint moments have not been counted. This criterion still requires the simultaneous supply of \(E\) and low overlap. It does not follow merely from the existence of many individual high-difference witnesses.

## An exact obstruction to composing proportional pair quotas

With exact seeds
\[
 A=\{2,4,7,9,12,14,17,19,22,24\}\subset I_{25},\qquad
 B=\{0,3,6,8,11,13,18,21,23,26\}\subset I_{27},
\]
we have \(D(25)=D(27)=10\). Set \(q=7\) and consider rows \(2,14,22\). The three cross-row graphs are literal matchings, of sizes \(5,6,5\) on pairs \((2,14),(2,22),(14,22)\), respectively. Every pair of rows can retain seven sites in each. For rows 2 and 22 to both retain seven, their six deletions must cover the size-six matching with exactly one deleted endpoint per edge, three on each side. The 20 choices of which three edges to cover in row 2 force at least six distinct deletions from row 14. Ten choices force six and ten force seven. Consequently the three rows cannot all retain a seventy-percent share. The obstruction comes from which actual high labels the pair matchings use, even when the bipartite matching sizes and separate pair quotas are known.

For a second instance use the exact seeds
\[
 A=\{0,5,8,13,15,18,20,23,26,28\},\qquad
 B=\{6,8,11,13,16,18,21,23,26,28\}\subset I_{29},
 \qquad D(29)=10.
\]
The full menu \(29\le q^2\le58\) consists of \(q=6,7\). The two actual output graphs on 100 vertices have 104 and 125 edges. In each graph the top-degree cover bound alone forces at least 33 deletions. Exact minimum covers have sizes 45 and 44. Thus choosing the map after these exact seeds are known still forces deletion of at least 44 percent at this finite scale. The independent checker recomputes all candidate edges, the signed high-difference moments, and the cover minima without a continuous relaxation.
