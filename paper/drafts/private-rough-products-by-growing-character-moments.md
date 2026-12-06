# Private products of primes above a polylogarithmic threshold

Let \(3/4<s<1,\ \eta>0\) be fixed, \(A\subset[0,N)\cap\mathbb Z\) of size \(M\ge N^s\) and \(\mu=M^{-1}\mathbf1_A\), using counting measure as reference. Assume
\[
             \mu(x=r\bmod d)\le C d^{-\sigma},\quad d\le N,\qquad
             \sigma=2s-1,\quad\delta=1-s,
\]
with a fixed constant \(C\). This holds at left records of \(D(N)/N^s\) by splitting into square-step progressions for \(d\le\sqrt N\) and using the ambient length for larger \(d\).

Write \(L=\log N\). For some \(D,c>0\) depending only on \(s,\eta\), and all sufficiently large \(N\), there is one two-colour partition of \(A\) with the following property. For each \(x\) in either colour choose an arbitrary set \(P_x\) of primes \(\ge Y\ge L^D\) with product at most \(M N^{-\eta}\), and signs \(\epsilon_{x,p}=\pm1\). On that colour the kernel
\[
        2^{|P_x|}\mathbf 1\{\chi_p(y-x)=\epsilon_{x,p}\text{ for all }p\in P_x\}
                         -1                                                  \tag{1}
\]
has \(L^2(\mu)\) operator norm at most \(O(Y^{-c})\). Here \(\chi_p\) is the Legendre symbol with value zero at multiples of \(p\). The operator uses \(d\mu(y)\), without renormalization onto the colour. The partition does not depend on \(Y\), lists, signs or test vectors. No separate length bound on the lists is needed.

## Counting incidence patterns when the moment order grows

Use the notation and proofs of the [squarefree maximal inequality](maximal-square-denominator-operator-on-records.md). We improve its count of the no-singleton terms in the interval moment. Out of \(B\) squarefree moduli with at most \(w\) prime factors each, the number of ordered \(2k\)-tuples in which every prime occurs either zero times or at least twice is at most
\[
                          B^k(2k)^{2wk}.                                    \tag{2}
\]
For each prime, sort its occurrences by row number and split them into consecutive pairs, taking a final triple if their number is odd. For every index subset \(I\subset[2k]\) of size two or three record the product of the primes assigned to that block. A prime can occur in several disjoint blocks. The product of the variables in row \(i\), meaning the blocks containing \(i\), recovers its modulus. The encoding is injective. Given that modulus each of its primes has at most \((2k)^2\) choices for its own block at this row. Thus each row subvector has at most \(B(2k)^{2w}\) possible values. Under the uniform law on the tuples, the sum of the row entropies is at least twice the joint entropy by the chain rule, since every block belongs to at least two rows. This proves (2).

## A power of the band size in the maximal inequality

Write \(T_qg(x)=\int\chi_q(y-x)g(y)d\mu(y)\) for odd squarefree \(q\), with \(\chi_q\) the product of the prime characters. For some \(D_0,\alpha>0\) and one partition, on either colour we have, for every \(Q\le M N^{-\eta}\),
\[
 \left\|\max_{\substack{Q/2<q\le Q,\ q>1\ {\rm odd\ squarefree}\\
                          p\mid q\,\Rightarrow\,p\ge L^{D_0}}}
                  |T_q g|\right\|_2\ll Q^{-\alpha}\|g\|_2.                 \tag{3}
\]
Inputs and outputs are restricted to the colour, and an empty maximum is zero. The implied constant is uniform in \(Q\). For \(q\ge N^{b_1}\) with any sufficiently small fixed \(b_1>0\) this is the polynomial-range estimate from the maximal inequality, using the endpoint \(MN^{-\eta}\). Its squarefree proof only needs the residue cap and \(M\ge N^s\). We handle the smaller moduli on all of \(A\), and may split crossing bands.

Choose \(\delta/\sigma<\rho<s\), which exists since \(s>3/4\). Take \(b_1>0\) small enough that \(\rho+2b_1<s\). For \(L^{D_0}\le Q\le 2N^{b_1}\) let \(k=\lceil\rho L/\log Q\rceil\), so
\[
                   \rho L\le k\log Q\le(\rho+2b_1)L .
\]
Fix small \(u>0\) and then sufficiently small \(\lambda>0\). For a unit input, each \(q\) in this band has at most \(Q^u\) rows with absolute response \(\ge Q^{-\lambda}\). Indeed the single-modulus argument (3)–(4) in the maximal inequality uses a **fixed** order \(k'>1/u\). Replace every occurrence of \(N\) in its threshold, divisor-count losses and lower bound for the residual modulus by \(Q\). Only the residue cap is used there. Its contradiction comes from the factor \(Q^{-(\sigma-1/2)u/2+o(1)}\).

If \(B>0\) moduli have a large row, choose one at each, align phases, and use the growing order \(k\) in the interval moment. Apply (2) with \(w=\lfloor\log Q/(D_0\log L)\rfloor\). This gives
\[
 Q^{-2k\lambda}\le M^{-1}
                \big(N B^{-k}(2k)^{2wk}+C_1 Q^k(1+2k\log Q)\big).          \tag{4}
\]
In a tuple with a singleton prime the complete mean vanishes. Fourier completion on the lcm costs at most an absolute constant times \(1+\log({\rm lcm})\) times the largest unnormalized Fourier coefficient. The latter is at most \(Q^k\), using \(\sqrt p\) at singleton primes and \(p\le p^{j/2}\) at primes of multiplicity \(j\ge2\). This ensures there is no hidden constant exponential in \(k\) multiplying the completion error.

The second term is absorbed by the left side since \((1+2\lambda)(\rho+2b_1)<s\) for small enough \(\lambda\). Thus
\[
 B\le 2^{1/k} Q^{2\lambda+\delta/\rho}(2k)^{2w}
                         \le 2Q^{2\lambda+\delta/\rho+4/D_0}
\]
for large \(N\), using \(k\ll L\). By the residue cap the union of all large rows has mass
\[
                         \ll Q^{u+2\lambda+\delta/\rho+4/D_0-\sigma}.
\]
Take \(u,\lambda\) small and \(D_0\) large so this is a negative power of \(Q\). All responses are at most one. This proves (3) for some fixed \(\alpha>0\), which stays valid if \(D_0\) is increased. The choice of colour only enters the polynomial range.

## Handling prescribed signs and zero residues

For odd squarefree \(q>1\) in (3) and arbitrary signs \(\epsilon_p\) let
\[
        V_{q,\epsilon}(t)=\prod_{p\mid q}\big(\epsilon_p\chi_p(t)
                                      -\mathbf1_{p\mid t}\big).
\]
The estimate (3) holds also for convolution with \(V_{q,\epsilon}\), with a maximum over all the signs as well as \(q\), and some smaller fixed exponent \(\alpha'>0\). Indeed expand over \(f\mid q\) the terms \(\pm\mathbf1_{f\mid t}\chi_{q/f}(t)\). For \(f\ge Q^\xi\) each such term has response \(\le C^{1/2} Q^{-\xi\sigma/2}\) on every row for every unit input by Cauchy–Schwarz. The number of divisors per row is \(Q^{o(1)}\), uniformly. For \(f<Q^\xi\) take the two-norm bound after summing over all possible \(f\). At any fixed \(f\), expand the congruence indicator in additive characters of total coefficient norm one. Apply (3) to each modulated input, at band \(Q/f\), and use the triangle inequality outside the maximum. The cost is
\[
                    O\big(Q^\xi Q^{-(1-\xi)\alpha}\big),
\]
since \(q/f>1\) for sufficiently large \(Q\) and \(\xi<1\). Take \(\xi>0\) sufficiently small. All signs in the expansion have modulus one, so the bounds allow arbitrary row-dependent choices.

## Expansion of individual products

Choose \(D\ge D_0\) large enough that \(D\alpha'/2>2\). Write \(n_x=\prod_{p\in P_x}p\). The expansion of (1) is \(\sum_{1<q\mid n_x}V_{q,\epsilon_x}(y-x)\), since \(1+\epsilon_p\chi_p(t)-\mathbf1_{p\mid t}\) is twice the requested indicator. The sum of the weights \(q^{-\alpha'/2}\) over these divisors is at most
\[
                        \prod_{p\in P_x}(1+p^{-\alpha'/2})
                               \le \exp(O(LY^{-\alpha'/2}))\le 2 .
\]
Consequently on a band the sum of the absolute responses costs at most \(2 Q^{\alpha'/2}\) times their maximum. Sum the resulting norm bounds over dyadic bands meeting \([Y,M N^{-\eta}]\), starting downwards from the upper end. The total is \(O(Y^{-\alpha'/2})\), proving (1).
