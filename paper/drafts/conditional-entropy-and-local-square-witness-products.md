# Conditional entropy and local square witness products

Let $P$ be an integer square, $A\subset I_P$ be a nonempty alphabet and $U$ its complete set of $k$-digit words, read as integers. Put $s=|A|^k$. Suppose $U$ contains $t$ pairwise vertex-disjoint true square-difference edges. This includes the short witnesses produced by the [three-digit trigger construction](depth-three-saturation-of-adic-prefix-filters.md) when its carry hypothesis holds. These real matchings impose a conditional entropy loss on arbitrary long legal subfamilies. Their coordinatewise product alone still allows essentially full joint entropy.

## The exact matching product

Split a word of $km$ digits into $m$ blocks and keep only the specified local matching edges used in a single block while all other blocks agree. Each such edge is a real square edge: its original difference is multiplied by $P^{ki}$ in block position $i$, which is itself a square. The witness graph is exactly the Cartesian power $G^{\square m}$ of $G=tK_2\sqcup(s-2t)K_1$, since the blocks are the actual labels and the base-$P$ decoding is injective. Its independence number is
\[
                      \alpha(G^{\square m})=\frac{s^m+(s-2t)^m}{2}.  \tag{1}
\]
To see this, specify for each coordinate its component of $G$. The resulting product component is a cube on the coordinates assigned to a matched pair. Every nontrivial cube has a perfect matching and hence independence number half its cardinality, attained by one parity class. Singleton product components are all retained. There are $(s-2t)^m$ of them. Equivalently choose one endpoint from each matched pair to have bit one, all remaining labels to have bit zero, and retain the words of even total bit parity. This single rule attains (1) on all components at once.

This is a product of given real witnesses. Other real square edges may remain in the even class. In particular (1) does not give the independence number of the full integer square graph on $A^{km}$.

## An entropy requirement on any truly legal subfamily

Let $Z=(Z_1,\ldots,Z_m)$ be uniform on any nonempty actual square-difference-free subfamily $X\subset A^{km}$, and write $Z_{-i}$ for all other blocks. For every occupied context $Z_{-i}$, the set of allowed block-$i$ labels misses at least one endpoint from each of the $t$ prescribed pairs. Consequently
\[
 H(Z_i\mid Z_{-i})\le\log(s-t)\quad\text{for every }i.               \tag{2}
\]
Let $d=m\log s-H(Z)$ and let $B(Z)=H(Z)-\sum_i H(Z_i\mid Z_{-i})$ be the dual total correlation. Thus
\[
                d+B(Z)\ge m\log\frac{s}{s-t}.                        \tag{3}
\]
For every subset $J$ of blocks there is also the conditional form, with $B(Z_J\mid Z_{J^c})=H(Z_J\mid Z_{J^c})-\sum_{i\in J}H(Z_i\mid Z_{-i})$:
\[
                       d+B(Z_J\mid Z_{J^c})\ge |J|\log\frac{s}{s-t}. \tag{4}
\]
This follows from the chain rule and $H(Z_{J^c})\le(m-|J|)\log s$. Hence near-full joint entropy forces linear dual total correlation whenever $t/s$ is bounded below. The parity example explains why ordinary joint entropy deficiency alone cannot substitute for this quantity. If the matching is perfect, its even class has $d=\log2$ and $B(Z)=(m-1)\log2$, attaining (3) exactly for the witness graph.

As one concrete restricted consequence, suppose the uniform law of $X$ is Markov of order $r$ on its **observed blocks**, so each conditional distribution given its entire past depends only on the preceding $r$ blocks. Choose a residue class of block indices modulo $r+1$ with at least $m/(r+1)$ indices. On conditioning on its complement, the law factorizes over these indices: each factor in the Markov expression contains at most one of them. Thus the conditional dual total correlation in (4) vanishes, and the genuine exponent loss per block is at least $(r+1)^{-1}\log(s/(s-t))$. Uniform long codes can violate the observed-block Markov premise, including when a single latent parity bit describes their constraint.

## A simultaneous residue filter for all bounded spans

For a true square edge of words, let $i$ be the first differing digit and $r$ its positive integer root. Because $P^i$ divides the difference, $\sqrt P^{,i}$ divides its root. Write $r_0=r/\sqrt P^{\,i}$. Equivalently $i$ is the largest whole-block exponent for which this square factor can be removed, because the first unequal digits give a difference not divisible by $P^{i+1}$.

For any $k\ge1$, take a prime $P^{k/2}<q<2P^{k/2}$. It is coprime to $P$. Every edge with $r_0\le P^{k/2}$ has $q\nmid r$, and hence cannot lie within one residue class modulo $q$ of the decoded integers. Partitioning **any** subfamily by its residues modulo $q$ removes all such edges with a cost of at most $\log q$. In particular, all square witnesses whose differences of digits are confined to at most $k$ consecutive positions are removed, at every translate of those positions, since their normalized integer differences have magnitude below $P^k$. Conversely for a legal alphabet, the highest unequal digit differs by at least two; its normalized difference has magnitude greater than $P^{\ell-1}$ when the differing span is $\ell$. Thus an edge with the above root cap has span at most $k$ as well.

In particular, if $a_A(n)$ is the genuine independence number of $A^n$, and $a_A^{>k}(n)$ is the independence number when only edges with larger reduced roots are tested, then
\[
                   a_A(n)\le a_A^{>k}(n)\le 2P^{k/2}a_A(n).         \tag{5}
\]
This applies even when $k=k(n)=o(n)$, and so both versions retain the same upper and lower rates. It rules out an exponential loss argument based solely on arbitrarily many padded copies of witnesses of bounded or sublinear digit span, even when their locations overlap. The complementary long-span edges are essential in any such argument on arbitrary subfamilies.

## An exact integer fixture

Take the exact width-nine alphabet $A=\{0,2,5,8\}$. The blocks $(2,18)$, $(20,45)$, and $(47,72)$ in $A^2$ form a real matching of size three, with respective roots $4,5,5$. Thus $s=16,t=3$. For one, two, and three blocks, (1) retains exactly $13,178,2548$ of the $16^m$ words. The [integer checker](../../work/check_conditional_entropy_square_witness_products.py) checks the witnesses after square scaling, the parity counts and legal conditional fibers for the specified witness graph, and the residue filter against all real edges of bounded digit span in that fixture.
