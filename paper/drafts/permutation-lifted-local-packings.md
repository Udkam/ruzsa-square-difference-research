# Phase transition of abstract local square-avoiding packings via permutation lifts

Use the abstract digit-packing capacity \(H_S(L)\) of the [prefix packing theorem](multiplicative-prefix-packing-and-positive-local-mass.md) and the [predecessor compression bound](predecessor-compression-of-local-square-codes.md). Points lie in \(\{0,1\}^{\mathbb N}\times\prod_{p\in S}\mathbb Z_p\), where \(S\) is a finite set of distinct primes, binary time is ordered lexicographically, and each prime coordinate lies in the ring \(\mathbb Z_p\). For distinct points \(x,y\), write \(v_{\rm time}(x,y)\) for the first differing binary index (counting from \(0\)), \(v_p(x,y)=v_p(z_p(y)-z_p(x))\), and
\[
              C(x,y)=v_{\rm time}(x,y)\log 2+\sum_{p\in S}v_p(x,y)\log p .
\]
A family \(A\) is a local avoiding packing at budget \(L\ge0\) if \(C(x,y)\le L\) for all distinct \(x,y\in A\) and every pair with increasing time fails the nonzero square test in \(\mathbb Q_p\) for at least one \(p\in S\). Write \(\tau_S\) for the [finite layout exponent](finite-prime-square-difference-exponents.md) and \(\tau_*=\sup_{S\text{ finite}}\tau_S\).

When \(S_N=\{p\le y(N)\}\) satisfies \(y(N)\log(2+y(N))=o(\log N)\), the [prefix packing theorem](multiplicative-prefix-packing-and-positive-local-mass.md) proves \(\lim_{N\to\infty}\log_N H_{S_N}(\log N)=\tau_*\). On the other hand, the [predecessor recording lower bound](cost-of-recording-predecessor-digits.md) shows only that the fixed grouping rule produces \(\lfloor N^{1/10000}\rfloor\) classes, leaving open whether preliminary thinning and recomputing predecessors, or an alternative ultrametric argument, could extend \(\log_N H_S(\log N)\le\tau_S+o(1)\) to larger prime lists.

We show that no abstract ultrametric or predecessor-recomputation method can do so once \(S\) contains \(\Theta(\log N)\) primes congruent to \(1\bmod4\), which already occurs at \(y(N)\asymp(\log N)\log\log N\). At \(\theta\ge 1/\log2\), the abstract avoiding exponent reaches \(1\), and at \(\theta>2/\log2\) all \(N\) integer time slots survive simultaneously with symmetric unit-digit rejections and uniform Frostman box constant \(2\) at exponent \(1\).

## Exact valuation and cylinder preservation under residue permutations

Fix an integer \(p\ge2\) and any bijection \(\pi:\{0,\ldots,p-1\}\to\{0,\ldots,p-1\}\). Define \(\Phi_{p,\pi}:\mathbb Z\to\mathbb Z\subset\mathbb Z_p\) using Euclidean division \(x=(x\bmod p)+p\lfloor x/p\rfloor\), \(0\le x\bmod p<p\), by
\[
                 \Phi_{p,\pi}(x)=\pi(x\bmod p)+p\lfloor x/p\rfloor .          \tag{1}
\]

**Lemma.** For all \(x,y\in\mathbb Z\) and every integer \(k\ge1\):

1. If \(p\mid y-x\), then \(\Phi_{p,\pi}(y)-\Phi_{p,\pi}(x)=y-x\) as integers.
2. \(p^k\mid \Phi_{p,\pi}(y)-\Phi_{p,\pi}(x)\) if and only if \(p^k\mid y-x\). In particular, for prime \(p\) and \(x\ne y\), \(v_p(\Phi_{p,\pi}(y)-\Phi_{p,\pi}(x))=v_p(y-x)\).
3. \(\Phi_{p,\pi}(x)\equiv\Phi_{p,\pi}(y)\pmod{p^k}\) if and only if \(x\equiv y\pmod{p^k}\).

**Proof.** If \(p\mid y-x\), then \(x\bmod p=y\bmod p\), so the \(\pi\)-terms cancel and
\[
   \Phi_{p,\pi}(y)-\Phi_{p,\pi}(x)=p\bigl(\lfloor y/p\rfloor-\lfloor x/p\rfloor\bigr)=y-x,
\]
proving 1. For \(k=1\) in 2, the forward implication notes that \(p\mid \Phi_{p,\pi}(y)-\Phi_{p,\pi}(x)\) forces \(p\mid\pi(y\bmod p)-\pi(x\bmod p)\); since both values lie in \(\{0,\ldots,p-1\}\), they are equal, and injectivity of \(\pi\) gives \(y\bmod p=x\bmod p\), hence \(p\mid y-x\). For arbitrary \(k\ge1\), either divisibility implies the \(k=1\) case \(p\mid y-x\), under which 1 identifies the two differences. Claim 3 is immediate from 2. These arithmetic equivalences and the dyadic bin bound below are formalized in [PermutationLiftedPackings.lean](../../MathlibResearch/PermutationLiftedPackings.lean).

Now take any integer \(N\ge2\), any finite prime set \(S\), and any family of bijections \((\pi_p)_{p\in S}\). Map each \(x\in\{0,\ldots,N-1\}\) to binary time \(t(x)=x/N\in[0,1)\), using terminating binary expansions at dyadic rationals, and prime coordinates \(z_p(x)=\Phi_{p,\pi_p}(x)\in\mathbb Z_p\).

* **Deterministic budget.** If \(0\le x<y<N\) first differ at binary time index \(j\ge0\), then \(\lfloor 2^j x/N\rfloor=\lfloor 2^j y/N\rfloor\), which gives \(2^j(y-x)<N\). By part 2 of the lemma, \(\prod_{p\in S}p^{v_p(z_p(y)-z_p(x))}=\prod_{p\in S}p^{v_p(y-x)}\) divides \(y-x\). Hence
  \[
                2^{v_{\rm time}(x,y)}\prod_{p\in S}p^{v_p(z_p(y)-z_p(x))}<N,
  \]
  and \(C(x,y)<\log N\) holds deterministically for every choice of the permutations \((\pi_p)_{p\in S}\).
* **Exact cylinder occupancy.** A prefix box of shape \((h_{\rm time},(h_p)_{p\in S})\) and volume \(V^{-1}=\bigl(2^{h_{\rm time}}\prod_{p\in S}p^{h_p}\bigr)^{-1}\) fixes \(\lfloor 2^{h_{\rm time}}x/N\rfloor\), an interval of at most \(\lceil N/2^{h_{\rm time}}\rceil\) consecutive integers, and fixes \(z_p(x)\bmod p^{h_p}\) for each \(p\in S\). By part 3 of the lemma and the Chinese remainder theorem, the prime conditions select at most one residue class modulo \(Q=\prod_{p\in S}p^{h_p}\). Thus the box contains at most \(\lceil N/V\rceil\) points of the full \(N\)-point image. Under normalized counting measure \(\mu\), every box of cost \(q=\log V\le\log N\) satisfies \(\mu(D)\le 2e^{-q}\), meeting hypothesis (1) of the [weighted clique bound](local-square-clique-or-independence.md) at full exponent \(s=1\).

## Continuous growth curve and full-capacity threshold

Let \(\theta>0\), and let \(S_N\) be a finite set of primes containing at least \(m_N\ge(\theta-o(1))\log N\) primes \(p\equiv1\bmod4\) with \(p\ge\log N\) (for any \(\theta>0\), if \(S_N\) has \((\theta+o(1))\log N\) primes congruent to \(1\bmod4\) in total, at most \(O(\log N/\log\log N)=o(\log N)\) of them lie below \(\log N\), so this condition is automatic). In particular, by the prime number theorem in progressions modulo \(4\), taking \(S_N=\{p\le y(N)\}\) with \(y(N)=2\theta(\log N)\log\log N\) suffices.

**Theorem.** Under the above assumption on \(S_N\):

1. As \(N\to\infty\),
   \[
      \liminf_{N\to\infty}\frac{\log H_{S_N}(\log N)}{\log N}
      \ \ge\ \min(1,\,\theta\log 2).                                          \tag{2}
   \]
   Whenever \(\theta>\tau_*/\log 2\), this strictly exceeds the finite-prime limit \(\tau_*\). At \(\theta\ge1/\log2\), \(\lim_{N\to\infty}\log_N H_{S_N}(\log N)=1\).
2. If \(m_N\ge\lceil(2/\log 2)\log N\rceil+\lfloor\log N/\log\log N\rfloor+2\) (for example \(\theta>2/\log 2\), which includes \(S_N=\{p\le(\log N)^B\}\) for every \(B>1\) and large \(N\)), then for all sufficiently large \(N\) there exist permutations \((\pi_p)_{p\in S_N}\) such that the entire \(N\)-element image is a valid local avoiding packing of budget \(<\log N\):
   \[
                             H_{S_N}(\log N)=N .                              \tag{3}
   \]
   Every distinct pair is symmetrically rejected in both directions by a nonsquare unit difference at position \(0\) on some prime \(p\in S_N\) with \(p\equiv1\bmod4\).

**Proof.** Let \(S_+\subset S_N\) be the subset of \(m_N\) primes \(p\equiv1\bmod4\) satisfying \(p\ge\log N\). Choose \(\pi_p\) independently and uniformly among all \(p!\) permutations of \(\{0,\ldots,p-1\}\) for \(p\in S_+\), and take \(\pi_p=\mathrm{id}\) on \(S_N\setminus S_+\).

Fix any pair \(0\le x<y<N\). Since \(1\le y-x<N\) and each \(p\in S_+\) satisfies \(p\ge\log N\), at most \(r_N=\lfloor\log N/\log\log N\rfloor\) primes of \(S_+\) can divide \(y-x\). At every remaining prime \(p\in S_+\) with \(p\nmid y-x\), the residues \(a=x\bmod p\) and \(b=y\bmod p\) are distinct, so \((\pi_p(a),\pi_p(b))\) is uniformly distributed over all \(p(p-1)\) ordered pairs of distinct elements of \(\mathbb F_p\). Consequently \(\pi_p(b)-\pi_p(a)\) is uniform on \(\mathbb F_p^\times\) and is a quadratic nonresidue modulo \(p\) with probability \(1/2\). Because \(-1\) is a square modulo \(p\), a nonresidue rejects both \(x\to y\) and \(y\to x\) at digit \(0\). By independence across \(p\in S_+\),
\[
   \mathbb P\bigl((x,y)\text{ passes at every }p\in S_+\bigr)
   \le 2^{-(m_N-r_N)_+} .
\]

Under hypothesis 2, \(\binom{N}{2}2^{-(m_N-r_N)}\le \tfrac12 N^2\cdot \tfrac14 N^{-2}=1/8<1\), so some outcome has zero bad pairs on all of \(\{0,\ldots,N-1\}\), proving (3). (Note that \(H_{S_N}(\log N)\le N\) holds for every \(S_N\) when \(N=2^r\), and in general \(H_S(L)\le 2e^L\) by binary time separation.)

For (2), fix any \(0<\sigma<\min(1,\theta\log 2)\), set \(M=\lfloor N^\sigma\rfloor\) and \(s=\lfloor N/M\rfloor\ge1\), and consider the \(M\) evenly spaced integers \(X=\{js:0\le j<M\}\subset[0,N)\). Since \(2\sigma-\theta\log 2<\sigma\), the expected number of unrejected pairs in \(X\) is at most
\[
   \binom{M}{2}2^{-(m_N-r_N)_+}\le N^{2\sigma-\theta\log 2+o(1)}=o(M).
\]
Deleting one endpoint per unrejected pair retains \((1-o(1))M\) points. Sending \(\sigma\uparrow\min(1,\theta\log 2)\) proves (2).

## Finite verification and implications for integer avoidance

The [verification script](../../work/check_permutation_lifted_and_sign_cells.py) checks 229,320 valuation and cylinder equivalences across primes and depths, and exhibits explicit realizations with \(H_S(\log 32)=32\) (while \(F_S(32)\le D(32)=10\)) and \(H_S(\log 64)=64\) (while \(F_S(64)\le D(64)=16\)) using \(20\) primes congruent to \(1\bmod4\), with maximum pair cost products \(29<32\) and \(61<64\) and verified cylinder bounds.

Every theorem proved purely on the abstract packing space \(\{0,1\}^{\mathbb N}\times\prod_{p\in S}\mathbb Z_p\)—including [predecessor compression](predecessor-compression-of-local-square-codes.md), the [weighted clique-or-independence bound](local-square-clique-or-independence.md), [robust fractional rejection](robust-rejection-in-local-packings.md), and [alternative predecessor thinning](variant-boundary-digit-compression.md)—applies equally to \(\Phi_{p,\pi_p}(x)\). Because \(\Phi_{p,\pi_p}(x)\) achieves exponent \(1\) at \(y(N)\asymp(\log N)\log\log N\), any upper bound showing \(F_{\{p\le(\log N)^B\}}(N)\le N^{\tau_*+o(1)}\) for \(B>1\) (and in particular at the Ankeny cutoff \(B=2\)) must exploit the global additive constraint \(\pi_p=\mathrm{id}\), which couples the residue coordinates across primes to a single integer \(x\). This note establishes the exact barrier for abstract local packings and does not resolve the integer growth exponent problem.
