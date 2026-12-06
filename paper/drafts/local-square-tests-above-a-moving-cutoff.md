# Local square tests above a moving cutoff

Write \(a,b\) for the lower and upper exponents of \(D\), and \(\tau=\sup_S\tau_S\) for the supremum of the [finite local exponents](finite-prime-square-difference-exponents.md). Thus \(\tau\le a\le b\). Let \(S=S_N\) eventually contain each fixed prime, with
\[
      \log(2\prod_{p\in S}p)\log(2+2|S|)=o(\log N).
\]
For instance one can use the first \(\lfloor\sqrt{\log N}\rfloor\) primes. For a positive difference \(h\) let \(r(h)\) be its squarefree part, so that \(h=w^2 r(h)\). Also put \(h_S=\prod_{p\in S}p^{v_p(h)}\).

Take \(1\le H\le N\) integral. Starting with the ordinary square-difference restriction, additionally forbid positive differences passing **all** the nonzero square tests in \(\mathbb Q_p,\ p\in S\), if \(r(h)>H\). Write \(B(N,H)\) for the largest cardinality. Write \(C(N,H)\) for the version using \(h/h_S>H\). Then, uniformly for all \(H\),
\[
          C(N,H)\le B(N,H),\qquad
          B(N,H),\ C(N,H)=(N/H)^\tau D(H)\, N^{o(1)} .                 \tag{1}
\]
The second assertion means that both logarithms differ from that of the stated main term by \(o(\log N)\). For a passing difference every prime of \(S\) has even valuation, hence \(r(h)\le h/h_S\).

## Lower bound

For any \(u<\tau\) choose a fixed layout of exponent above \(u\), with square modulus \(Q\), time partition into \(B_0\) intervals and \(K\) occupied rows. Its prime set is included in all sufficiently large \(S_N\). Put \(L=B_0 Q\). Use the largest \(m\ge0\) with \(HL^m\le N\). At scale \(HL^m\) apply the layout \(m\) times, placing an optimal ordinary set of size \(D(H)\) in each terminal row. Distinct rows at the first separation fail a local test, since previous steps are square dilations. Inside a terminal row every difference is \(Q^m h'\) with \(0<h'<H\), and is an integer nonsquare. Here \(h/h_S\le h'\). This proves \(C(N,H)\gg_u(N/H)^u D(H)\). Without the extra restriction the same argument gives \(D(H)\gg_u(H/n)^u D(n)\) for **every** \(n\le H\), with a constant independent of both lengths.

## Upper bound

If \(\tau=1\) the lower bound and the trivial interval bound suffice. Otherwise fix \(\tau<s<1\), also \(s>1/2\). We use \(\tau>1/2\), which already follows by using two residues with nonsquare difference modulo 5 and the full next digit, giving a ten-row layout modulo 25. Maximize occupancy divided by length to power \(s\) among square-step progressions on an optimal set for \(B(N,H)\). In the resulting progression let \(n\) be length and \(M\) occupancy. Then
\[
       B(N,H)\le (N/n)^s M,\qquad M\le D(n).
\]
In divided coordinates the uniform law gives mass at most \((l/n)^s\) to each square-step progression of length \(l\le n\). Both passing all local tests and the value of \(r(h)\) are invariant under this division.

We claim \(n\le H N^{o(1)}\) uniformly. Otherwise work on a subsequence \(n>H N^\xi\) with fixed \(\xi>0\). Apply the [positive local mass estimate](multiplicative-prefix-packing-and-positive-local-mass.md) with fixed gap \(s-\tau>0\). The progression cap gives the required box bound with constant 2 by rounding up, through cost \(o(\log N)<\log n\). At least \(N^{-o(1)}\) of all ordered pairs pass. Gaps below \(n N^{-\xi/4}\) have mass \(O(N^{-s\xi/4})\) by the interval cap. Distinct pairs with a common residue modulo some \(w^2,\ w>N^{\xi/4}\), have mass at most
\[
       O\left(\sum_{N^{\xi/4}<w\le\sqrt n}w^{-2s}\right)
       \ll_s N^{-(2s-1)\xi/4}.
\]
This follows by applying the cap to the class of the first endpoint and averaging. Hence some passing pair has squarefree part at least \(n N^{-3\xi/4}>H\), a contradiction.

For \(n\ge H\), partition into intervals of length \(H\) to give \(D(n)\le \lceil n/H\rceil D(H)\le N^{o(1)}D(H)\). For \(n<H\) use the uniform amplification in the lower bound to obtain
\[
          (N/n)^s D(n)\ll_u (N/H)^s (H/n)^{s-u} D(H).
\]
Let \(u\uparrow\tau,\ s\downarrow\tau\). This proves (1).

## Equivalence and a quantitative gap

For \(H=\lfloor N^\gamma\rfloor,\ 0<\gamma\le1\), both extremal problems in (1) have lower and upper exponents
\[
             (1-\gamma)\tau+\gamma a,\qquad (1-\gamma)\tau+\gamma b.
\]
Indeed the integer cutoffs take every sufficiently large integer value. Their oscillation is exactly \(\gamma(b-a)\). For \(\log H=o(\log N)\) both limits exist and equal \(\tau\). Thus proving existence even at a single fixed positive power cutoff would settle the original question. The shrinking oscillation as \(\gamma\downarrow0\) proves no such assertion.

## Application to small nonzero perturbations

Use [the three-point capacity](near-equal-coefficients-and-the-zero-tolerance-gap.md) \(K_S(N,\eta)\), the first \(\lfloor\sqrt{\log N}\rfloor\) primes and \(\eta=\exp(-c\sqrt{\log N})\). A nonzero perturbation with \(h=y-z\) has integer numerator \((U^2-V^2)(y-x)\) of absolute value at most \(\eta N^{3/2}h\), divisible by \(h_S\prod_{p\in S}p^{\lceil\log_p(1/\eta)\rceil}\). Thus \(h/h_S\ge\eta^{-(|S|+1)} N^{-3/2}> N^{c-3/2}\). Also \(h\) passes every local test by the relative error condition. It follows for \(3/2<c<5/2\) that \(K_S(N,\eta)\ge C(N,\lfloor N^{c-3/2}\rfloor)\). Its lower and upper exponents are therefore at least the respective expressions in (1) with \(\gamma=c-3/2\), and at most \(a,b\), respectively. For \(c\ge5/2\) the extremal function is identically \(D(N)\) for all sufficiently large \(N\).

## One prime and an exact integer formula

There is a simple standalone example with no analytic or compactness input. For positive integers \(N,H\) let \(C_5(N,H)\) denote the largest size of a subset of \(\{0,\ldots,N-1\}\) with no positive integer square difference and no positive difference of the form
\[
            25^j u,\qquad j\ge0,\quad u\ge H,\quad u\bmod5\in\{1,4\}.
\]
This uses an inclusive cutoff and only the prime 5. For every \(N\ge H\),
\[
               C_5(25N,H)=10C_5(N,H),\qquad
               C_5(25^m H,H)=10^m D(H)\quad(m\ge0).                    \tag{5}
\]

For the lower bound put copies of an optimizer on the ten rows modulo 25 with residues \(0,2\bmod5\). Differences between rows are either divisible by 5 exactly once or have residue 2 or 3 modulo 5. Within each row division by 25 preserves both restrictions.

For the upper bound consider the occupied classes modulo 5 as vertices of the five-cycle, adjacent at difference \(\pm1\bmod5\). Each class contains at most \(5C_5(N,H)\) points by splitting it into its five rows modulo 25 and dividing. Any occupied class with an occupied neighbour contains at most \(2D(H)\) points. Indeed fix one point of the neighbour. Every point in the class must be at distance \(<H\) from it by the forbidden list with \(j=0\). The resulting interval is covered by two intervals of \(H\) positions.

An independent set of the cycle has at most two vertices. If the occupied vertices have an edge and at least one isolated vertex, there is exactly one isolated vertex and at most two other occupied vertices, since the two neighbours of the isolated vertex must be vacant. The size is then at most \(5C_5(N,H)+4D(H)\le9C_5(N,H)\). If there are no isolated vertices the size is at most \(10D(H)\le10C_5(N,H)\). If there is no edge use the independent-set bound. Here \(C_5(N,H)\ge C_5(H,H)=D(H)\). This proves both identities.

In particular, writing \(\alpha=\log_{25}10\), monotonicity in the first argument gives
\[
        \tfrac1{10}(N/H)^\alpha D(H)
       \le C_5(N,H)\le 10(N/H)^\alpha D(H).
\]
The exponents for \(H=\lfloor N^\gamma\rfloor,\ 0<\gamma\le1\), are therefore \((1-\gamma)\alpha+\gamma a\) and \((1-\gamma)\alpha+\gamma b\). The exact recursion holds with **fixed** \(H\). When \(H\) grows it leaves \(D(H)\) as an uncontrolled factor.

For example \(C_5(50,2)=10D(2)=10\), but \(D(50)=14\). An ordinary witness in \([1,50]\) is
\[
     \{1,3,6,8,11,14,16,21,35,38,40,43,45,48\}.
\]
The [independent finite check](../../work/check_five_cutoff.py) solves the actual forbidden-distance graphs by exhaustive inclusion and exclusion with component splitting. It verifies the value 14 and (5) for \(1\le H\le N\le8\), including separate tests of the cutoff boundary. The witness alone suffices to refute the alleged exact recursion for \(D\).

## Eventual exact recursion for squarefree parts

Fix any prime \(p\equiv1\bmod4\). Define \(B_p(N,H)\) just as \(B(N,H)\) above using only \(S=\{p\}\), with the original strict cutoff \(r(h)>H\). Let \(k\) be the largest number of residues modulo \(p\) with all distinct differences nonsquares modulo \(p\), and put \(\alpha_p=\log_{p^2}(pk)>1/2\) since \(k\ge2\). For some constant \(R_p\) depending only on \(p\),
\[
  B_p(p^2 N,H)=pk\, B_p(N,H) \qquad(N\ge R_p H),                       \tag{6}
\]
and throughout \(1\le H\le N\),
\[
                  B_p(N,H)\asymp_p (N/H)^{\alpha_p} D(H).             \tag{7}
\]
This proof is elementary. For an odd prime a nonzero integer passes its local test exactly when its valuation is even and the unit part is a square modulo \(p\). This predicate and \(r(h)\) are invariant under multiplication by any integer square.

The \(pk\) rows formed by the independent low digits and all next digits give the lower inequality in (6) at every scale. Iteration and monotonicity thus give
\[
            B_p(l,H)\ll_p (l/X)^{\alpha_p} B_p(X,H)
                  \qquad (1\le l\le X).
\]
This argument works even when \(l<H\). On a maximizing set of size \(M=B_p(X,H)\), every progression of square step and length \(l\) therefore contains at most \(O_p((l/X)^{\alpha_p}M)\) points, by division. For \(H\le X\) and **any** fixed \(x\) in the interval, the number of its distinct neighbours \(y\) with \(r(y-x)\le H\) is
\[
                     \ll_p M(H/X)^{\alpha_p-1/2},                      \tag{8}
\]
where \(r\) is applied to the absolute difference. Indeed split at \(W=\sqrt{X/H}\). The square parts \(w\le W\) contribute at most \(2W D(H)\) by fixing \(w\) and the sign, then dividing by \(w^2\). Use \(D(H)=B_p(H,H)\) and the preceding amplification inequality. For \(W<w\le\sqrt X\) count all points congruent to \(x\bmod w^2\). The progression bound summed over \(w\) gives \(O_p(M W^{1-2\alpha_p})\).

Now let \(X=p^2N\) and join residues modulo \(p\) at nonzero square differences. This graph is undirected since \(-1\) is a square. Among occupied classes, any vertex with an occupied neighbour has at most the bound (8) by fixing a point in the neighbour. Every cross difference passes the local test and must therefore have \(r\le H\). If any edge occurs there are at most \(k-1\) isolated occupied vertices, since adjoining one endpoint of an edge still gives an independent set. Each isolated class has at most \(p B_p(N,H)\) points by division in its \(p\) rows. So the total size is at most
\[
             (k-1)p B_p(N,H)+O_p(M(H/X)^{\alpha_p-1/2}) .
\]
The first term is at most \((1-1/k)M\) by the lower inequality in (6). Thus an edge is impossible once \(N/H\) exceeds a constant. With no edge, the \(k\)-class bound proves (6). Repeatedly applying (6) on the sequence \(X=p^{2m}H\), and covering the initial bounded ratios by intervals of length \(H\), proves (7) by monotonicity. In fact every optimizer at the scales of (6) consists of \(pk\) full optimizing rows over a maximum independent set of low digits.

The corresponding exponents for the fixed power cutoff are exactly \((1-\gamma)\alpha_p+\gamma a,\ (1-\gamma)\alpha_p+\gamma b\). No property of the ordinary maximizers forces the extra restriction at a smaller cutoff. In fact, when \(p=5\), the [uniform amplification exponent](square-parts-and-dilations.md) for \(D\) is strictly larger than \(\alpha_5\). Hence \(B_5(N,H)/D(N)\) decays by a power of \(H/N\) as \(N/H\to\infty\).

## A bound relative to the scale ratio

Put \(R=N/H,\ J_S=\log(2\prod_{p\in S}p)\log(2+2|S|)\). For an arbitrary finite list \(S\) use \(B_S,C_S\) to indicate the list in the two-point conditions at the start of this note. Given \(1/2<s<1\) and \(\Delta>0\), if \(\tau_S\le s-\Delta\), then
\[
               B_S(N,H)\le R^s D(H)\exp(O_{s,\Delta}(1+J_S)).         \tag{9}
\]
In particular if the hypotheses at the beginning hold with \(R\to\infty\) and \(J_S=o(\log R)\), the factor \(N^{o(1)}\) in (1) can be replaced by \(R^{o(1)}\). For one fixed list with \(\tau_S\ge1/2\) the same assertion holds with exponent \(\tau_S\) by using only layouts on that list. When the target exponent is 1, the interval covering bound suffices for the upper estimate.

To prove (9) assume the optimizer has more than \(R^s D(H)\) points. In the first extraction maximize only over progressions of length \(n\ge H\) up to \(N\), allowing positions outside the interval. The occupied set of size \(M\) then satisfies \(M\ge(n/H)^s D(H)\). In divided coordinates the cap \((l/n)^s\) still holds for \(H\le l\le n\). Below \(H\), use the ordinary amplification bound from the ten rows modulo 25 to get
\[
        D(l)/M\ll (l/H)^u (H/n)^s\le(l/n)^u,\qquad
             u=\min(s,\log_{25}10)>1/2 .
\]
Thus the weaker cap with exponent \(u\) and an absolute constant holds at every length. The stronger one applies to box costs at most \(\log(n/H)\), by covering the positions by a progression of the rounded-up length. Their mass is bounded by twice the normalized box volume to power \(s\).

If \(n/H\) exceeds \(\exp(C_{s,\Delta}(1+J_S))\), the positive local mass lemma gives passing probability at least \(\exp(-O_\Delta(1+J_S))\). The same gap and square-divisor argument as for (1), now discarding gaps below \(n(n/H)^{-1/4}\) and square roots \(w>(n/H)^{1/4}\), costs \(O_s((n/H)^{-(2u-1)/4})\) by the weaker cap. Taking the constant large leaves a passing gap with \(r>H\), impossible. Otherwise \(M\le\lceil n/H\rceil D(H)\). Multiplication by \((N/n)^s\) proves (9). The lower bound in terms of \(R\) is already part of the layout construction.

## How many exceptional square classes would one prime need?

Suppose \(A\) is an ordinary maximum of size \(M=D(N)\). For each prime \(p\), let \(T_p\) count the distinct squarefree parts of positive differences in \(A\) passing the local square test at \(p\). Uniformly,
\[
           T_p\gg M\quad(p\le N),\qquad
           1+T_p\ge N^{-o(1)}M^{3/4}/\sqrt N\quad(p>N).              \tag{10}
\]
In particular even a prime chosen after seeing the set, with no size limit, must miss a polynomial number of different square classes. The bound for \(p>N\) also applies to the count of classes with sign \(+1\) for **any** completely multiplicative function into \(\{\pm1\}\).

Use a fixed [ordinary amplification exponent](square-parts-and-dilations.md) \(\alpha>3/4\). Then the normalized square-step cap holds with a constant at this exponent. For bounded primes the positive mass lemma applies since [each single-prime exponent](single-prime-exponents.md) is at most \(3/4\). For all sufficiently large \(p\le N\) use the bottom and top thirds of \(A\) separately as probability laws. Each has maximum mass in a class modulo \(p\) at most \(O(p^{1-2\alpha})\). For \(p^2\le N\) split into \(p\) classes modulo \(p^2\). Otherwise count \(\lceil N/p\rceil\) positions and use \(M\gg N^\alpha\), \(N\le p^2\). Their expected Legendre symbol on the increasing difference has absolute value \(O(p^{3/2-2\alpha})\), by the additive Fourier transform of the Legendre symbol (operator norm \(\sqrt p\)) and Cauchy–Schwarz. Zero residue also costs \(O(p^{1-2\alpha})\). Thus a fixed positive fraction passes in either prime range. The square-step cap shows that a sufficiently large **constant** bound on \(w\) retains a fixed positive fraction, by summing \(O(w^{-2\alpha})\). Some first endpoint has \(\gg M\) such neighbours. Their squarefree parts have bounded multiplicity, proving the first estimate.

For the second estimate write \(T=1+T_p\) and call classes of sign \(+1\) positive. When \(p>N\) only the signs on gaps below \(N\) matter, and one may assign either sign to \(p\) itself to extend the Legendre signs multiplicatively. A set of points with all gap classes in any prescribed collection of size \(\le2T\) has size \(\ll T^2 N^{o(1)}\), by fixing two points and using the [two-centre norm bound](endpoint-squareclass-menus-and-real-pair-capacity.md) for the possible classes of the product of the two signed gaps to each further point.

If there are no negative gaps this already yields \(M^3\ll N^{2+o(1)}T^4\) since \(M\le N\). Otherwise take the least negative gap \(d\). Partition into intervals of \(d\) positions. All gaps in each piece have positive sign, so
\[
                     d\ll N^{1+o(1)}T^2/M .
\]
Each fibre of \((x,y)\mapsto x+dy\) on \(A^2\) has distinct \(y\)'s. For any two of them, both \(e=|y-y'|\) and \(de\) occur as gaps in \(A\). Exactly one has positive sign. Thus the classes of \(e\) lie in the positive list or its translate by the square class of \(d\), at most \(2T\) possibilities. Apply the two-centre bound to each fibre and count \(O(Nd)\) image positions. This gives \(M^2\ll N^{1+o(1)}dT^2\), proving (10).

More generally let \(A\) be legal of arbitrary size and suppose \(T_p\le N^{\gamma+o(1)}\) at some prime which can vary with the set and with \(N\). Then
\[
        \limsup \log_N |A|
               \le \min\left(b,\ \frac34+
                          \gamma\,\frac{4(b-3/4)}{3b-2}\right).       \tag{11}
\]
Indeed take \(3/4<s<b\) and make the ordinary capped extraction of length \(n\), size \(m\ge n^s\), so \(|A|\le (N/n)^s m\). Square division preserves all gap classes and local square status. Bounded \(n\) is harmless. For \(p\le n\) the first proof works unchanged using the cap with exponent \(s\) and \(m\ge n^s\), giving \(m\ll_s 1+T_p\). For \(p>n\) the second proof requires no cap or maximality and gives \(m\le n^{2/3+o(1)}(1+T_p)^{4/3}\). This latter upper bound thus works in both cases. Interpolate it with \(m\le D(n)\le n^{b+o(1)}\) using weight \((b-s)/(b-2/3)\) on the former bound so the power of \(n\) becomes \(s\). Now let \(s\downarrow3/4\). In particular at upper peaks even allowing an arbitrary menu of \(N^{\gamma+o(1)}\) exceptions fails for \(\gamma<(3b-2)/4\). This obstruction concerns a single prime, and does not supply an upper bound on \(b\) by \(a\).

## Two multiplicative signs

Let \(\chi=(\chi_1,\chi_2)\) be any two completely multiplicative functions with values in \(\{1,-1\}\). Let \(T\) be one plus the number of distinct square classes among the gaps of \(A\) with \(\chi=(1,1)\). Suppose the four sign patterns have positive integer representatives \(d_0=1,d_1,d_2,d_3\le P_0\). Then
\[
                     |A|^4\ll N^{3+o(1)} P_0 T^2 .                    \tag{12}
\]
Partition \([1,N]^4\cap\mathbb Z^4\) into lines of step \(v=(1,d_1,d_2,d_3)\). Each has a unique first point, and this point is within \(d_i\) positions of the lower boundary in at least one coordinate. There are at most \(N^3\sum_i d_i\) lines. For any two distinct points of \(A^4\) on one line the four absolute coordinate gaps are \(d_i e\) for the same positive integer \(e\). One has sign pattern \((1,1)\). Thus the first-coordinate gaps on that line all fall in a union of four translates of the exceptional square classes. The two-centre norm bound gives at most \(T^2 N^{o(1)}\) points per line, with an absolute factor. This proves (12). If there are no exceptional gaps each line has at most one point.

For any fixed pair of signs, an image of size two or one is covered by the preceding one-sign argument, while an image of size four admits constant \(P_0\). Therefore no fixed pair, even with \(N^{o(1)}\) permitted exceptional classes, covers sets of exponent above \(3/4\). For variable pairs with four patterns, an ordinary upper peak requires \(P_0 T^2\ge N^{4b-3-o(1)}\). The representative sizes can grow with \(N\), so (12) does not give that obstruction unconditionally for variable pairs. With \(m\) fixed sign patterns in a larger group one can take \(m\) coordinates, obtaining exponent \(1-1/m\) with bounded representatives and subpower exceptions. This already allows exponent \(7/8\) for eight patterns.

## How short a scale comparison would suffice?

Suppose \(a<b\). Choose \(a<s<t<b\). At arbitrarily large left records of \(D(N)/N^t\), **simultaneously for every** \(1\le H<N\) and every finite \(S\), (9) gives
\[
      \frac{B_S(N,H)}{D(N)}
       \le (N/H)^{s-t}\exp(O_{s,s-a}(1+J_S)).
\]
Indeed \(D(H)/D(N)\le(H/N)^t\) and \(\tau_S\le a\). Thus it would suffice for convergence that at every large \(N\) one can choose a single \(H\) with \(R=N/H\to\infty\) and \(S\) of cost \(J_S=o(\log R)\) and retain a proportion \(R^{-o(1)}\) of an optimizer while ensuring that **just the gaps with squarefree part above \(H\)** fail at least one of these tests. Even \(R\) growing more slowly than every positive power of \(N\) would do. No such retention estimate is established. A fixed list of exponent strictly below the ordinary amplification exponent cannot meet this condition by (9) and amplification.
