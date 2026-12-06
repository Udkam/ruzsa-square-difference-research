# Packing by the total length of common prefixes

Let \(S\) be any finite list of primes, \(P=\prod S,\ d=1+|S|\), and use the time and prime coordinates of the [predecessor argument](predecessor-compression-of-local-square-codes.md). Time consists of binary strings ordered lexicographically. A comparison passes if time strictly increases and the second minus first coordinate is a nonzero local square at every prime. The first differing positions \(v_i\) on the time and prime axes have cost \(C(x,y)=\sum_i v_i\log b_i\), infinite if any coordinate is equal. These points may be arbitrary digit strings. A box has as its cost the sum of its prefix lengths times the log bases. A square-step box has even prefix lengths at primes.

## Packing bound

Let \(H_S(L)\) be the largest size of a family with \(C(x,y)\le L\) for distinct points and with no passing ordered pair. For \(L\ge0\) define
\[
 E(L)=\log(2d)(\log(2P)+d\log(2+d+L)).
\]
Then
\[
       \log H_S(L)\le \tau_S L+O\big(E(L)\log(2+L/E(L))\big).          \tag{1}
\]
In the predecessor argument replace \(\log n\) by \(L\). All directed comparisons are rejected, and the packing assumption supplies exactly the cost bound used for the predecessor choices. The grouping, stopping and layout proof carry over unchanged. Inside a box of cost \(\log V\) every pair has its cost reduced by exactly \(\log V\) upon deleting its prefixes. Avoidance persists because the prime shifts have even lengths. Thus each class has \(\le V^{\tau_S}\) boxes and each box contains at most \(H_S(L-\log V)\) points if \(\log V\le L\). It contains at most one if \(\log V>L\), and also at most one if the scan exhausts all thresholds before reaching \(L/2\). Otherwise \(L-\log V\le L/2\). Sum over \(\exp(O(E(L)))\) classes and iterate as there. At small remaining costs \(U\), the trivial bound \(H_S(U)\le 2e^U\) follows by taking \(\lfloor U/\log2\rfloor+1\) bits on the time axis.

## Positive mass and controlled valuation

Fix \(\Delta>0\) and \(\tau_S+\Delta\le s\le1\). Set
\[
    J=\log(2P)\log(2d),\qquad H=K_\Delta(J+\log(2C_0)),\quad C_0\ge1 .
\]
With a sufficiently large \(K_\Delta\) depending only on \(\Delta\), the following holds. If a probability \(\mu\) on the product gives every square-step box of cost \(m\le H\) mass at most \(C_0 e^{-sm}\), two independent samples have probability at least \(e^{-2H}\) of **passing in the specified order** and having \(C(x,y)\le H\).

Here are details of uniformity in \(S\). As \(P\ge d!\), we have \(d\log(2+d+J)=O(\log(2P))\). For example, writing \(u=\log(2P)/d\), we have \(\log(2d)=O(1+u)\) and \(\log(2+d+J)=O(\log(2d)+\log(2+u))=O(u)\), with \(u\) bounded below by a positive constant. Consequently \(E(H)/H\ll (1+\log K_\Delta)/K_\Delta\), by first taking \(H=K_\Delta J\) and using that \(E(H)/H\) decreases. Thus (1) gives \(H_S(H)\le e^{(\tau_S+\Delta/4)H}\) upon taking \(K_\Delta\) large.

If \(C(x,y)>H\), the pair shares a square-step box of cost between \(H-3\log(2P)\) and \(H\). Indeed rounding the common prime prefix lengths down to even numbers loses at most \(\log P\), and one may stop adding whole digits of base \(p^2\) or 2 just before exceeding \(H\), losing at most \(2\log(2P)\) more. For infinite lengths one may simply stop after finitely many digits. For each shape the probability of sharing a box is bounded by the maximum box mass. The number of shapes through this cost is at most \((1+H/\log 2)^d\). Therefore
\[
 \Pr(C(x,y)>H)\le (1+H/\log2)^d C_0 e^{-s(H-3\log(2P))}
                         \le e^{-(s-\Delta/4)H}
\]
for the same choice of a sufficiently large \(K_\Delta\).

Join a pair of points if its cost exceeds \(H\) or if it passes in either order. Every independent family has size at most \(H_S(H)\). The probability of this event is at least \(1/H_S(H)\): take \(m\) independent samples, join distinct sample indices according to the rule (including coincident samples), and apply the complement of Turán's theorem. Take expectations and let \(m\) tend to infinity. Subtract the preceding upper bound for excessive cost and divide by two. This proves the assertion. By partitioning according to the shared lengths and then the next digit (three digits at 2), one can also find two boxes of cost \(H+O(\log(2P))\) each and mass \(\ge e^{-O(H)}\) whose entire ordered product passes. Indeed the possible pairs of boxes number at most \(e^{O(H)}\) by the shape count and cost bound.

## Consequence for integer records

Let \(s>3/4\), \(N\) a left record of \(D(N)/N^s\), \(A\) a maximizing set of size \(M\), and \(\mu\) a probability on \(A\) with \(\max_x\mu(x)\le C/M\). Suppose \(s\ge\tau_S+\Delta\). If \(H=K_\Delta(J+\log(4C))\le\log N\), the square-step box hypothesis holds with \(C_0=2C\) under \(x\mapsto(x/N,(x)_{p\in S})\) by the progression bound and upward rounding. In particular a proportion at least \(e^{-2H}\) by weight of the ordered pairs has \(x<y\), all local tests passing, and \(\prod_{p\in S}p^{v_p(y-x)}\le e^H\). When \(H=o(\log N)\), one may also require \(y-x\ge Ne^{-10H}\) with cost at most half the lower bound. This follows by the same cap on ordinary intervals.

There is also an application to the signed contributions \(c_q(\mu)\) of the [common frequency estimate](common-negative-frequency-witness-on-record-points.md). Let \(J+\log(2C)=o(\log N)\). For every fixed \(0<\nu<1/2\),
\[
             \sum_{\substack{q\le N^\nu\\\pi(q)\subset S}}c_q(\mu)
                          \ \ge\ \tfrac14 e^{-42H}                    \tag{2}
\]
for sufficiently large records. The notation \(\pi(q)\) denotes the set of prime factors. In contrast with using a common high-precision CRT modulus on every axis, this proof bounds the **entire tail** of the sum over \(S\).

Indeed the Möbius root-count coefficients \(R_q(d')\) are multiplicative in \(q\) at each positive integer \(d'\). Their sum over all \(q\) supported on \(S\) is finite and equals the product of the eventual root counts modulo \(p^j\) as \(j\to\infty\). It is nonnegative, and at least 1 on the passing pairs. This gives \(\tfrac12 e^{-42H}\) for the untruncated weighted sum, including the fourth power of the distance divided by the width. To bound the tail, \(R_{p^j}(d')=0\) for \(j>v_p(d')+1\) at odd primes and for \(j>v_2(d')+3\) at 2. This follows by factoring out the prime power and using the unit square test. Consequently nonzero \(R_q(d')\) requires a square \(w_q^2\mid d'\) with
\[
 w_q^2=\prod_{p^j\parallel q}
      p^{2\lfloor\max(0,j-1-2\mathbf1_{p=2})/2\rfloor}
                       \ \ge\ q/(4P^2).
\]
If \(w_q^2\ge N\) the coefficient is zero on all positive differences of \(A\). Otherwise the record bounds the total \(\mu\times\mu\) mass of pairs congruent modulo \(w_q^2\) by \(2C(w_q^2)^{-s}\). Also \(|R_q(d')|\le\sqrt{2q}\) by the complete Gauss sum formula. Thus \(|c_q(\mu)|\ll C P^{2s}q^{1/2-s}\) on this entire semigroup. With \(\beta=(s-1/2)/2>0\), the absolute tail beyond \(N^\nu\) is at most
\[
          O(C P^{2s} N^{-\nu\beta})
                       \prod_{p\in S}(1-p^{-\beta})^{-1}
                             =N^{-\nu\beta+o(1)} .
\]
This proves (2).

If also \(2(1-s)<\nu<1/2\), the sum over **all** \(q\le N^\nu\) is \(O(C N^{-c})\) for some \(c>0\) by the [signed kernel estimate](negative-denominators-outside-growing-prime-sets.md). Thus for \(s>\sup_S\tau_S\), the sum over denominators with at least one prime outside any list with \(J=o(\log N)\) is negative by at least \(e^{-O_\Delta(J+\log(2C))}\). Polynomially sparse families from the preceding estimates may still be removed at negligible cost. For deleting a subpower interval with error \(\exp(-c'(\log N)^\gamma)\), one needs \(J+\log(2C)=o((\log N)^\gamma)\) or a corresponding strict quantitative margin. This last restriction cannot simply be dropped.
