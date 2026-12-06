# Finite differences localize a prescribed array of square blockers

For integers \(m\ge2\) and \(d\ge U\ge1\), put \(M=4^m\). Prescribe \(2m\) disjoint windows of width \(U\), with starts
\[
0,d,2d,\ldots,(2m-2)d,\quad (2m-1)d+MU .
\]
The entire array can be translated. A common square neighbour of the windows is an integer having a point at positive square distance in each window.

**Localization.** Every common square neighbour outside the hull of the windows has distance from that hull less than
\[
R_m=(4m!d^m)^{2/(2m-1)} + \bigl(2^{m+1}(M+1)U\bigr)^2 .
\tag{1}
\]
For fixed \(m\), this is \(O_m(d^{1+1/(2m-1)}+U^2)\), uniformly over all possible choices of points within the windows. In particular, if \(U\le d^{1/2-\varepsilon}\) for fixed \(0<\varepsilon<1/2\), one can take \(2m=O_\varepsilon(\log d)\) windows and obtain \(R_m=O_\varepsilon(d\log d)\). The hull itself has width \(O_\varepsilon(d\log d)\) in that choice.

## The forced polynomial and the shifted last window

Suppose \(y\) is exterior, at distance at least \(R=R_m\) from the hull. Pick square neighbours \(a_j\) for each window, writing
\[
a_j=jd+\epsilon_j+\boldsymbol{1}_{j=2m-1} MU,\qquad
0\le\epsilon_j\le U-1,\qquad
r_j=\sqrt{|y-a_j|}\in\mathbb Z_{>0}.
\]
On the full segment in question, \(f(x)=\sqrt{|y-x|}\) has derivatives of all orders, since the hull lies on one side of \(y\). Along the reference grid \(jd\), each \(m\)-th forward difference of \(f\) is the integral of \(f^{(m)}\) over an \(m\)-dimensional box of side \(d\). This follows by iterating \(f(x+d)-f(x)=\int_0^d f'(x+t)\,dt\). In absolute value the derivative is at most \(m!R^{1/2-m}\), so the reference differences are at most \(m!d^m/R^{m-1/2}\). The displacement of each root from its reference value is at most \((M+1)U/(2\sqrt R)\) by the mean value theorem.

The sum of the absolute binomial coefficients of an \(m\)-th difference is \(2^m\). Therefore each of the \(m\)-th differences of the integer sequence \(r_0,\ldots,r_{2m-1}\) has absolute value bounded by
\[
\frac{m!d^m}{R^{m-1/2}}
+\frac{2^{m-1}(M+1)U}{\sqrt R}
\le\frac12<1.
\]
All these integer differences vanish. By the finite-difference recurrence, the roots agree with a polynomial of degree at most \(m-1\) on the indices \(0,\ldots,2m-1\). Because \(y\) is on one side of the hull, all \(a_j\) are of the form \(y+r_j^2\), or all are of the form \(y-r_j^2\). They must have vanishing \((2m-1)\)-st difference.

The \((2m-1)\)-st difference of the reference grid \(jd\) vanishes. The offset of the last window contributes \(MU\) with coefficient \(1\). The remaining offsets change the difference by at most \(2^{2m-1}(U-1)\), strictly less than \(MU\). Hence the difference is nonzero, a contradiction.

For the growing choice of \(m\), take \(m=\max\{2,\lfloor \varepsilon\log d/(6\log 2)\rfloor\}\). The first term of (1) is \(O_\varepsilon(md)\) by \(m!\le m^m\) and \(d^{1/(2m-1)}=O_\varepsilon(1)\). The second term is \(O(2^{6m}U^2)=O(d^{1-\varepsilon})\). The last-window displacement \(4^mU\) is \(O(d)\). These bounds give the stated conclusions with constants depending on \(\varepsilon\).

## Transfer to a genuine finite capacity

Let \(A\subset I_N=[0,N)\cap\mathbb Z\) be an exact square-difference-free extremizer. Use a translated array as above and let \(X\) be the subset of \(A\) in those windows. Take all exterior sites \(y\in I_N\setminus A\) whose entire old square neighbourhood is contained in \(X\), and which have at least \(2m\) old neighbours. Beyond exterior distance \(U^2\), any window of width \(U\) contributes at most one square neighbour, because consecutive squares at that distance are separated by more than \(U\). Hence any such remote \(y\) must have a neighbour in every window, so (1) localizes it.

Write \(W\) for the integer width of the array hull enlarged on each side by \(\lceil R_m+U^2\rceil\) and intersected with \(I_N\). The resulting sites have independence number at most \(|X|\), since any larger legal subset would permit replacing \(X\) in \(A\) and increasing the true cardinality. Intersecting them with a uniform translate of a length-\(W\) extremizer yields
\[
\#\{\text{such exterior sites}\}
\le |X|\frac{2W-1}{D(W)}.
\tag{2}
\]
For the growing choice above \(W\le O_\varepsilon(d\log d)\). This controls coalitions supported by the prescribed array when the captured sites have sufficiently many old blockers. For fixed \(m\), equation (2) controls the corresponding fixed blocker rank \(2m\). Supplying many occupied windows on this deterministic array and controlling sites with fewer than \(2m\) blockers are separate arithmetic problems.

## Two copies reduce the relevant capacity to the width of one local window

Take two copies of the array whose hulls are separated by more than \(2R_m+d\). Every point that meets all windows in one copy is within \(R_m\) of its hull. Since these two enlarged hulls are disjoint, no point can meet every window of both copies. Set \(W_0=U+2U^2\), and enlarge each of the \(4m\) separate windows by \(U^2\) at each end. For a genuine extremizer whose coalition \(X\) consists of old points in the two copies, any captured site of old blocker rank at least \(4m\) lies in at least one of these \(4m\) small expanded windows. Outside them, it can have at most one blocker per original window and would therefore meet every window of both copies.

Assume also \(d\ge8W_0^2\). For any pair of expanded windows the available positive differences lie in an interval of length at most \(2W_0-2\) with minimum at least \(d-W_0\). The gap between consecutive squares there exceeds \(2W_0-2\). The cross-conflict graph between the sites of the two windows is thus a matching, since there is at most one square length, with a fixed direction between the windows.

Let \(Y\) be the captured sites of rank at least \(4m\), and put \(p=D(W_0)/(2W_0-1)\). In each expanded window independently sample the intersection of its part of \(Y\) with a uniform translate of a length-\(W_0\) extremizer. A site is retained with probability \(p\). There are no within-window conflicts. Between two windows containing \(y_i,y_j\) sites the number of possible conflict edges is at most \((y_i+y_j)/2\), and a cross edge survives with probability \(p^2\). Deleting at most one site per surviving edge therefore gives a legal set with expected lower bound
\[
p|Y|\left(1-\frac{(4m-1)p}{2}\right).
\]
Every such legal set can replace its blockers in \(X\), so exact extremality gives
\[
|Y|\le\frac{|X|}{p(1-(4m-1)p/2)}
\qquad\text{if }(4m-1)p<2.
\tag{3}
\]
In particular, if \(U=d^{\kappa+o(1)}\) for fixed \(0<\kappa<1/4\), choose \(m\) proportional to \(\log d\) as above. The [strict power upper bound](https://hexagonmath.org/pdf/2611.00293v1) ensures \(mp=o(1)\). This places the actual capacity in (3) at width \(W_0=O(U^2)\), while the total span of the coalition is \(O(d\log d)\). The rank threshold in this growing-window application is \(4m\). For a fixed number of windows the same argument controls fixed rank.

The finite checker enumerates all exterior candidates from the first two windows using difference-of-squares factorization. It tests 1,460 single arrays and 16 double arrays, and checks 1,616 local visible-square bounds for the double arrays. Four unshifted arrays have an explicit far-away common neighbour built from an arithmetic progression of roots, which is removed at that site by the last-window displacement. The Lean lemma formalizes the noncancellation of the imposed shift against the sum of bounded offsets.
