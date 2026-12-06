# Five balanced cuts preserve every nonsquare difference in at least one coordinate

For \(P\ge1\) define \(\Psi_P(x)=x+3P\lfloor x/P\rfloor\) on integers. When \(P\) is a square this inserts a zero in a mixed-radix representation with low block \(P\) and next radix four. Let \(T=N^{1/4}\). For every sufficiently large \(N\) one can choose **five distinct primes** \(t_i\in[T,2T]\) such that for every nonsquare integer \(1\le d\le N\), some \(i\) satisfies
\[
       \Psi_{t_i^2}(x+d)-\Psi_{t_i^2}(x)
       \ \text{is nonsquare for every }x\in\mathbb Z.
       \tag{1}
\]
The first two distinct primes may be prescribed. The five cuts are chosen before seeing a set of integers, a difference, or the phases of the five coordinates. In particular for any true square-difference-free set \(A\subset I_N\), the map \(a\mapsto(\Psi_{t_i^2}(a))_{i=1}^5\) gives a code of exactly \(|A|\) points in \(I_{4N}^5\), in which each distinct pair has a nonsquare-difference coordinate. Independent phase shifts may be added to the inputs; for a shifted source interval the output width is at most \(4N+3P\). Each output graph is one-dimensional; the guarantee combines five such graphs by their strong product.

## Counting the roots that can spoil a prescribed difference

Call a root \(t\in[T,2T]\) *bad for \(d\)* if the difference in (1) is square at some \(x\). The two possibilities for the quotient increment are \(\lfloor d/t^2\rfloor,\lceil d/t^2\rceil\). In the bad case, for some integer \(j\ge1\) among these and some \(r>0\),
\[
 r^2=d+3t^2 j,\qquad |d-t^2j|<t^2,\qquad
 |r^2-4d|<3t^2 .
 \tag{2}
\]
The case \(j=0\) cannot spoil a nonsquare. All error estimates below are uniform in \(d\).

For fixed \(j\) the number of possible \(t\) is \(N^{o(1)}\). For completeness set \(3j=u^2 f\), \(f\) squarefree. When \(f=1\), factor \((r-ut)(r+ut)=d\) into positive integers. Otherwise in the ring of integers of \(\mathbb Q(\sqrt f)\) consider \(\alpha=r+ut\sqrt f\). Both real embeddings are positive, its norm is \(d\), and \(1\le\alpha\le2r\ll\sqrt N\). There are at most \(\tau(d)\) integral ideals of norm exactly \(d\): for a split prime of exponent \(e\) there are \(e+1\) choices, and for inert or ramified primes there is at most one. Two generators with the same norm and ideal differ by a totally positive unit of norm one. When their ratio exceeds one its trace is an integer at least three, so the ratio is at least \((3+\sqrt5)/2\). Hence there are \(O(\log(2N))\) such generators per ideal. A generator determines \(t\) uniquely for this \(j\). This yields a bound \(\ll\tau(d)\log(2N)\) independent of the quadratic field. [Generalized Pell equations and ideals of prescribed norm, Conrad](https://math.stanford.edu/~conrad/154Page/handouts/genpell.pdf)

There are \(O(1+d/T^2)\) choices of \(j\). Alternatively count \(r\): since \(r\ge\sqrt d\), the last inequality in (2) puts it in an interval of length \(O(T^2/\sqrt d)\). For each \(r\), \(t^2\) divides the nonzero integer \(r^2-d\ll N\). The elementary divisor bound thus gives
\[
 \#\{t\ {\rm bad\ for}\ d\}
 \ \le\ N^{o(1)}
 \min\left(1+\frac{d}{T^2},\,1+\frac{T^2}{\sqrt d}\right).
 \tag{3}
\]
The count is over all integer roots; among the primes in this interval the bad fraction has an additional factor \(T^{-1+o(1)}\). In particular it is at most \(T^{-1/3+o(1)}=N^{-1/12+o(1)}\) for *each* nonsquare, including nearly square integers.

## Thinning the candidates with two prescribed cuts

Fix two distinct primes \(t,s\in[U,2U]\), where \(T\le U\) and \(U^2=o(N)\). For \(1\le d\le N\) in a dyadic shell \(D\le d<2D\), their common bad differences number at most \(N^{o(1)}(1+D/U^2)\). Indeed let \(j,j'\) be their positive quotient increments. There are \(O(1+D/U^2)\) choices of \(j\), and \(|d-t^2j|<t^2,\ |d-s^2j'|<s^2\) leave \(O(1)\) candidates for \(j'\) once \(j\) is fixed. For each pair,
\[
                   (r-r')(r+r')=3(t^2j-s^2j').
\]
The right side cannot vanish: a common positive multiple would be at least \(t^2s^2\ge U^2(U+1)^2>N+4U^2\), whereas \(t^2j<d+t^2\le N+4U^2\). The signed factor pairs are \(N^{o(1)}\) in number, and recover \(r,r'\) and then \(d\). Distinct prescribed primes matter here.

Set \(U=T\) and select three further distinct primes uniformly without replacement. In a shell with \(D\le T^2\), the expected number of common bad differences is at most \(T^{-3+o(1)}\) by the first bound of (3). For \(T^2\le D\le T^{8/3}\), the bound per shell is
\[
       T^{o(1)}(D/T^2)(D/T^3)^3 .
\]
For \(T^{8/3}\le D\le T^4=N\), it is at most
\[
       T^{o(1)}(D/T^2)(T/\sqrt D)^3 .
\]
Both are largest at \(D=T^{8/3}\), with value \(T^{-1/3+o(1)}\). The \(O(\log N)\) shells and endpoints have no effect on the saving. The expected number tends to zero, proving (1). Thus **two prescribed primes and three random additional ones fail with probability at most \(N^{-1/12+o(1)}\)**.

If different internal scales are available, one can use fewer cuts. Given \(0<\epsilon<1/8\), prescribe two distinct primes at \(U=N^{1/4+\epsilon}\), and take two random primes at \(T\). In a shell multiply \(1+D/U^2\) by the squared one-cut bad fraction from (3). The constant term costs at most \(T^{-2/3+o(1)}\); the \(D/U^2\) term costs \(N^{o(1)}T^2/U^2=o(1)\), since for \(D\le N=T^4\) the one-cut fraction is \(\ll N^{o(1)}T/\sqrt D\). This gives four cuts with widths within \(O(\epsilon)\) in exponent of the square-root scale. Taking instead \(U=N^{3/8+\epsilon}\), one additional random prime at \(T\) suffices: the \(D/U^2\) term now costs at most \(N^{o(1)}T\sqrt N/U^2=o(1)\). All three widths stay between fixed positive powers of \(N\) and \(N^{1-c}\) for some \(c>0\). A lone cut at any of these scales can fail: for \(P=t^2,\ t\ge5\), the nonsquare \(d=t^2+4t+1<2P\) is mapped at phase zero to \((2t+1)^2\).

Two nearby roots can also share a bad difference. For \(t<s\) in the balanced range and \(e=s-t\le\sqrt t/10\), put \(d=4(t+s)^2-3e^2=t^2+s^2+14ts\). For large \(N\), \(d\le N\) and it lies strictly between the two consecutive squares ending at \(4(t+s)^2\). But
\[
             d+48t^2=(7t+s)^2,\qquad d+48s^2=(t+7s)^2 .
\]
Since \(|d-16t^2|=e(16t+e)<t^2\) and \(|d-16s^2|=e(16s-e)<s^2\), each quotient increment can be 16 at a suitable phase. This rules out choosing any two nearby roots without checking compatibility. It leaves open whether every sufficiently large balanced interval contains a suitable pair.

For comparison, direct finite enumeration gives three as the minimum number among all primes in the stated interval for \(N=2^{16},20^4,2^{20},2^{28}\), and two for \(N=2^{24}\), where the roots 67 and 97 suffice. The verifier enumerates attainable image squares, and independently checks both phase endpoints in the two smallest instances. These finite minima and the unconditional asymptotic bound have different scopes. [Exact verification script](../../research/check_pell_cuts.py)

## A polynomial family tolerating arbitrary erasures

Fix \(l\ge5\). The proof with \(l-2\) further primes bounds the probability that a random \(l\)-tuple has even one common bad nonsquare by \(T^{-(l-4)/3+o(1)}\). For
\[
          0<\eta<\frac{l-4}{12(l-1)}
\]
start with \(2\lceil N^\eta\rceil\) distinct random prime roots. The expected number of offending \(l\)-subsets is \(O(N^{l\eta-(l-4)/12+o(1)})=o(N^\eta)\). For some choice remove at most one root per offending subset and keep \(\lceil N^\eta\rceil\) of those left. Every \(d\) now has at most \(l-1\) bad roots, **simultaneously for all \(d\)**. Thus any five survivors suffice when \(\eta<1/48\) and \(l=5\); for any \(\eta<1/12\) a constant number depending on \(\eta\) suffices.

## The same five cuts can all be poor scalar choices on the same true input

Take **the very five cuts satisfying (1)**. Given \(K,F\ge1\) with \(KF=N^{o(1)}\), there exists a genuine \(A\subset I_N\), \(|A|\ge D(N)N^{-o(1)}\), such that the following holds. Each of \(K\) tables may choose any one of the five cuts, add any common input phase, and retain an arbitrary subset whose scalar image is genuinely square-difference-free. The union of the retained subsets is \(o(|A|/F)\). Nevertheless the five-coordinate map separates **every pair** of \(A\), even if phases are set independently. Thus this distinction already occurs on the actual integer square graph.

More generally prescribe \(J\ge1\) possibly nonnested prime-square cuts \(P_j\asymp\sqrt N\) with absolute comparison constants. The assertion about poor scalar choices holds if \(J\log(2KF)=o(\log N)\). In particular **every preselected list of \(o(\log N)\) cuts can fail to preserve a positive fraction of a single input of full size exponent**, even when the selector sees the whole input and may choose a new phase. To see the stronger statement choose \(g\to\infty\) with \(J\log g=o(\log N)\), possible since \(J=o(\log N)\). Write \(D(n)\ll n^{1-\kappa}\), pick a prime \(p\asymp (2KF g)^{1/\kappa}\) by Bertrand, and note \(p\ge5,\ p^{2J}=N^{o(1)}\), and \(p\) divides none of the prime roots of the given cuts for large \(N\). Number these from zero. For each put
\[
 r_j=p\left\lceil2\sqrt{pP_j}/p\right\rceil,\quad
 s_j=r_j^2-4pP_j,\qquad d_j=pP_j+s_j .
\]
Then \(0<s_j\ll p^{3/2}\sqrt{P_j}+p^2\) and \(p\) divides \(d_j=r_j^2-3pP_j\) exactly once. Choose \(U\) attaining \(D(\lfloor N/(2p^{2J})\rfloor)\) and put
\[
 A=p^{2J}U+\sum_{j=0}^{J-1}p^{2j}d_j I_p .
\]
The lower sum has span at most \(O(\sqrt N\,p^{2J})=o(N)\), by summing the geometric series, so \(A\subset I_N\). The first differing digit gives an odd \(p\)-adic valuation; equal lower digits reduce to \(U\) by square dilation. Thus the representation is injective and \(|A|\ge D(N)/(4p^J)\) by interval covering. At the \(j\)-th cut, hold all other digits fixed and vary just this digit. Its total low-part rise is \(p^{2j}(p-1)s_j\le N^{1/4+o(1)}<P_j\). Thus in any phase the row splits into at most two progressions whose padded step is \((p^jr_j)^2\). A genuine output table retains at most \(2D(p)/p\) of the input, including a table free to select which cut to use. Sum over the tables and use \(KF D(p)/p=o(1)\). This argument uses the prescribed list itself; it requires no divisibility nesting between its cut widths. [Related construction covering an entire quaternary radix ladder](adaptive-zero-insertion.md)

The gap for Ruzsa's problem is to map joint separation back to a single integer interval of suitable width, or to bypass that operation by constructing a favorable seed at each necessary scale. In a finite example, two equally good paired vector codes retain respectively 81 and 145 words when concatenated as ordinary integers. The finite two-phase criterion used in (2) is kernel checked in Lean. [Exact vector and integer examples](paley-pair-capacity.md) · [Lean phase criterion](../../MathlibResearch/DigitPadding.lean) · [Finite simulation](../../research/check_pell_cuts.py)
