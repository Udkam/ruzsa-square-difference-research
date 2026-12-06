# Square homogeneity permits oscillating extremal exponents

For a set \(F\) of positive forbidden differences, let \(D_F(N)\) be the largest size of a subset of \([0,N)\cap\mathbb Z\) avoiding \(F\). Write \(\operatorname{sf}(d)\) for the unique squarefree integer \(c\) such that \(d=cr^2\), \(r\ge1\). Specifying a set of **allowed** kernels \(\mathcal C\) defines
\[
F=\{d\ge1:\operatorname{sf}(d)\notin\mathcal C\}.
\]
Then \(d\in F\) if and only if \(q^2d\in F\) for every \(q\ge1\).

**Theorem.** There is such an \(F\) containing every positive square for which, with \(\alpha=\log 2/\log25\) and \(\rho=\log10/\log25\),
\[
\liminf_{N\to\infty}\frac{\log D_F(N)}{\log N}=\alpha
<\tfrac12\le\limsup_{N\to\infty}\frac{\log D_F(N)}{\log N}\le\rho<1.
\]
In fact \(D_F(NM)\ge \tfrac12N^\alpha D_F(M)\) for every \(N,M\ge1\). There is a single infinite \(F\)-avoiding set \(A\) with \(A(N)=|A\cap[0,N)|\gg D_F(N)/(\log N)^{2/\alpha}\) for all sufficiently large \(N\). Thus this same \(A\) has both extremal exponents. The specific forbidden set \(F\) constructed here has additional forbidden differences beyond the squares.

## Permanent restrictions and the lower bound at every scale

Let \(\mathcal C_0\) consist of squarefree integers that are \(2\) or \(3\bmod5\). Let \(\mathcal C_*=\mathcal C_0\cup\{c\text{ squarefree}:5\mid c\}\). Throughout we allow at least \(\mathcal C_0\) and at most \(\mathcal C_*\). In terms of a positive difference \(d\), an odd \(v_5(d)\) places its kernel in \(\mathcal C_*\setminus\mathcal C_0\). For even \(v_5(d)\), membership in \(\mathcal C_*\) requires the first nonzero base-five digit of \(d\) to be \(2\) or \(3\), and these differences are permanently allowed. This follows by stripping off a square, since the nonzero squares modulo \(5\) are \(1,4\).

In a set whose differences have kernels in \(\mathcal C_*\), consider its tree of base-five digits, read from the least significant end. At an even position, the possible next digits after a fixed prefix form a subset of \(\mathbb Z/5\) with pairwise differences in \(\{\pm2\}\). This graph is a five-cycle, so at most two children occur. At odd positions all five children may occur. In \([0,25^k)\) the tree therefore has at most \(10^k\) leaves. Taking \(k=\lceil\log_{25}N\rceil\) gives the global bound \(D_F(N)\le 10N^\rho\).

Conversely, take all \(2^\ell\) low words on digits \(0,2\) in base \(25\), and place any \(F\)-avoiding \(U\subset[0,M)\) above them. A difference across words, after division by its first common power of \(25\), has unit \(\pm2\bmod5\). Within a word a difference is \(25^\ell\) times a difference of \(U\). Choosing \(\ell=\lfloor\log_{25}N\rfloor\) proves \(D_F(NM)\ge 2^\ell D_F(M)\ge N^\alpha D_F(M)/2\).

## A finite list of extra kernels has a small effect

Suppose all positive differences of \(T\subset[0,N)\) have kernels in a list \(K\) of size \(t\ge1\). Let \(\Delta(N)=\max_{1\le h\le N}\tau(h)\), where \(\tau\) counts positive divisors. Then
\[
|T|\le \max\{4t+1,\,4t^2\Delta(N)\}.
\]
To see this, take the lowest \(m=\lfloor |T|/2\rfloor\) points. If \(m\ge2t\), every upper point \(z\) colors those \(m\) lower points by the kernel of \(z-x\). With class sizes \(m_c\), the number of same-color pairs is at least \((m^2/t-m)/2\ge m^2/(4t)\). Averaging over pairs produces two lower points \(x<y\) and at least \(|T|/(4t)\) upper points with the same color to \(x,y\). For each common color \(c\), the equations \(z-x=cu^2,\ z-y=cv^2\) imply \(y-x=c(u-v)(u+v)\). Each positive divisor \(u-v\) of \((y-x)/c\) determines at most one \(z\). Summing over \(c\) proves the bound. If \(t=0\), then \(|T|\le1\). For each \(\epsilon>0\), \(\Delta(N)\ll_\epsilon N^\epsilon\). Indeed, \(a+1\le2^a\le p^{\epsilon a}\) for sufficiently large primes \(p\), and each of the finitely many smaller primes has \(\sup_a(a+1)p^{-\epsilon a}<\infty\).

Now allow the kernels \(\mathcal C_0\cup K\), where \(K\subset\mathcal C_*\setminus\mathcal C_0\) is finite. For an admissible set in \([0,25^k)\), give each leaf a binary label of length \(k\) by recording its child's rank among the actual children at each even position. Two distinct leaves with the same label must first differ at an odd position. Their difference has kernel in \(K\). Applying the preceding bound in each of at most \(2^k\) classes yields, for general \(N\),
\[
D_F(N)\ll_{K,\epsilon} N^{\alpha+\epsilon}.
\]

## Adding a large set while preserving all earlier scales

Fix \(L\ge1\). For every \(N=25^k\) there is a set \(B\subset[0,N)\) of size \(\gg_L \sqrt N\) all of whose positive differences have kernels in \(\mathcal C_*\) and greater than \(L\).

Take \(E\) with even base-five digits in \(\{0,2\}\) and odd digits arbitrary, so \(H=|E|=10^k\). Put \(\delta=H/N\). Choose \(a\) uniformly among residue classes \(1\bmod5\) modulo \(N\). The least nonnegative representatives in \(a^{-1}E\bmod N\) still satisfy the \(\mathcal C_*\) condition. Multiplication by \(a^{-1}\) preserves the first nonzero unit digit, and changing the sign of a difference preserves the set \(\{\pm2\}\).

Fix a positive \(d<N\) with \(j=v_5(d)\). The variable \(ad\bmod N\) is uniform on its congruence class modulo \(5^{j+1}\), of size \(N/5^{j+1}\), by writing \(a=1+5h\). Every residue class modulo \(5^j\) contains at most \(H/(10^{\lfloor j/2\rfloor}2^{j\bmod2})\) points of \(E\). Consequently each \(x\in E\) satisfies
\[
\mathbb P(x+ad\in E\bmod N)\ll\delta(5/2)^{j/2}.
\]
Count pairs of representatives in \(a^{-1}E\) with positive difference \(d=cr^2<N,\ c\le L\). The expected count is bounded by summing the last display over \(x,c,r\). For fixed \(c\) and \(R\ge1\),
\[
\sum_{r\le R}(5/2)^{v_5(r)}
\le R\sum_{s\ge0}(5/2)^s/5^s=2R.
\]
Since \(v_5(cr^2)=v_5(c)+2v_5(r)\), the expected number of pairs is \(O_L(H\delta\sqrt N)=O_L(H^2/\sqrt N)\). Modular wraparound only increases this count. Choose an \(a\) attaining the average bound. A graph with \(H\) vertices and \(e\) edges has an independent set of size at least \(H^2/(H+2e)\), as follows by selecting vertices first in their closed neighborhood in a random order and applying Cauchy–Schwarz. Here \(H\ge\sqrt N\), giving the asserted \(B\).

Start with \(K_0=\varnothing\). At stage \(j\ge2\), take the current finite list \(K\), choose an integer \(L_j\) exceeding every previously chosen scale and large enough that its extremal value at \(L_j\) is at most \(L_j^{\alpha+1/j}\). This is possible by the finite-list bound with \(\epsilon=1/(2j)\). Next choose a power \(N_j\) of \(25\) so large that the preceding construction gives \(|B_j|\ge N_j^{1/2-1/j}\) and \(N_j>L_j\). Add to \(K\) all kernels of differences of \(B_j\) outside \(\mathcal C_0\). These finitely many additions all exceed \(L_j\). The final allowed family is \(\mathcal C_0\) together with the union of the lists. A difference between points in \([0,L_j)\) has kernel less than \(L_j\), so no later update can change the extremal value at this scale. Every \(B_j\) remains admissible. This proves the asserted subsequence bounds.

## A single infinite witness

For \(m\ge1\) encode \(m\) by its binary expansion preceded by \(\lfloor\log_2m\rfloor\) zeros. These words are prefix-free, since the number of leading zeros determines the total length \(\ell_m=2\lfloor\log_2m\rfloor+1\). Read each word from its start into the *least* significant base-\(25\) positions, sending its bits to \(0,2\). Denote its residue by \(b_m\) and its modulus by \(Q_m=25^{\ell_m}\ll m^{2/\alpha}\). Differences between two cylinders have kernels in \(\mathcal C_0\), regardless of the higher digits. Within one cylinder, multiplying high differences by \(Q_m\) preserves their kernels.

For large \(m\), place an extremizer in \([0,\lfloor 2^m/Q_m\rfloor)\) inside that cylinder by the map \(u\mapsto b_m+Q_m u\). It lies below \(2^m\). Partitioning \([0,2^m)\) into intervals of length \(\lfloor 2^m/Q_m\rfloor\) gives this extremizer size \(\gg D_F(2^m)/Q_m\). Take \(A\) to be the union over \(m\). With \(2^m\le N<2^{m+1}\), partitioning into two intervals gives \(D_F(N)\le2D_F(2^m)\), proving the uniform tracking bound. Since \(A(N)\le D_F(N)\), its lower and upper exponents coincide respectively with those of \(D_F\).

## An ordinary Euclidean limit for the actual square problem

Write \(D(N)\) for the extremal function when only positive squares are forbidden. Even sets of size \((1-o(1))D(N)\) can have the full interval as their normalized Hausdorff limit, along *every* sequence of scales \(N\to\infty\), including perfect squares.

Given any square-difference-free \(S\subset[0,N)\), choose a prime \(\sqrt N<p<N\). Each fiber \(G_a=[0,N)\cap(a+p\mathbb Z)\) has no square difference, since a nonzero difference is \(pk\) with \(0<|k|<p\). For fixed \(x\in S\), at most \(2\lfloor\sqrt N\rfloor\) residue classes \(a\) allow a positive square absolute difference from \(x\) to \(G_a\), by reduction of \(x\pm r^2\) modulo \(p\). Averaging in \(a\), remove at most \(2\sqrt N|S|/p\) points of \(S\) and then insert the entire fiber. The result is square-difference-free and meets every interval of \(p\) consecutive integers in \([0,N)\).

Apply this to an extremizer. By Bertrand's postulate one can take \(p\asymp\sqrt N\log N\) for large \(N\). The resulting \(C_N\) has size at least \((1-O(1/\log N))D(N)\), while the Hausdorff distance between \(N^{-1}C_N\) and \([0,1]\) is \(O(\log N/\sqrt N)\). Thus Euclidean normalization alone cannot retain the arithmetic difference condition needed to descend from a large-scale extremizer.
