# A repeated local certificate yields a code valid at every higher scale

Let \(I_n=\{0,\ldots,n-1\}\), let \(D(n)\) be the largest size of a set in \(I_n\) avoiding nonzero square differences, and put \(a=\liminf_{n\to\infty}\log D(n)/\log n\). Consider \(K\ge2\) disjoint ordered translates \(g_i+I_n\), and selected low labels \(A_i\subset A\subset I_n\). A selected occurrence \((i,x)\) can have its own positive integer modulus \(m_{i,x}\). For an earlier occurrence \((i,x)\) and a later one \((j,y)\) with \(x\ne y\), call the pair certified when

\[
g_j+y-g_i-x\text{ is not a square modulo }\gcd(m_{i,x},m_{j,y}).
\tag{1}
\]

The witness may be any prime power available to both endpoints, depending on the particular pair. A modulus may collect a point's whole list by taking its least common multiple. Every congruence counts zero as a square. Write \(U\) for the number of uncertified pairs just defined. They may still have genuinely nonsquare difference. Equal low labels are exempt throughout the extraction.

Assume \(m_{i,x}\le B\), \(B\ge2\) an integer. Write \(\mathrm{sf}(m)\) for the square-free kernel of \(m\), and \(Q(m)=m\,\mathrm{sf}(m)\) for its smallest positive square multiple. A two-sided code is a set of distinct low labels \(C\) in one observed row, each with its modulus in that row, such that for every distinct \(x,y\in C\), both \(y-x\) and \(x-y\) are nonsquares modulo the gcd of their moduli. Let \(c\) be the maximum size of such a code over the observed rows.

## A finite extraction with uncertified physical pairs

The profile of occurrence \((i,x)\) is \((m_{i,x},g_i\bmod m_{i,x})\). Count repeated profiles separately at each low label. Write \(S=\sum_i|A_i|\), \(T\) for the number of distinct (low label, profile) pairs, and \(h_\lambda\) for their respective multiplicities. For an integer \(R\ge1\) define

\[
V_R=\sum_\lambda (h_\lambda-R)_+\ \ge S-RT .
\]

Then whenever \(V_R>0\),

\[
\boxed{\quad
c\ \ge\ \frac{V_R^2}{(K-1)(V_R+2U/R)} .
\quad}
\tag{2}
\]

In particular \(S\le T+(K-1)c\) if all unequal-label cross pairs are certified.

Delete the last \(R\) occurrences of each label and profile, or all of them if fewer occur. In each row draw a graph on the remaining low labels: two are adjacent if at least one signed difference is a square modulo their two moduli's gcd. Take any such edge and choose a failing direction \(x\to y\). The current \(y\) has at least \(R\) later occurrences of its very same profile. At each such occurrence \((j,y)\), the actual positive difference from \((i,x)\) is congruent to \(y-x\) modulo the gcd: the two copies of \(y\) have the same modulus and row phase. This gives \(R\) uncertified physical pairs, allowing the witnesses to depend arbitrarily on each pair. A charged physical pair determines the earlier row and the two low labels and hence determines the unique original bad edge. Therefore the resulting graphs have at most \(U/R\) edges in total. The last row has no remaining vertices. Their disjoint union has independence number at least \(V_R^2/(V_R+2U/R)\) by the degree bound \(\alpha(G)\ge\sum_v1/(1+\deg v)\) and Cauchy–Schwarz. Each of the at most \(K-1\) graphs has independence number at most \(c\). This proves (2).

## A retained row gives a genuine all-scale inequality

For \(x\) in an extracted code use its actual modulus \(m_x\) as its slope, and put \(s_x=\mathrm{sf}(m_x)\). A positive high-label difference \(d\) makes \(m_x d\) a square exactly when \(d=s_x r^2\) for a positive integer \(r\). Hence the exact capacity along this column, for \(L\) candidate heights, is

\[
\mathcal A_s(L)=\sum_{r=0}^{\min(s,L)-1}
D\left(1+\left\lfloor\frac{L-1-r}{s}\right\rfloor\right)
\ \ge D(L).
\tag{3}
\]

For the equality defining the physical capacity, different residues modulo \(s\) are mutually compatible, and within one residue \(r+sI_\ell\) the height parameter must avoid ordinary square differences. This is the [exact same-label formula](equal-step-squarefree-kernels-at-critical-span.md). For the inequality, partition \(I_L\) into consecutive intervals of those same lengths and restrict a maximum set to them. Equivalently, any given high set \(E\) can be mapped injectively to legal heights: translate its part in each consecutive interval to \(I_\ell\), then send it to \(r+sI_\ell\). The resulting permutation of heights can depend on the low label.

For different \(x,y\), the modulus \(\gcd(m_x,m_y)\) divides both slopes. Both signs of the physical difference are therefore obstructed for any independently chosen legal column heights. This excludes collisions as well. For \(C\) attaining the maximum,

\[
D\bigl(n+B(L-1)\bigr)\ge\sum_{x\in C}\mathcal A_{s_x}(L)\ge cD(L)\quad(L\ge1).
\tag{4}
\]

Thus square completion incurs **no modulus cost** for the capacity inequality. If instead every column must retain the identical high coordinates \(E\) without permutation, slope \(Q(m_x)\) works, with its potentially greater width. For \(n\ge2\) put \(L_j=1+(n-1)(B^j-1)/(B-1)\). Iteration gives \(D(L_j)\ge c^j\). Monotonicity between consecutive \(L_j\) and \(\log L_{j+1}/\log L_j\to1\) imply \(c\le B^a\). At any given finite scale \(W\ge L_j\), \(j\ge1\), one also has \(c\le D(W)^{1/j}\). Either bound can be substituted on the left side of (2). Formula (4) concerns the true capacity of the entire output interval. When its slopes differ, the copies do not generally occupy translates of the original windows.

## An entropy budget in place of a bounded menu

Select one of the \(S>0\) occurrences uniformly, and let \(X\) be its low label, \(\Phi\) its profile, \(h\) the multiplicity of its full pair \((X,\Phi)\), and \(k_X\) the total multiplicity at \(X\). Set \(M=|A|\), and use natural logarithms. Then

\[
\mathbb E\log(K/h)
=H(\Phi\mid X)+\mathbb E\log(K/k_X)
\le H(\Phi\mid X)+\log(KM/S)=:s .
\tag{5}
\]

The equality is the finite definition of conditional entropy and the inequality follows from \(\mathbb E[1/k_X]\le M/S\) and Jensen. Moreover \(V_R/S=\mathbb E(1-R/h)_+\). For every \(1\le R<K\) one has the finite bound

\[
\frac{V_R}{S}\ge
(1-R/K)\left(1-\frac{\mathbb E\log(K/h)}{\log(K/R)}\right)_+
\ge (1-R/K)\left(1-\frac{s}{\log(K/R)}\right)_+ .
\tag{6}
\]

To see this, on the interval \(\log R\le t\le\log K\) the concave function \(1-Re^{-t}\) lies above the chord joining its endpoint values. Below that interval the positive part is zero. Substitute \(t=\log h\), take expectations, and use convexity of the positive part of the chord. The first bound is exact for multiplicities supported on \(R,K\). Consequently \(s=o(\log K)\) allows \(V_R=(1-o(1))S\) and \(R=K^{1-o(1)}\) simultaneously. For instance take \(w=\sqrt{(1+s)\log K}\) and \(R=\lfloor Ke^{-2w}\rfloor\). Arbitrarily rare profile values are allowed. Row phase is part of the budget. Entropy of a layout's single global random seed alone does not bound the spatial profile entropy in (5).

**Comparable logarithmic scales.** Consider a sequence \(n\to\infty\) with \(K=n^{\kappa+o(1)}\), \(0<\kappa<\infty\), and \(b=\limsup \log D(n)/\log n\). Suppose

\[
M=n^{b+o(1)},\qquad S=KM n^{-o(1)},\qquad
B\le n^{1+o(1)},\qquad H(\Phi\mid X)=o(\log n),\qquad
U\le K^2 M n^{o(1)}.
\tag{7}
\]

Here the occurrences use only the \(M\) labels in \(A\); for the intended application \(A\) is an actual near-peak square-difference-free set. Under (7), (5) gives \(s=o(\log K)\). Choosing \(R\) above, \(2U/(RV_R)\le n^{o(1)}\); hence (2) gives \(c\ge n^{b-o(1)}\). Formula (4) now forces \(a=b\). The allowed number of uncertified pairs per pair of rows averages as much as \(M n^{o(1)}\). Proving existence under (7) remains open. Even completely legal physical layouts need not have certifications with these parameters. Conversely an already known two-sided low code can be certified on repeated common-period rows, though a short common period need not follow from bounding the individual moduli \(m_x\).

There is a quantitative tradeoff. Keep the first two size assumptions of (7) and suppose \(B\le n^{\beta+o(1)}\), \(s/\log K\le h_0+o(1)\) with \(0\le h_0<1\), and \(U\le K^2 M n^{u+o(1)}\). For any \(h_0<\eta<1\), \(R=\lfloor K^{1-\eta}\rfloor\) leaves a positive proportion of the vertices by (6). In (2) the ratio \(U/(RV_R)\) is at most \(n^{u+\kappa\eta+o(1)}\). Letting \(\eta\downarrow h_0\) yields

\[
\beta a\ge b-\max(0,u+\kappa h_0).
\tag{8}
\]

For \(U=0\), take \(R=1\) directly in (6). A fixed entropy saving \(s\le(1-\delta)\log K\) for any \(\delta>0\) suffices to extract \(c=n^{b-o(1)}\); sublogarithmic entropy is unnecessary in this case.

## A compulsory number of misses for shallow or restricted prime lists

For arbitrary moduli, the classes \(x\bmod m_x\) of an extracted code are pairwise disjoint as subsets of the integers: an intersection would make \(x-y\) zero modulo the gcd. Counting them over their common period gives \(\sum_{x\in C}1/m_x\le1\).

**Real modulus budget \(B\le n^{1+o(1)}\).** For every fixed \(\epsilon>0\), the labels whose \(s_x\ge n^\epsilon\) can all be filled to height \(L=\lfloor n^\epsilon\rfloor\) with every integer in \(I_L\), since \(\mathcal A_s(L)=L\) for \(L\le s\). Formula (4) and the upper-envelope definition of \(b\) therefore bound their number by \(n^{b-(1-b)\epsilon+o(1)}\) for \(0<\epsilon\le1\). At \(b<1\) all such groups have a power deficit relative to a putative \(c=n^{b-o(1)}\). It follows by a diagonal choice of \(\epsilon\downarrow0\) that all but \(o(c)\) of such a successful code have \(Q(m_x)\le n^{1+o(1)}\) automatically.

If all \(m_x\) are squarefree, group them dyadically in \([J,2J)\). The disjoint classes bound the group by \(2J\). Filling each to height \(J\) also bounds it by \(D(n+2J^2)/J\). With \(J=n^u\), \(0\le u\le1+o(1)\), the combined exponent is at most
\(\min\{u,b\max(1,2u)-u\}+o(1)\), uniformly by the limsup envelope at arguments at least \(n\). For \(u\le1/2\) this is at most \(b/2\); for \(u\ge1/2\) and \(b\ge1/2\) it is at most \(2b-1+o(1)\). Summing the \(O(\log n)\) groups gives

\[
c\le n^{\max(b/2,2b-1)+o(1)} .
\]

This holds for prime-level certificates with **arbitrary primes** at the actual modulus budget. At \(2/3<b<1\) the exponent simplifies to \(2b-1<b\). If the primes are all \(1\bmod4\), there is a direct stronger bound when \(b>3/4\): in the finite tensor product over all primes involved, assign to \(x\) its Paley unit vector in each prime it specifies and the common handle elsewhere. Distinct vectors are orthogonal, while their squared inner products with the all-handle vector equal \(m_x^{-1/2}\). Bessel's inequality gives \(\sum_xm_x^{-1/2}\le1\), hence \(c\le B^{1/2}\). [Paley vectors and handles](ranked-pair-prime-signs.md)

**A bound on pairwise shared asymmetric places.** Call \(2\) and odd primes \(3\bmod4\) asymmetric. Let \(C_0\subseteq C\) be any subcode in which each pair of points shares at most one asymmetric prime factor of its two moduli. The prime can vary with the pair. Each point may specify arbitrarily many asymmetric primes and all depths can vary. Writing \(e_p=v_p(m_x)\) separately for each \(x\), one has

\[
\sum_{x\in C_0}
2^{-(e_2-\lceil e_2/4\rceil)}
\prod_{p\equiv3\ (4)}p^{-\lfloor e_p/2\rfloor}
\prod_{p\equiv1\ (4)}p^{-\lfloor e_p/2\rfloor-\lceil e_p/2\rceil/2}
\le1,\qquad |C_0|\le B^{3/4}.
\tag{10}
\]

For each odd prime choose uniformly and independently one common digit in each odd-numbered position, starting the numbering at zero. In base two fix every digit whose position is not a multiple of four in the same way. Keep a point exactly when it matches every digit specified up to its local depth. Its survival probability is the dyadic factor in (10) times \(\prod_{p\ {\rm odd}}p^{-\lfloor e_p/2\rfloor}\). For any pair of survivors, the first differing common digit in an odd prime has even position. When the prime is \(3\bmod4\), one of the two signed units is then a square in that prime power. At \(2\) a first differing common digit has position \(4j\) and the following three digits agree as far as the common modulus reaches. Its unit is consequently \(+1\) or \(-1\bmod 8\) up to the available precision, and one sign is a square. For precision at least three this uses the elementary lifting of odd squares from \(1\bmod8\); an odd root modulo \(2^k\), \(k\ge3\), may be shifted by \(2^{k-1}\) to choose either lift modulo \(2^{k+1}\). Equal residues are squares for both signs.

Because the two points share at most one asymmetric place, their two signed gcd obstructions require a nonresidue in some common \(1\bmod4\) prime. Its first differing digit is an even-numbered position, and the sign of the difference is immaterial there. Use the Paley vector and handle separately at all even-numbered positions of the \(1\bmod4\) primes, using the handle for coordinates absent from a given point. Distinct surviving points have orthogonal vectors, and the squared overlap with the all-handle vector is \(\prod_{p\equiv1\ (4)}p^{-\lceil e_p/2\rceil/2}\). Bessel's inequality and averaging over the frozen digits prove (10). Each displayed point weight is at least \(m_x^{-3/4}\), giving the cardinality bound. With only primes \(1\bmod4\) the weight becomes \(m_x^{-3/4}\mathrm{sf}(m_x)^{1/4}\). This retains the partial top digit at odd depth; the [earlier even-depth inequality](ranked-pair-prime-signs.md) is consistent with this formula.

In a general extracted code, join a pair when its two moduli have at least two common asymmetric prime factors. Every independent set in this auxiliary graph satisfies (10), so it has at least \(c(c/B^{3/4}-1)/2\) edges by the elementary independence bound. For a successful code at \(b>3/4\), the average number of these partners is therefore at least \(n^{b-3/4-o(1)}\). This only counts which prime places the endpoints can share; it does not assert nonresiduosity there for every such pair.

The optional stronger **square-slope** budget \(Q(m_x)\le n^{1+o(1)}\) gives exponents \(1/2\) for arbitrary squarefree lists and \(1/4\) for squarefree lists restricted to \(1\bmod4\) primes by the same disjoint-class and Paley bounds. These use a different cost convention.

Under the scale and size assumptions in (7), take \(s=o(\log K)\) and leave \(U\) unrestricted. For any exponent bound \(c\le n^{\gamma+o(1)}\) just proved under the relevant budget, (2) forces

\[
 U\ \ge\ K^2 M\,n^{\,b-\gamma-o(1)}
 \qquad\text{if }b>\gamma .
\tag{9}
\]

Indeed \(2U/R\ge V_R[V_R/((K-1)c)-1]\), and (6) allows \(R=K^{1-o(1)}\) and \(V_R=(1-o(1))S\). Thus the excess survives relation-specific witnesses, variable point moduli, arbitrary high positions and re-use of rare profiles. In the squarefree cases (9) already applies using the elementary lower exponent \(\log_{25}10\); the unrestricted-depth case for primes \(1\bmod4\) applies with any verified lower exponent exceeding \(3/4\), such as the [project's finite interval amplification](nested-interval-amplification.md).

## Finite checks and the need for the phase

Take \(I_4\), low labels \(0,3\) and starts \(0,5\). Give all four points modulus \(3\). All cross-row differences \(2,5,8\) are nonsquares modulo \(3\). Inside either row the two labels' differences are zero modulo \(3\). Discarding the phase would count the profiles as repeated and would falsely extract the whole first row; the actual phases are \(0,2\).

For a further exhaustive check use \(A=(0,2,5)\), starts \((0,16,43,58,88)\), and modulus triples alternating between \((3,5,15)\) and \((5,15,3)\), starting with the former. For each of the \(2^{15}\) selections and \(R=1,2,3\), direct residue enumeration counts uncertified physical pairs and bad edges among the returning labels. The charging bound \(R\sum_i e_i\le U\) holds in all 98,304 cases; three cases achieve positive equality. These finite tests do not assert (7).

For all 720 pairs \(1\le m\le40\), \(1\le L\le18\), exact maximum independent set computations on the physical positions \(0,m,\ldots,(L-1)m\) agree with (3) and dominate \(D(L)\). For example \(m=L=6\) permits all six heights, while \(D(6)=3\).
