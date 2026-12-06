# Necessary diagonal cost of joint square kernels

A single joint convolution kernel can assign nonmultiplicative, signed weights to simultaneous square residues. This note measures how small its diagonal can be if its Fourier transform is confined to a sector. The calculation concerns the sector method of [infinite-precision shared tests](shared-sector-tests-beyond-the-interval.md). It does not give an upper or lower bound of the same size for independent sets. For interval squares the failure of nonnegative trigonometric polynomials to yield a power saving is already known, with a stronger quantitative bound from [Theorem 1.3 of The optimal van der Corput property for squares](https://arxiv.org/pdf/2610.07765). We work on the individual CRT product and its powers.

Let \(p_1,\ldots,p_k\) be distinct primes \(3\bmod4,\ k\ge1,\ P=\prod p_i\). On the additive group modulo \(P\), let \(\mu\) be any real signed mass of total 1 supported on square residues, including zero. Assume all its Fourier coefficients lie in \(\{z:|\arg z|\le\Theta\}\cup\{0\}\), where \(0\le\Theta\le\pi/2\). Its mean-one convolution kernel has diagonal \(P\mu(0)\). Put
\[
                B=\prod_{i=1}^k\min(1,k/\sqrt{p_i}).
\]
Then
\[
 \begin{split}
 \mu(0)&\ge \exp(-O_\Theta(k))B &&(\Theta<\pi/2),\\
 \mu(0)&\ge \frac{\exp(-O(k))B}{1+\sum_i\sqrt{p_i}}
                                      &&(\Theta=\pi/2).
 \end{split}                                                               \tag{1}
\]
For each fixed \(0<\Theta<\pi/2\) the first bound is sharp up to \(\exp(O_\Theta(k))\) by a product kernel. At the endpoint the lower bound also holds for symmetric mass supported on squares **or their negatives**, with nonnegative Fourier transform. Indeed the two supports intersect only at zero in this group. Fold the negative part of the support onto the square part by reflection, keeping zero unchanged. This preserves the real parts of Fourier coefficients. Here the negative part refers to the negative-square locations, irrespective of coefficient signs.

## A sector constraint on tie moments

Write \(X_i(z)=\mathbf1_{p_i\mid z}\), \(m_S=\int\prod_{i\in S}X_i\,d\mu\). All masses \(m_S\) are nonnegative because the indicator of a subgroup is an average of characters. In particular \(m_\varnothing=1\), and \(m_{[k]}=\mu(0)\).

At prime \(p_i\), an additive character averaged uniformly over either nonzero quadratic class of frequencies takes value 1 at 0 and \((-1\pm i\sqrt{p_i})/(p_i-1)\) on every nonzero square. This follows by the prime Gauss sum. The convex hull of these two values and 1 contains
\[
                        z_i=\frac{it_i}{1+it_i}\quad
                        (0<t_i\le 1/\sqrt{p_i}).
\]
Indeed the boundary lines have \(|\Im z|=(1-\Re z)/\sqrt{p_i}\) and the left edge is at real part \(-1/(p_i-1)\). There is thus a mixture of characters giving \((X_i+it_i)/(1+it_i)\) on the support. Taking independent mixtures on \(S\) and trivial characters elsewhere shows that
\[
      \left(\prod_{i\in S}(1+it_i)\right)^{-1}(H_S+iJ_S)
          \quad\text{lies in the sector},\qquad
      H_S+iJ_S=\int\prod_{i\in S}(X_i+it_i)\,d\mu .                       \tag{2}
\]
No positivity of the original mass was needed.

## A fixed angle below the endpoint

Take \(t_i=c_\Theta/(k+\sqrt{p_i})\) with \(0<c_\Theta<\min(1,\pi/2-\Theta)\), and \(\Phi=\Theta+c_\Theta\). The argument of the prefactor removed in (2) has absolute value at most \(c_\Theta\). Hence \(H_S\ge0,\ H_S\ge\cot\Phi\,|J_S|\).

In the commutative algebra with \(\zeta_i^2=0\), encode arrays by \(m=\sum_S m_S\prod_{i\in S}\zeta_i\), likewise \(H,J\), and put \(v=\sum_i t_i\zeta_i\). Equation (2) gives
\[
                   H+iJ=m\exp(iv),\quad m=H\sec v,\quad J=H\tan v .
\]
The Taylor coefficients of \(\sec x\) in even orders and of \(\tan x\) in odd orders are at least \(2^{-j}\) at order \(j\). Indeed their sum \(f\) satisfies \(f'=(1+f^2)/2,\ f(0)=1\), giving this bound by coefficient induction. Because \(H_\varnothing=1\), for even \(k\) use the constant term of \(H\) in \(m=H\sec v\). For odd \(k\) use \(m_{[k]}\ge H_{[k]}\ge \cot\Phi\,J_{[k]}\) and the constant term of \(H\) in \(J=H\tan v\). Either way
\[
                      m_{[k]}\ge \min(1,\cot\Phi) 2^{-k} k!\prod_i t_i .
\]
Use \(k!\ge(k/e)^k\) and \(k/(k+\sqrt{p_i})\ge\frac12\min(1,k/\sqrt{p_i})\) to get (1).

For sharpness allocate angle \(\Theta/k\) to each prime in the [one-prime sector construction](sector-bounds-for-mixed-square-difference-moduli.md). The tied mass there after normalization is
\[
          \frac{1+\tan(\Theta/k)/\sqrt p}{1+\sqrt p\tan(\Theta/k)}
                \le C_\Theta\min(1,k/\sqrt p).
\]
Multiplying the probability kernels gives a Fourier sector of half-angle at most \(\Theta\).

## Real-part positivity alone

Take \(t_i=1/(200(k+\sqrt{p_i}))\) and \(v_S=\tan(\sum_{i\in S}\arctan t_i)\in[0,1/100]\). We now only know \(H_S+v_S J_S\ge0\). Define
\[
     M_j=\binom{k}{j}^{-1}\sum_{|S|=j}\frac{m_S}{j!\prod_{i\in S}t_i},
                   \quad M_j=0\ (j<0),\qquad G_j=M_j+M_{j-1}.
\]
Since \(m_S\ge0\), dropping the negative odd contributions and replacing the positive odd prefactors by \(\kappa=1/100\) gives, after division and averaging over subsets of size \(j\),
\[
 L_j=\sum_{r\ge0}\frac{(-1)^r M_{j-2r}}{(2r)!}
               +\kappa\sum_{r\ge0}\frac{M_{j-4r-1}}{(4r+1)!}\ge0.
\]
For a term of degree difference \(l\), the sum over smaller subsets after normalization gives \(M_{j-l}/l!\) by counting their supersets. All sums here stop when the subscript becomes negative.

For \(j\ge2\) add \((1-\kappa)L_{j-1}\) to \(L_j\). The leading two coefficients are 1. Those at differences 2 and 3 are respectively \(-1/2+(1-\kappa)\kappa\) and \(-(1-\kappa)/2\), both at most \(-.49\). Bounding positive tail coefficients separately at differences \(2r,2r+1\) gives
\[
               G_j\ge .49G_{j-2}-
                     \sum_{r\ge2}\frac{1+.02r}{(2r)!} G_{j-2r}.
\]
Indeed the shifted odd term at difference \(2r\) costs at most \(\kappa/(2r-1)!\), and at \(2r+1\) the unshifted odd term costs at most \(\kappa/(2r+1)!\). The numerical tail \(\sum_{r\ge2}(1+.02r)4^{r-1}/(2r)!<.21\), by the first term and the ratio bound \(<.14\) for successive terms. Thus induction gives \(G_j\ge G_{j-2}/4\), and \(G_k\ge2^{-k}\) since \(G_0,G_1\ge1\).

For each \(i\), \(m_{[k]}\ge m_{[k]\setminus\{i\}}/p_i\). To see this average characters to tie every other coordinate, and average all frequencies in coordinate \(i\). The zero frequency alone contributes the indicated lower bound, and the other real parts are nonnegative. Hence
\[
                   G_k\le (1+\sum_i p_i t_i) M_k.
\]
This proves the endpoint version of (1).

## Iteration in depth

Let the initial group instead have modulus \(P^{2h}\), \(h\ge1\), with support on squares. Push forward onto the prime first digits, whose transform stays in the same sector. On the support, simultaneous first-digit ties imply \(P^2\mid z\). The total mass of that subgroup is at least the lower bound \(b_*\) from (1). Restrict and renormalize, then divide the subgroup by \(P^2\). The Fourier coefficients before renormalization are averages of the original ones, by character extension and subgroup projection. The support is square modulo \(P^{2h-2}\). Inductively \(\mu(0)\ge b_*^h\). At the endpoint one may fold symmetric support on squares and their negatives first, since at these primes the two possibilities for a nonzero residue cannot occur together, even at higher precision.

For example if \(p_i\le C k^2\) for all \(i\) with fixed \(C\), both versions give \(\mu(0)\ge\exp(-O_C(kh))\), allowing dependence on the angle. The diagonal of the kernel of mean 1 on this group is consequently at least
\[
                  P^{2h}\exp(-O_C(kh))=(P^{2h})^{1-O_C(1/\log(2k))}
\]
by distinctness of the primes. Even general signed joint kernels in this class cannot provide a diagonal bound with fixed exponent strictly below 1 uniformly in these lists. Avoidance by an actual set has stronger constraints than positivity of a convolution kernel. The result does not preclude using these extra constraints to address the interval exponent.
