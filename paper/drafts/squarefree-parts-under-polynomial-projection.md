# Squarefree parts of gaps under polynomial projections

This bounds a proposed use of [square-part compression](square-parts-of-gaps-above-square-root-density.md). One might first embed a large portion of several peak alphabets in a wider interval, obtaining a square-difference-free image, then pay for the extra width by finding many differences with small squarefree parts. The next result rules this out for a broad class of fixed-degree projections. It does not require square avoidance of the image.

## Hypotheses and conclusion

Fix positive integers \(k,d\) and constants \(C,\xi>0\). Take \(X=\prod_{i=1}^k N_i\to\infty\), with each \(N_i\ge X^\xi\). Let \(A_i\subset[0,N_i)\cap\mathbb Z\) have uniform measure \(\mu_i\). Suppose for a fixed \(1/2<s\le1\) that each \(\mu_i\) gives every arithmetic progression of positive square step and length \(l\le N_i\) mass at most \(X^{o(1)}(l/N_i)^s\). This includes legal alphabets of size \(N_i^{b-o(1)}\) if \(b=\limsup\log_N D(N)>1/2\) and \(s\le b\). Indeed division by a square step preserves legality, and \(D(l)\le N_i^{o(1)}l^b\) uniformly up to \(N_i\).

Let \(P(\mathbf x)=\sum_\nu c_\nu\mathbf x^\nu\) be an integer polynomial of degree at most \(d\) in each variable. The gcd of its nonconstant coefficients is 1. Set
\[
 H=\max_{\nu\ne0}|c_\nu|\prod_i N_i^{\nu_i},\qquad H\le X^C .
\]
The constant coefficient is unrestricted. Take any image subset \(Y\subset P(\prod_i A_i)\) with
\[
 |Y|\ge X^{-o(1)}\prod_i |A_i|,\qquad |Y|\ge H^{1/2+\delta}
\]
for fixed \(\delta>0\). No injectivity beyond this size condition is necessary. For each fixed \(\epsilon>0\), there is \(c>0\) such that for all sufficiently large \(X\)
\[
 \#\{y,y'\in Y:\ y\ne y',\ \operatorname{sf}(|y-y'|)\le H X^{-\epsilon}\}
                     \le |Y|^2 X^{-c}.                                  \tag{1}
\]
Here \(\operatorname{sf}\) is the squarefree part. Also the actual diameter of \(Y\) is between \(H X^{-o(1)}\) and \(O_{k,d}(H)\). Thus using the actual diameter in place of \(H\) in (1) changes none of the power-saving conclusions.

## Uniformity modulo large integers and in short real intervals

Let \(\mu=\bigotimes_i\mu_i\). For every fixed \(a>0,\ C'>0\), both kinds of events
\[
 P(\mathbf x)\equiv z\bmod h\quad(X^a\le h\le X^{C'}),\qquad
 |P(\mathbf x)-z|\le H X^{-a}
\]
have \(\mu\)-probability at most \(X^{-c'}\) for some \(c'>0\), uniformly in the center (integral in the first case).

For an event of probability \(\rho\), sample independently \(d+1\) points of each coordinate law, with replacement. The chance their entire rectangular grid lies in the event is at least \(\rho^{(d+1)^k}\). Indeed, replicate one coordinate at a time, conditioning on the other coordinates including the samples already replicated. The new probability is the expectation of the old conditional probability raised to \(d+1\). Apply Jensen at each stage.

In the modular case let \(\Delta_i\) be the Vandermonde determinant of the \(i\)-th coordinate sample, and \(\Delta=\prod_i\Delta_i\). By multiplying the grid evaluation array of \(P-z\) successively by the adjugate Vandermonde matrices, \(h\) divides \(\Delta\) times each coefficient. This holds even for repeated samples. Primitivity implies \(h\mid\Delta\). Consequently one of the \(J=k\binom{d+1}{2}\) coordinate differences must have gcd with \(h\) at least \(h^{1/J}\), since \(h\) divides the product of these gcds. For a prescribed divisor \(v\mid h\), the probability of divisibility of one difference is
\[
 \ll X^{o(1)}(v^{1-2s}+N_i^{-s}).
\]
When \(v\le\sqrt{N_i}\), split a residue into \(v\) classes modulo \(v^2\). For larger \(v\) use the length-one cap and count at most \(N_i/v+1\) positions, using \(N_i^{1-s}/v\le v^{1-2s}\). Sum over the \(X^{o(1)}\) divisors of \(h\) above the threshold. As \(s>1/2\) and \(N_i\ge X^\xi\), the grid event has power-small probability.

In the real case use normalized coordinates \(x_i/N_i\). Choose \(0<\lambda<\min(\xi,a/(kd))\). The interval cap shows that the chance any two samples in the same coordinate have normalized distance below \(X^{-\lambda}\) is power-small. Otherwise every one-variable Lagrange basis polynomial at these nodes has coefficients \(O_d(X^{d\lambda})\). If all grid values of \(P-z\) have magnitude at most \(H X^{-a}\), tensor interpolation bounds every normalized coefficient by \(O_{k,d}(H X^{kd\lambda-a})\). This contradicts the definition of \(H\). The grid probability lower bound now proves both assertions.

For either event, counting one preimage per point of \(Y\) transfers the power saving to its uniform probability, with at most \(X^{o(1)}\) loss. This already gives the diameter assertion, using the coefficient sum for its upper bound.

## Removing the largest square divisor

For a nonzero integer \(e\) denote by \(w(e)^2\) its largest square divisor. Translate \(Y\) into an interval of length \(O_{k,d}(H)\). Since \(H\ge X^\xi\), the square-part theorem cited above applies with a fixed exponent greater than \(1/2\). For any fixed \(a>0\), it gives integers \(j_y\ll_{k,d}\sqrt H\) such that
\[
 w(y'-y)/\gcd(w(y'-y),j_y)\le X^a
\]
on all but a power-small fraction of distinct pairs. Here one may use an arbitrarily small fixed exponent in that theorem because \(H\le X^C\). If \(w(y'-y)>X^{2a}\), a divisor \(v>X^a\) of \(j_y\) has \(v^2\mid y'-y\). For each \(y\), use the modular bound at \(v^2\) and sum over the subpower number of divisors. Thus \(w(y'-y)\le X^{2a}\) except on a power-small fraction. The real estimate also gives \(|y-y'|>H X^{-a}\) with the same type of exception. Taking \(5a<\epsilon\) proves (1).

## Common factors, rational functions and limitations

For an output of the form \(gP+c\) with \(0<|g|\le X^{O(1)}\), apply the theorem to the primitive image before scaling. For \(r=\operatorname{sf}(|g|)\), the new squarefree part of a gap \(e\) equals \(r\operatorname{sf}(|e|)/\gcd(r,\operatorname{sf}(|e|))^2\). Uniformity modulo divisors of \(r\) shows that the gcd is \(\le X^a\) except on a power-small fraction, for every fixed \(a>0\). Hence the same conclusion holds with threshold \(rH X^{-\epsilon}\). Any saving of a power through a global square multiplier just undoes the width introduced by that multiplier.

There is a separate obstacle for rational maps \(P/Q\) of bounded degree with integer coefficients of magnitude \(X^{O(1)}\), coprime in \(\mathbb Q[\mathbf x]\), with \(Q\) nonconstant. Only a power-small fraction of the input grid gives a defined integer value. Choose a variable appearing in \(Q\) and freeze the others. Its leading coefficient for \(Q\) and the resultant of \(P,Q\) in that variable are nonzero polynomials of bounded degree in the other variables. Their vanishing costs a power-small fraction, by the length-one cap and induction counting roots in one variable at a time. On the other fibers \(Q(\mathbf x)\) divides the nonzero specialized resultant if the value is integral, by the integral polynomial Bézout identity for the resultant. That resultant has polynomial size, hence at most \(X^{o(1)}\) signed divisors. Each determines at most a bounded number of values in the chosen coordinate. The length-one cap again gives a power saving. No estimate for a large common denominator beyond the polynomial coefficient regime follows from this argument.

For (1) the square-root margin is needed only when invoking the square-part theorem. The real and modular estimates alone do not bound the union over all possible large square divisors. If some \(N_i=X^{o(1)}\), a coordinate may have a large atom in power terms, and a polynomial may be primitive solely through that coordinate. One can freeze such coordinates, but must then check the primitive normalization, actual degree and width, and image density on the resulting fibers. The proof also gives no uniform saving as the degree or dimension grows. It does not decide convergence of the Ruzsa exponent.
