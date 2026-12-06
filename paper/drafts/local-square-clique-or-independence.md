# Clique size in a graph of simultaneous local square differences

A high growth rate forces cliques of locally compatible differences. The estimate below uses the [avoiding packing bound](multiplicative-prefix-packing-and-positive-local-mass.md) only through its bound for independent sets. In particular the multiplier of \(\log K\), where \(K\) is the clique number, costs \(O_\epsilon(\log(2P))\), even when the estimate for independence has an additional factor \(\log(2d)\).

## Notation and result

Let \(S\) consist of distinct primes, \(P=\prod_{p\in S}p,\ d=1+|S|\), and \(\tau=\tau_S\) be the [finite layout exponent](finite-prime-square-difference-exponents.md). Points have binary time strings ordered lexicographically and one coordinate in \(\mathbb Z_p\) per prime. Index digits from 0, with low prime digits first. Write \(b_i=2\) on time and \(b_i=p\) on the prime \(p\). A forward edge \(x\to y\) means that time increases and \(y_p-x_p\) is a nonzero square in each \(\mathbb Q_p\). Cliques and independent sets use the underlying undirected graph.

Write \(v_i(x,y)\) for the first different digit position and \(C(x,y)=\sum_i v_i(x,y)\log b_i\), with cost infinite if any coordinate is equal. Let \(A\) be a finite nonempty packing of cost at most \(L\ge0\), meaning \(C(x,y)\le L\) for every distinct pair. For \(0\le U\le L\) let \(K_U\) be the clique number using only edges of cost at most \(U\). A prefix box of cost \(q=\sum h_i\log b_i\) prescribes \(h_i\) digits on each axis. We use only boxes with all prime lengths even, allowing zero lengths.

For \(0<\epsilon<1\) put
\[
 A_\epsilon(S)=\sup_{l\ge0} H_S(l)\exp[-(\tau+\epsilon)l],
 \qquad J=\log(2P)\log(2d),
\]
where \(H_S(l)\) is the maximum size of an independent packing at cost \(l\). The [packing estimate](multiplicative-prefix-packing-and-positive-local-mass.md) shows that \(1\le A_\epsilon(S)\le\exp(O_\epsilon(J))\). Indeed for \(l\ge C_\epsilon J\) its error in log size is at most \(\epsilon l\), and at smaller costs the trivial bound is \(2e^l\).

**Weighted bound.** Suppose \(\tau+\epsilon<s\le1\), and give \(A\) nonnegative masses \(\mu\) with
\[
                      \mu(D)\le \exp[-s\min(q,L)]                      \tag{1}
\]
for every permitted box \(D\) of cost \(q\). Then
\[
 \boxed{\quad
 \mu(A)\le A_\epsilon(S)\exp(O_\epsilon(\log(2P)))
         \exp[-(s-\tau-\epsilon)U]\,
         K_U^{\,O_\epsilon(\log(2P))} .\quad}                          \tag{2}
\]
All constants are uniform in \(s,L,U,S\). For a finite range \(L\le L_0\) the supremum defining \(A_\epsilon(S)\) may instead be restricted to \(0\le l\le L_0\).

**Unweighted bound.** In particular, with \(K=K_L\),
\[
             \log |A|\le(\tau+\epsilon)L+
              O_\epsilon\big(J+\log(2P)\log K\big).                    \tag{3}
\]
Indeed each point can be given mass \(1/(2e^L)\) to satisfy (1) with \(s=1\). Inside a box of cost \(q\le L\), deleting prefixes leaves a packing of cost at most \(L-q\), of size at most \(2e^{L-q}\) by separation on time alone. A box with \(q>L\) contains at most one point. When \(\tau+\epsilon\ge1\) the trivial size bound already suffices. In particular, packings with bounded clique number have the same limiting upper exponent as independent packings for fixed \(S\).

## A single predecessor gives a layout

Suppose every forward edge among the points of a packing \(A'\) has cost \(>t\). Points with no incoming forward edge form an independent set. At each other point \(x\), choose a forward edge \(y\to x\) of minimum cost, writing \(e_i=v_i(y,x)\) and \(H=\sum_i e_i\log b_i\). Group these points by the vector \(e\), and record the following data about \(x\).

* Record its digit at \(e_i\) on time and each odd-prime axis. At prime 2 use positions \(e_i-2\) through \(e_i+2\), omitting negative positions.
* Give time length \(e_i+1\). Give odd primes the smallest even length at least \(e_i+1\), and 2 the smallest even length at least \(e_i+3\). If rounding to an even length adds a digit, record it too.

For fixed \(e\), the number of classes is at most \(C_0P^2\) with an absolute constant \(C_0\). The resulting box cost \(q\) satisfies \(H\le q\le H+\log(8P^2)\). Each such class occupies at most \(\exp(\tau q)\) boxes.

To verify this last assertion, take a comparison \(x\to z\) in the class for which the destination time bin is at least the source bin and the signed CRT difference is a square modulo the prescribed square modulus. Here the notation \(x\to z\) refers to the prospective direction even if the full local tests fail. Put \(f_i=v_i(x,z)\). The recorded digits guarantee \(f_i\ne e_i\), with separation at least 3 at prime 2. In particular \(y\ne z\). The comparison from \(y\) to \(z\) inherits its position and orientation or local-square status from the smaller position on each axis. This follows for time by the first differing bit, for odd primes by addition of signed differences, and at 2 by preserving the odd unit modulo 8. If \(f_i<e_i\), the prescribed time and residue tests ensure the status inherited from \(x\to z\) is passing. If \(e_i<f_i\), the status inherited from \(y\to x\) passes by construction. Hence \(y\to z\) is a full forward edge.

If any \(f_i<e_i\), the cost of this edge is strictly smaller than \(H\), contradicting the identical minimum incoming costs at \(x,z\). Thus \(f_i>e_i\) on all axes, by at least 3 at prime 2. The rounding digits then give identical boxes. We have proved the layout rule on distinct boxes, which gives the asserted count. This uses one predecessor per point, chosen from actual passing pairs, regardless of how many other pairs fail.

## The induction

Write \(g=s-\tau-\epsilon\), so \(0<g<1\). Fix \(t=C_\epsilon\log(2P)\ge1\) sufficiently large, and \(\beta=C_1t\) for a sufficiently large absolute \(C_1\). We prove
\[
                 \mu(A)\le D e^{-gU}K_U^\beta,\qquad
                 D=4 e^t A_\epsilon(S).
 \tag{4}
\]
For \(U\le t\) use \(\mu(A)\le1\). Otherwise use lexicographic induction on \((\lfloor U/t\rfloor,K_U)\), simultaneously for all admissible \(L\) and mass distributions. The claim is empty for an empty set.

Let \(K=K_U\). Remove the union of all boxes of cost \(\le t+\log(8P^2)\) on which the induced graph of edges of cost \(\le U\) has clique number at most \(K/2\). There are at most \(\exp(O(t))\) such boxes in the entire ambient digit space. Indeed the integer \(V=e^q\) determines the shape by prime factorization up to \(1+\log_2 V\) allocations of the exponent at 2 between time and prime 2, and that shape has \(V\) boxes. On each nonempty removed box restrict the original measure without changing \(L,U\). The smaller clique number allows induction. Taking \(C_1\) large enough bounds total removed mass by at most one quarter of the right side of (4).

The remaining set has no forward edge of cost \(\le t\). Indeed around the endpoints of such an edge take the two boxes of lengths prescribed from its first differing positions in the preceding section. Their costs are \(\le t+\log(8P^2)\). Every cross pair is a forward edge with the same first differing positions, hence cost \(\le t<U\). Both boxes have clique number \(>K/2\) in the original graph because neither endpoint was removed. Combining two such cliques is impossible.

Apply the single-predecessor argument on the remaining set, using all forward edges, including those above \(U\). The no-incoming class has at most \(H_S(L)\) points, each of mass \(\le e^{-sL}\). Its mass is therefore at most \(A_\epsilon(S)e^{-gL}\), at most one quarter of the target.

Consider any other class at cost \(q\ge H>t\). In an occupied box with \(q\le U\), delete the prefixes and multiply masses by \(e^{sq}\). This leaves a valid packing and mass bound with \(L'=L-q,\ U'=U-q\). Even prime depths ensure that deletion preserves the square status. Pair costs drop by exactly \(q\), and the new restricted clique number is at most \(K\). Induction, now using a smaller first index, bounds the original mass of the box by
\[
                    D K^\beta e^{-gU} e^{-(\tau+\epsilon)q}.
 \tag{5}
\]
For \(U<q\le L\) this also follows from (1), since \(gq\ge gU\). For \(q>L\), use (1) and \(q\le L+\log(8P^2)\), obtaining (5) with an additional factor at most \(8P^2\). In all cases multiply this relaxed bound by the number \(\le e^{\tau q}\) of occupied boxes.

The total mass in the predecessor classes divided by the target in (4) is therefore at most
\[
 C_2 P^4\sum_{e:\,H>t}e^{-\epsilon H}
 \le C_2 P^4 e^{-\epsilon t/2}
          \prod_i(1-b_i^{-\epsilon/2})^{-1}
 \le (2P)^{O_\epsilon(1)}e^{-\epsilon t/2}.
\]
Here the number of axes is at most \(1+\log_2P\). This ratio is at most \(1/2\) with our choice of \(C_\epsilon\), completing the proof. In particular there is no \(\log d\) cost in \(\beta\). The independence constant \(A_\epsilon(S)\) is paid just once in (4).

## Actual record sets and the size of the positive differences

Let \(M=D(N)\), assume \(D(j)\le M(j/N)^s\) for all \(1\le j\le N\), and let \(A\subset[0,N)\cap\mathbb Z\) attain \(M\). For any fixed \(\Delta>0\) and \(0<\theta\le1\), suppose \(s\ge\tau_S+\Delta\) and \(J=o(\log N)\). For sufficiently large \(N\), there is a subset of size at least
\[
                            \exp\!\left(c_{\Delta,\theta}
                                    \frac{\log N}{\log(2P)}\right)
 \tag{6}
\]
on which every positive difference \(d_0\) is a nonzero square in every \(\mathbb Q_p,\ p\in S\), and satisfies
\[
                      d_0/\prod_{p\in S}p^{v_p(d_0)}>N^{1-\theta}.
 \tag{7}
\]
The same conclusion holds in any subset of the record of relative size \(N^{-o(1)}\).

Here are details to ensure (7) even across dyadic boundaries. Embed \(x\) by its prime digits and time \(x/(2N)+u\), where \(u\) is uniform on \([0,1/2)\). Use terminating binary expansions when possible. Delete points of the chosen subset lying within \(2^{-j}/\log^2(2N)\) of a time boundary at depth \(1\le j\le\lceil\log_2(2N)\rceil+1\). The expected proportion deleted is \(O(1/\log(2N))\) by periodicity and a union bound. Fix a shift retaining at least half for large \(N\).

The embedded points form a packing with \(L=\log(2N)\). Indeed shared time bits give \(2^{v_{\rm time}}d_0\le 2N\), and the product of the prime powers divides \(d_0\). The mass \(1/(4M)\) per retained point meets (1). A box with \(V=e^q=BQ\) has positions in one class modulo the square \(Q\) and an interval of length \(2N/B\). After translation and division by \(Q\) the points avoid integer square differences and occupy width at most \(\min(N,\lceil2N/V\rceil)\). Apply the record bound when \(V\le2N\). For larger \(V\) there is at most one point, and \(M\ge N^s\).

Take \(U=(\theta/2)\log N\) and \(\epsilon=\Delta/2\) in (2). Since the retained mass is \(N^{-o(1)}\), (6) follows. For a pair with first time difference at \(j\), a depth \(j+1\) boundary lies between the points. The deletion criterion gives \(d_0\ge N2^{-j}/\log^2(2N)\). Therefore the left side of (7) is at least \(Ne^{-U}/\log^2(2N)>N^{1-\theta}\).

## Limitation

For fixed \(S\), (6) is a polynomial lower bound. Its exponent can tend to zero with growing \(P\). For instance, if \(p\in S\) and \(p\equiv1\bmod4\), the size of any such clique in \([0,N)\) is at most
\[
              \omega(\mathrm{Paley}_p)^{\lceil\log_{p^2}N\rceil}.
\]
In base \(p^2\) the next low digits at each node form a Paley clique, and after the low digit is fixed there is at most one high digit by the odd-valuation obstruction. This explains one constraint on possible strengthenings of (6). Neither (6) nor (7) makes the remaining factor a square in the integers. The existence of the original growth exponent remains unresolved here.
