# A forward occupation criterion on short square dilations

Let \(D(n)\) be the genuine square-difference-free capacity of \(I_n=[0,n)\cap\mathbb Z\). For integers \(j\ge1\), put \(F_j=\log_2D(2^j)\) and \(g_j=F_j/j\), and write \(a=\liminf g_j\), \(b=\limsup g_j\). Monotonicity identifies these with the two exponents for all integer widths. By ordinary interval division, \(0\le F_{j+k}-F_j\le k\) for \(k\ge0\), so
\[
                 |g_{j+k}-g_j|\le k/(j+k).                    \tag{1}
\]

Fix \(0<\kappa<1\) and \(0\le\xi\le1-\kappa\). Let \(h_j=\lfloor j^{1-\kappa}\rfloor\). At each sufficiently large \(j\), choose a probability \(\pi_j\) on the even \(k\in[h_j,2h_j]\). The evenness restriction makes the physical dilation \(2^k\) square and can be dropped for the analytic argument. Assume every atom has mass at most \(C j^{-(1-\kappa-\xi)}\), and put
\[
       A_j=j\left[g_j-\sum_k\pi_j(k)g_{j+k}\right]_+ .
\]
All choices may depend on the true capacity values. For any fixed \(\theta<b\), if
\[
             \sum_{\substack{j\ge j_0\\ g_j>\theta}}
                    j^{\kappa+\xi-2} A_j <\infty,             \tag{2}
\]
then \(a=b\). This uses only forward tests, each between two genuine widths. The strictly increasing path gives the occupation factor \(j^{\kappa+\xi-1}\), in place of \(j^{2\kappa+\xi-1}\) in the [two-sided short-width criterion](dyadic-midpoint-occupation-and-exceptional-centers.md).

## Finite forward bridge inequality

Define \(g_j^\sharp=\max(g_j,\theta)\). At \(g_j\le\theta\) its one-step expected deficit is nonpositive. At \(g_j>\theta\) its one-step expected deficit is at most \(A_j/j\).

Start at an integer \(x\) and repeatedly choose the forward increment according to the rule at the current state. Stop at the first index at least \(Y>x\). The stopping time is bounded by \(Y-x+1\). The ending index lies in \([Y,Y+2h_Y]\), so (1) controls its clipped value by \(g_Y^\sharp+O(h_Y/Y)\).

For any target state \(j>x\), the only possible predecessors \(i\) lie in \([j-2h_j-2,j)\). On this interval \(h_i\asymp h_j\), so every strictly increasing path visits this predecessor interval at most a bounded number of times. At each of those visits the conditional probability of jumping to \(j\) is \(O(j^{\kappa+\xi-1})\), by the atom bound. The probability of visiting \(j\) is therefore \(O(j^{\kappa+\xi-1})\). There is no required common increment component or uniform lower bound on an atom. Summing expected one-step deficits up to stopping gives
\[
  g_x^\sharp\le g_Y^\sharp+
       O_\kappa\!\left(h_Y/Y+h_x/x\right)
       +C_\kappa\!\!\sum_{\substack{x<j<Y\\g_j>\theta}}
                        j^{\kappa+\xi-2}A_j .                 \tag{3}
\]
The initial-state error was bounded using (1). In (3) first let \(Y\) follow the lower limit, then let \(x\) follow the upper limit. Under (2) the tail sum tends to zero. Since \(\theta<b\), this forces \(a=b\). The proof is also valid for transition rules depending on the preceding path, provided the atom and local deficit bounds hold conditionally on that path.

One usable specialization has \(0\le\xi<1-\kappa\). At every sufficiently large \(j\) in the high band except a set \(B\), suppose at least \(c j^{1-\kappa-\xi}\) distinct allowed widths satisfy
\[
           D(2^{j+k})\ge C_0^{-1}D(2^j)^{\,1+k/j}.             \tag{4}
\]
Take the transition uniformly over these widths. Then \(A_j\le \log_2 C_0\) on those centres. On \(B\) use the uniform rule on the whole menu and \(A_j=O(h_j)\) by (1). The criterion therefore holds if
\[
                     \sum_{j\in B}j^{\xi-1}<\infty .
\]
For \(\xi=0\) it allows any exceptional set of finite harmonic mass. It does not currently follow from arithmetic estimates on \(D\) that (4) holds with such exceptions.

Conversely, let \(B\) be precisely the high-band centres at which (4) has fewer than the stipulated number of widths. On any later descent from \(x\) to \(Y\), the same bridge estimate gives
\[
   \sum_{j\in B\cap[x,Y)}j^{\xi-1}
      \gg_{\kappa,\xi} \bigl(g_x^\sharp-g_Y^\sharp-o_x(1)\bigr)_+.
\]
Indeed the good-centre tail contributes \(O(x^{\kappa+\xi-1})\) and the overshoot contributes \(O(h_Y/Y)\). If the true \(D\) has distinct growth exponents, there are arbitrarily late disjoint descents with \(g_x^\sharp-g_Y^\sharp\) bounded below. Each must pay a positive amount of this exceptional-centre mass. This necessary condition concerns the actual forward slopes of \(D\) and the number of acceptable square dilations.

## Density-zero exceptions alone do not imply convergence

This boundary can be tested by capacities of actual hereditary families of legal integer sets. Let \(\ell_k>0\) tend monotonically to zero, with \(\ell_k\le1/8\) and \(\sum_k\ell_k=\infty\). In the variable \(t=\log j\), mark the intervals
\[
                    J_k=[k+1/3,k+1/3+\ell_k].
\]
Let \(T(t)\) be the cumulative length of all these intervals up to \(t\). Take \(u(t)\) to be a continuous triangular wave in \(T(t)\), with fixed bounds \(a_0<b_0\) and fixed slope magnitude \(\eta>0\) in the active variable. Thus \(u\) is constant off the marked intervals, with two distinct limit values \(a_0,b_0\). Choose \(a_0,b_0,\eta\) inside a range where the true \(D\) has a strictly larger uniform amplification exponent, so that \(u+u'\) is bounded below by a positive constant and above by a constant strictly below that amplification exponent.

Set \(f(x)=\exp((\log x)u(\log\log_2 x))\) for \(x>1\), and \(f(1)=1\). The stated bounds on \(u+u'\) give the two uniform log-slope bounds for \(f\). The [prescribed smooth capacity construction](prescribed-smooth-capacity-under-all-square-window-bounds.md) realizes \(C(n)\asymp f(n)\) as the capacity of a hereditary family of genuine square-difference-free sets, closed under square fibre restrictions. It may preserve any prescribed finite true capacity prefix. Its normalized dyadic values satisfy
\[
          \frac{\log_2 C(2^j)}{j}=u(\log j)+O(1/j).
\]
They still have different exponents \(a_0,b_0\).

Declare a centre exceptional if the full forward time interval from \(\log j\) to \(\log(j+2h_j)\) meets any \(J_k\). In the shell \(e^k\le j<e^{k+1}\), there are \(O(e^k(\ell_k+e^{-\kappa k})+1)\) exceptions. Indeed the time interval advances by \(O(e^{-\kappa k})\), so the exceptional time set is just the marked interval enlarged to its left by that amount. In particular the exceptional proportion tends to zero on every dyadic interval of centres. Every nonexceptional centre has \(A_j=O(1)\) for every choice of forward widths and probabilities, because the underlying \(u\) is constant throughout its forward interval. The loss of a bounded additive term in \(\log C\) only adds \(O(1)\) to the raw defect.

The harmonic mass of the exceptional set is infinite: the marked intervals already have total infinite length on the \(t\)-axis, and the difference between those lengths and their harmonic grid masses is summable. This demonstrates the obstruction to replacing the harmonic-mass hypothesis by density-zero exceptions, even on capacities with actual legal supports and all square-window restrictions. It is a family restriction of the genuine problem, and does not assert oscillation of \(D\).
