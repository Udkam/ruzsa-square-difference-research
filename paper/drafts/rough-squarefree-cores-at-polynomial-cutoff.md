# Almost-prime squarefree parts of differences on upper peaks

Write \(b=\limsup_{N\to\infty}\log D(N)/\log N\), and fix \(3/4<s<b\). For any sequence of square-difference-free sets \(A\subset[1,N]\) of sizes \(M=N^{b-o(1)}\) there is a constant \(c=c(s)>0\) with the following property. At least \(M^2N^{-o(1)}\) pairs \(x<y\) have
\[
 y-x=w^2 m,\qquad w=N^{o(1)},\qquad m=N^{1-o(1)},
\]
where \(m\) is squarefree and every prime factor of \(m\) exceeds \(N^c\). The estimates hold simultaneously and uniformly over the counted pairs. Thus \(m\) has at most \(1/c\) prime factors. In fact one can choose **one** \(w\) and **one** class of \(x,y\bmod w^2\) and still have this many pairs, hence at least \(M N^{-o(1)}\) distinct squarefree parts. The same pairs can avoid all odd valuations on private lists of at most \(N^{c(2s-1)/2}\) primes per endpoint.

This strengthens the parity conclusion of the [polylogarithmic sieve](even-valuation-sieve-with-long-private-lists.md). It uses a different truncation. All asymptotic constants can depend on the fixed \(s\). The argument gives no effective useful small bound for the number of prime factors.

## The hypothesis used in the sieve

First work at a scale \(N\) with \(M\ge N^s\), uniform measure \(\mu\) on \(A\) and a bound
\[
 \mu(J)\le (l/N)^s
\]
on every square-step progression of length \(1\le l\le N\). The sieve needs only this bound. Set \(L=\log N\), \(e(t)=\exp(2\pi i t)\), and
\[
 E_q=\sum_{(a,q)=1,\ 0\le a<q}|\mathbb E_\mu e(ax/q)|^2 .
\]
There exist \(a_0>0,\ 0<\gamma<1,\ h>0\), depending only on \(s\), such that
\[
 \sum_{Q/2<q\le Q} E_q\ll Q^{1/2-3h}
 \quad(\exp(L^\gamma)\le Q\le N^{a_0}).                    \tag{1}
\]
This follows from (8) of [the higher moment restriction estimate](higher-moments-on-farey-bands.md). For clarity, put \(\delta=1-s\), choose \(k_0\) with \(2\delta(k_0+1)/(k_0+\delta)<\rho<1/2\), and take \(a_0=1/(2k_0)\). The bound there by duality is \(Q^\rho[C\max(1,(1+L)/l)]^l\) when \(\omega(q)\le l\). One can take \(l=(1+o(1))\log Q/\log\log Q\) rounded up using \((\omega(q)+1)!\le q\). The bracket raised to \(l\) is \(\le Q^{1/\gamma-1+o(1)}\) uniformly. Take \(\gamma\) near enough to one and \(h\) small enough to leave room for (1). Although the cited argument is stated for records, it uses only \(m_X=M(X/N)^s\ge X^s\) and the count cap \(m_X\). In its suprema take the subsets obtained by restricting to and dividing square-step progressions of the initial set (and all their subsets). This class is closed under every progression descent. The outer large sieve bound, all moment bounds and both recursions then remain valid. In particular \(\sup_X X/m_X\le N/M\).

## A blockwise lower sieve

Choose \(\gamma<\lambda<1\). Take \(1<t<2\) so close to 1 that \(\log_2 t<h/2\). Sieve through \(z=N^\chi\), where \(\chi>0\) will be sufficiently small. Group primes into nonempty blocks \(B\) with
\[
 D_B/2<\log p\le D_B,\qquad D_B=2^{-j}\chi L,\qquad
 r_B=\lfloor(L/D_B)^\lambda\rfloor,\qquad j=0,1,\ldots .
\]
There are \(O(\log L)\) blocks and \(\sum_{p\in B}1/p=O(1)\) uniformly by the elementary Chebyshev estimate and partial summation. Call a block small if \(D_B\le 2 L^\gamma\). All primes of the other blocks exceed \(\exp(L^\gamma)\).

Use the letters \(u,v,a\) for integers with prime factors in a single block, allowing 1. Let \(\Omega\) count with multiplicity and \(r=r_B\). In a small block put
\[
 S_B(d)=\sum_{\Omega(v)\le r,\ v^2\mid d} v t^{\Omega(v)}
             \prod_{p\in B}(1-\mathbf1_{p\mid d/v^2}).
\]
In other blocks retain only \(v=1\). Each function vanishes at zero, is nonnegative, and has at most one surviving term. Expand the product with the Möbius function \(\mu_{\rm Mob}(a)\), keeping terms with \(\Omega(av)\le r\), and call the result \(F_B\). Let \(G_B\) be the sum of the absolute terms with \(\Omega(av)=r+1\), allowing also \(v\) of height \(r+1\) in small blocks. This extra term is harmless. Explicitly the terms of \(F_B\) are
\[
 v\,t^{\Omega(v)}\mu_{\rm Mob}(a)\,\mathbf1_{av^2\mid d}.
\]
For fixed \(v\) of height \(\le r\), the error is bounded by the absolute sum at the next degree by the alternating binomial identity (Bonferroni). Thus \(|S_B-F_B|\le G_B\) pointwise even at zero. Put \(H_B=F_B+G_B\ge S_B\). A telescoping product gives
\[
 \prod_B S_B(d)\ \ge\ T(d):=
 \prod_B H_B(d)-2\sum_B G_B(d)\prod_{I\ne B}H_I(d).       \tag{2}
\]

## Relative error at low frequencies

Expand each function in reduced additive frequencies. Coefficients depend only on the denominator \(q\), since the coefficient of \(\mathbf1_{n\mid d}\) is \(1/n\) when \(q\mid n\), zero otherwise. Denote such coefficients by hats.

For small \(B\), at a given \(u=av\), the contribution to \(\widehat F_B(q)\) for \(q\mid u^2,\ \Omega(u)\le r\) is
\[
 \frac{t^{\Omega(u)}}{u}
 \prod_{\substack{p\mid u\\v_p(q)<2v_p(u)}}(1-1/t).
                                                               \tag{3}
\]
Indeed \(a\) selects any subset of precisely these eligible primes. The corresponding formula for \(\widehat G_B\) has \(1+1/t\) in place of \(1-1/t\) and height \(r+1\). In particular both coefficients are nonnegative. The strict inequality \(t>1\) leaves a positive contribution even when \(q\) has odd valuations.

Let \(u_0=\prod_{p\mid q}p^{\lceil v_p(q)/2\rceil}\), with \(q\) supported on \(B\). If \(q\le\exp(L^\gamma)\), then \(k=\Omega(u_0)\le2L^\gamma/D_B=o(r)\) uniformly in small blocks, by \(D_B\ge\log2\) and \(\lambda>\gamma\). The \(u_0\) term of (3) is at least \((t-1)^k/u_0\). Choose \(R>1\) with \(Rt<2\). In \(\widehat G_B\) write \(u=u_0 n\) and sum over \(n\) by inserting \(R^{\Omega(n)-(r+1-k)}\). The remaining Euler sum is bounded uniformly because
\[
 \prod_{p\in B}\left(1+(1+1/t)\frac{Rt}{p-Rt}\right)\ll_{t,R}1.
\]
Hence \(\widehat G_B(q)/\widehat F_B(q)\ll C_{t,R}^{k} R^{-r}\), exponentially small in \(r\). Also \(\widehat F_B(1)\ge1\).

In larger blocks only \(q=1\) is needed for low frequencies. Averaging \(S_B\) over a complete period gives \(\prod_{p\in B}(1-1/p)\gg1\). Thus \(\widehat H_B(1)\gg1\), while \(\widehat G_B(1)\le (\sum_{p\in B}1/p)^{r+1}/(r+1)!\). Summing all the relative errors \(\widehat G_B(q_B)/\widehat H_B(q_B)\) gives at most \(1/4\) for large \(N\) if \(\chi\) is sufficiently small. Indeed \(r_B\) grows geometrically from \(\lfloor\chi^{-\lambda}\rfloor\) as the block scales decrease.

By coprimality, every reduced frequency in the product splits uniquely into block frequencies with denominators \(q_B\), \(q=\prod_B q_B\). Equations (2) and (3) now give \(\widehat T(q)\ge0\) for \(q\le\exp(L^\gamma)\) and
\[
 \widehat T(1)\ge\tfrac12\prod_B \widehat H_B(1)\gg L^{-C}.
\]
Unsupported denominators have coefficient zero.

## High frequencies and the pair count

In a small block, for arbitrary supported \(q\) both coefficients of \(F_B,G_B\) in absolute value are \(\ll t^{\Omega(u_0)}(1+1/t)^{\omega(u_0)}/u_0\), by summing over all extra factors \(n\) as above without the height constraint. In a large block they are \(\ll 1/q\) for squarefree \(q\), zero otherwise, by summing \(1/a\) over squarefree multiples of \(q\). Thus on \(q>\exp(L^\gamma)\)
\[
 |\widehat T(q)|\le \exp(O(\log L+\omega(q))) q^{-1/2+\log_2 t}
 \ll q^{-1/2+h}.
\]
All denominators involved are at most \(\exp(2\sum_B(r_B+1)D_B)\le\exp(C_\lambda\chi^{1-\lambda}L)\). Decrease \(\chi\) so that this is at most \(N^{a_0}\). By (1) the total absolute high-frequency contribution to \(\mathbb E_{x,y}T(y-x)=\sum_q\widehat T(q)E_q\) is \(O(\exp(-h L^\gamma))\).

Therefore \(\mathbb E_{x,y}\prod_B S_B(y-x)\gg L^{-C}\). The product vanishes on the diagonal. Its positive entries are bounded by
\[
 \exp\left(O_t\left(\sum_{D_B\le 2L^\gamma} r_B D_B\right)\right)
 \le\exp(O_{t,\lambda}(L^{\lambda+\gamma(1-\lambda)}))=N^{o(1)} .
\]
There are \(M^2 N^{-o(1)}\) contributing positive differences counted with multiplicity. Each has the form \(w^2m\), with \(w\) the product of the unique small-block \(v\)'s, \(w=N^{o(1)}\), and \(m\) free of primes through \(z\).

The fraction of distinct-endpoint pairs with \(p^2\mid y-x\) for some \(p>z\) is \(O(\sum_{p>z}p^{-2s})\ll z^{1-2s}\) by the progression bound (primes above \(\sqrt N\) cannot occur). For any fixed \(\epsilon>0\), pairs with \(0<y-x\le N^{1-\epsilon}\) cost \(O(N^{-s\epsilon})\). Discard both exceptions, taking \(\epsilon\to0\) sufficiently slowly. The retained \(m\) is squarefree and \(N^{1-o(1)}\). If there are private lists, the fraction with a listed \(p>z\) dividing the difference is at most \(O(\max_x |P_x|\,z^{-(2s-1)})\), by conditioning on the list owner and splitting into classes modulo \(p^2\), or counting shifts if \(p>\sqrt N\).

## Return to an upper peak

Maximize \(|A\cap J|/l^s\) over all square-step progressions with \(l\le N\). The maximum is \(\ge N^{b-s-o(1)}\). Since \(|A\cap J|\le D(l)\le N^{o(1)} l^b\), the maximizing length is \(n=N^{1-o(1)}\), with \(M N^{-o(1)}\) points. Its two extreme positions are occupied (otherwise shorten), so its square step \(j^2\le (N-1)/(n-1)=N^{o(1)}\). In divided coordinates the cap holds by maximality and the count is \(\ge n^s\). Apply the result at length \(n\), and put \(c=\chi/2\) to cover the scale change and private-list budget. Returning to the initial coordinates only multiplies \(w\) by \(j\). Pigeonhole over the subpower choices of \(w\) and residue modulo \(w^2\). Each fixed difference occurs at most \(M\) times.

The sieve leaves a positive, bounded number of large primes in the squarefree part. In fact this count conclusion deliberately retains \(m=N^{1-o(1)}\). It provides no passage from such parts to \(m=1\), and does not prove or disprove convergence.
