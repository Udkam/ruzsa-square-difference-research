# Square-residual phases that retain complete affine rows

Let $A\subset I_U=[0,U)$ be a genuine square-difference-free low seed. Put whole copies of this same seed in rows with high labels $b\in B\subset I_V$, initially at $A+mb$ for a prescribed integer coefficient $m$. A row may receive one integer phase, independent of which low point is selected. This note gives a positive local repair and a quantitative condition for combining it across the true row graph.

## One long gap can be repaired by a phase of order the square root of the seed width

Let $t=mh$ for one positive high gap $h$. Choose the square $r^2$ nearest to the positive integer $t$, taking the smaller root at a tie, and put $e=t-r^2$. Then $|e|\le r$. Choose a positive square $s^2\le r$ nearest to $|e|$ subject to this bound, and let
$$
                         \delta=\sigma s^2-e,
      \qquad \sigma=\begin{cases}1&e\ge0,\\-1&e<0.\end{cases}
$$
It follows that $t+\delta=r^2+\sigma s^2$ and $|\delta|\le2\sqrt r+1$. If $r>U$, every square other than $r^2$ has distance at least $2r-1-s^2\ge r-1>U-1$ from the repaired centre. For the remaining square, the required low difference is $-\sigma s^2$, a nonzero square in absolute value. It cannot occur in $A-A$. Thus the two complete rows have no true cross square edge after setting their phase difference to $\delta$. In the balanced long-gap regime $t\asymp U^2$ with $r>U$ this phase is $O(\sqrt U)$, uniformly in the freely specified $m$ and in the whole low seed.

## A row-graph condition for a genuine near-product cardinality

Fix a phase radius $T$ and assume $m\ge U+2T$. Build the actual potential row graph on $B$ by putting an edge $b<b'$ when some square lies within $U-1+2T$ of $m(b'-b)$. On an edge whose nearest root exceeds $U$, assign the required signed phase difference $\delta$ from the preceding formula. On the other edges no universal correction is assumed. Choose any phases $s_b\in[-T,T]$. Mark as bad each edge with no assigned correction, or whose correction is not realized by $s_{b'}-s_b$. If $R$ is a vertex cover of these bad edges, then
$$
                 D\big(m(V-1)+U+2T\big)\ge |A|(|B|-|R|).            \tag{1}
$$
Indeed omit only the rows with labels in $R$. Each surviving potential edge receives its exact universal repair. A nonedge cannot acquire a square under any such phases because the original band included the full $2T$ shift allowance and all possible low differences. The retained rows are disjoint and retain every low point. An overall shift by $T$ puts the result in the stated interval.

To find candidate phases, choose a spanning forest of the eligible edge graph and add the assigned differences from a root in each component. This satisfies every forest edge. An eligible nonforest edge is unsatisfied precisely when its signed correction sum around the forest cycle is nonzero. If the forest depths are at most $L$ and all nearest eligible roots are $O(U)$, all potentials have magnitude $O(L\sqrt U)$. For a fixed choice that fits the original radius bound, the number of omitted rows needed for contradictions is at most the number of offending nonforest edges, with the actual vertex-cover bound in (1) often smaller. Cycles whose sums vanish are harmless.

When $A,B$ are true exact seeds and the conditions yield $|R|=o(D(V))$, $m=O(U)$ and $T=O(U)$, (1) is a **real** near-multiplicative bound, even at width $UV$ up to a constant via interval subdivision. It is a sufficient test on the actual row graph, and the hypothesis is not known for arbitrary asymptotic extrema. In particular short active high gaps with small roots may contribute a large bad-edge cover.

## One large high squareclass can be handled simultaneously without a forest

Let $c$ be a positive squarefree integer and choose $m=cq^2$ with $q\ge1$. Use the phase $s_b=\lfloor b/c\rfloor$ for every row. For any high gap $h=ck^2$, both high labels have the same residue modulo $c$, and the phase difference is $k^2$. The physical centre is exactly
$$
                               (cqk)^2+k^2.
$$
Thus all edges of this high squareclass are protected at once whenever the other square roots cannot enter the low window, for example if $2cqk-1-k^2>U-1$ for every occurring $k$. This is a true integer identity, and the phases are bounded by $V/c$. For $c\asymp U\asymp V$ a sufficiently large bounded $q$ suffices and the phases are bounded. This only protects the nominated class, with any other true conflicts still to be resolved in (1).

## Sharp phase scale and a complete exact-seed example

The local $\sqrt U$ phase scale cannot be replaced uniformly by $o(\sqrt U)$ if every low label must be preserved. For $k\equiv1\pmod4$ put $e=k(k+1)$, $a=2k$, $r=e+a(a+1)$, $m=r-a$, $h=r+a+1$, and $U=3e$. The high gap is $h=5k(k+1)+1\equiv3\pmod4$, so the two high rows can come from the genuine legal high seed $\{0,h\}$. The freely prescribed values satisfy $mh=r^2+e$ and $m,h\asymp U$. Every relative phase $|\delta|<k$ leaves $e+\delta$ strictly between $k^2$ and $(k+1)^2$, with size at most $U/2$. For an actual width-$U$ legal low seed with every positive nonsquare difference up to $U/2$ represented, this forces a true square edge via root $r$. Such a low seed can be made within $o(D(U))$ edits of any specified exact extremizer by the existing marking construction. On the same example $\delta=-k$ makes the residual $k^2$ and isolates $r$, so it repairs the whole seed. [Genuine difference-marking construction](complete-nonsquare-differences.md)

For a complete unedited pair, take $U=11$, $V=13$, $m=68$, and the true exact seeds
$$
               A=\{0,3,5,8,10\},\qquad B=\{0,2,5,7,10,12\}.
$$
There are nine edges in the potential graph with radius $T=1$. Seven high pairs support true square edges in the unshifted layout. The phases $(1,0,1,0,1,0)$ in the displayed order of $B$ satisfy every prescribed correction, including those on cycles. All 30 original labels then give an actual legal set in $I_{827}$. The full integer graph and the endpoint capacities were independently verified. [Integer verifier](../../work/check_square_residual_affine_phase_repair.py)

The same verifier checks 39,990 isolated-root repairs, 2,626 phase values in the sharpness examples, and nine repairs on a common large squareclass.
