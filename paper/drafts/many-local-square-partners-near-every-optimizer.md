# Many partners invisible to private tests near every optimizer

Let \(I=[0,N)\cap\mathbb Z\), and \(A_0\subset I\) be any optimizer for \(D(N)\). Fix \(0<\epsilon<1\). There is a legal set \(A\subset I\) with \(|A\triangle A_0|=o(D(N))\) and the following simultaneous properties.

1. For **every** \(x\in I\) and **each** positive integer \(m\) with \(\operatorname{rad}(m)\le N^{2-\epsilon}\), there are at least \(D(N)N^{-o(1)}\) partners \(y\in A,\ y\ne x\) such that \(|y-x|\) is a unit square in \(\mathbb Z_p\) for every \(p\mid m\). This count holds separately in **any** subinterval of \(I\) of length \(\ge 6N\exp(-(\log N)^\gamma)\) for some fixed \(0<\gamma<1/2\).
2. For **every** \(x\in I\) and every \(m\) with \(\operatorname{rad}(m)\le N^{4-\epsilon}\) there are at least \(N^{1/2-o(1)}\) partners \(y\in A,\ y\ne x\) with the same local property. These may all be on one side.

All errors are uniform. For \(x\in A\) these gaps cannot be integer squares. If a forward gap must be certified as a nonsquare modulo the gcd of two private periods, a pass at all the primes of even one endpoint precludes certification. Thus the first property forces minimum uncertified degree \(D(N)N^{-o(1)}\) at its radical bound, even after deleting at most \(D(N)N^{-c}\) points for any fixed \(c>0\). There is no bound on the exponents of the prime powers. This leaves open the choice of a special optimizer, or the extraction of a suitable large subset with greater deletion allowance.

## Interval averages for one or two tests

In a positive gap require residue 1 modulo 8 and a nonzero square modulo every prime of a squarefree odd \(R\). This suffices for the asserted local property when \(R\) is the odd part of the radical. Write
\[
             \rho_R=\tfrac18\prod_{p\mid R}(p-1)/(2p).
\]
For \(R\le N^4\) we have \(\rho_R\ge\exp(-O(L/\log L))\), \(L=\log N\), by the factorial bound on \(\omega(R)\).

Consider a uniform random integer shift in an interval of length \(N^{1-o(1)}\). At each odd prime of a squarefree \(F\le N^{2-\epsilon+o(1)}\) impose at most two conditions on a translate or reflected translate of the shift, each asking for a square, with zero either allowed or disallowed. Also allow any one restriction modulo 8. The probability differs from its full-period mean by \(N^{-\epsilon/2+o(1)}\) in absolute value.

Indeed the local indicator of the conditions at \(p\) has normalized additive Fourier coefficients \(O(p^{-1/2})\) away from frequency zero. Expand using Legendre characters and point masses. For the product of characters at distinct centres this follows from the [Weil bound for Kloosterman sums](https://www.csun.edu/~sungjin/WeilBound-CharacterTwistedSum.pdf). After completing the square we sum \(\chi_p(z^2-c)\) against a nontrivial additive character, with \(c\ne0\). Replacing the character by \(1+\chi_p(z^2-c)\) counts the solutions of \((z-w)(z+w)=c\), hence gives a Kloosterman sum by taking \(z=(u+c/u)/2\). Identical centres reduce to a constant except at one residue. At frequency zero the product at distinct centres has character sum of absolute value 1 by the same conic count. In particular two individual conditions with different centres have joint mean \(1/4+O(1/p)\).

Split each local indicator into its mean and centred part. For the term with centred factors on \(v\mid F,\ v>1\), normalized Fourier coefficients on period \(8v\) are \(O(C^{\omega(v)}/\sqrt v)\), supported on frequencies nonzero at every prime of \(v\). Summing nonzero additive characters on an interval by a geometric series gives total error in the unnormalized sum \(O(C^{\omega(v)}\sqrt v\log(2v))\). The term with \(v=1\) has bounded discrepancy. Sum over divisors and divide by the interval length to obtain the estimate.

## Many independent shifts with disjoint guard primes

First we give a simpler construction supplying partners on both sides of the retained middle optimizer points. Then we modify the arrangement for arbitrary positions and subintervals.

Use [uniform amplification](nested-interval-amplification.md) at a fixed exponent \(3/4<s<1\), so the uniform law of every optimizer on length \(n\) has square-step progression masses \(\ll(l/n)^s\) for length \(l\le n\). Choose
\[
                \max(2-2s,1/3)<\gamma<1/2,\quad J=\lceil\exp(L^\gamma)\rceil,
                \qquad k=\lceil 20\log J\rceil,\quad H=\lfloor N/J\rfloor .
\]
Select \(J\) disjoint packets of \(k\) primes each in \([J^2,2J^2]\), possible by the prime number theorem. Let \(T_i\) be the product in packet \(i\), so \(\log T_i=O(L^{2\gamma})=o(L)\). Put \(n_i=\lfloor H/(3T_i^2)\rfloor\), choose an optimizer \(C_i\) on \([0,n_i)\), and propose a translated block
\[
                       b_i+T_i^2 C_i .
\]
For odd indices sample \(b_i\) uniformly on \([0,H/2)\), for even indices on \([N-H,N-H/2)\), independently and using integer positions. Blocks lie entirely in the two tails of length \(H\). Each block is legal and has size \(M_i=D(n_i)\ge D(N)\exp(-O(L^{2\gamma}))\) by partitioning the host into ordinary intervals of length \(n_i\).

Process blocks in index order. From block \(i\) erase positions \(y\) for which either sign of \(y-b_j\) is a square modulo \(T_j\) for any \(j<i\), allowing zero. Keep the other positions permanently for this construction. This prevents both collisions and true square gaps with all earlier blocks.

Keep the original optimizer only outside the two tails. From its middle points erase those for which either sign of \(x-b_j\) is a square modulo some \(T_j\). Also erase points **exceptional** for some packet, meaning \(x=b_j\bmod p\) for at least \(k/2\) packet primes. The middle points retained are legal with all surviving blocks. The initial tail loss is \(O(J^{-s}D(N))\). Under a full-period shift each sign event has probability \(\le(0.6)^k\) and the exceptional event has probability \(\le 2^k J^{-k}\). In the shift interval add \(O(T_j/H)\) per event. Summing and applying Markov gives total loss \(o(D(N))\) with probability tending to one. Since the enlarged set is legal, the number of points added cannot exceed the number lost.

## First and second moments at an arbitrary point

Fix any middle position \(x\), an odd squarefree \(R\le N^{2-\epsilon}\), and one side. On that side all but \(O(L)\) blocks have \((R,T_i)=1\). Consider such a block with all past shifts fixed. Suppose that \(x\) is not exceptional for any earlier packet. For each proposed position \(y=b_i+T_i^2 z\) the probability of passing at \(R\) and modulo 8 in the positive gap is \(\rho_R+N^{-\epsilon/2+o(1)}\) up to the sign of the error. For a past packet \(j\), bound the joint probability of passing and being erased by that packet. In the full-period mean, conditional on passing, each of at least \(k/2\) packet primes either does not divide \(R\) or has different centres \(x,b_j\). For either erasing sign its conditional probability there is \(\le0.6\), by the distinct-centre estimate. Other primes cost at most one. Thus the joint mean is \(\le2\rho_R (0.6)^{k/2}\). Interval completion at \(\operatorname{lcm}(R,T_j)\) adds \(N^{-\epsilon/2+o(1)}\). The shift lengths and the number of packets are within the admitted subpower losses. Consequently the count \(Z_i\) of surviving hits has
\[
                    \mathbb E Z_i\ge \tfrac12 M_i\rho_R .                   \tag{1}
\]

For its second moment ignore erasures. At two proposed positions indexed by \(z,w\in C_i\), the centres for the shift agree modulo \(p\mid R\) exactly when \(p\mid z-w\). The full-period mean of both hit indicators is at most
\[
        8\rho_R^2 \prod_{p\mid R}(1+C/p)\,2^{\omega(\gcd(R,z-w))}.
\]
This follows by the distinct-centre estimate or the reciprocal single-test probability at equal centres. The factor 8 suffices for the two tests modulo 8. Again the interval error is \(N^{-\epsilon/2+o(1)}\).

Average the last multiplicity over two uniform points of \(C_i\). Expanding in divisors, each \(v\mid R,\ v\le n_i\) contributes \(O(v^{1-2s})\) by the progression cap. For \(v\le\sqrt{n_i}\) split into \(v\) classes modulo \(v^2\), and above this threshold use the atom bound \(O(n_i^{-s})\) and at most \(2n_i/v\) atoms in a class. Larger divisors contribute only on the diagonal, for a total \(\le2^{\omega(R)}/M_i=o(1)\). Bounding a sum of reciprocal powers by the sum over the first \(O(L)\) integers now gives
\[
             \mathbb E Z_i^2\le M_i^2\rho_R^2\exp(O(L^{2-2s})).            \tag{2}
\]

By (1)–(2), conditional on any such past, the probability of at least \(M_i\rho_R/4\) permanent hits is \(\ge\exp(-O(L^{2-2s}))\). Count earlier exceptionality of \(x\) as automatic success. Sequential conditioning shows the probability that \(x\) never becomes exceptional and no block on the specified side supplies this many hits is at most
\[
                 \exp\!\left(-\lfloor J/3\rfloor\exp(-O(L^{2-2s}))\right).
\]
This is smaller than every negative power of \(N\). No conditioning on future erasures of original points is needed. Take a union bound over the two sides, all middle points and all radicals. Simultaneously with the small loss, we obtain the simpler assertion with partner count at least
\[
                  D(N)\exp(-O(L^{2\gamma}+L/\log L)).                     \tag{3}
\]

## Partners for arbitrary positions and prescribed intervals

Partition \(I\) into \(J\) consecutive cells of lengths \(H\) or \(H+1\). Use \(J\) groups of blocks. Each group has \(J\) blocks **in each cell**, for \(J^3\) separate packets in total. Take all guard primes distinct in \([J^5,2J^5]\). This preserves the estimates on packet sizes and permits independent uniform shifts in the first \(H/2\) positions of each block's cell. Blocks stay in their assigned cell.

Put \(t=\lceil L^{1-2\gamma}\rceil\). Fix a tournament on the groups such that every set of at most \(t\) groups has an exterior group with arrows to all of them. Indeed independent random arrows fail for a given set with probability \(\le\exp(-(J-t)2^{-t})\), and the union bound works since \(t=o(\log J)\). Inside each group fix a linear order. For a block in a group \(G\), erase as before against all earlier packets of \(G\) and all packets in groups with arrows to \(G\). Use the **original** shifts of all erasing packets, regardless of which of their points will survive. Thus group cycles introduce no recursive dependence. Each pair of blocks is protected in one direction, with both signs excluded. Keep all original points except those erased by a sign test from any packet. At \(J^3\) packets the expected loss is still \(o(D(N))\). As before, legality bounds the number of additions by the loss.

Here we can dispense with exceptional positions altogether. For each \(R\) at most \(t\) guard packets share at least \(k/2\) of their primes with \(R\). Indeed each such packet uses \(\ge (5k/2)\log J\) of the log budget \(2L\) on disjoint primes. Apply the tournament property to the groups containing those packets. The resulting exterior group \(G\) and **all** its incoming groups have fewer than \(k/2\) primes of \(R\) per packet. We can choose \(G\) before sampling any shifts.

In fact choose any centre \(a_p\bmod p\) and sign \(s_p=\pm1\) for each \(p\mid R\), and any residue modulo 8. Ask for \(\chi_p(y-a_p)=s_p\) and for \(y\) in that residue modulo 8. The completion estimate applies with either unit sign by the same expansion. Condition on all incoming shifts of \(G\) and expose its own shifts in order. For the \(J-O(L)\) eligible blocks in any one cell (those with \((R,T_i)=1\)), (1)–(2) always apply. Each erasing packet has at least \(k/2\) primes absent from \(R\), and \(J^3(0.6)^{k/2}=o(1)\). The second moment is unchanged with these signs and centres. All erasing shifts for a block have already been exposed. The failure probability for the count (3) in the cell is therefore smaller than every negative power of \(N\).

Take the union bound over cells, radicals, centres and signs, still polynomially many choices since one radical has \(8R\,2^{\omega(R)}\) assignments. We obtain (3) for **every prescribed sign pattern and collection of centres** in every cell. For a gap of given orientation take \(a_p=x\bmod p\), the signs for the indicated orientation, and residue \(x\pm1\bmod8\). Every interval in the assertion contains a whole cell not containing \(x\). This proves the first property.

## A final sparse random sample

For \(R\le N^{4-\epsilon}\) there are \(\gg N\rho_R\) gaps in \([1,\lfloor(N-1)/2\rfloor]\) satisfying the tests. To see this, fix residue 1 modulo 8 and expand \(\prod_{p\mid R}(1+\chi_p-{\bf1}_{p\mid\cdot})\) before dividing by \(2^{\omega(R)}\). The terms without characters give the coprime count, with error \(O(2^{\omega(R)})\). Each other term sums a primitive quadratic character of odd squarefree conductor \(v>1\), on multiples of a coprime \(d\mid R\) in the prescribed class modulo 8. For \(d>N^{\epsilon/8}\) use the trivial count. Otherwise the progression has length \(\gg N^{1-\epsilon/8}\) and the character becomes a constant times a translated character. The [Burgess bound](https://arxiv.org/abs/2511.17778) of sufficiently large fixed integer order gives a fixed power saving, since the length exceeds \(v^{1/4}\) by a fixed power of \(N\). The \(3^{\omega(R)}=N^{o(1)}\) terms retain this saving.

Take a uniform sample without replacement of \(m_*=\lfloor\sqrt N\exp(-L/\sqrt{\log L})\rfloor\) positions in \(I\). From any \(x\) the longer side contains the preceding gap range. Hypergeometric concentration and a union bound over at most \(2N^5\) choices give simultaneously \(\gg m_*\rho_R\) hits, with probability tending to one. Erase both endpoints of sample square edges. The expected number lost is \(O(m_*^2/\sqrt N)\), negligible even against the smallest hit count. From the already constructed legal set erase all sample positions and their square neighbours, then insert the surviving sample. Expected erasures from the constructed set are \(O(D(N)m_*/\sqrt N)\), negligible against (3) since \(2\gamma<1\). By Markov all losses can simultaneously be negligible on the specified scales. This proves both properties.

The construction obstructs [short private certificates](bands-of-private-square-tests.md) for certain nearly optimal sets arbitrarily close in relative size to any optimizer. It has no implication that the two growth exponents differ. The added points can themselves be discarded at relative cost \(o(1)\).
