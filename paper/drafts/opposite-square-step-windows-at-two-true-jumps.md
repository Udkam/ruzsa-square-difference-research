# Opposite square-step windows at two true jumps

Write \(D(n)\) for the maximum size of a subset of \([0,n)\cap\mathbb Z\) with no positive square difference, with \(D(0)=0\). An integer \(u\) is a true jump if \(D(u)>D(u-1)\). In that case the increment is one, and each size-\(D(u)\) set in \([0,u)\) contains both endpoints. Otherwise a one-step shift or truncation would place it in an interval of length \(u-1\).

## Exact accounting on the overlap

Let \(Q,R\) be positive squares and let \(u,v\ge2\) be true jumps. Assume \(Q\le R\le Qu\) and put
\[
 a=Q(u-1),\qquad b=R(v-1),\qquad n=a+b+Q.
\]
Work with any legal \(A\subset[-b,a+Q)\). Consider its right window \([0,a+Q)\) in the square-step fibres of step \(Q\), and its left window \([-b,R)\) in the square-step fibres of step \(R\). The overlap \(J=[0,R)\) contains all the anchor positions below.

For \(x\in[0,Q)\), let \(c_+(x)\) be the number of points of \(A\) in \(x+Q[0,u)\). For \(x\in[0,R)\), let \(c_-(x)\) count the points in \(x-R[0,v)\). All ranges of labels and quotients here are integral. Define
\[
\begin{aligned}
 E_+ &= \{x:c_+(x)=D(u)\},&\qquad E_-&=\{x:c_-(x)=D(v)\},\\
 \Delta_+&=\sum_{0\le x<Q}(D(u)-1-c_+(x))_+,&
 \Delta_-&=\sum_{0\le x<R}(D(v)-1-c_-(x))_+.
\end{aligned}
\]
Since both steps are squares, the quotient support in each fibre is legal. The exact jump hypothesis gives \(x,x+a\in A\) for \(x\in E_+\), and \(x-b,x\in A\) for \(x\in E_-\). In particular \(E_+\cup E_-\subset A\cap J\). For any integer \(c\le d\) one has \(c=d-1+1_{c=d}-(d-1-c)_+\). Sum this identity over each family of fibres, then subtract the double count \(|A\cap J|\). This gives
\[
\begin{split}
|A|={}&Q(D(u)-1)+R(D(v)-1)+|E_+\cap E_-|\\
&-\Delta_+-\Delta_- - |(A\cap J)\setminus(E_+\cup E_-)|.
\end{split}                                                     \tag{1}
\]
Every term describes an actual unmodified subset of the same host. In particular, no assumption on the distribution of the extremizer among fibres is used.

Define \(K_{a,b}(Q)\) to be the maximum cardinality of \(B\subset[0,Q)\) such that \((B-b)\cup B\cup(B+a)\) is legal. Then \(E_+\cap E_-\) is an admissible \(B\). Applying (1) to an exact extremizer at width \(n\) yields
\[
 D(n)\le Q(D(u)-1)+R(D(v)-1)+K_{a,b}(Q).                      \tag{2}
\]
The three-copy capacity can be determined on just \(Q\) vertex labels. Reject a label with an internal square difference among its three sites. Join two labels when there is a positive square difference among their sites. Independent sets in this graph are exactly the possible sets of shared labels.

If \(a+b\) is a positive square, then \(K_{a,b}(Q)=0\) and
\[
\boxed{D\bigl(Q(u-1)+R(v-1)+Q\bigr)
\le Q(D(u)-1)+R(D(v)-1).}                                    \tag{3}
\]
In this case the slack in (3) is exactly the sum of the three nonnegative deficits in (1), for every exact host. At equality every fibre is within one point of its local capacity, and every occupied overlap site anchors a saturated fibre on exactly one side. For \(Q=R\), the estimate also follows by first applying the step-one inequality to each separate common residue. When \(Q\ne R\), a single common-residue argument need not preserve the two capacities of lengths \(u\) and \(v\), but the same overlap identity still applies.

## A finite tight case and the scale of the saving

Take \(Q=1,R=4,u=v=6\), so \(a=5,b=20,n=26\). Here \(D(5)=2,D(6)=3\) and \(a+b=25\), giving \(D(26)\le10\). The independent capacities of the two ordinary windows of lengths \(6,24\) sum to \(13\). Even minimizing \(D(j)+D(26-j)\) over ordinary disjoint two-interval splits gives \(11\). The bound \(10\) is attained, and (1) describes all exact hosts in this cover. The same width also admits the heterogeneous distinct-height choice \((Q,R,u,v)=(1,4,18,3)\). It gives \(D(26)\le11\) and has one unit of slack. The equal-step implication at width 26 can also attain the bound 10 with a different cover.

The guaranteed saving in (3) relative to the sum of the individual fibre budgets is \(Q+R\). With both \(u\) and \(v\) tending to infinity, the relative saving against that sum tends to zero, since \(D(u),D(v)\to\infty\). Thus this accounting alone does not bound the growth exponent at all large scales. A quantitative improvement would need a growing average contribution from the explicit fibre deficits or overlap deficit in (1), or a coupled family of covers that amplifies the saving. The equality case identifies the exact structure such an improvement would need to exclude.

[Finite verification](../../work/check_opposite_square_step_windows.py) recomputes the capacities and the tight case. It checks 646 exact-host identities across 69 parameter choices at widths at most 30, including 10 choices with square outer separations.
