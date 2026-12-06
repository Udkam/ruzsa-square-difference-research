# Sharp size of sets whose gaps pass local square tests

Let \(S\ne\varnothing\) be a fixed finite set of primes, each equal to 2 or \(3\bmod4\). Call a subset of \([0,N)\cap\mathbb Z\) a clique if **every positive gap is a square in \(\mathbb Q_p\) for every \(p\in S\)**. Let \(J_S(N)\) be the maximum size of a clique, and \(J_S^-(N)\) its maximum with the additional condition that **none** of its positive gaps is an integer square.

For odd \(p\in S\) take \(b_p=p^2\), and let \(t_p\) be the maximum length of a list of distinct residues modulo \(p\) in which every later minus earlier residue is a square. It is the largest transitive subtournament in the Paley tournament. Put \(b_2=16,\ t_2=2\). Then
\[
      J_S(N)\asymp_S J_S^-(N)\asymp_S N^{\gamma_S},\qquad
      \gamma_S=\left(1+\sum_{p\in S}\frac{\log b_p}{\log t_p}\right)^{-1}.
                                                               \tag{1}
\]
For example at 2 alone the exponent is \(1/5\), at 3 alone it is \(\log 2/\log18\), and for \(\{2,3\}\) it is \(\log 2/\log288\). This is a complementary problem to [local avoidance](finite-prime-square-difference-exponents.md). In particular, finding a polynomial-size clique at these fixed primes does not by itself contradict true integer avoidance, even if the clique attains the full possible exponent.

## Chronology gives the upper bound

In the increasing sequence of a clique, the points in each residue class modulo \(b_p^k\) occur consecutively. Otherwise two successive positive gaps through a point outside the class would add to a multiple of \(b_p^k\). Their valuations below that precision must agree. At odd \(p\), two square units cannot sum to zero modulo \(p\), since \(-1\) is nonsquare. At 2 their sum has valuation exactly one, and adding one to the common even valuation still leaves it below the even precision.

At each prefix for odd \(p\), divide by its square place factor. There are at most \(t_p\) next first digits in chronological order, since each forward difference of distinct first digits is a unit square. For each first digit there is just one possible second digit, since valuation one is excluded. At 2 there are at most two next residues modulo 16. Within a parity the residue modulo 4 is unique, and there is at most one lift modulo 16 of each residue modulo 8. If both parities occur, fix one point of the opposite parity. The differences from it must be \(1\) or \(-1\bmod8\). Only one of these two classes has the required residue modulo 4, so each parity now gives only one class modulo 16.

Thus after choosing depths \(k_p\) the joint partition is into at most \(1+\sum_p(t_p^{k_p}-1)\) chronological runs. In a run successive points are separated by at least \(P=\prod_p b_p^{k_p}\). Summing the run spans costs at most \(N\). Hence the clique has at most \(1+\sum_p(t_p^{k_p}-1)+N/P\) points. Taking \(k_p=\lceil\gamma_S\log N/\log t_p\rceil\) gives the upper bound.

## Attaining the exponent with integer squares forbidden

Let \(L\ge2\), take \(k_p=\lceil\log L/\log t_p\rceil\) and \(P=\prod_p b_p^{k_p}\). At each odd prime take a maximizing list as the single-digit alphabet in base \(p^2\), using least nonnegative representatives. At 2 use 0 and 1 in base 16. Take the first \(L\) words of length \(k_p\) in lexicographic order from the units digit, using the chosen list order. Between word indices \(i<j\), the later minus earlier residue has even valuation and square unit. The sign is fixed by the first differing digit and further digits cannot change it. At 2 the unit is \(1\bmod8\).

Multiply all words at each prime by a **common** uniform random square unit modulo \(b_p^{k_p}\), independently between primes. For \(0\le i<L\) use CRT on the transformed words of index \(i\) and take the unique representative \(x_i\) in \([iP,(i+1)P)\). These form an increasing clique. Its interval has length \(LP\ll_S L^{1/\gamma_S}\).

Fix two indices at distance \(l=j-i\). Let \(j_p\) count their common initial digits at \(p\), and \(D^2=\prod_p b_p^{j_p}\). The blocks of identical prefixes in the untruncated lexicographic list have size \(t_p^{k_p-j_p}\), hence \(l<t_p^{k_p-j_p}\). In particular
\[
            D/\sqrt P\le l^{-\lambda},\qquad
            \lambda=\frac12\sum_p\log b_p/\log t_p\ge1 .
\]
The residue of \(x_j-x_i\bmod P\) is uniform on a set of size \(\gg_S P/D^2\). At each prime its valuation is determined and the remaining unit is uniform on the subgroup of square units at that reduced precision. This follows by the unit action, and the subgroup has constant relative size there (at 2 the reduced precision is at least four bits). No independence across different pairs of indices is required.

If the gap is an integer square, its root is divisible by \(D\) and lies between \(\sqrt{(l-1)P}\) and \(\sqrt{(l+1)P}\). There are \(O(1+\sqrt{P/l}/D)\) candidate roots. Bounding one residue per candidate gives probability
\[
               O_S\big(D^2/P+D/\sqrt{Pl}\big)
                  =O_S(l^{-2\lambda}+l^{-\lambda-1/2}).
\]
This is summable in \(l\). Thus for some multipliers the \(L\) points have \(O_S(L)\) integer square edges. The elementary independence bound \(L^2/(L+2\,\#\text{edges})\) gives a subset of size \(\gg_S L\) with no such edge. Choose \(L\asymp_S N^{\gamma_S}\) small enough to fit the host. This proves (1).

## A consequence for the original growth problem

For **any** fixed finite \(S\), now allowing other primes too, write \(\tau_S\) for the exponent of integer avoidance of simultaneous local squares at \(S\). For \(s>\tau_S\) there are constants \(c,\eta>0\) such that every nonempty \(A\subset[0,N)\cap\mathbb Z\) contains a clique at \(S\) of size at least \(c(|A|/N^s)^\eta\). The [quantitative clique estimate](local-square-clique-or-independence.md) is stronger in its parameter control. Here is a short independent argument for this qualitative version.

Maximize the ratio of points of \(A\) in an arithmetic progression to its length in positions raised to \(s\), over positive square-step progressions, including singletons and the original interval. We can trim to endpoints in the set for the maximum. Write \(R\) for the maximum. Use the quotient indices of a maximizing progression of length \(n\). Every square-step subprogression there of length \(l\le n\) has probability mass at most \((l/n)^s\). For all sufficiently large \(n\) there are two chronologically separated subsets each of mass at least a fixed \(0<\theta<1/2\) with **all** cross gaps simultaneous local squares. Otherwise take a weak limit in time and the \(S\)-adic coordinates as in the fixed-prime theorem. All prefix boxes have mass at most their volume to power \(s\). The compact lemma gives a forbidden support pair and then two positive-mass boxes with fully compatible cross comparisons, contradicting failure of every fixed positive mass threshold.

If \(R\) exceeds a fixed constant, \(n\) must be large. Each of the two subsets, returned to original positions, has maximizing ratio at least \(\theta R\), by using the same progression. All cross comparisons stay valid by square scaling. Induction on cardinality with \(2\theta^\eta=1\) now gives a clique of size \(\ge cR^\eta\). Small ratios are covered by a singleton.

In particular the [weak-overlap criterion for pointwise periods](private-period-cost-in-physical-order.md) need only impose its overlap bound on **forward-compatible pairs at \(S\)**. Give each point \(x\) an arbitrary exterior period \(t_x\) supported outside \(S\). For those pairs assume \(\gcd(t_x,t_y)\le N^{o(1)}\) and that the positive gap is a nonsquare modulo this gcd. A clique at \(S\) is then an exterior-only code with pairwise gcd \(\le H=N^{o(1)}\). By the divisor argument in the cited note it has size at most \(H^2+H\). The clique lower bound implies \(|A|\le N^{\tau_S+o(1)}\). Any exception graph of average degree \(N^{o(1)}\) is again allowed by first taking an independent subset. No such assignment is known for arbitrary optimizers.
