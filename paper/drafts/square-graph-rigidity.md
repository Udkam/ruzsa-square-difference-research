# Universal changes of variable between integer square-difference graphs

Let \(I_n=\{0,\dots,n-1\}\), and let \(G_n\) join distinct vertices at positive square distance. An injection \(f:I_n\to\mathbb Z\) pulls back **every** square-difference-free subset of its target to a square-difference-free set if and only if it takes each edge of \(G_n\) to a square distance. For necessity test the two image points of a single edge. Thus the question of which maps one may use to sample an arbitrary extremizer at a smaller scale is an ordinary graph-homomorphism question.

**Rigidity.** For every \(\epsilon>0\), all sufficiently large \(n\) have the following property. If such a universal injection has total variation
\[
                  V(f)=\sum_{i=0}^{n-2}|f(i+1)-f(i)|\le n^{2-\epsilon},
\]
then \(f(i)=a+vi\), where \(v\) is a nonzero signed integer square. In particular this classifies every increasing or decreasing universal injection into an interval of length at most \(n^{2-\epsilon}\). No polynomial or rational formula for \(f\) is assumed. There is also a conclusion without any variation assumption at equal widths: for all sufficiently large \(n\) the only graph automorphisms of \(G_n\) are the identity and reflection.

## Transport along squares after some edges are removed

There are absolute \(c,C>0\) such that, after deleting at most \(c\sqrt n\) edges incident to each vertex, the remaining \(G_n\) is connected, of diameter at most 32. Its original edge boundary satisfies
\[
               |\partial S|\ \ge\ c\sqrt n\min(|S|,n-|S|)
               \quad(S\subset I_n).
               \tag{1}
\]
The local tolerance has the right order: separating even and odd vertices deletes only \(O(\sqrt n)\) edges per vertex.

Write \(R_j(d)\) for the number of ordered nonnegative \(j\)-tuples of squares (equivalently of their nonnegative roots) summing to \(d\). Jacobi's formula for signed eight-square representations gives
\[
  r_8(d)=16\sum_{a\mid d}(-1)^{d+a}a^3,\qquad
                c_0d^3\le R_8(d)\le C_0d^3\quad(d\ge1).
\]
Indeed the term \(d^3\) dominates the sum of all the other absolute values, at most \(d^3(\zeta(3)-1)\), and passing to nonnegative roots costs at most \(2^8\). Consequently \(R_j(d)\le C_j(1+d)^{j/2-1}\) for \(8\le j\le16\), by freely choosing all but eight roots. For large \(d\), \(R_{16}(d)\ge c_1 d^7\): choose each of the first eight roots in \([0,\sqrt{d/16}]\), then represent the remainder, which is at least \(d/2\). [Arithmetic proof of Jacobi's eight-square theorem](https://people.math.carleton.ca/~williams/papers/pdf/236.pdf)

For \(x<y\) at distance \(d\), each representation gives a nondecreasing walk in the interval, ignoring zero steps. If at most \(B\) incident edges have been removed per vertex, walks whose \(j\)-th step uses a removed edge, \(j\le8\), number at most
\[
 C d^{(j-1)/2}B(1+d)^{(16-j)/2-1}\le C' B d^{13/2}.
\]
The prefix is free and the suffix is constrained to end at \(y\). Count backwards when \(j>8\). If \(d\ge n/8\) and \(B\le c\sqrt n\), some walk survives for small enough absolute \(c\). For nearer endpoints choose the same far end of \(I_n\) for both walks, proving the diameter assertion.

For (1), assign the uniform measure on these walks to every pair \(x<y\) with \(y-x\ge n/8\). The sum, over these pairs, of the probabilities of using a given edge is \(O(\sqrt n)\). In fact, for a fixed step index and oriented edge, specifying the other fifteen roots determines the two endpoints; there are \(O(n^{15/2})\) choices, and each walk has weight \(O(n^{-7})\). A set \(S\) of size at most \(n/2\) has \(\gg n|S|\) far pairs going from it to its complement, all of which must traverse its boundary. This proves (1).

## Square neighbors distinguish changes in slope

Work with the derivative indices \(I_{n-1}\). Write \(h_x=f(x+1)-f(x)\). If \(x,y\) have square distance, both \(f(y)-f(x)\) and \(f(y+1)-f(x+1)\) are signed squares, and their difference is \(h_y-h_x\). For fixed \(x\) and a fixed different value \(b\ne h_x\), there are at most \(C\tau(|b-h_x|)\) such \(y\) with \(h_y=b\). Indeed a nonzero difference of two signed squares is counted by a factorization for a difference of ordinary squares, or by the two-square formula for a sum of ordinary squares. For each choice of the first signed square there is at most one \(y\), by injectivity. The same argument without \(f\) shows that two distinct integers in an interval of polynomial width have at most \(n^{o(1)}\) common integer square neighbors. These bounds are uniform under translations of the whole configuration. [Jacobi's two-square formula](https://dlmf.nist.gov/27.13)

It suffices to treat \(0<\epsilon<1\). Put \(L=n^{1-\epsilon/2}\) and let \(H=\{x:|h_x|>L\}\). Then \(|H|\le n^{1-\epsilon/2}\) by the variation bound. The remaining labels are signed squares, so there are at most \(2\sqrt L\) of them. From each vertex of \(H\), at most \(n^{1/2-\epsilon/4+o(1)}\) neighbors carry any of the small labels, by the divisor bound. Thus \(|\partial H|\le n^{1/2-\epsilon/4+o(1)}|H|\). Since \(|H|<(n-1)/2\), (1) forces \(H\) to be empty.

All labels are now small, so the maximum number of square neighbors with a different label is \(n^{1/2-\epsilon/4+o(1)}\). Delete just these edges. The local connectivity theorem forces every \(h_x\) to have the same value. The unit input edges ensure that this value is a nonzero signed square. This proves the rigidity theorem.

The same reasoning permits a small absolute constant times \(\sqrt n\) failed square edges per vertex, provided the number of failed unit edges is at most \(n^{1-\eta}\) for some fixed \(\eta>0\). Define \(H\) by “large or not a signed square.” Its complement contains only bounded square labels, all different from the label of every vertex in \(H\). At a vertex in the derivative graph at most twice the per-vertex failure budget can spoil one of the two image edges used in the identity. With this additional error the cut still contradicts (1) for nonempty \(H\); after \(H\) is ruled out, local connectivity still forces a common slope. Thus such a map actually preserves every edge.

The proof also applies to maps with at most \(K\) preimages of any one value. The fixed-label neighbor bound is then \(C K\tau(|b-h_x|)\). For \(K\le n^\kappa\), \(\kappa<\epsilon/4\), the cost across each cut is still \(o(\sqrt n)\) per vertex, so the map must in fact be injective and affine. The constant \(1/4\) here can be improved to any fixed fraction below \(1/2\) by choosing \(L=n^{1-\epsilon+\xi}\) with \(0<\xi<\epsilon-2\kappa\). In particular a subpolynomial number of repeated samples per output cannot evade the conclusion. For an injective map a uniform divisor average gives a stronger variation range \(V(f)\le n^2/(\log n)^A\) for an absolute \(A\), as well as a local restriction on any nonaffine map into polynomial width. [Uniform divisor average and its consequences](square-graph-divisor-mean.md)

## A global stability bound when unit lengths are preserved

Suppose \(f\) still has variation at most \(n^{2-\epsilon}\), preserves every unit length as a nonzero square distance, and fails on \(E\le n^{3/2-\delta}\) edges of \(G_n\), with fixed \(\delta>0\). Then there exists a nonzero signed square \(v\) for which
\[
             |\{x:h_x\ne v\}| \ \le\ C E/\sqrt n .
             \tag{2}
\]
Here \(f\) is injective. The implicit threshold may depend on \(\epsilon,\delta\). To prove it, edges incident to large labels contribute at most \(O(n^{3/2-\epsilon/2})\) edges. Of the other edges with unequal endpoint labels, those for which either image edge failed total at most \(2E\); the rest total at most \(n^{3/2-\epsilon/4+o(1)}\) by the divisor bound. Apply (1) to the individual label classes. If no class has size greater than \((n-1)/2\), the sum of their boundary sizes is \(\gg n^{3/2}\), a contradiction. If one does, its exceptional complement \(S\) satisfies \(|S|\le n^{1-\delta'}\) for some \(\delta'>0\), again by (1). Across this final cut, an exceptional vertex can have at most \(n^{o(1)}\) neighbors with the single majority label unless an image edge failed. Thus \(c\sqrt n|S|\le|\partial S|\le |S|n^{o(1)}+2E\), proving (2).

If \(E\le n^{1-\eta}\) for some fixed \(\eta>0\), there is also an integer \(a\) with
\[
              |\{x:f(x)\ne a+vx\}|\le C'E/\sqrt n.                     \tag{3}
\]
Indeed the phase \(p_x=f(x)-vx\) changes at most \(CE/\sqrt n\) times, so it takes at most \(1+CE/\sqrt n\) values. For a fixed \(x\) and a different phase \(b\), a successful square neighbor \(y=x\pm r^2\) of phase \(b\) gives \(b-p_x=\pm u^2\pm (|v|^{1/2}r)^2\). Hence at most \(n^{o(1)}\) values of \(y\) are possible. The bound is uniform since phase differences have polynomial size. Across all phases the number of successful unequal-phase neighbors per vertex is \(o(\sqrt n)\). If no phase contained more than half of \(I_n\), summing (1) over all phase classes would give \(\gg n^{3/2}\) crossing incidences, whereas their count is \(o(n^{3/2})+2E\). For the complement \(S\) of the majority phase, only one other phase is relevant from each \(x\in S\), so \(|\partial S|\le E+n^{o(1)}|S|\); (1) now gives (3).

This order is attained by \(f(x)=x+3\mathbf1_{x\ge n-k}\) for \(1\le k\le n/4\). It has one unit image gap of length four. Exactly the crossing square edges of length \(r^2\) with \(r>1\) fail, since \(u^2-r^2=3\) has unique positive solution \((u,r)=(2,1)\). For each of the last \(k\) vertices one can take all \(r^2\in[n/3,n/2]\), giving \(E\asymp k\sqrt n\). The two affine pieces have the same slope and distinct intercepts; a line with any other slope meets their union at most twice. Thus the minimum number of points to change to fit an affine map is \(k\) for all large \(n\).

For any target set \(A\), (3) implies \(|A\cap f(I_n)|\le \max_{a\in\mathbb Z,\,q\ge1}|A\cap(a+q^2 I_n)|+C'E/\sqrt n\), where the maximum runs over all \(a\in\mathbb Z,\ q\ge1\); the progression may extend beyond the original target interval. Reversing a negative-slope progression does not change its image. More generally, in the full range of (2), partition \(I_n\) at every exceptional derivative, giving at most \(J=1+CE/\sqrt n\) runs of lengths \(l_j\). If \(A\subset I_N\) is extremal at a \(\beta\)-record and \(n\le N\), the progression bound on each run and concavity give
\[
 |A\cap f(I_n)|\le |A|N^{-\beta}\sum_j l_j^\beta
                  \le |A|(n/N)^\beta J^{1-\beta}\qquad(0<\beta<1).
\]
The first inequality also holds with the right side replaced by \(\sum_j D(l_j)\) for every square-difference-free \(A\).

## Automorphisms and sampling extremizers

**Deleting sample locations.** For fixed \(\epsilon,\eta>0\), let \(U\subset I_n\) omit \(h\le n^{1/2-\eta}\) points. Suppose that \(f:U\to\mathbb Z\) is injective, preserves all square edges whose endpoints are in \(U\), and has total variation along the ordered points of \(U\) at most \(n^{2-\epsilon}\). Then \(f(x)=a+vx\) on all of \(U\), with \(|v|\) a positive square.

Indeed on \(J=\{x:x,x+1\in U\}\) all unit increments are signed squares and their absolute sum is at most the stipulated variation. At most \(2h\) derivative indices are missing. For any set \(S\) of at most half the vertices of \(J\), the induced graph on \(J\) satisfies \(|\partial_J S|\ge(c\sqrt{n-1}-2h)|S|\) by (1), since a vertex loses at most one edge to each missing index. Thus the argument with the large-label set and then with individual label classes applies on \(J\), giving a common derivative \(v\). On \(U\) the phase \(f(x)-vx\) is constant on each consecutive run and hence takes at most \(h+1\) values. For each \(x\), the successful square neighbors with any specified different phase number at most \(n^{o(1)}\), by the same signed-square count as in (3). The total number of neighbors of different phase is \(o(\sqrt n)\). The graph induced on \(U\) still has edge expansion at least \(c\sqrt n-h\) per vertex of the smaller side. Consequently there is only one phase, proving the assertion.

The threshold exponent \(1/2\) cannot be increased, even for increasing maps of linear variation. Remove precisely the \(\lfloor\sqrt{n-1}\rfloor\) positive squares from \(I_n\). Set \(f(x)=4x\) at every remaining \(x>0\) and \(f(0)=1\). The map is increasing and the vertex \(0\) is isolated in the induced graph. Hence every edge is preserved, although no affine map agrees everywhere. This obstruction uses a single exceptional image and does not rule out approximation by an affine map with few point errors.

**Propagation from one interval.** Suppose a square-edge-preserving map has image of polynomial diameter. If it agrees with \(a+vx\), \(v\) a nonzero signed square of polynomial size, on an interval of length \(m\ge n^\theta\) for fixed \(\theta>0\), it agrees on all of \(I_n\), without a global injectivity hypothesis. For any exterior vertex \(x\) at distance at most \(m^{3/2}\) from that interval, there are \(\gg m^{1/4}\) square neighbors of \(x\) in the interval: the eligible squared distances run over \(m\) consecutive integers of size \(O(m^{3/2})\). The images of these neighbors are distinct and are common square neighbors of \(f(x)\) and \(a+vx\). If those two integers differ, their difference has polynomial size, by anchoring \(a+vx\) at a point of agreement. The signed-square representation bound allows only \(n^{o(1)}\) common neighbors. Thus agreement extends by \(m^{3/2}\) positions in each available direction; iteration reaches both endpoints.

**Maps with few repeated values.** Assume every square edge succeeds, \(V(f)\le n^{2-\epsilon}\), and \(n-|f(I_n)|=B\le n^{1-\eta}\), with fixed \(\epsilon,\eta>0\). Then \(f\) is square-affine even if the \(B\) repetitions concentrate in a single fiber. Choose exactly one representative index per image value. The fixed-label divisor bound applies to all neighbors which are representative indices. Edges incident to a nonrepresentative index cost \(O(B\sqrt n)\) in total. As in the proof of (2), large labels and unequal small labels on representative vertices contribute \(o(n^{3/2})\) crossing edges, so there is a majority derivative \(v\). For its exceptional complement \(S\), orient the cut toward the majority. There are at most \(n^{o(1)}\) representative endpoints per starting vertex, while all nonrepresentative endpoints together cost \(O(B\sqrt n)\). By (1), \(|S|\ll B\). A longest interval of consecutive agreement with a single line of slope \(v\) now has length at least \(n/(1+|S|)\gg n^\eta\). The propagation lemma proves the assertion. In particular the defect is actually zero.

For a graph automorphism \(f\) let \(s=n-1\) and \(u=\min(f(x),s-f(x))\). Vertex degrees give
\[
   \lfloor\sqrt u\rfloor+\lfloor\sqrt{s-u}\rfloor
      =\lfloor\sqrt x\rfloor+\lfloor\sqrt{s-x}\rfloor .
\]
On \(0\le x<L=\lfloor n^{1/4}\rfloor\) this implies \(u=O(L)\), with \(u=O(1)\) at \(x=0\): for \(u\le s/2\) the left side before flooring exceeds \(\sqrt s\) by at least \((1-1/\sqrt2)\sqrt u\). Between the two resulting endpoint windows all distances lie in \([s-O(L),s]\), containing \(O(1)\) squares. Hence each vertex of the input \(I_L\) has at most \(O(1)\) square neighbors mapping to the opposite window. Local connectivity of \(G_L\) puts the whole initial segment on one side. Reflect the codomain if necessary. Then \(f(x)=u\), and the same degree identity gives \(|\sqrt u-\sqrt x|=O(1)\), since the two large square roots differ by \(O(L/\sqrt n)\). In particular \(f(x)=x+O(\sqrt L)\) throughout the segment and its variation there is \(O(L^{3/2})\). Rigidity makes \(f(x)=a+vx\) there. The endpoint estimates force \(v=1\) and \(a=O(1)\).

If the formula holds on \(I_m\), \(m\ge L\), then for \(m\le x<\min(n,\lfloor m^{3/2}\rfloor)\) there are \(\gg m^{1/4}\) square neighbors of \(x\) in \(I_m\), by counting consecutive square roots in the relevant window of length \(m\). Their translated images are common square neighbors of \(x+a\) and \(f(x)\). Distinct integers have at most \(n^{o(1)}\) common neighbors, while \(m^{1/4}\ge n^{1/16-o(1)}\). Thus \(f(x)=x+a\); iteration covers \(I_n\). Surjectivity gives \(a=0\). This proves the automorphism assertion.

For finite checks, individualization and color refinement followed by direct adjacency comparison enumerate all automorphisms for \(2\le n\le80\) and \(n=100,128,169,225\). The exceptional orders on this list are 10 at \(n=5\) and 4 at \(n=6\). The same script checks Jacobi's signed eight-square count up to 256 and compares the terminal-shift error formula with exact edge enumeration. [Reproducible standard-library check](../../research/check_square_graph_rigidity.py)

For \(n\le M\le n^{2-\epsilon}\), the greatest number of points of any given input \(A\subset I_M\) sampled by an increasing universal injection from \(I_n\) therefore equals
\[
          \max_{a,q:\,a+q^2I_n\subset I_M,\ q\ge1}|A\cap(a+q^2I_n)|.
\]
Consequently, once a peak set obeys the known upper bounds on its intersections with square-step progressions, changing to an arbitrary increasing universal sampler in this range cannot improve them. The argument imposes no such rigidity on maps tested only against the given peak set. Precisely such input-dependent transfer, or a way of finding many points already on one square progression, is still needed to propagate the peak to intermediate scales. [Extremizers at record scales](record-scales.md) · [Ruzsa's question](https://www.cs.umd.edu/~gasarch/TOPICS/vdw/sqdiff-ruzsa.pdf#page=4)
