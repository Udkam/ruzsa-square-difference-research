# A divisor mean and the variation threshold for square-distance maps

Let \(I_n=\{0,\ldots,n-1\}\), and let \(G_n\) join points at positive square distance. There is an absolute \(A>0\) such that, for all sufficiently large \(n\), every injective map \(f:I_n\to\mathbb Z\) preserving all square distances and satisfying
\[
       \sum_{x=0}^{n-2}|f(x+1)-f(x)|\le \frac{n^2}{(\log(2n))^A}
\]
has the form \(f(x)=a+vx\), with \(|v|\) a nonzero square. Here preserving square distances means sending every edge to an edge. The proof uses the interval estimate \(|\partial S|\ge c_0\sqrt n\min(|S|,n-|S|)\) from the [square-graph rigidity note](square-graph-rigidity.md).

## A uniform divisor sum

Fix \(b\ge2\). For every integer \(X\ge2\) and integer \(a\) with \(|a|\le X^b\), there are constants \(C_b,B_b>0\), depending only on \(b\), such that
\[
 \sum_{\substack{1\le u\le X\\u^2-a\ne0}}\tau(|u^2-a|)
       \le C_b X(\log(2X))^{B_b}.                                    \tag{1}
\]
Both signs of \(a\) are allowed. In particular the same estimate counts \(\tau(|a+u^2|)\) by replacing \(a\) with \(-a\) and excluding any zero term.

Write \(m=|u^2-a|\) for a nonzero term, so \(1\le m\le2X^b\le X^h\) with \(h=\lceil b\rceil+1\). The prime factors of \(m\) greater than \(X\), counted with multiplicity, number at most \(h\). Their product contributes a factor at most \(2^h\) to \(\tau(m)\). List the remaining prime factors with multiplicity and group them consecutively, starting a new group whenever multiplying by the next prime would exceed \(X\). All group products \(d_i\) are at most \(X\). Two consecutive completed group products multiply to more than \(X\), since even the first prime in the second group would have overflowed the first. If there were \(2h\) groups, pairing them disjointly would give a product larger than \(X^h\). Thus there are fewer than \(2h\) groups. By submultiplicativity of \(\tau\),
\[
 \tau(m)\le 2^h\sum_{\substack{d\mid m\\d\le X}}\tau(d)^{2h}.
\]
Indeed the product of the group divisor counts is at most the largest one raised to \(2h\), and the term \(d=1\) covers the empty list. For \(b=5\) this proves the bound for every \(m\le 2X^5\) with exponent \(12\).

Put \(\rho_a(d)=|\{w\bmod d:w^2\equiv a\bmod d\}|\). For \(d\le X\) at most \(2X\rho_a(d)/d\) integers \(1\le u\le X\) lie in these classes. Summing the last display and then enlarging the congruence counts to include possible zero terms bounds the left side of (1) by
\[
 2^{h+1}X\sum_{d\le X}\frac{\tau(d)^{2h}\rho_a(d)}{d}.
\]
For every prime \(p\) and \(e\ge1\),
\[
       \rho_a(p^e)/p^e\ \le\ 4p^{-\lceil e/2\rceil}.
\]
If \(p^e\mid a\), there are exactly \(p^{\lfloor e/2\rfloor}\) roots. Otherwise the valuation of \(a\) must be \(2s<e\) for any roots to exist. Dividing a root by \(p^s\) gives a unit root modulo \(p^{e-2s}\) and then at most \(p^s\) lifts for each such root. Unit roots number at most two for odd \(p\) and at most four for \(p=2\). Indeed, dividing by a fixed unit root reduces the count to \(z^2=1\); the factors \(z-1,z+1\) are coprime at odd \(p\), while at \(2\) their smaller valuation is one for odd \(z\) (the moduli \(2,4\) follow directly).

The Chinese remainder theorem makes \(\rho_a\) multiplicative. The sum over \(d\) is therefore bounded by
\[
 \prod_{p\le X}\left(1+4\sum_{e\ge1}(e+1)^{2h}p^{-\lceil e/2\rceil}\right)
 \le \prod_{p\le X}(1+C_h/p)\ll_h(\log(2X))^{B_b}.
\]
For the last inequality one may take \(s=1+1/\log X\), use \(\sum_{p\le X}1/p\le \mathrm e\log\zeta(s)\) and \(\zeta(s)\le1+1/(s-1)\). This proves (1) uniformly in the discriminant, including \(a=0\).

## Counting neighbors and controlling short increments

Write \(h_x=f(x+1)-f(x)\) on \(I_{n-1}\). Each \(h_x\) is a signed nonzero square. For fixed \(x\), a square-distance neighbor \(y\), and a specified different label \(h_y=c\), both \(f(y)-f(x)\) and \(f(y+1)-f(x+1)\) are signed squares, and their difference is \(c-h_x\). When the two signs coincide, factoring a nonzero difference of two squares gives \(O(\tau(|c-h_x|))\) possibilities. Opposite signs require a sum of two squares of size \(|c-h_x|\), with at most \(4\tau(|c-h_x|)\) ordered integral representations. Each first signed square specifies at most one \(y\), by injectivity. Thus when \(|h_x|\le X^b\), the number of neighbors carrying any different label among \(\{\pm u^2:1\le u\le X\}\) is at most \(K_b X(\log(2X))^{B_b}\), by (1) applied twice. The excluded zero terms correspond precisely to a label equal to \(h_x\). [Jacobi's two-square formula](https://dlmf.nist.gov/27.13)

Here is a local version of the variation conclusion. Suppose the image has diameter at most \(n^M\), where \(M\) is fixed. Given \(0<\eta<1/2\), choose \(b\ge\max(2,M/\eta)\). For any integer \(n^\eta\le X\le\sqrt n\), set \(L_X=K_bX(\log(2n))^{B_b}\). Whenever \(L_X<c_0\sqrt{n-1}/2\), either \(f\) is affine with signed square slope, or
\[
     |\{x:|h_x|\le X^2\}|
      \ \le\ \frac{L_X}{c_0\sqrt{n-1}}\,(n-1).                     \tag{2}
\]
In fact \(|h_x|\le X^b\) for every \(x\). Put \(H=\{x:|h_x|>X^2\}\). If \(H\) is empty and at least two labels occur, choose a nonempty label class of size at most \((n-1)/2\). Its boundary is at most \(L_X\) times its size, contradicting the edge expansion of \(G_{n-1}\). Hence \(f\) is affine in this case. If \(H\) is nonempty, each \(x\in H\) has at most \(L_X\) neighbors outside it. Expansion rules out \(0<|H|\le(n-1)/2\). For the remaining case apply expansion to its complement to obtain (2), including an empty complement. In particular, a nonaffine map of fixed polynomial image diameter has at most \(n^{1-\epsilon/2+o(1)}\) increments of size at most \(n^{1-\epsilon}\), for every fixed \(0<\epsilon<1\), by taking \(X=\lfloor n^{(1-\epsilon)/2}\rfloor\).

Finally assume the stated variation bound. Use (1) with \(b=5\) and take \(X=\lfloor\sqrt n/(\log(2n))^{B_5+1}\rfloor\). For large \(n\) all labels have magnitude at most \(n^2\le X^5\), and \(L_X=o(\sqrt n)\). Take \(A=2B_5+4\). The variation estimate yields \(|H|\le V(f)/X^2=O(n/(\log(2n))^2)<(n-1)/2\). The preceding boundary argument forces \(H\) to be empty and all labels to be equal. Summing those increments gives the asserted formula.
