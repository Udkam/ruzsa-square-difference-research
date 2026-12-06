# Joint replacement with distinct third blockers

Let \(A\subset I_N\) be square-difference-free, with deficit \(b=D(N)-|A|\). Fix an old set \(P\subset A\) of common blockers, such as the old points in two anchor windows. Let \(C\subset A\setminus P\) be a set of old points lying in the occupied third cells. Take distinct candidate sites outside \(A\) and define \(F_x\) for \(x\in C\) by the requirement that each candidate in \(F_x\) have \(x\) as its only old blocker outside \(P\). The fibres are disjoint. We use the full old blocker sets, even if a candidate could be witnessed by more than one anchor pair. Write \(r_x=|F_x|\), let \(e_x\) count square edges within \(F_x\), and let \(e_{xz}\) count square edges between \(F_x,F_z\).

## Sampling and the cost of activating a third point

For every \(0<p<1\), one has
\[
\begin{split}
 &\sum_x\bigl(pr_x-1+(1-p)^{r_x}\bigr)
  -p^2\sum_x e_x
  -p^2\sum_{x<z}e_{xz}
       \bigl(1-(1-p)^{r_x-1}\bigr)\bigl(1-(1-p)^{r_z-1}\bigr) \\
 &\hspace{35mm}\le b+|P|.
\end{split}\tag{1}
\]
Terms for empty fibres can be omitted. Sample every candidate independently with probability \(p\). Discard any singleton occupied fibre before repairing edges. Each such fibre would contribute one new point and cost its one third blocker. The expected surplus over third blockers after dropping singleton fibres is the first sum. Repair square edges by deleting an endpoint of each surviving edge. Each deletion reduces the surplus by at most one. For an internal edge the event that both endpoints are sampled already activates its fibre, so the repair bound charges that edge with probability \(p^2\). For a cross edge, both endpoints must be sampled and each of their distinct fibres must contain at least one other sampled site. The exact probability is the factor multiplying \(e_{xz}\) in (1). All remaining blockers can be removed from \(P\) together with the third labels of the occupied fibres. The resulting legal set gives (1) by taking expectations.

The upper bound \(|P|\) can be replaced by the exact expected number of anchor points hit before square repair but after discarding singleton fibres. For \(a\in P\), put \(d_{xa}=|\{y\in F_x: |y-a|\text{ is a positive square}\}|\). Within one fibre the probability of at least one active hit at \(a\) is
\[
 \sigma_{xa}=1-(1-p)^{d_{xa}}-d_{xa}p(1-p)^{r_x-1}.
\]
The subtraction removes cases where the sole sampled point happens to hit \(a\). The exact bound on the expected anchor cost is \(\sum_{a\in P}[1-\prod_{x\in C}(1-\sigma_{xa})]\). The repair can further reduce the number of actual old hits.

Let \(Q\) be the number of nonconflicting pairs within fibres, \(T=\sum_x\binom{r_x}{3}\), and \(V=\sum_{x<z}e_{xz}(r_x-1)(r_z-1)\). The first three orders of inclusion-exclusion in the activation probability and the union bound for each of the two cross occupancies give the convenient consequence
\[
                  p^2Q-p^3T-p^4 V\le b+|P|.\tag{2}
\]
Thus extra compatible sites at one third point enter at second order. Square conflicts between different third fibres enter at fourth order, because a singleton can be given up together with its deletion charge. If each third point has only one candidate, (1) certifies zero surplus. Additional occupied third cells by themselves do not give an improvement.

## A sharper bound when square offsets to the third points are fixed

Suppose the candidates are partitioned into ordered disjoint leaf windows \(J_i\), and an integer \(d_i\) satisfies \(x=y+d_i\) for every leaf \(y\in J_i\) assigned to a third point \(x\in C\). One visible square between \(J_i\) and a third-point band gives such a signed offset when the two windows are disjoint. As before all other actual blockers must be in \(P\).

For windows \(J_i<J_j\), each visible square \(s^2\) gives a potential forbidden third-point difference \(s^2+d_j-d_i\). Let \(\mathcal D\) collect the distinct absolute values of the nonzero nonsquare differences thus obtained. Square values can be discarded because \(C\subset A\) is independent. For each \(x\), put \(w_x=(\alpha(F_x)-1)_+\), where \(\alpha(F_x)\) is the largest independent subset of the true fibre. On the positive-weight third points put a graph \(H\) with an edge between points whose distance lies in \(\mathcal D\). Then
\[
 \sum_{x:w_x>0}\frac{w_x}{1+\deg_H(x)}\le b+|P|,
 \qquad
 \sum_x w_x\le (1+2|\mathcal D|)(b+|P|).\tag{3}
\]
To see this, choose an independent subset of \(H\). Replace each chosen third point by a maximum independent subset of its fibre. Two leaves in the same window have the same difference as their old third points. Across windows a positive square difference would force the indicated forbidden difference. Different chosen fibres can therefore be combined, and paying for \(P\) leaves a gain of the sum of the selected weights. The weighted greedy bound follows by keeping vertices earlier than all their neighbours in a uniform ordering. The maximum degree is at most \(2|\mathcal D|\). The set \(\mathcal D\) can be restricted to differences actually attained on these third points.

## Three occupied third cells on an exact interval

Use the untouched exact host
\[
 A=\{0,5,10,18,20,23,28,31,33,38,50,52,55,57,60,62\}\subset I_{63},
 \qquad D(63)=16.
\]
Take \(P=\{0,5,20,31,50\}\) and the following sites from distinct fibres.

| Third blocker | Exterior site | Other actual blockers |
| --- | --- | --- |
| \(52\) | \(16\) | \(0,20\) |
| \(52\) | \(36\) | \(0,20\) |
| \(55\) | \(30\) | \(5,31\) |
| \(57\) | \(21\) | \(5,20\) |
| \(57\) | \(41\) | \(5,50\) |

The pairs at 52 and 57 are independent. Among the four sites with positive fibre weight there is just the edge \(16,41\), of square difference 25. It incurs a repair at probability \(p^4\). The edge \(21,30\) has no repair cost after the singleton fibre at 55 is discarded. Thus the exact surplus over the third blockers is \(2p^2-p^4\). In the length-6 windows starting at 16 and 36, and the singleton window at 30, the signed square offsets to the band \([52,58)\) are respectively \(36,16,25\). On the positive-weight third points the only possible forbidden nonsquare difference is 5, which is realized by the cross edge. These data exhibit both the useful within-fibre multiplicity and the true cross constraint on one exact host.

The bounds constrain actual repeated use of third points. Supplying many occupied third cells by localization does not ensure repeated compatible candidates at a given third point, and the geometric bound further needs control of the number of different forbidden shifts.
