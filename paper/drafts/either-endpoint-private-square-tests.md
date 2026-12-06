# Square tests chosen at either endpoint of each pair

Let \(a,b\) denote the lower and upper growth exponents of \(D\). Suppose
\[
              b>\max(3/4,\tau_*),\qquad \tau_*=\sup_{S\ {\rm finite}}\tau_S\le a.
\]
In particular this holds if \(a<b\), by [Krachun's lower bound](https://arxiv.org/abs/2608.01325). Fix \(k\ge1\) and
\[
                          0\le\lambda<b/2 .
\]
For every sequence of legal sets \(A\subset[0,N)\cap\mathbb Z\) with size \(M=N^{b-o(1)}\), give each point \(x\) an arbitrary list \(P_x\) of at most \(k\) distinct primes of product \(\le N^\lambda\). Then
\[
 \#\{x<y\text{ in }A: y-x\text{ is a nonzero square in every }\mathbb Q_p,\
                             p\in P_x\cup P_y\}\ \ge\ M^2 N^{-o(1)}.       \tag{1}
\]
Thus even if it is decided separately for each pair which endpoint supplies its local obstruction, a representation of some upper peaks with such lists would prove convergence. One may miss up to \(M^2 N^{-\epsilon}\) pairs for a fixed \(\epsilon>0\). One may also work internally on \(M N^{-o(1)}\) points. If \(\lambda=3/8\) the strict bound on \(\lambda\) holds since \(b>3/4\). The [one-sided rule](one-sided-private-prime-witnesses.md) allows a larger product budget.

## A conditional estimate on an arithmetic progression

Use \(N\) as the reference scale throughout. Suppose a finite set \(C\) lies in a progression \(x=x_0+l j\) with parameter interval of length \(\le N^{f+o(1)}\), and \(|C|\ge N^{m-o(1)}\), \(0<m\le f\le1\). Write \(\pi\) for its uniform measure, transferred to the parameter \(j\). Let \(v\) be a varying odd squarefree product of at most \(k\) primes, with \((v,l)=1\) and \(v=N^{\theta'+o(1)},\ \theta'>0\), in a sampling law on pairs \((v,z\bmod v)\). Assume

1. every one such state has mass \(\le N^{-h'\theta'+o(1)}\),
2. each prime occurs in the sampled \(v\) with probability \(\le N^{-\xi}\), for a fixed \(\xi>0\).

A subprobability satisfying the same bounds is allowed. Suppose
\[
     2(f-m)+\theta'<2m,\qquad
              (f-m)/h'<j_0\theta'<m                                     \tag{2}
\]
for some positive integer \(j_0\) and \(h'>0\). Then
\[
                    \mathbb E_{v,z}\left|\int\chi_v(x_0+l j-z)\,d\pi(j)\right|
                          \le N^{-c}                                      \tag{3}
\]
for some fixed \(c>0\) and sufficiently large \(N\). Here \(\chi_v\) is the product of the Legendre symbols, with their zero values. Reversal of the sign of the difference is harmless. We allow all the data to vary while the exponents, strict margins and uniform \(o(1)\) bounds are fixed. In changing to parameter coordinates each \(z\) becomes a residue modulo \(v\) by a bijection, and the character acquires a factor of modulus one.

First we need a version of the [primitive heavy class bound](heavy-composite-rows-by-progressive-crt.md) for \(C\). At exponent \(r\) a class at \(d\) with positive mass is primitive heavy if its mass is at least \((d/g)^{r-1}\) times its ancestor mass at every proper divisor \(g\mid d\). For some \(r<1/2\) the expected number of such classes hit by a \(\pi\)-sample, counting all \(2\le d\le N^{\theta'+o(1)}\), is at most \(N^{o(1)}\). In detail, by (2) choose \(0<r<1/2\) close to \(1/2\) and a fixed \(t>0\) with
\[
                     (f-m)/r<t<t+\theta'<m/(1-r).
\]
The incidence selection in the cited proof uses no cardinality or ambient-length cap until the final CRT intersection. In a band with expected hit count \(F\ge N^\gamma\), for some fixed \(\gamma>0\), take a dyadic hit-count bucket \([B,2B)\) of contribution \(\gg F/\log N\), retain rows that capture at least \(1/\lceil 2+\log_2 N\rceil^2\) of their mass in that bucket, and keep points there with at least \(B/4\) retained hits. These points still supply \(\gg F/\log N\) retained incidence mass. Starting at each retained hit of such a point, extend with compatible retained rows, requiring growth in lcm by at least \(N^{\gamma/3}\) at each extension. Stop as soon as the lcm is \(\ge N^t\), including a first hit that already qualifies. The number of choices of smaller growth through the point is \(N^{\gamma/3+o(1)}=o(B)\), by the divisor bound. There are boundedly many steps and final lcm \(W\le N^{t+\theta'+o(1)}\).

Give each extension weight \(16/B\). The integrated total weight of the stopped tuples is \(\gg F/\log N\), since every extension has enough choices. For a given starting band with upper end \(Q\), there are at most \(FQ^{1-r}\) first rows. In an extension at lcm \(l'\), fix \(g=(l',d)\) and the band of the growth \(d/g\) with upper end \(B'\). The previous congruences fix the class at \(g\). The relative mass lower bound and the retention rule, combined with bucket multiplicity \(\le2B\), give at most \(O(B(\log N)^2 (B')^{1-r})\) possible compatible retained rows, as in (3) of the cited proof. Rows of zero bucket mass here can be omitted. After summing over \(g\mid l'\) and grouping all growth factors in bands, the total tuple weight for final lcm of order \(W\) is at most \(F N^{o(1)}W^{1-r}\). Each intersection has mass at most \(N^{o(1)}(N^{f-m}/W+N^{-m})\). The choice of \(t,r\) makes the integrated upper bound polynomially smaller than \(F\), a contradiction.

For each \(v\) delete from \(C\) the points hitting a primitive heavy class at any \(d>1\) dividing \(v\). By assumption 2 and the expected hit bound, the average removed \(\pi\)-mass over the sampled moduli is \(\le N^{-\xi+o(1)}\), using any one prime divisor of each \(d\). Outside sampling mass \(N^{-\xi/2+o(1)}\), the deletion costs \(\le N^{-\xi/2}\). In such a modulus the remaining subprobability has every residue mass at every divisor \(e\mid v\) at most \(e^{r-1}\). Otherwise, at a remaining point in that class, maximize \(d^{1-r}\) times the **original** class mass over \(d\mid e\). The value would exceed 1, so a maximizer would be primitive heavy at \(d>1\).

Use the [moment estimates for squarefree moduli](maximal-square-denominator-operator-on-records.md). For any fixed small \(u>0\), take a sufficiently small response exponent \(\zeta>0\). For each modulus surviving the previous exclusion, there are \(\le N^u\) rows where the absolute response of the **original** \(\pi\) is at least \(N^{-\zeta}\). Indeed the trimmed response differs by at most \(N^{-\xi/2}\), and the single-modulus proof applies to the trimmed subprobability with marginal exponent \(1-r>1/2\). It needs only divisors of the tested modulus and tolerates the factor \(1/2\) in the threshold. Use \(\zeta<\xi/2\).

For the different-moduli moment keep the **same original \(\pi\)** in every term. For \(B_1\) moduli with a large row, (5) of the maximal inequality applied to the parameter interval gives
\[
             N^{-2j_0\zeta}\le N^{o(1)-m}
                             (N^f B_1^{-j_0}+N^{j_0\theta'}).
\]
The second term is negligible by (2) for small enough \(\zeta\). Hence \(B_1\le N^{(f-m)/j_0+2\zeta+o(1)}\). The sampling mass of the large rows at surviving moduli is at most this number times \(N^{u-h'\theta'+o(1)}\), polynomially small by (2). Since all responses are bounded by 1, we obtain (3). This argument does not require that \(C\) inherit any progression cap of its host.

## Mixing two varying states

Start with a host of size \(M\ge N^s\), \(3/4<s<1\), and progression cap \(2M(d/N)^s\) on progressions of square step and length \(1\le d\le N\). Put \(\sigma=2s-1,\ \delta=1-s\) and choose a fixed \(\kappa<s\). Fix \(X<Y\) in the host with sizes \(M N^{-o(1)}\). For some fixed \(\xi>0\), use a common squarefree product \(t\) and two varying squarefree products \(u(x),v(y)>1\), each made of at most \(k\) odd primes \(\ge N^\xi\). We allow \(t=1\). Require \((u,t)=(v,t)=1\), \(t u(x)v(y)\le N^\kappa\) for every pair, and that under each of the uniform laws on \(X,Y\) the occurrence probability of each variable prime on that side is \(\le N^{-\xi}\). Then
\[
              \mathbb E_{x\in X,y\in Y}
                      \chi_t(y-x)\chi_{u(x)}(y-x)\chi_{v(y)}(y-x)=o(1).
                                                                            \tag{4}
\]
All common factors must be odd. The bound \(k\) may be enlarged by any fixed amount.

Partition each side into dyadic bins by three quantities. They are the size of the variable modulus, the mass of the state consisting of this modulus and the residue at it, and the conditional mass within that state of the residue modulo \(t\). To do this use each side's original uniform law. Drop bins of mass \(<(\log N)^{-5}\), costing \(o(1)\) since there are \(O((\log N)^3)\) bins. Also drop the portions of a state in bins taking less than \((\log N)^{-6}\) of that state's mass. This costs \(o(1)\) in total, and in each surviving bin costs at most \((\log N)^{-6}\) of the full mass, negligible compared with the bin threshold.

If (4) fails, then along a subsequence two such bins have a signed average bounded away from zero. Take a further subsequence so that all six normalized logarithms converge. Write \(U,V\) for the limiting base-\(N\) log sizes of the two variable moduli, and \(z\) for the common one. Then \(U,V>0,\ U+V+z\le\kappa\). Write \(N^{-A_1+o(1)},N^{-A_2+o(1)}\) for the individual state masses in these bins, and \(N^{-c_1+o(1)},N^{-c_2+o(1)}\) for the individual conditional masses at \(t\). Renormalizing the laws inside the bins after the stated drops incurs only \(N^{o(1)}\) factors in both quantities. Indeed the initial binning does not split a cell at a fixed state and residue modulo \(t\). We have
\[
 \sigma\le h_1=A_1/U,\ h_2=A_2/V\le2,\qquad 0\le c_1,c_2\le z.
\]
Here each \(h_i\) lies between the displayed endpoints, by the residue cap for the lower bound and the count of all possible modulus-residue pairs for the upper bound. The bound on \(c_i\) follows by counting at most \(t\) conditional cells per state.

If \(c_1+c_2>z\), condition on both variable states. The character at \(u\) depends only on the opposite point, and so does the character at \(v\). Incorporate these factors of magnitude at most one as weights on the two conditional laws projected modulo \(t\). Their counting two-norms are at most \(N^{-c_1/2+o(1)}\) and \(N^{-c_2/2+o(1)}\). The convolution norm of \(\chi_t\) there is at most \(\sqrt t\), by CRT and the prime Gauss bound. This makes the signed average polynomially small. We henceforth assume \(c_1+c_2\le z\).

We may exchange the two sides at any time, preserving the original signed difference. Conditioning on the first state **and** on its residue at \(t\) gives a class \(C\) of size \(\ge N^{m-o(1)}\) in a progression of step \(tu\) and parameter length \(\le N^{f+o(1)}\), where
\[
                   m=s-A_1-c_1,\qquad f=1-U-z .
\]
We have \(m\le f\) by feasibility, and we choose the order below so that \(m>0\). The characters at \(u,t\) are constant across \(C\) for each opposite point. It suffices to show that the mean over opposite states of the **absolute response** of their character averaged over \(C\) goes to zero. This covers the choice of either orientation since reversal of the character is a constant sign at each modulus.

**Many states.** When \(\max(h_1,h_2)>1\), choose the order so \((h_2-1)V\ge(h_1-1)U\). Write \(Q=N^{V+o(1)}\) for the upper end of the opposite modulus band. In the original interval coordinates
\[
 \sum_{v\ {\rm in\ band}}\ \sum_{a\bmod v}
          \left|\mathbb E_{x\in C}\chi_v(x-a)\right|^2
       \ll Q N^{o(1)}+Q^2/|C| .                                            \tag{5}
\]
For each odd squarefree \(v\) the inner sum is at most \(v\Pr_{x,x'\in C}[v\mid x-x']\), by its \(\sqrt v\) convolution norm. For \(x\ne x'\) at most \(N^{o(1)}\) integers in the band divide the difference. For \(x=x'\) use all \(O(Q)\) moduli. Weighting (5) by the maximum state mass \(N^{-A_2+o(1)}\) gives a power saving since \(A_2>V\) and
\[
                  A_1+c_1+(2-h_2)V
                          \le U+V+z\le\kappa<s .
\]
Cauchy–Schwarz then gives the desired mean absolute bound.

**Fewer states.** Now \(\sigma\le h_1,h_2\le1\). For each conditioned class the opposite label \(v\) is coprime to \(tu\) outside mass \(O(kN^{-\xi+o(1)})\) by rarity. Drop that mass. We have two estimates on the parameter interval. One is (3) with \(\theta'=V,\ h'=h_2\) and a slightly smaller rarity exponent. The other uses the spacing large sieve on the opposite moduli,
\[
              \sum_v\sum_{a\bmod v}
                   \big|\mathbb E_{j\in C}\chi_v(j-a)\big|^2
                 \ll (N^{f+o(1)}+Q^2)/|C|,                                \tag{6}
\]
using \(C\) here for the set of progression indices. Indeed the inner sum equals the sum of the squared absolute Fourier averages of \(C\) over reduced fractions of denominator \(v\), by Parseval and the primitive Gauss identity. The fractions are separated by at least \(1/Q^2\). The coprimality ensures the substitution to indices permutes the rows. Thus (6) suffices when
\[
                          f-m<A_2,\qquad 2V-A_2<m .                         \tag{7}
\]

Put \(d_1=U-A_1,\ d_2=V-A_2\), and \(E_1=d_1+z-c_1,\ E_2=d_2+z-c_2\). Both \(d_i\) are nonnegative. Choose the order so that \(E_1\ge E_2\). Then \(f-m=\delta-E_1\ge0\), and
\[
         m=s-U-z+E_1 > V+d_2=2V-A_2 ,
\]
using \(s>U+V+z\) and \(E_1\ge E_2\ge d_2\). If \(A_2>\delta-E_1\), (7) applies.

Otherwise \(V=A_2+d_2\le\delta\). When \(m>2\delta\), we have \(2(f-m)+V\le3\delta<2m\) and
\[
             V+(f-m)/h_2
               \le ((2h_2-1)V+\delta)/h_2
               \le 2\delta<m,
\]
because \(h_2\ge\sigma>1/2\). Thus the open interval in (2) contains a positive integer multiple of \(V\), and (3) applies.

Finally suppose \(m\le2\delta\). Then \(A_1+c_1\ge s-2\delta>\delta\). Reverse sides. The new deficit is \(\delta-E_2<A_1\) since \(E_2\ge z-c_2\ge c_1\). The new mass exponent \(m'=s-A_2-c_2\) exceeds \(U\) since \(s>U+V+z\). We have
\[
            A_2+c_2\le\delta-E_1+c_2\le\delta-U+A_1
\]
by \(c_1+c_2\le z\). If \(U<\sigma=s-\delta\) this gives \(m'>2U-A_1\) and hence (7) in reverse order. If \(U\ge\sigma\), then \(U>2\delta\) since \(s>3/4\). Thus \(2(\delta-E_2)+U<2U<2m'\), and since \(A_1>\delta-E_2\), the conditions of (2) hold in reverse with \(j_0=1\). In every case the signed average tends to zero, contradicting the selected bins and proving (4).

## Applying the estimate to all pairs

Fix \(\max(3/4,\tau_*)<s<b\) close enough to \(b\) that \(2\lambda<s\). For a sequence of upper peaks, maximize the size of the intersection with a square-step progression divided by its length to the power \(s\). The [upper-peak regularization](growing-private-prime-lists-on-peak-sets.md) gives divided width \(N^{1-o(1)}\), size \(M N^{-o(1)}\), and the progression cap. For the rest of this proof rename the width and size \(N,M\), increasing \(\lambda\) slightly within the strict margin. Multiplication back by a positive square preserves all nonzero local square tests.

Argue along a subsequence where (1) fails by a power. First select a common list length. If some prime occurs on a fraction \(N^{-o(1)}\) of the points, restrict to those points and declare that prime common. Repeat on the remaining labels, taking subsequences as necessary. After at most \(k\) steps either the remaining labels are empty or the maximum occurrence fraction is \(\le N^{-\xi}\) for some fixed \(\xi>0\). Indeed one can take a convergent subsequence of the negative base-\(N\) log of the maximum nonzero fraction at each step. Discard points with remaining primes below \(N^{\xi/2}\), costing \(o(1)\) relatively by the union bound. The retained set still has size \(M N^{-o(1)}\). Separate common primes into subpower and polynomial sizes by a further subsequence. Reduce \(\xi\) to have a uniform polynomial lower bound for the polynomial common and remaining primes.

Retain the larger colour of the [maximal estimate](maximal-square-denominator-operator-on-records.md) for polynomial moduli in this range. Obtain two ordered subsets \(X<Y\) in that colour passing all the common subpower tests across the two sets, each of size \(M N^{-o(1)}\), by the [positive mass and resolving box argument](multiplicative-prefix-packing-and-positive-local-mass.md). This uses \(s-\tau_*>0\) and a bounded number of common subpower primes. A possibly smaller positive rarity exponent still works on both subsets.

Order the remaining primes on each side by size. Expand the product of \(1+\chi_p(y-x)\) over the common polynomial list once and the two remaining lists separately. Each nonconstant term with both variable portions nonempty has mean \(o(1)\) by (4), since the combined product is at most \(N^{2\lambda}\), with \(2\lambda<s\). Terms with just one or no nonempty variable portion have mean \(o(1)\) by the squarefree maximal estimate, applied on the appropriate side with the selected entire nonconstant modulus. Normalization costs \(M/\sqrt{|X||Y|}=N^{o(1)}\), and the upper cutoff fits since \(\lambda<s\). The total number of terms is bounded. Thus the mean of the product is \(1+o(1)\).

The chance of a tied residue at any tested polynomial prime is \(o(1)\), by fixing the endpoint owning the prime and applying the opposite set's residue cap. Off these pairs the product equals \(2^{k'}\) times the indicator of all the corresponding unit-square tests, where \(k'\le2k\) is the number of factors with repetitions. Therefore a positive fraction of \(X\times Y\) passes both lists, proving (1). No inference about a common integer root of these tests is made.

## Only the combined budget matters

More generally each point may carry a forward list \(P_x^+\) and a backward list \(P_x^-\), each of length \(\le k\). For \(x<y\) test \(P_x^+\cup P_y^-\). It suffices that for fixed \(\kappa<b,\ \zeta>0\),
\[
                    \prod_{p\in P_x^+\cup P_y^-}p\le N^\kappa
\]
outside at most \(M^2N^{-\zeta}\) pairs. Then the lower bound (1) holds for tests in this union, even counting only pairs within the budget. In particular the costs of the two roles need not be balanced, and a shared prime is charged only once.

To see this, restrict to the middle half of the original set by rank. Outside \(O(M N^{-\zeta})\) points there, both individual products are \(\le N^\kappa\), since a larger product incurs \(\gg M\) over-budget pairs. Discard these points. Regularize as before, taking \(s>\max(\kappa,3/4,\tau_*)\) and allowing a slight increase in \(\kappa\) and decrease in \(\zeta\). Perform the common-prime selection on the union of the two lists of length at most \(2k\), and retain fixed membership indicators for the common primes in the two roles, as well as fixed lengths of both remaining lists. Retain one additional bin specifying the dyadic sizes of both remaining products. Only \(O((\log N)^2)\) bins are needed. All these selections leave \(M N^{-o(1)}\) points. Take ordered subsets as before, passing the common subpower list.

On their product almost all pairs are within budget and have disjoint variable portions, by the sizes of the subsets and prime rarity. On such a pair the combined product of the common polynomial primes used in either role, the variable forward primes, and the variable backward primes is \(\le N^\kappa\). Its value varies by at most a factor four on the product of the subsets, counting the two variable lists with multiplicity throughout. Thus (4) applies to every mixed term after another slight increase in \(\kappa<s\). The one-sided terms also fit the maximal inequality. Recover positive density of successful pairs in the product, and discard the negligible fraction of over-budget pairs. This proves the extension.

Additionally, at each point in either role one can include a list of unrestricted length with \(\log(2P)\log(2+2d)=o(\log N)\) uniformly, where \(P\) is the product and \(d\) the number of these additional primes. To handle the two extra lists, group by their products before the bounded common-prime selection, losing only \(N^{o(1)}\) in size. When applying the resolving box argument, combine them with the bounded common subpower lists using (2) of the [prioritized scan estimate](growing-private-prime-lists-on-peak-sets.md). For the union of the two extra lists one must account for differing sizes. A safe sufficient condition for this extension is that the displayed cost bound hold for the **union** of the extra lists at each point. We impose that condition. With this union as the basic list, the metadata cost involving \(d\log(2+d+\log N)\log(2d)\) is \(o(\log N)\) by splitting at \(d=\sqrt{\log N}\) and using \(\log(2P)\gg d\log(2d)\). The bounded common subpower additions cost \(o(\log N)\) in the prioritized scan. Common primes already in the basic list can be removed from the other tests. These extra tests can be required to pass at all selected pairs.

## Limitation

The bounded number of prime labels and the product constraint both enter the proof. An arbitrary nonsquare difference has a prime of odd valuation, but this gives no assignment of short lists to its endpoints simultaneously across all partners. The result is a necessary condition on a hypothetical oscillation and a sufficient criterion conditional on finding such assignments.
