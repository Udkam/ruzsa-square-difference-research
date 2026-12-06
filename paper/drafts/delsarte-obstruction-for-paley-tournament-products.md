# A Delsarte bound with exponent approaching one on products of Paley tournaments

Let \(G=\prod_{i=1}^d\mathbb F_{p_i}\) for distinct primes \(p_i\equiv3\bmod4\), let \(P=\max_i p_i\), and suppose \(d\ge2\). A difference \(x\in G\) is mixed if its nonzero coordinates include both a square and a nonsquare. A separated code is a set in \(G\) whose distinct points have mixed differences. This is the common-modulus instance of [separation by prime cylinders](weighted-taylor-bound-for-prime-cylinders.md).

Along a sequence of such groups with all \(p_i>P/2\) and \(P\to\infty\), the Delsarte linear-programming upper bound for the maximum size of a separated code is at least
\[
                              |G|^{1-o(1)}.                              \tag{1}
\]
This applies even to dual bounds allowing the kernel to be negative on mixed differences. It gives no separated code of comparable size.

## The relaxation

Write \(\widehat f\) for the Fourier transform with normalized counting measure. Consider real even functions \(f\) with \(f(0)>0,\ f\ge0,\ \widehat f\ge0\), vanishing at every nonzero difference that is not mixed. Maximize \(\sum_x f(x)/f(0)\). This bounds code size above since the unnormalized difference-count function of a code is feasible and has objective equal to its size.

In particular any real even kernel \(K\) with nonnegative Fourier coefficients, \(\widehat K(0)>0\), and \(K(x)\le0\) at mixed differences must satisfy
\[
         \frac{K(0)}{\widehat K(0)}
                    \ge\frac{\sum_x f(x)}{f(0)}
\]
for every feasible \(f\), by applying Parseval to \(\sum_x K(x) f(x)\). No duality theorem is needed to obtain this obstruction.

## A feasible function

Use \(\chi_i\) for the quadratic character extended by zero. Put \(I_i=\mathbf1_{x_i\ne0}\), \(\delta_T=\prod_{i\in T}(1-I_i)\), and \(p_T=\prod_{i\in T}p_i\). Define
\[
 f(x)=D\mathbf1_{x=0}+
       \sum_{|T|\le d-2} b_{|T|}\delta_T
         \sum_{\substack{i<j\\ i,j\notin T}}
                   (I_i I_j-\chi_i(x_i)\chi_j(x_j)).
                                                                    \tag{2}
\]
Take \(b_0=1\) and
\[
      \frac{b_l}{b_{l-1}}=\frac{16\sqrt{P(l+1)}}{d-l-1}
                         \qquad(1\le l\le d-2),
       \qquad D=10d^2P^2 b_{d-2}.
\]
For other indices use \(b_l=0\). Each bracket in (2) is twice the indicator that the two positions give opposite nonzero signs. Thus \(f\) is even, has the required sign and support, and \(f(0)=D\).

Fix a frequency with set of nonzero positions \(R\). At a nonzero frequency on a prime, the transforms of \(1-I_i,I_i,\chi_i\) are respectively \(1/p_i,-1/p_i,\mathrm i e_i/\sqrt{p_i}\) with \(e_i=\pm1\). This last identity follows by oddness and the character autocorrelation sum \(-1\) at a nonzero shift. At zero frequency these transforms are \(1/p_i,1-1/p_i,0\).

Group the nondiagonal terms in (2) by \(U=T\setminus R\), and write \(V=[d]\setminus(R\cup U)\), \(l=|R\cup U|\), \(v=d-l\), \(t=|R|\), \(w_i=1-1/p_i\). Multiplied by \(p_{R\cup U}\), the contribution of this group is exactly
\[
       b_l\sum_{i<j,\ i,j\in V}w_iw_j
        -b_{l-1}\,t\sum_{j\in V}w_j
        +b_{l-2}\left(\binom t2+
                     \sum_{i<j,\ i,j\in R} e_i e_j\sqrt{p_i p_j}\right).
                                                                    \tag{3}
\]
Indeed only zero, one or two positions of \(R\) can be absent from \(T\), as each omitted position needs to occur in the bracket. The positive sign of the last character sum uses the imaginary Fourier coefficients at both positions. Squaring \(\sum_{i\in R}e_i\sqrt{p_i}\) bounds that sum below by \(-Pt/2\). This loss is linear in \(t\).

For \(v\ge2\), (3) is at least
\[
           b_l v(v-1)/8-b_{l-1}lv-b_{l-2}P l/2\ \ge0 .
\]
Relative to the positive term, the first error costs at most \(l/(2\sqrt{P(l+1)})\le1/2\), since \(l\le d\le P\). The second costs at most \(4l/(16^2\sqrt{l(l+1)})\le1/64\) when present.

There are at most \(d\) choices of \(U\) with \(v=1\), and one with \(v=0\). Now measure the contributions in units \(1/|G|\), multiplying (3) by \(p_V\). Each group with \(v=1\) costs at most \(P(d b_{d-2}+P d b_{d-3}/2)\) in possible negativity, and \(v=0\) costs at most \(P d b_{d-2}/2\). Since \(b_{d-3}\le b_{d-2}\), including the convention when \(d=2\), all these terms are covered by \(D\). This proves \(\widehat f\ge0\) everywhere.

## Size and limitations

Keeping just \(T=\varnothing\) gives \(\widehat f(0)\ge\frac14\binom d2\). On the other hand
\[
          b_{d-2}=(16\sqrt P)^{d-2}
                      \frac{\sqrt{(d-1)!}}{(d-2)!},
       \qquad \log D=\tfrac d2\log(P/d)+O(d+\log P).
\]
There are arbitrarily large dyadic intervals \((X/2,X]\) with at least \(X/(\log X)^2\) primes \(3\bmod4\). Otherwise their reciprocal total would converge, contrary to the Euler-product difference of \(\log\zeta(u)\) and \(\log L(u,\chi_4)\) as \(u\downarrow1\). Take all such primes in these intervals. Then \(\log |G|=d\log P+O(d)\), while \(\log D=o(d\log P)\). The objective is at least \(|G|\binom d2/(4D)\), proving (1).

The construction depends only on the number of tied coordinates and the presence and frequency of mixed signs. It satisfies the pair-distribution constraints of the relaxation. It need not be the autocorrelation of any nonnegative function on \(G\). An ordinary separation bound with exponent bounded away from 1 on these groups would have to use information beyond translation-invariant two-point positivity, sign and support alone. The construction has no implication for the existence of the integer growth exponent.
