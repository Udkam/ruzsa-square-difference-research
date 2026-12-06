# Constraints on moving residue tests from square dilations

For an integer \(m>1\) write \(S_m=\{v^2\bmod m\}\), including zero. A test asks whether a residue belongs to \(a_m+\epsilon_m S_m\) modulo \(m\), where the centre \(a_m\) is arbitrary and \(\epsilon_m\) is either sign. Put \(L_m=\prod_{p^k\parallel m}p^{\lceil k/2\rceil}\), so \(L_m^2=m\,\operatorname{sf}(m)\). A finite family below uses pairwise coprime moduli, one test per modulus. Write \(F\) for the clopen event that **none** of its tests succeeds.

## The theorem for ordinary extremizers

Let \(\mu\) be any weak limit on \(\widehat{\mathbb Z}\) of the uniform laws of actual legal sets \(A_N\subset[0,N)\cap\mathbb Z\) with \(|A_N|\ge\theta D(N)\), where \(\theta>0\) is fixed. Take a sequence of test families \(\mathcal M_j\) as above, with arbitrary centres and signs. Assume the minimum prime factor of the moduli goes to infinity and
\[
                         \sum_{m\in\mathcal M_j}1/m\ge\delta>0 .
\]
Then \(\mu(F_j)\to0\). In fact the number of successes tends to infinity in probability. This statement concerns a **fixed weak limit**, equivalently an iterated limit with \(N\to\infty\) first. It requires no estimate on the growth exponent, uniform or ordinary.

For example any family of arbitrarily large disjoint prime blocks of reciprocal sum bounded below, on each of which a positive proportion is prescribed a single pattern of nonzero quadratic characters at primes \(3\bmod4\), contradicts this theorem. The signs and centres can be different on the different blocks. This rules out realization of the [ordered counterexample with both couplings](directed-avoidance-with-two-profinite-couplings.md) at positive relative capacity. Indeed use arbitrarily late fresh nodes in the right-hand part of the time tree. On the times preceding such a node, of measure bounded below, its block has independent residues uniform on zero and the nonzero squares. With probability \(\prod_p(1-2/(p+1))\) bounded below none of them is zero. Every test with centre 0 and sign minus then fails. This uses the specified reciprocal mass bounds from the construction. The same exclusion holds for any implementation with those block marginals.

## Compression and expansion in the same integer interval

First take a fixed finite family of the same sign, and a fixed positive integer \(d\) coprime to the moduli and \(\le\min L_m\). We claim for every class \(c\bmod d^2\),
\[
       \mu\{z=c\bmod d^2,\ z\in F\}
              \ll\frac{1}{\theta\,d^2\sum_m 1/m},                    \tag{1}
\]
with an absolute constant. The modulus used in the proof can be arbitrarily large but is fixed as \(N\to\infty\).

Take the source subset \(B\) of \(A_N\) in the indicated event. For each \(m\), restrict it to a most populous interval in a partition into intervals of \(\lfloor Nd^2/(2L_m^2)\rfloor\) positions. For large \(N\) this keeps \(\gg |B|d^2/L_m^2\) points. Divide the differences by \(d^2\) using the integral coordinate \((x-c)/d^2\), then multiply by \(L_m^2\). The span is at most \(N/2\), and both operations preserve legality. Translate this copy independently to each of the \(L_m^2/m\) residues divisible by \(m\) modulo \(L_m^2\). At all other test moduli \(n\) prescribe the translation so that the output has residue
\[
                         (L_m/d)^2 (x-a_n)\pmod n .
\]
This is possible by CRT and the spare half interval, since the simultaneous translation period is fixed. Division here uses the unit \(d\bmod n\). Thus each output is zero modulo the chosen \(m\) and outside \(\epsilon_n S_n\) at every other \(n\).

Two different copies for the same \(m\) have differences divisible by \(m\) but not \(L_m^2\), hence cannot overlap or differ by a square. For copies chosen at two different moduli, one modulus excludes the forward square difference and the other excludes the reverse, since the signs agree. Overlap is excluded as well. All copies fit simultaneously and their total size is \(\gg |B|d^2\sum 1/m\). Comparison with \(D(N)\) and passage to the clopen event proves (1). For mixed signs, retain a same-sign subfamily of at least half the reciprocal weight and enlarge the failure event.

## Why vanishing follows without a rate estimate for \(D\)

Let \(m_G\) denote Haar probability on the profinite integers. The elementary lower bound \(|S_m|\ge\sqrt m\) follows by squaring the nonnegative integers below \(\sqrt m\). Independence at coprime moduli gives
\[
              m_G(F_j)\le \exp(-\textstyle\sum_m m^{-1/2})
              \le \exp(-\delta\min_m\sqrt m)\to0 .
\]
Every weak cluster point \(\nu\) of the submeasures \(\mathbf1_{F_j}\mu\) is dominated by the singular part of \(\mu\) relative to \(m_G\). Indeed the absolutely continuous part assigns vanishing mass to \(F_j\), and domination by a fixed measure is closed under weak limits. On the other hand (1) holds eventually at each fixed \(d\), so \(\nu\le C(\theta\delta)^{-1}m_G\) on every square-modulus cylinder, hence on every Borel set. A measure both singular and absolutely continuous is zero. This proves the theorem. For any fixed positive integer \(k\), split each sufficiently late family into \(k\) subfamilies of reciprocal mass \(\ge\delta/(2k)\) since the largest individual weight tends to zero. Apply the result to each.

In particular for any nonzero submeasure of \(\mu\) and any sequence of pairwise coprime moduli, the moduli on which the success probability of a specified test is at most \(K/m\) in the normalized submeasure have finite reciprocal sum for each fixed \(K\). Otherwise use successive finite blocks of small fixed reciprocal mass and the union bound.

## Stronger bound with homogeneous capacities

Use the [functional and capacities](homogeneous-prices-and-ordered-supports.md) at an exponent \(1/2<s\le1\). For any finite family put
\[
        u_m=L_m^{\,2-2s}/m,\qquad U=\sum_m u_m .
\]
Then the capacity of the simultaneous failure event satisfies
\[
              V(F)\ll\frac{(1+U)^{s/2}}{\prod_m(1+u_m)} .             \tag{2}
\]
For primes \(u_p=p^{1-2s}\), which can be much larger than \(1/p\). No assumption of an avoiding profile is needed. Every law satisfying the rectangle bound of the homogeneous model therefore obeys this estimate.

For each subset \(J\) of the family, write \(P_J=\prod_{m\in J}L_m\). Define \(W_J\) by requiring zero modulo \(m\) in \(J\) and avoidance of \(\epsilon_m S_m\) at all other test moduli. Then
\[
                       V(W_J)\ge V(F)\prod_{m\in J}u_m .
\]
Indeed take an optimizer in \(F\) of length \(x/P_J^2-O_{\mathcal M}(1)\), multiply by \(P_J^2\), and translate to the \(\prod_{m\in J}(L_m^2/m)\) separate rows as in (1), subtracting the scaled centres off \(J\). The bounded width allowance suffices for CRT and disappears under homogeneous averaging. Changes of bounded interval length change restricted capacities by bounded amounts. The empty subset uses only a translation.

Give \(J\) rank \(\sum_{m\in J}\epsilon_m\). If \(J\ne K\) and a positive square is possible from \(W_J\) to \(W_K\), then every \(m\in J\setminus K\) has negative sign and every \(m\in K\setminus J\) has positive sign. Hence rank strictly increases. Equal ranks can share a time slot, and distinct ranks can be placed in decreasing order. Under the normalized subset weights proportional to \(\prod_{m\in J}u_m\), membership is independent with probabilities \(u_m/(1+u_m)\). The rank has variance \(\le U\). Therefore \(O(\sqrt{1+U})\) consecutive ranks carry a fixed positive fraction of all weight. Use equal slots for these ranks and apply the schedule bound, obtaining (2). If \(-S_m=S_m\), changes at \(m\) forbid both directions, so one may give that modulus rank weight zero.

## Remaining issue

An actual nonsquare needs a single failing test and can pass very many other tests. The estimates control extreme concentration at prescribed failures over coprime moduli. Requiring each individual pair to fail somewhere does not put a common set of its endpoints in any one event \(F\). Neither vanishing for a fixed weak limit nor (2) supplies a finite local description of an integer optimizer.
