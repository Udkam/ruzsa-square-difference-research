# Coupled opposite square-step covers and the cost of eliminating their anchors

Use the notation of [the one-cover overlap identity](opposite-square-step-windows-at-two-true-jumps.md). Fix a common host interval \([0,N)\), a positive square \(Q\), and a positive square \(T=N-Q\). For each cut \(i\), take true jumps \(u_i,v_i\), a square \(R_i\ge Q\), and an offset \(b_i=R_i(v_i-1)\) such that \(Q(u_i-1)+b_i=T\) and \(R_i\le Qu_i\). The left window is \([0,b_i+R_i)\), the right window is \([b_i,N)\), and their overlap is \([b_i,b_i+R_i)\). Choose distinct offsets when using the following cut graph.

## Joint saturation demands on a genuine host

Let \(A\subset[0,N)\) be legal and \(S=|A|\). The numbers of saturated right and left fibres on cut \(i\) are at least
\[
  L_i^+(S)=(S-D(b_i)-Q(D(u_i)-1))_+,
 \qquad
  L_i^-(S)=(S-D(N-b_i-R_i)-R_i(D(v_i)-1))_+ .                 \tag{1}
\]
For example, the right window contains at least \(S-D(b_i)\) points, and every unsaturated right fibre holds at most \(D(u_i)-1\) points. The left argument uses the other end interval.

Set \(R_* =\max_i R_i\), \(X_0=A\cap[0,R_*)\) and \(X_T=\{0\le j<Q:T+j\in A\}\). These are sets of integral labels, and they are disjoint since \(T\) is square. On the cut graph with vertices \(b_i\), adjacency means that the offsets differ by a positive square. Write \(\alpha_\lambda(B)\) for the maximum weight of an independent subset of a menu \(B\), with nonnegative weights \(\lambda_i\) on the cuts. For \(B_*=\{b_i\}_i\) and \(B_j=\{b_i:j<R_i\}\), the same unedited host obeys
\[
\boxed{\quad
 \sum_i\lambda_i(L_i^+(S)+L_i^-(S))
 \le |X_T|\alpha_\lambda(B_*) +\sum_{j\in X_0}\alpha_\lambda(B_j).
 \quad}                                                     \tag{2}
\]
A saturated right fibre with label \(j\) requires \(b_i+j,T+j\in A\). A saturated left fibre with label \(j\) requires \(j,b_i+j\in A\). For each label, the same endpoint type is used on every participating cut, since \(X_0\) and \(X_T\) are disjoint. The occupied positions \(b_i+j\) for that label enforce independence in the cut graph. This proves (2) after summing labels and using (1). A capacity-only upper bound on its right side is
\[
 \min\{R_*,D(Q)+D(R_*)\}\,\alpha_\lambda(B_*).
\]
More complete tests may also compare endpoints from different labels, which (2) does not use. For \(Q=R_i=1\), both demands in (1) are zero throughout the size range permitted by that cut's own square-overlap bound. In fact \(D(b_i)=D(v_i)-1\) and \(D(N-b_i-R_i)=D(u_i)-1\), so both expressions in (1) equal \((S-D(u_i)-D(v_i)+2)_+\). Thus an independence saving in the cut graph need not create any tightening.

## A limitation of coupling through saturated fibres alone

Consider a relaxation where each cut has its own local configuration of common size \(s\). A configuration obeys any specified deletion-closed one-cut tests and is square-difference-free separately in the two windows of that cut. Coupling tests use only the tables of saturated fibre pins, and must accept when all tables are empty. They can include every square constraint among all pinned sites of all cuts. The local configurations and all other occupancy data are allowed to differ between cuts.

Let \(s_*\) be the minimum of the individual maximum permitted sizes over the cuts. There are separate local configurations of size \(s_*\), by deletion closure. Remove the occupied anchors of every saturated fibre from each configuration. Its two anchor sets lie in the same overlap of length \(R_i\). This overlap is legal since it lies inside either one-cut window. At most \(D(R_i)\) sites are removed. Each saturated fibre loses its anchor, and further deletions cannot saturate a fibre. Each configuration can therefore be trimmed to the same size \((s_*-D(R_*))_+\) with its entire pin table empty. All coupling tests then accept. This proves the maximum possible improvement from this relaxation is at most \(D(R_*)\).

In the genuine square problem the uniform amplification bound \(D(N)\gg (N/H)^\gamma D(H)\) holds for integers \(1\le H\le N\) and a fixed \(\gamma>0\), by integer comparison with [the nested-interval amplification](nested-interval-amplification.md). Since \(R_i(v_i-1)\le N\), along families with \(\min_i v_i\to\infty\) one has \(D(R_*)=o(D(N))\). The independent relaxation already has \(s_*\ge D(N)\), since an actual extremizer is admissible. The extra loss from arbitrary saturated-pin coupling is therefore subrelative on this regime. This statement concerns what can be proved with the stated relaxation. It does not alter an extremizer or produce distinct cut configurations inside one exact host.

The same argument extends to coupling only nearly saturated fibres with specified rank thresholds. On the right of cut \(i\), delete the first \(Qh_i^+\) positions of the right window. On the left, delete the final \(R_ih_i^-\) positions of the left window. Every remaining right and left fibre has at most \(D(u_i-h_i^+)\) and \(D(v_i-h_i^-)\) points, respectively. Thus all above-threshold tables empty at cost at most \(D(Qh_i^+)+D(R_ih_i^-)\) per cut. If these strips each have width \(o(N)\) uniformly across cuts, amplification again makes their cost \(o(D(N))\). A relative saving must use shared occupancy information beyond these isolated rank tables, or must include thresholds for which every uniform strip deletion is macroscopic.

## Finite contrasts

At \(N=26,Q=1\), the distinct feasible cut offsets are \(5,8,10,15,20\). None of their positive differences is square. The mixed-step cut \((Q,R,u,v)=(1,4,6,6)\) nevertheless has a forced left saturation at size \(D(26)=10\). At \(N=50,Q=1\) there are nine distinct feasible offsets. Their cut graph has independence number seven, but every demand in (1) is zero at size \(D(50)=14\). Both are actual capacity computations with the same true jumps as in the one-cover lemma.

[Integer verification](../../work/check_coupled_opposite_square_step_covers.py) checks 46 exact-host weighted inequalities, 386 individual anchor erasures, and 1,544 strip bounds.
