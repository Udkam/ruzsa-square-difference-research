# Arbitrarily long finite reach in approximate capacity multiplication

Let \(D(n)\) be the genuine square-difference-free capacity of \([0,n)\cap\mathbb Z\). A potential route to the limit of \(\log D(n)/\log n\) is approximate multiplication of two capacities, measuring the loss against the logarithm of the **smaller** input. The natural question is how far one would have to make this estimate uniform. A preassigned finite reach of any size, with a vanishing relative loss, is insufficient on its own. The counterexample below uses only genuine square-difference-free sets and can preserve any prescribed finite part of the original problem.

## An oscillating family with arbitrary prescribed reach

Fix an arbitrary finite-valued, nondecreasing \(\Phi:\mathbb N\to\mathbb N\) with \(\Phi(x)\ge x\). Assume that \(D\) has a uniform amplification exponent \(\lambda\), so that \(D(y)\gg(y/x)^\lambda D(x)\) for all integers \(1\le x\le y\). This follows from [the uniform interval construction](nested-interval-amplification.md), by monotonicity to pass to real scale ratios. Fix \(0<\gamma<a<b<\lambda\). Then there is a hereditary family of genuine integer square-difference-free sets with interval capacity \(C(n)\) having the following properties.

1. The family is closed under translations, reflection and integer nonzero square dilations. It can include every genuine legal configuration of at most any prescribed finite number of points. In particular it can have \(C(n)=D(n)\) on any prescribed finite initial interval of widths.
2. Uniformly for all integers \(1\le x\le y\), \(C(y)\gg(y/x)^\gamma C(x)\). The lower and upper exponents of \(C\) are \(a,b\).
3. Uniformly for all integers \(x\le y\le\Phi(x)\),
\[
 \left|\log C(xy)-\log C(x)-\log C(y)\right|=o(\log x)
 \qquad (x\to\infty).                                       \tag{1}
\]

For a proof, define a continuous logarithmic profile
\[
 f(x)=\exp\bigl((\log x)g(\log\log x)\bigr)\quad(x>1),\qquad f(1)=1.
\]
Choose \(g\) as follows. Set \(H(t)=\log\log\Phi(\lceil\exp(e^t)\rceil)\) for all sufficiently large \(t\), and choose an increasing sequence \(t_j\) with
\[
 t_{j+1}\ge\max(t_j+1,H(t_j)+2).
\]
Let \(A(t_0)=0\), let its increase on \([t_j,t_{j+1}]\) be \(\eta/(j+1)\), and interpolate linearly. Extend \(A=0\) to the left. Put \(g(t)=(a+b)/2+(b-a)\sin A(t)/2\), with \(\eta>0\) a small fixed constant. The phase \(A\) is continuous with unbounded range, so \(g\) attains both \(a\) and \(b\) at arbitrarily large arguments. On \([t_j,\infty)\) its Lipschitz constant is \(O(1/(j+1))\). For almost every \(z>0\), the derivative of \(\log f(e^z)=zg(\log z)\) with respect to \(z\) is \(g(\log z)+g'(\log z)\). Choosing \(\eta\) small keeps it in \([\gamma,\lambda]\).

Write \(q=\log x\), \(p=\log y\), \(t=\log q\), \(s=\log p\) and \(r=\log(p+q)\), with \(x\le y\le\Phi(x)\). If \(t\in[t_j,t_{j+1}]\), then \(t\le s\le r\le H(t)+\log 2\le t_{j+2}\). The oscillation of \(g\) on this interval is \(O(1/(j+1))\). In the expression
\[
 \log f(xy)-\log f(x)-\log f(y)
 =p\bigl(g(r)-g(s)\bigr)+q\bigl(g(r)-g(t)\bigr),
\]
the second term is \(O(q/(j+1))\). The first satisfies the same bound, since \(p(r-s)=p\log(1+q/p)\le q\) and the tail Lipschitz constant is \(O(1/(j+1))\). This controls the term with coefficient \(p\) even when \(p/q\) is arbitrarily large.

To realize the profile by actual legal sets, fix a sufficiently large constant \(K\) and keep exactly those finite square-difference-free sets whose count in every ordinary integer interval of length \(L\) is at most \(K f(L)\). This defines the required hereditary family. A window pulled back under square dilation is an interval of no greater length. Invariance and preservation of finite patterns follow from monotonicity of \(f\) and \(f(1)=1\).

The upper bound \(C(N)\le K f(N)\) is immediate. For the matching lower bound take an actual \(N\)-extremizer and keep every \(m\)-th point in rank order, starting at the first point, where \(m=\lceil D(N)/f(N)\rceil\). Since \(D(N)\gg N^\lambda\) and \(f(N)\le N^b\), for sufficiently large \(N\) the count is at least \(f(N)/2\). For every integer window of length \(L\le N\), its ranks in the original extremizer are consecutive. Its retained count is therefore at most
\[
 1+D(L)/m\ll 1+(L/N)^\lambda f(N)\le 2C_0 f(L)
\]
for a fixed constant \(C_0\), by uniform amplification and the upper log-slope of \(f\). For \(L>N\) the total retained count is at most \(1+f(N)\le2f(L)\). Thus a uniform choice of \(K\) works for all windows and scales, and \(C(N)\asymp f(N)\). The profile bounds and (1) now follow. Integer rounding preserves both limiting exponents, since the logarithmic profile has bounded slope. The earlier [oscillating family with all true rank cuts](oscillation-with-all-real-rank-cuts.md) retains the original problem's full upper exponent. The present construction prescribes both exponents strictly within a range where genuine uniform amplification is available, in exchange for comparable capacity at every width and the uniform multiplication estimate (1).

## A summable reach-chain criterion

Conversely, let \(C(n)\) be any nondecreasing capacity with \(1\le C(n)\le n\). Suppose \(R(n)=\log\Phi(n)/\log n\to\infty\) and suppose, for some nonnegative \(\epsilon(n)\), that
\[
 \log C(nm)\ge\log C(n)+\log C(m)-\epsilon(n)\log n
 \qquad(n\le m\le\Phi(n)).                                  \tag{2}
\]
Start from an integer \(n_0\) and set \(n_{i+1}=n_i^{\lfloor\sqrt{R(n_i)}\rfloor}\), using only sufficiently large starts. Let \(b_C=\limsup_n \log C(n)/\log n\). If there is a sequence of starts along which the starting exponents tend to \(b_C\) and the sums \(\sum_i\epsilon(n_i)\) tend to zero, then the exponent converges.

In fact repeating (2) along the successive powers of one seed \(n_i\) gives
\[
 \frac{\log C(n_{i+1})}{\log n_{i+1}}
 \ge\frac{\log C(n_i)}{\log n_i}-\epsilon(n_i).
\]
For a fixed integer \(L\ge2\) and any \(y\in[n_i^L,\Phi(n_i)]\), compare \(y\) to the greatest integer power of \(n_i\) at most \(y\). Applying the same estimate and monotonicity gives
\[
 \frac{\log C(y)}{\log y}
 \ge \frac{\log C(n_i)}{\log n_i}-\epsilon(n_i)-1/L.
\]
For sufficiently large starts the intervals \([n_i^L,\Phi(n_i)]\) overlap, because \(L\lfloor\sqrt{R(n_i)}\rfloor\le R(n_i)\). Hence the lower bound applies to every large \(y\), with total error at most \(1/L+\sum_i\epsilon(n_i)\). Taking the high starts and then \(L\to\infty\) proves the claim.

For example, let \(\Phi(n)=\lfloor\exp((\log n)^{1+\delta})\rfloor\) for a fixed \(\delta>0\) at all large \(n\). Writing \(w_i=\log\log n_i\), the chain satisfies \(w_{i+1}=(1+\delta/2)w_i+O(1)\). Thus the greedy sums tend to zero under \(\epsilon(n)=O((\log\log n)^{-\kappa})\) for any \(\kappa>0\), or under \(\epsilon(n)=O((\log\log\log n)^{-1-\kappa})\). For this same reach the counterexample can use \(t_{j+1}=(1+\delta)t_j+3\) once \(t_0\) is large. It then satisfies (1) with an explicit error bound \(O(\log x/\log\log\log x)\), while its two exponents still differ.

For the genuine \(D\), (2) and the summable-loss hypothesis along such chains remain arithmetic requirements. The construction shows that merely proving a vanishing smaller-factor loss over a very long, preassigned but finite reach cannot replace quantitative propagation of that error.
