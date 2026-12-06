# Monotone changes of time for a two-prime square-difference alphabet

**Subsequent refinement.** Applying an integer change of time to the complete doubled \((19,23)\) graph raises the certified exponent below to \(0.7580764615\). The new geometry and rational budget are given in the final section.

Write \(D(N)\) for the largest cardinality of a subset of \(\{0,\ldots,N-1\}\) with no positive square difference. The finite construction below gives an absolute constant \(c>0\) such that

\[
D(XM)\ge cX^{0.7580764250805}D(M)\qquad(X,M\ge1).
\]

This improves the [previous project certificate](nested-interval-amplification.md) by \(0.0000000000805\) in the exponent. Its main change is a monotone deformation of the intervals on the actual \((5,43)\) low-word graph. The \(4,913\) low words and \(6,031,254\) directed constraints come from [Naslund's public attachment](https://github.com/enaslund/sarkozy-lower-bound-0.758/blob/master/papers/square-difference-free-sets-of-exponent-0.7580758318.tex). The other components and the finite-product implication are those in the previous certificate.

## A concave moment on an ordered endpoint grid

Start with intervals \(I_i\) lying in \([0,1]\), all of positive length, and precedence constraints requiring the right endpoint of \(I_i\) to precede or coincide with the left endpoint of \(I_k\). Cut the time axis at all endpoints. Let the elementary cells have lengths \(x_j>0\), with \(\sum_jx_j=1\). Denote the new lengths of the original intervals by \(w_i(x)=\sum_{j\subset I_i}x_j\). Changing \(x\) on this simplex preserves every precedence constraint. For \(0<f<1\), set \(Z(x)=\sum_i w_i(x)^f\). One update is

\[
y_j=\frac{x_j}{Z(x)}\sum_{i:\,j\subset I_i}w_i(x)^{f-1}.
\tag{1}
\]

It has \(\sum_jy_j=1\), and, when each cell is covered,
\[
\log Z(y)-\log Z(x)\ge fD_{\mathrm{KL}}(y\|x)\ge0.
\tag{2}
\]

Indeed use the weights \(b_i=w_i(x)^f/Z(x)\). For interval \(i\), its new-to-old length ratio is the average of \(y_j/x_j\) under weights \(x_j/w_i(x)\) on its cells. Jensen's inequality first for \(\log\sum_i b_i(w_i(y)/w_i(x))^f\) and then inside each interval gives \(f\sum_j y_j\log(y_j/x_j)\). An uncovered cell can be discarded on the first update. The sums in (1) need only one prefix sweep after adding and subtracting \(w_i^{f-1}\) at the two endpoints. A candidate map can be generated in floating point; the integer data below determine the accepted construction.

## The finite certificate

The old \((5,43)\) schedule has integer span \(99,999,974,386,028\). Its earliest feasible placement following four midpoint updates has 4,857 elementary cells. Applying (1) 100,000 times at \(f=0.0265\) proposes a monotone map. The stored endpoints are integers on the grid of denominator \(10^{16}\). A verifier reconstructs the old directed graph from the pinned public attachment, applies this stored map, checks that every interval has positive length, and checks every directed precedence constraint by an exact bit-mask sweep. The smallest resulting width numerator is \(1,949,909,452,384\).

For the odd components of radix root \(F\), the verifier checks \(\log Z(f)>(2\alpha-1)\log F\). The two-prime base roots are \(215^3\) for \((5,43)\) and \((19^3 23^2)^2\) for the existing double-level \((19,23)\) table. The binary component uses the existing 25-state lower-growth certificate. The following entries \(10^{13}f\) are integers; strict margin lower bounds are rounded down.

| Component | \(10^{13}f\) | Log margin exceeds |
|---|---:|---:|
| \(3\) | 1819170878543 | \(1.17\cdot10^{-13}\) |
| \(7\) | 857674905403 | \(1.93\cdot10^{-13}\) |
| \(11\) | 1072022550515 | \(1.92\cdot10^{-13}\) |
| \(31\) | 891345708474 | \(2.54\cdot10^{-13}\) |
| \(59\) | 421404370681 | \(3.64\cdot10^{-13}\) |
| \(103\) | 23631957007 | \(4.30\cdot10^{-13}\) |
| \(5,43\) | 264955610821 | \(3.63\cdot10^{-12}\) |
| \(19,23\) | 681322939467 | \(6.42\cdot10^{-12}\) |
| Binary | 1549235330039 | \(4.96\cdot10^{-14}\) |

Their sum exceeds \(\alpha=0.7580764250805\) by exactly \(29/2,000,000,000,000\). Naslund's finite product proposition and iteration of the resulting digit alphabet give the stated all-scale lower bound. The endpoint map's floating-point optimization need not be reproduced for this implication. From the project root run

~~~text
python -B work/phased_interval_retiming.py
~~~

It uses only the Python standard library in verification mode, the [integer coordinate map](../../work/retimed_joint_prime_grid.txt), the pinned author attachment and the [previously checked chord histogram](../../work/nested_goal_chords.txt). The same [script](../../work/phased_interval_retiming.py) accepts \(\texttt{--generate}\) to regenerate a candidate map with NumPy. The verified width numerators, joined with a single LF and no trailing LF, have SHA-256 \(\texttt{64015c8b0afb80323b16dad59155744e61da06eeff813e21e67952434142b0e5}\).

Numerically, most of the gain above \(0.758076425\) already fits the existing geometry: the unchanged preceding certificate verifies \(0.758076425075\), with surplus \(319/2,500,000,000,000\). The new bound gives an explicit family at every scale. Its conclusion concerns the lower exponent; equality with the upper exponent remains open.

## What recent AI-assisted work contributes to the choice of variables

Issan, José, Landreman, Citrin and Tracey's November 5 preprint uses Gemini 4-assisted exploration to find exact toroidal MHD equilibria with arbitrary numbers of field periods. Appendix A chooses coordinates adapted to the magnetic field so that several original equations are automatic, then solves and checks the remaining constraints. The authors state that they reviewed the derivations and symbolic checks. A concrete parallel here is using monotone endpoint coordinates: the original comparison constraints hold for every admissible proposal and only the moment is optimized. Equation (2) is a separate proof for this discrete problem. [Paper, including the AI disclosure and Appendix A](https://arxiv.org/html/2611.07672v1)

Shirobokov and collaborators' quantum-program paper first appeared on November 6 and was updated on November 16, with DeepMind's public account on November 23. Its Gemini agents optimized against specifications that capture both correctness and resource cost in Lean. For these finite constructions there are likewise separate obligations: preserve the exact square constraints and prove the numerical lower bound for the moment. The present certificate verifies these in ordinary integer and rational arithmetic, reusing existing analytic implications. [Research paper](https://arxiv.org/abs/2611.09822) · [Lean library](https://github.com/google-deepmind/formal-quantum-computation) · [November 23 account](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/)

## A coarsened change of time on the full doubled graph

The doubled graph has \(3645^2=13{,}286{,}025\) intervals, with endpoints on a common integer time axis after the eighteen midpoint passes. A derivative calculation on all distinct endpoints would require storing and sorting millions of events per update. Partition \([0,L]\) into \(65536\) consecutive cells with integral endpoints \(e_j=\lceil jL/65536\rceil\). For an interval \([a_i,b_i]\), put \(w_i=(b_i-a_i)/L\). On a cell \([e_j,e_{j+1}]\), the derivative used for the new rate, up to a common normalization, is the cell average of \(\sum_i w_i^{f-1}\mathbf1_{[a_i,b_i]}\). Partial cells at the two ends of each interval are charged by their actual overlap lengths. Full cells between those two endpoints are handled by a difference array. Thus each proposal uses one pass over intervals and one pass over cells.

Round each proposed rate to a positive multiple of \(2^{-32}\), with the numerator capped at \(16\cdot2^{32}\). If the rounded numerator is \(r_j\), define

\[
 T(e_{j+1})=T(e_j)+\lfloor (e_{j+1}-e_j)r_j/2^{32}\rfloor,
 \qquad
 T(t)=T(e_j)+\lfloor (t-e_j)r_j/2^{32}\rfloor\quad(e_j\le t\le e_{j+1}).
\]

The two definitions agree at a boundary, and the integer clock is nondecreasing. Every exact precedence inequality \(b_i\le a_{i'}\) survives. Check that each new width is positive, then recompute the exact longest path for these widths. Its span is at most \(T(L)\), since the mapped intervals themselves form a feasible placement. Floating point arithmetic only proposes rates. Positivity, the width arithmetic, the path-span check and the final moment certificate use integers or rationals.

Eighteen such passes give final span \(99880987203061398579324194735327\). At the numerical search power \(f=0.06811505925836\), the moment is approximately \(5{,}911{,}910.4303\), compared to \(5{,}911{,}822.9748\) after the midpoint passes. Continuing only the midpoint passes to forty instead gives about \(5{,}911{,}822.9757\). These approximate values are for comparison. The lower bound uses the exact chord buckets below.

At \(\alpha=0.7580764615\), exact lower budgets are the following numerators over \(10^{13}\).

| Component | Numerator |
|---|---:|
| \(3\) | 1819169724072 |
| \(7\) | 857673615247 |
| \(11\) | 1072021290607 |
| \(31\) | 891344423069 |
| \(59\) | 421403018959 |
| \(103\) | 23630549152 |
| \(5,43\) | 264953914669 |
| \(19,23\) | 681333568483 |
| Binary | 1549234559001 |

Each component's logarithmic inequality is strict. The budget sum exceeds \(\alpha\) by exactly \(48259/10^{13}\). The finite-product implication therefore gives \(D(XM)\gg X^{0.7580764615}D(M)\) for all positive integers \(X,M\), an exponent increment of \(3.64195\cdot10^{-8}\) over the earlier certificate. The change of time acts on a fixed residue alphabet. This improves the uniform lower exponent and leaves the transfer of arbitrary high-scale extremizers unresolved.

From the project root, the following commands regenerate the geometry and independently verify the moment from its integer buckets. The supplied [integer bucket file](../../work/nested_goal_retimed_chords.txt) has SHA-256 `0f089b7e52de18d094c297a88b73f0a76978921e5fe2b0c68c250bbae777116a` on the current Windows artifact. The [independent path check](../../work/check_nested_repack_geometry.py) enumerates every true edge on 28 small instances and recomputes the final transformed path spans.

~~~text
python -B work/prepare_nested_dag.py --exchanged
g++ -O3 -std=c++20 -o work/goal_nested_clock.exe work/search_nested_longest_paths.cpp
work/goal_nested_clock.exe work/nested_dag_graph.bin 18 work/nested_goal_retimed_chords.txt retimed-chords 18
python -B work/phased_interval_retiming.py --alternate-chords work/nested_goal_retimed_chords.txt --alpha 0.7580764615
python -B work/check_nested_repack_geometry.py work/naslund-5a83f417.tex work/goal_nested_clock.exe
~~~
