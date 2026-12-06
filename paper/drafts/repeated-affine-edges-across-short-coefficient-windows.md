# Repeated affine edges across short coefficient windows

Let \(A,B\subset I_N=[0,N)\cap\mathbb Z\) be square-difference-free. Let \(G_m\) be the square-conflict graph on the same vertex labels \(A\times B\) at coefficient \(m\ge N\), with integer position \(a+mb\) at label \((a,b)\). Every edge has an ordering with \(b<b'\), high gap \(h=b'-b\ge2\), and signed low gap \(d=a'-a\) with \(|d|<N\). It is present exactly when \(mh+d\) is square.

## Two coefficients share few labelled edges

For \(1\le k\le\sqrt N\), the common edges of \(G_m,G_{m+k}\) use at most \(7k\) gap pairs \((h,d)\). In particular
\[
       |E(G_m)\cap E(G_{m+k})|\le 7k\,|A||B|.                     \tag{1}
\]
For \(k=1,2\) the common edge set is empty.

For a common edge put \(r^2=mh+d\), \((r+t)^2=(m+k)h+d\), with \(r,t>0\). Since \(r^2\ge Nh/2\), the equality \(t(2r+t)=kh\) gives \(t\le k\sqrt{h/(2N)}\). There is no positive \(t\) for \(k=1\). For \(k=2\) only \(t=1\) is possible, but \(2h=t(2r+t)\) has no such solution by parity. For general \(k\) in range, solving for \(r\) yields
\[
       d=\frac{k^2h^2}{4t^2}-(m+k/2)h+\frac{t^2}{4}.
\]
The deviation of \(h\) from \(4t^2(m+k/2)/k^2\) is at most
\[
        \frac{4t^2|d|+t^4}{k^2h}\le 2+\frac{k^2h}{4N^2}<3.
\]
Thus each \(t\) gives at most seven possibilities for \(h\), each fixing \(d\). A given gap pair has at most \(|A||B|\) labelled representations.

## Three coefficients require a separation of order \(N^{1/3}\)

Suppose one edge occurs at \(m_1<m_2<m_3\), with positive roots \(r_1<r_2<r_3\). Put \(i=m_2-m_1\), \(j=m_3-m_2\), \(a=r_2-r_1\), \(b=r_3-r_2\). There is the exact integer identity
\[
            h(ja-ib)=ab(a+b).                                     \tag{2}
\]
Indeed \(ih=a(r_1+r_2)\) and \(jh=b(r_2+r_3)\). Multiply by the other root gap and subtract. As \(a,b>0\), the integer \(ja-ib\) is at least 1. Using the two-coefficient upper bound on root increments gives
\[
  1\le \frac{ab(a+b)}h
     \le \frac{ij(i+j)\sqrt h}{(2N)^{3/2}}
     \le \frac{(i+j)^3\sqrt h}{4(2N)^{3/2}}.                      \tag{3}
\]
Thus the span is at least a constant times \(N^{1/2}h^{-1/6}\), in particular at least a constant times \(N^{1/3}\). Every edge occurs at most twice in a coefficient window of span \(N^{1/3}\). If \(p\) is an odd prime divisor of \(h\), a further necessary condition is \(m_3-m_1\ge p\sqrt{2N/h}\). There are at most two roots modulo \(p\), so two of the three roots have the same residue and differ by at least \(p\). Their difference is at most \((m_3-m_1)\sqrt{h/(2N)}\).

The scale \(N^{1/3}\) is attained up to a constant, including by seeds within \(o(D(N))\) edits of arbitrary exact extremizers. Take \(x\ge5\), \(x\equiv1\bmod4\), and set \(a=x\), \(b=x+4\), \(c=x+2=(a+b)/2\), \(h=abc\). The factors are odd and pairwise coprime. Take \(r\in[2h,3h)\) satisfying
\[
              2r\equiv-a\pmod{bc},\qquad
              2r\equiv-b\pmod a .
\]
The first congruence gives \(h\mid a(2r+a)\). The second congruence modulo \(a\) and the first modulo \(c\) give \(h\mid b(2r+2a+b)\), since \(a+b=2c\). Therefore \(r^2,(r+a)^2,(r+a+b)^2\) share a residue \(d_0\bmod h\), with \(0\le d_0<h\). Since \(h\equiv3\bmod4\), at least one of \(d_0,d_0-h\) has positive nonsquare absolute value. Otherwise \(h\) would be a sum of two squares including possibly zero. Choose such a representative \(d\), set \(N=h+1\), and use \(B=\{0,h\}\) and \(A=\{0,|d|\}\). The high gap is itself nonsquare. Ordering the two low labels with signed difference \(d\) gives the same edge at coefficients \((r_\ell^2-d)/h\). All are in \([N,16N]\) for large \(x\), with span \(\asymp a+b\asymp N^{1/3}\). To realize this edge near any pair of exact extremizers, insert the prescribed two points on each axis and remove old points with square distance to an insertion. This costs \(O(\sqrt N)=o(D(N))\) edits.

The bounds control persistence of the same labelled pair. The [joint degree estimate](affine-slope-wedges-and-common-deletion.md) treats distinct edges sharing an endpoint and isolates the required remaining count of nonproportional wedges.

Even for exact seeds, the common deletion can cost more than twice the deletion for any one coefficient. At \(N=11\), \(A=B=\{0,3,5,8,10\}\) reaches \(D(11)=5\). For coefficients \(39,40,41\) the three graphs have 5, 5, and 7 edges, respectively, with minimum vertex cover 5 each. Their union has minimum cover 11. Its nontrivial components have cover sizes \(3,2,1,1,1,1,1,1\). The five-vertex component has a triangle and an edge disjoint from it, with a three-vertex cover. The next component is a triangle, and the other six are single edges or paths of length two. Consequently one can retain 20 of the 25 points for any one coefficient and at most 14 on a common support.

[Lean](../../MathlibResearch/AffineSquareStepMenu.lean) checks the exact identity (2). The [integer checker](../../work/check_repeated_affine_edges_across_short_coefficient_windows.py) tested 110,111 pairs of coefficients and 368,248 triples of successive occurrences of a signed gap pair at widths \(4\) through \(52\). It also verified 250 instances of the asymptotically sharp family. At \(N=316\), the two gaps \(h=315\), \(d=274\) give the three coefficients \(2282,2309,2358\).
