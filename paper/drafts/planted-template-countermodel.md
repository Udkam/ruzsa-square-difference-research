# Large independent sets can coexist with failure of every tensor assignment

Consider a table with two labelled coordinates and an undirected conflict relation on its cells. A template is a simple bipartite support graph; separate injections of its row and column vertices specify a set of distinct target cells. This note constructs conflict relations for which the optimal independent exponent exists, large regular independent supports exist at every scale, and every assignment of every sufficiently large tensor template loses a fixed power of the target scale. It tests which properties of the prime table can prove propagation. The edges here are defined over finite fields.

## The targets and their quantitative properties

Fix \(3/4<b_0\le b_1<1\), any values \(b_M\in[b_0,b_1]\) at the integer scales \(M\), and a constant \(c_*>0\). Take a power of two \(q\) with \(M/(2\log M)<q\le M/\log M\), put \(v=q-1\), and use the table \(\mathbb F_q^\times\times\mathbb F_q^\times\). For all sufficiently large \(M\) the following properties can hold simultaneously.

1. Rows and columns are independent. The neighbours of a fixed cell form a matching between the other rows and columns. Distinct cells have at most one common neighbour. The conflict probability on a uniform ordered pair with distinct rows and columns is \((c_*+o(1))/M\). Every degree has order \(q^2/M\), giving a bounded normalized second moment.
2. For \(\theta=q^{2b_M-2}\) the independent number satisfies \(\alpha=(1+o(1))\theta v^2\). There is an independent support using every row and every column at common degree \((1-o(1))\theta v\). There can also be a complete independent square rectangle with \(\lfloor q^{3/5}\rfloor\) rows and columns.
3. The adjacency matrix has at least \(M^{3/5}\) eigenvalues below \(-M^{11/20}\).
4. For a family of prescribed templates with at least \(K_{\min}\ge q^{3/2}\) cells, all of whose widths fit in the table, let \(\mathcal N\) count all their different assignment images. If \(\log(2+\mathcal N)=o(\theta K_{\min})\), the same target can ensure that for every assignment \(S\) of every template in this family, writing \(K=|S|\),
   \[
      \alpha(G[S])\le 2\theta K+4q^{3/2}+\lfloor q^{3/5}\rfloor^2.    \tag{1}
   \]
   If \(K/q^{3/2}\to\infty\), every such assignment also has \(\gg K^2/M\) conflicts. Both comparisons hold against arbitrary relabellings and subsequent cell deletions. The quantifiers over all base supports and tensor depths are spelled out below.

One can choose \(c_*\) equal to the actual prime-table constant \(4J\). Item 3 concerns the spectrum of the whole table. The finite-field model does not reproduce integer differences, their actual roots, or all tests on dense induced subgraphs. [Actual prime-table estimates](random-prime-assignments.md) · [Spectrum on dense subsets of the integer table](prime-product-square-graph.md)

## The finite-field background

First work on all of \(\mathbb F_q^2\), including the possible loops, with the symmetric zero-one matrix
\[
 A_{(x,y),(z,w)}=\mathbf 1_{\{y+w=xz\}} .
\]
Every row of the matrix sums to \(q\). For two distinct first coordinates there is exactly one common neighbour, obtained by solving two linear equations. Two different cells with equal first coordinate have none. Thus
\[
                  A^2=qI+J-\operatorname{diag}(J_q,\ldots,J_q).
\]
On the orthogonal complement of the all-ones vector, \(\|Af\|\le\sqrt q\,\|f\|\), since the subtracted block matrix is positive semidefinite. Restrict to nonzero coordinates and delete same-row and same-column edges to obtain a simple graph \(G_0\). For every \(U\) of size \(t\) in this table, extend its indicator by zero before applying the full-table bound. Deleting at most two possible neighbours per vertex gives
\[
                  2e_0(U)\ge t^2/q-(\sqrt q+2)t.                      \tag{2}
\]
For nonzero \(x\), as \(z\) varies, \(w=xz-y\) takes distinct values, proving the matching property. It survives taking arbitrary subgraphs. In characteristic two, between any two different nonzero rows there are exactly \(q-2\) allowed cells in the matching: exclude \(y=0\) and \(y=xz\), and \(w=y\) would require \(xz=0\). The initial matrix is the affine-plane graph of Reingold, Vadhan and Wigderson. [Original construction and its matrix square, Section 3.4](https://www.math.ias.edu/~avi/PUBLICATIONS/ReingoldVaWi2000.pdf)

Here is a thinning that also supplies the negative spectrum in item 3. Write \(q=2^a\), set \(k=2^{\lceil0.61a\rceil}\), and fix a surjective \(\mathbb F_2\)-linear projection \(\pi:\mathbb F_q\to\mathbb F_2^{\log_2 k}\). Let \(H_{ij}=(-1)^{i\cdot j}\) on this last group. For each background edge between rows \(x,z\), independently keep it with probability
\[
                 \xi(1+\tfrac12 H_{\pi(x),\pi(z)}),\qquad
                 \xi=c_*q/M .
\]
These probabilities are in \([\xi/2,3\xi/2]\subset[0,1]\) for large \(M\). Call the resulting graph \(G_1\). With probability tending to one, *every* set \(U\) with \(t\ge4q^{3/2}\) has \(e_1(U)\gg \xi t^2/q\). Indeed (2) gives \(e_0(U)\gg t^2/q\), and the lower Chernoff tail is \(\exp(-\Omega(\xi t^2/q))\). The number of sets at size \(t\) is at most \(q^{2t}\), while \(\xi t/q\gg \sqrt q/\log M\gg\log q\). Summing over \(t\) proves the assertion.

## Planting and all the assignments at once

Independently select each cell for a set \(T\) with probability \(\theta\). Fix any \(w=\lfloor q^{3/5}\rfloor\) rows and \(w\) columns, forming a rectangle \(W\). Delete from \(G_1\) all edges internal to \(T\) and all edges internal to \(W\), to get \(G\). Both sets are now independent. Every set disjoint from \(T\cup W\) still induces its original thinned graph. Hence every independent set has size at most \(|T|+w^2+4q^{3/2}\). Chernoff gives \(|T|=(1+o(1))\theta v^2\), and \(q^{3/2}=o(\theta v^2)\) uniformly because \(b_0>3/4\).

The bipartite support \(T\) contains a spanning regular factor of degree \((1-o(1))\theta v\). To verify this directly, choose \(\epsilon_q\to0\) with \(\epsilon_q^2\theta v/\log q\to\infty\). For all row sets \(X\) and column sets \(Y\) of sizes \(x,y\) with \(x+y>v\), with probability tending to one their \(T\)-edge count is at least \((1-\epsilon_q)\theta xy\). Assume \(x\le y\). For \(x\le v/2\) there are \(\exp(O(x\log q))\) choices since \(v-y<x\), and the mean is at least \(\theta xv/2\). For \(x>v/2\) there are at most \(4^v\) choices and the mean is at least \(\theta v^2/4\). The two Chernoff bounds are summable. Since \(xy\ge v(x+y-v)\), every cut has the capacity needed for an integral bipartite factor of degree \(\lfloor(1-\epsilon_q)\theta v\rfloor\). This is item 2.

For a fixed assignment \(S\), \(|S\cap T|\) is binomial with mean \(\theta K\), regardless of the shape of its support. The upper tail \(\Pr(|S\cap T|>2\theta K)\le\exp(-\theta K/3)\) permits a union bound over all the \(\mathcal N\) images. In particular \(S\setminus(T\cup W)\) has size at least \((1-2\theta)K-w^2\). The uniform lower edge count for \(G_1\) on this complement proves both (1) and the conflict lower bound when \(K/q^{3/2}\to\infty\).

**Seeds chosen after seeing the targets.** At a scale \(M\), take *all* integer pairs \(n\ge2,\ j\ge2\) with \(M=n^j\). For each pair take *all* zero-one supports on at most \(n\) rows and \(n\) columns, pad by zeros if needed, and form the \(j\)-fold tensor support. Vertices with no incident edge may be omitted. Discard supports whose active sides do not fit or whose tensor has fewer than \(q^{3/2}\) cells. These templates have at most \(\exp(O(M))\) assignment images in total: there are at most polynomially many \(n,j\), at most \(2^{n^2}\le2^M\) supports per pair (an extra polynomial factor allows the side sizes), and at most \(v^{2v}=\exp(O(M))\) injections per template. Also
\[
                \theta q^{3/2}=q^{\,2b_M-1/2}\gg M
\]
uniformly over \(b_M\ge b_0>3/4\). Therefore one target can enforce (1) against all of them. There is no condition that the seed be chosen independently of the eventual target: the union bound covers even the supports which are independent or extremal in any earlier graph in the sequence.

For example, fix \(b_M=b\) and any \(\rho>0\). Every fitting seed with \(e\ge n^{3/2+\rho}\) edges and \(M=n^j\) has \(K=e^j\ge M^{3/2+\rho}\). Its best possible independent fraction under all assignments is
\[
  O\!\left(M^{-(2-2b)+o(1)}+M^{-\rho+o(1)}\right).                   \tag{3}
\]
This applies to every sufficiently large \(j\). In particular a seed on at most \(q(n)-1<n\) active rows and columns fits for all large depths, since the target has \(\asymp n^j/\log(n^j)\) labels per side. The spanning regular supports just constructed at large base scales have \(n^{2b+o(1)}\) cells. Thus the model has a genuine independent exponent \(b\) on *all* scales and still precludes every near-lossless tensor assignment of these seeds. Alternatively, prescribing \(b_M\) to alternate between two distinct constants gives two different limiting exponents with the same uniform combinatorial constraints and the same leading collision probability.

## Degree and spectral checks after planting

For a fixed vertex, condition on whether it lies in \(T\). Its incident edge indicators, before deleting edges within \(W\), are then independent with probabilities between \((1-\theta)\xi/2\) and \(3\xi/2\). Its background degree is \(q-O(1)\). A Chernoff bound and union bound give all degrees between constant multiples of \(\xi q\). The last deletion removes at most \(w=o(\xi q)\) neighbours from any one cell.

Compress the final symmetric matrix to the normalized row indicators, \(\mathbf1_{\text{row }x}/\sqrt v\). For \(x\ne z\), before the \(W\)-deletion its entry counts matching edges between the two rows divided by \(v\). On this matching all endpoints are disjoint. Thus its \(q-2\) indicators are independent, each of mean \((1-\theta^2)\xi(1+H_{\pi(x),\pi(z)}/2)\). Hoeffding and a union bound imply entry errors \(O(\sqrt{\log q/q})\) simultaneously, giving operator-norm error \(O(\sqrt{q\log q})\) by row sums. The absent diagonal costs \(O(\xi)\). The \(W\)-deletion costs at most \(w^2/v\) in operator norm because it affects at most \(w\) other rows per row and at most \(w\) matching edges per row pair.

On the full \(q\)-row index the comparison matrix is
\[
  \frac{q-2}{v}(1-\theta^2)\xi
       \left(J_q+\tfrac12 H\otimes J_{q/k}\right),
\]
after ordering the fibres of \(\pi\); for the true compression omit row and column \(x=0\). Since \(H^2=kI\) and \({\rm tr}(H)=0\), its negative eigenspace has dimension \(k/2\), with eigenvalue \(-\sqrt k\). Lifting these vectors constantly on each fibre gives eigenvalue \(-q/\sqrt k\) for the tensor factor. Imposing zero at \(x=0\) and zero total sum costs at most two dimensions. The min-max principle on this subspace of the actual row-indicator space gives at least \(k/2-2\) eigenvalues at most \(-c\xi q/\sqrt k\), as the two error terms above are \(o(\xi q/\sqrt k)\). Both \(k/2-2>M^{3/5}\) and \(\xi q/\sqrt k>M^{11/20}/c\) hold for all sufficiently large \(M\), since their exponents are \(0.61\) and \(0.695\) up to \(o(1)\).

Finally the mean of \(H_{\pi(x),\pi(z)}\) over all ordered row pairs is \(1/k\), by character orthogonality. Excluding zero rows and diagonal pairs changes it by \(O(1/q)\). The entry errors are \(o(\xi)\), and the \(W\)-deletion has maximum degree \(o(\xi q)\). The mean degree is therefore \((1+o(1))\xi q\). Dividing by \((v-1)^2\), the number of eligible partner cells per vertex, gives \((c_*+o(1))/M\). Every stated event has probability tending to one, so a deterministic choice exists at each large \(M\).
