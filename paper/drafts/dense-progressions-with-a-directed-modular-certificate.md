# Dense progressions in sets with a common directed modular certificate

Write \(D(N)\) for the largest size of a set in \([0,N)\cap\mathbb Z\) without positive square gaps. Write \(a,b\) for the lower and upper limits of \(\log D(N)/\log N\). Let \(A\subset[0,N)\cap\mathbb Z\) and suppose that for a common positive integer \(m\)
\[
             x,y\in A,\quad x<y\quad\Longrightarrow\quad
                 y-x\notin S_m=\{z^2\bmod m:z\in\mathbb Z\}.                  \tag{1}
\]
This includes nonunit squares and zero. No condition is imposed on \(x-y\).

The [near-full progression bound](finite-residue-tests-at-growth-records.md) uses actual integer squares and needs very small deficits. Under (1) the allowed density can tend to zero. There is also a reason why the standard fixed-block amplifications cannot exhibit even this weaker covering.

## Result

Along any sequence \(N\to\infty\) suppose \(m\le N^{1+o(1)}\). Choose any \(V=N^{o(1)}\), \(V\ge1\). Count all pairs \((d,v)\) with integer \(\sqrt N/V\le d\le V\sqrt N\), \(0\le v<d\), for which
\[
             |\{x\in A:x=v\bmod d\}|\ \ge\ \sqrt N/V.                        \tag{2}
\]
Assuming just \(b<1\), their **whole progressions** in \([0,N)\) have union of size at most \(N^{a+o(1)}\). There are at most \(N^{o(1)}\) distinct counted steps. Squarefreeness of the steps is unnecessary. We use \(b<1\) only to deduce a large common factor in the next section. A [power saving for square-difference-free sets](https://github.com/openai/math/tree/main/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026) supplies this input.

Without that input the same conclusions hold if each counted row has, on some piece of at least \(\sqrt N/V\) consecutive row positions, density at least \(1/2+1/V\). The conclusions also hold, with either criterion, for the union of the rows counted **separately** in any \(N^{o(1)}\) families satisfying (1), with uniform modulus and threshold bounds. With (2) one may count densities on the union of the families by increasing \(V\) by their number and using the pigeonhole principle.

## The common factor of the step and the modulus

Write \(d=d_0 c^2\) with \(d_0\) squarefree. Put
\[
             g=\prod_{p\mid d_0,\ p^2\mid m}p,\qquad n=m/g^2 .
\]
For every fixed \(\epsilon>0\) there is a positive integer
\[
               t\ll_\epsilon g n^{1/4+\epsilon}
                      \quad\text{such that}\quad dt\in S_m.                   \tag{3}
\]
In fact take \(t=gz\). It suffices that \((d_0/g)z\) be a square modulo \(n\). Any prime dividing both \(d_0/g\) and \(n\) occurs to exponent one in \(n\), so there is no constraint there. At the other odd prime divisors of \(n\) prescribe the nonzero quadratic character of \(z\) to equal that of \(d_0/g\). A unit square modulo an odd prime lifts to every power, by solving for one additional root digit at a time. If \(2\mid n\) and \(d_0/g\) is odd, prescribe \(z\equiv d_0/g\bmod8\). Any integer \(1\bmod8\) is a square modulo every power of two, since for a root odd modulo \(2^j\), \(j\ge3\), adding \(2^{j-1}\) toggles the next bit of its square. In other cases choose any odd class modulo 8.

For completeness let \(R\) be the product of the constrained odd primes. A representative of the prescribed signs and residue modulo 8 exists with \(z\ll_\epsilon R^{1/4+\epsilon}\). To see this, for \(1\le z\le X=R^{1/4+\epsilon}\) in the specified class sum
\[
       {\bf1}_{(z,R)=1}\prod_{p\mid R}(1+\eta_p\chi_p(z)),
\]
where \(\chi_p\) is the quadratic character and \(\eta_p\) the desired sign. The constant term is \(X\varphi(R)/(8R)+O(\tau(R))\), where \(\tau\) counts divisors. A nonempty product of characters has odd squarefree conductor \(f>1\) dividing \(R\) and is primitive modulo \(f\) by CRT. Impose coprimality to \(R/f\) by inclusion-exclusion over \(e\mid R/f\). The summands with \(e\mid z\) are, up to a unit character factor, interval sums of this primitive character, by writing \(z=e(8j+k)\) and translating \(j\) modulo \(f\). The interval length is at most \(1+X\). The [Burgess inequality for cubefree moduli](https://arxiv.org/abs/2511.17778) bounds the total error by
\[
       O_{r,\nu}\big(3^{\omega(R)}(1+X)^{1-1/r}
                        R^{(r+1)/(4r^2)+\nu}\big).
\]
Take an integer \(r>1/(4\epsilon)\) and then \(0<\nu<\epsilon/r-1/(4r^2)\). Since \(3^{\omega(R)}\) and \(R/\varphi(R)\) are \(R^{o(1)}\), the main term wins. Bounded \(R\), including \(1\), is handled by CRT. This proves (3). For square \(m\) one can instead use the elementary Pólya–Vinogradov bound and \(R\le\sqrt n\).

On a piece of \(L\) positions with step \(d\), partition the indices modulo \(t\). The selected quotient indices in each part have no positive square difference by (1), since \(dt\) is a square modulo \(m\). Thus occupancy is at most \(tD(\lceil L/t\rceil)\). If \(b<1\) and \(L=N^{1/2+o(1)}\), occupancy \(N^{1/2-o(1)}\) forces \(t\ge N^{1/2-o(1)}\). Indeed \(D(u)\ll u^{1-\delta}\) for some fixed \(\delta>0\). Without \(b<1\), excluding index gaps of one in each quotient bounds occupancy by \((L+t)/2\), giving the same conclusion under the alternative piece criterion.

Use (3) with \(\epsilon=1/8\). Then \(t\ll \sqrt m\, n^{-1/8}\), so \(n=N^{o(1)}\), \(g=N^{1/2+o(1)}\), and \(d/g=N^{o(1)}\), uniformly. There are at most \(\tau(m)=N^{o(1)}\) choices of \(g\) and then \(N^{o(1)}\) choices of \(d\). If \(m\ll N\), \(d\asymp\sqrt N\) and the occupancy on a piece of length \(\asymp\sqrt N\) exceeds \(1/2\) by a fixed fraction, the number of possible steps is even bounded independently of \(N\). Indeed \(n\) and \(d/g\) are bounded, and \(n\) determines \(g\).

## Turning the directed exclusion into a two-sided alphabet

Fix one counted step. Delete the primes of \(n\) from \(g\), obtaining \(G=g/\gcd(g,n)\). Then \(m=G^2 h\), \(G\) is squarefree, \((G,h)=1\), \(G\mid d\), \(G=N^{1/2+o(1)}\) and \(h=N^{o(1)}\). Each counted progression gives a residue \(v\bmod G\) and some residue \(w\bmod h\) for which the joint class contains at least \(G/U\) points of \(A\), with \(U\ge1\) and \(U=N^{o(1)}\) uniform. For a given pair there are at most \(d/G=N^{o(1)}\) possible original rows. Fix \(w\) and let \(K\) be the number of qualifying residues modulo \(G\).

The following extraction uses the physical order. Set \(Z=\lceil16U\tau(G)\rceil\), and partition \([0,N)\) into consecutive half-open bins of width \(G^2/Z\), truncating the last bin. There are \(T=\lceil NZ/G^2\rceil=N^{o(1)}\) bins. In each of the \(K\) classes perform the following deletions simultaneously, always using the original points to determine the bins.

For every divisor \(B\mid G\) with \(B>Z\), partition the class further modulo \(G^2/B\). There are at most \(G/B\) parts. In each nonempty part delete all points in its earliest occupied bin and in its latest occupied bin. Each bin holds at most \(B/Z+1\) points in a part, by spacing. The total deleted per class is at most
\[
           \sum_{\substack{B\mid G\\ B>Z}}2(G/B)(B/Z+1)
                  \le 4G\tau(G)/Z \le G/(4U).
\]
Consequently each remaining point has, for every such \(B\), original points of its class in strictly earlier and strictly later bins, both congruent to it modulo \(G^2/B\).

Choose one bin uniformly and, independently, a common uniform second base-\(p\) digit for each \(p\mid G\). Keep the surviving points in the bin that have exactly those second digits. Each has probability \(1/(TG)\) of selection. Within a class there is at most one selected point, since these digits and the first digits determine the residue modulo \(G^2\) and the bin has width smaller than \(G^2\). Some choice therefore represents at least \(3K/(4UT)\) different classes.

For two represented residues let \(B\) be the product of primes at which their first digits differ. Remove close pairs by greedy selection, retaining at least a fraction \(1/(1+Z\tau(G))\) of the representatives. Indeed the number of other residues with \(B\le Z\) relative to one residue is at most \(\sum_{B\mid G,\ B\le Z}B\).

If \(2\mid G\), keep the more frequent first digit at 2, at a loss of at most a factor two. Now \(2\) never divides \(B\).

We claim that the remaining labels are incompatible with squares in **both** directions modulo \(G\). Suppose \(y-x\) is a square modulo \(G\) between representatives, without assuming \(x<y\). Replace \(x\) by an original point \(x'\) in an earlier bin, congruent to \(x\bmod G^2/B\) in the same class. This exists since \(B>Z\). At each \(p\mid G/B\) the two representatives have identical first and second digits, hence \(y-x'=0\bmod p^2\). At every \(p\mid B\) the difference is a nonzero square modulo \(p\) and lifts to a square modulo \(p^2\). Finally \(y-x'=0\bmod h\). Thus \(y>x'\) and \(y-x'\in S_m\), contradicting (1). Interchanging the labels handles the other direction. Only the earlier witnesses are needed.

The resulting alphabet has size \(F\ge K N^{-o(1)}\). Modulo \(G^2\) allow all \(G\) lifts of every letter. A square divisible by squarefree \(G\) must be divisible by \(G^2\), so distinct lifts of one letter are mutually safe. Arbitrary concatenations in base \(G^2\) are legal by the first differing low digit, after removing the common square place factor. Thus \(D(G^{2j})\ge(FG)^j\) for every \(j\). Fix \(G\) and use monotonicity between successive powers to get \(F\le G^{2a-1}\). Hence \(K\le N^{a-1/2+o(1)}\). Sum over \(h\) classes, over the at most \(d/G\) original rows per label and the \(N^{o(1)}\) steps, and multiply by the whole row length \(N^{1/2+o(1)}\). This proves the result.

## Fixed blocks and the unresolved case

The [ranked block induction](ranked-block-phase-colors.md) gives (1) with \(m=P^j\) for the \(j\)-fold iteration of a fixed square-base Krachun or Naslund block. Even with no upper bound on \(m\), formula (3) can be replaced by \(t\le 8\operatorname{rad}(m)^2\) by CRT alone, where the radical is the product of distinct prime divisors. Thus every progression of length \(L\) with any step has occupancy \(O_P(L^{1-\delta})\) under the power saving. Without that input the density is at most \(1/2+O_P(1/L)\). This excludes the near-full covering for those explicit iterates and their translates. More generally \(\operatorname{rad}(m)=N^{o(1)}\) excludes (2) under the power saving. This includes iterating a varying square block a number of times tending to infinity, provided the common certificate still has size \(N^{1+o(1)}\).

The overlap condition on the prime factors is achievable. Given an alphabet excluding square differences in both directions modulo squarefree \(d\), take all its lifts in \([0,d^2)\). The resulting set satisfies (1) for \(m=d^2\) and is covered completely by full \(d\)-rows. The extraction shows that even subpower-density coverage of a common-certificate upper peak would require alphabets of essentially the same exponent as these full-row examples. No such covering or common certificate is known here for arbitrary integer optimizers. The proof does not establish \(a=b\).
