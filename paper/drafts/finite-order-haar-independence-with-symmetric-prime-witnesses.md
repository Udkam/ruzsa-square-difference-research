# Independent Haar marginals of any fixed order and separation at symmetric primes

Fix \(r\ge1\) integral and \(0<s_0<1\). The [infinite-prime construction](infinite-symmetric-prime-avoidance-with-full-box-dimension.md) can be made to satisfy the following stronger requirements.

* On every list of at most \(r\) distinct primes, the joint law is product Haar, even conditional on the entire binary time path.
* For each \(r'>r\) this holds for lists of size at most \(r'\) if all their primes exceed a threshold depending on \(r'\).
* For every finite modulus \(q\), conditional on the time path every class modulo \(q\) has mass at most \(q^{-s_0}\), and at most \(C_s q^{-s}\) for every \(s<1\).
* Every two distinct points of the compact support have a nonsquare unit difference at some prime \(1\bmod4\). Time has uniform law on \([0,1]\).

Thus no fixed finite order of exact marginal independence suffices for the infinite-prime analogue of the [finite-prime dimension argument](finite-prime-square-difference-exponents.md). We prove a finite construction first.

## Two incompatible probability laws

Given an integer \(r\ge1\), \(0<s<1\), and a lower bound on the primes, we construct two probabilities on the same finite product of fields \(\mathbb F_p\), with all primes \(1\bmod4\) exceeding that bound. Each law is exactly product uniform on every list of at most \(r\) fields. Prescribing one residue at each prime in any subset \(I\) has probability at most \(\prod_{p\in I}p^{-s}\). Every pair drawn from the two respective supports differs by a nonsquare at some prime.

The first law will always have several distinguished zero residues. The second uses parity equations to ensure a nonsquare at one of those zeros. We can require both laws individually to have uniform marginals. In particular the probability of the bit choosing between them can be arbitrary.

### Prime groups and binary labels

Choose an integer \(k\) sufficiently large in terms of \(r,s\). In particular require \(k/2\ge2r,\ k/8>2r+3\) and \((1-s)k/4>2r+3\). A segment uses primes between \(L\) and \(L^2\) for a sufficiently large \(L\). Use \(r+1\) disjoint systems of \(k\) groups each in the segment. With \(b=(100k(r+1))^{-1}\), take each group's reciprocal prime sum between \(b\) and \(2b\). The segment sum is at most \(1/50\).

There are arbitrarily large eligible \(L\). For completeness, the Euler-product calculation in the earlier construction gives \(\sum_{p\equiv1\bmod4}p^{-u}=\tfrac12\log(1/(u-1))+O(1)\) as \(u\downarrow1\). If the reciprocal sum on \([L_j,L_{j+1})\), \(L_j=\exp(2^j)\), were less than \(1/10\) for all sufficiently large \(j\), taking \(u=1+2^{-m}\) would bound the sum by \(m/10+O(1)\), using weights at most \(\exp(-2^{j-m})\) for \(j\ge m\). This contradicts the coefficient \((\log 2)/2\). Greedy allocation now gives the groups. All segments can be chosen disjoint.

In group \(i\) put \(\pi_i(p)=1/(p\sum_{q\in i}1/q)\). Give every prime in the segment a label \(v_p\) in the binary vector space \(G=\mathbb F_2^d\), with \(L^{2r+2}\le |G|\le2L^{2r+2}\). We can require simultaneously that

1. any set of at most \(r\) labels is linearly independent,
2. for every group and nonzero \(u\in G\),
   \[
        \left|\sum_{p\in i}\pi_i(p)(-1)^{u\cdot v_p}\right|\le L^{-1/4}.
   \]

Indeed choose labels independently uniformly. A union bound over nonempty subsets of size at most \(r\) bounds the probability of a zero sum by \(O_r(L^{2r}/|G|)\). In the second condition the independent signs have weights of squared sum \(\le1/(bL)\). Their exponential moment at parameter \(t\) is at most \(\exp(t^2/(2bL))\) by \(\cosh z\le\exp(z^2/2)\). Optimizing \(t\) bounds the two-sided failure probability by \(2\exp(-b\sqrt L/2)\). This beats the polynomial number of choices.

### Exact marginal correction on a parity constraint

In one system take a tuple of primes \(p_i\), one per group. There is a law on such tuples supported on \(\sum_i v_{p_i}=0\) for which any \(r\) entries have the product law of the \(\pi_i\)'s. The marginal density on any at most \(k/2\) entries is at most 2 relative to their product law, and on any number of entries it is at most \(2|G|\).

To prove this, start with the product probability \(\pi\). Let \(W=|G|\mathbf1_{\sum_i v_{p_i}=0}\), and let \(E_J\) denote conditional expectation given the entries indexed by \(J\) under \(\pi\). Expanding the group identity indicator into characters gives
\[
       \|E_J W-1\|_\infty\le |G| L^{-(k-|J|)/4}=o(1)
                          \qquad(|J|\le k/2).
\]
Here and below \(k,r\) are fixed while \(L\) tends to infinity. Put
\[
        P=\sum_{|I|\le r}\ \sum_{J\subset I}(-1)^{|I|-|J|}E_J,
\]
where the inner sum includes \(I\). In the product space \(E_J E_K=E_{J\cap K}\). Thus the summands indexed by \(I\) in the outer sum are pairwise orthogonal projections, also seen by taking the product of coordinate mean-zero projections on \(I\) and coordinate averaging elsewhere. In particular \(P\) is the projection onto sums of functions depending on at most \(r\) entries. Its supremum operator norm is bounded in terms of \(k,r\).

On this range, the map \(f\mapsto P(Wf)\) differs from the identity by \(o(1)\) in supremum operator norm. Indeed write \(f=Pf\) using the displayed finite sum. Each term of \(P((W-1)Pf)\) is up to sign \(E_J((W-1)E_K f)\), with \(|J\cup K|\le2r\). Its absolute value is bounded by \(\|f\|_\infty\|E_{J\cup K}(W-1)\|_\infty\) by conditioning first on \(J\cup K\). Hence there is \(f=1+o(1)\) uniformly with \(P(Wf)=1\), by the convergent geometric series for the inverse. The density \(Wf\) is nonnegative, has mean one and has all required exact marginals since \(E_JP=E_J\) for \(|J|\le r\). The other bounds follow from the estimates for \(W\).

### The first law

First describe a reference experiment for one group. Start with product uniform first residues. If the group has a unique zero at prime \(p\), mark that prime with a further randomized decision. Take the probability of the event of marking \(p\) to be \(\rho\pi_i(p)\), with the same \(\rho=b/4\) for every group. This is possible since the probability of a unique zero at \(p\) is at least \((1-2b)/p\). Equivalently, sample a Bernoulli flag of mean \(\rho\), sample an independent potential mark \(p\) from \(\pi_i\), and generate the reference residue law conditional on the indicated mark if the flag is on, or on no mark if it is off. In the latter case the potential mark is ignored.

Use this representation in all groups, changing the potential marks in each system to the corrected parity law, independently across systems and segments. Keep the flags independent for the moment. Any at most \(r\) groups retain the original product experiment exactly. A segment is active if all its flags are on, an event of probability \(\gamma=\rho^{k(r+1)}>0\), independent of the primes and of all potential marks.

Use a large fixed number \(m\) of segments. We can couple their activity indicators to be \(r\)-wise independent Bernoulli variables of mean \(\gamma\), with at least one active segment surely and density at most 2 relative to the independent law. In the binomial probabilities for the count \(j\), subtract
\[
              (1-\gamma)^m(-1)^j\binom{r+1}{j}\quad(0\le j\le r+1)
\]
and leave the rest unchanged. This kills mass at zero and preserves the moments through degree \(r\) by finite differences. For large \(m\) each changed positive layer \(j\ge1\) had mass much greater than the absolute adjustment, since the ratio to layer zero is \(\binom mj(\gamma/(1-\gamma))^j\). Given the count, select its active segments uniformly. Falling factorial moments give the claimed independence. Within each segment sample all its flags conditionally on its activity as in the independent experiment. This change preserves the entire former joint experiment on any at most \(r\) segments.

Consequently any at most \(r\) prime residues are independent uniform. For the cylinder bound take any nonempty list of prescribed primes. Before the activity change, each system it meets costs a factor of at most 2 relative to independent uniform residues if at most \(k/2\) groups there are prescribed, and at most \(2|G|\) otherwise. Indeed only potential marks of the prescribed groups enter their conditional probabilities, with unchanged flags and residue kernels. After the activity change allow one additional global factor 2. In the first case \(4\le p^{1-s}\) for every prime used. In the second case \(4|G|\le L^{(1-s)k/2}\) for large \(L\), and more than \(k/2\) primes are prescribed. Absorbing the extra factor 2 into one or more of the systems proves the required bound.

### The second law

In each segment independently choose a uniform \(u\in G\). Give prime \(p\) a bit \(u\cdot v_p+c_p\) in \(\mathbb F_2\), where \(c_p=1\) on the first group in each system and 0 elsewhere. Any at most \(r\) bits are independent fair. On the marks of a complete active system of the first law, their sum is always 1.

Independently of \(u\), erase some prime positions in this segment. Choose the erasures to be \(r\)-wise independent with means \(1/p\), and to have total number at most \(r\). Explicitly the probability of erasing exactly a set \(I\) of size \(\le r\) is
\[
     \prod_{p\in I}p^{-1}
     \sum_{\substack{J\cap I=\varnothing\\|J|\le r-|I|}}
                  (-1)^{|J|}\prod_{p\in J}p^{-1},
\]
with \(J\) drawn from the segment. The inner sum is positive since its nonconstant terms have absolute total at most \(\exp(1/50)-1<1\). Subset inversion gives probability \(\prod_{p\in I}1/p\) that all positions of \(I\) are erased, including probability 1 for the empty condition. For larger \(I\) this probability is zero.

At an erased position output zero. Else sample independently from the nonsquares for bit 1 and the nonzero squares for bit 0. Any \(r\) primes thus have product uniform law. For any cylinder, its required zeros cost at most the product of the corresponding \(1/p\)'s, and each required nonzero costs at most \(2/(p-1)\le p^{-s}\) for large \(p\), even given all bits and erasures.

Take any two outcomes of the two laws. In an active segment of the first law there are \(r+1\) systems of marks at zeros. At least one of these systems has none of its marks erased under the second law. There the bits sum to 1, so a mark with bit 1 gives a nonsquare unit difference. This proves the entire finite assertion. All random variables here except auxiliary decisions have finite support, so it applies to every pair of support points.

## Infinite product and scope

Follow the [scheduling and support argument](infinite-symmetric-prime-avoidance-with-full-box-dimension.md#scheduling-and-the-closed-support). At stage \(i\), use a fresh finite construction of order \(r+i\) and exponent \(s_i=1-(1-s_0)/(i+1)\), choosing between its two laws by the pending test. Use independent Haar higher digits, and introduce the least missing prime with independent Haar law before processing the test. Choose all prime groups in advance, independently of the outcomes. The finite cross-support separation is closed on the path space, since the test and all first digits use only finitely many coordinates and digits. Every distinct pair of paths disagrees on some test. The binary map to real time gives the asserted compact support.

Integrate backwards to obtain product Haar for at most \(r\) prescribed axes even given the time path. For any larger order \(r'\), omit primes introduced at stages with \(r+i<r'\), a finite set. The same backwards argument gives the stronger tail assertion. The cylinder estimates multiply over stages. For any \(s<1\) only finitely many stages have \(s_i<s\), and only the first digit at each of their block primes can incur a loss. This proves both box bounds.

One cannot require product Haar on all finite lists without a restriction on the order or the primes. That would force full support in the prime product. The [ordinary integer weak realization](infinite-symmetric-prime-avoidance-with-full-box-dimension.md#relation-to-actual-integers) applies here too, at sizes \(D(N)N^{-o(1)}\). It does not give uniform marginal estimates on growing lists at the integer scale. No estimate for the growth exponent of \(D\) follows.
