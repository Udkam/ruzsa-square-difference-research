# A common orientation for genuine square matchings at dense short shifts

Let \(A\subset [0,N)\cap\mathbb Z\) be an exact square-difference-free
extremizer of size \(S=D(N)\). Put \(\Delta=D(N+H)-D(N)\) and
\[
\mathcal H=\{h:1\le h\le H,\ h\equiv3\pmod {36}\}.
\]
Use the original labels on each of the two copies of \(A\). An arrow
\(x\to y\) at phase \(h\) records an actual conflict: \(y+h-x\) is zero
or a signed positive square.

**Joint orientation.** The union over \(mathcal H\) contains no loop and
no pair of opposite arrows, even when the two arrows use different
phases. In fact \(h\equiv3\pmod9\) excludes a loop. If opposite arrows
occur at phases \(h,h'\), two signed squares, allowing zero, add to
\(h+h'\). A difference of squares is impossible because
\(h+h'\equiv2\pmod4\). A sum of squares is impossible because
\(h+h'\equiv6\pmod9\), which is absent from the sumset of
\(\{0,1,4,7\}\) with itself. Two nonpositive squares have nonpositive
sum. This argument does not require the old labels to be far apart.

At each phase choose any largest matching. Its partial map
\(P_h:A\rightharpoonup A\) misses at most \(\Delta\) sources and
targets by Kőnig's theorem: an independent set of labels projects
injectively to a genuine legal set in \([0,N+h)\). In particular,
\(P_{h'}P_h\) is defined on at least \(S-2\Delta\) labels and has no
fixed point, uniformly over every choice of phases and matchings.
On an exact plateau all these maps are permutations. Any probability
mixture of their uniform arrow laws has two uniform marginals and is
supported on the same oriented relation. Its transpose has disjoint
support. A symmetric probability law can put at most half its mass
on this genuine relation, since the relation and its transpose are
disjoint. Thus symmetry of the one-label marginals gives no license
to impose reversal symmetry on an actual joint law.

**The orientation persists for matchings with only deep positive
edges.** For any integer \(Q\ge0\), the sum over the phases of the
number of edges discarded on excluding zero and roots
\(1,\ldots,Q\) is at most
\[
                     S(2Q+1)D(H+1).
\]
Indeed, fix the source \(x\) and the signed square value \(d\), allowing
zero. The phases that allow this value satisfy \(x+d-h\in A\).
Reflection preserves legal sets and the phases lie in an interval
of width at most \(H+1\). Sum over sources and signed values. In
particular, if \(H\to\infty\), \(H=o(N)\), and
\((Q+1)D(H+1)=o(H)\), all but \(o(|\mathcal H|)\) phases have a
matching of size \((1-o(1))S\) on roots larger than \(Q\).
This follows by Markov's inequality, \(|\mathcal H|\asymp H\), and
\(\Delta\le D(H)=o(S)\) by
[uniform amplification](nested-interval-amplification.md).
Both the omission bound and the orientation apply to edges on the
actual integer line.

**A third step has an arithmetic obstruction and a real boundary.**
Consider a directed three-cycle, independently choosing its three
phases in \(\mathcal H\). If the three physical conflict magnitudes
are greater than \(H\), at least one of the three roots is divisible
by three. In this range the signs of the physical conflicts are
the signs of the old-label displacements. The old displacements sum
to zero, so the signs split two against one. If all roots were
units modulo three, the sum of the three signed squares would be
\(1\) or \(-1\) modulo three. It is in fact the sum of the three
phases and hence zero modulo three. Consequently, in any vertex-disjoint
union of deep directed triangles at least one third of the arcs use
a root divisible by three. There is no corresponding one-third claim
for long cycles.

At the true plateau \(D(43)=D(46)=13\) the exact seed
\[
A=\{0,3,5,8,10,22,27,29,32,34,37,40,42\}
\]
has a perfect matching at phase \(3\) containing
\(34\to40\to37\to34\), with signed gaps \(9,0,0\).
The restriction to deep edges still permits genuine three-cycles:
\(0\to33\to199\to0\) at phase \(3\) has signed gaps
\(36,169,-196\), with just one root divisible by three.
The seed \(\{0,33,199\}\) is genuinely legal. It can also be
inserted into an arbitrary exact seed in \(I_N\), \(N\ge200\),
by deleting at most \(6\lfloor\sqrt{N-1}\rfloor\) old points,
including every old point that conflicts with one of the three
insertions. The result has size \(S-O(\sqrt N)\). For that near-extremal
seed, a largest matching at phase \(3\) misses
\(O(\sqrt N)+\Delta\) labels. Deleting the at most six arcs incident
to the three distinguished labels, then adding the cycle, gives a
matching of size \(S-O(\sqrt N)-\Delta\) containing the deep cycle.

This excludes a reversible approximation to the joint Hall laws
even for a dense set of shifts and all but a vanishing proportion of
deep matched labels. The directed relation can still carry long
permutation cycles. The argument does not bound their contribution
or derive an inequality comparing different polynomial scales of
\(D\).

The [integer check](../../work/check_dense_oriented_true_square_shifts.py)
reuses the exact interval solver and checks the orientation, short
root budget, and both three-cycle examples.
