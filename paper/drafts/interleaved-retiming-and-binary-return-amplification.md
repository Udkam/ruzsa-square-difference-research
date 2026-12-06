# Interleaved monotone retiming and binary return amplification at exponent \(0.75807646554\)

Write \(D(N)\) for the largest cardinality of a subset of \(\{0,\ldots,N-1\}\) with no positive integer square difference. Combining interleaved midpoint slack-widening and \(2^{20}\)-cell monotone integer retiming on the doubled \((19,23)\) graph with the \(317\)-leaf binary first-return dictionary yields an absolute constant \(c>0\) such that
\[
  D(XM)\ge c\,X^{0.75807646554}\,D(M)\qquad(X,M\ge 1),
\]
and in particular \(\liminf_{N\to\infty}\log D(N)/\log N\ge 0.75807646554\). Whether \(\lim_{N\to\infty}\log D(N)/\log N\) exists remains open.

## 1. Interleaving monotone integer clocks with exact midpoint widening

In [Monotone changes of time for a two-prime square-difference alphabet](monotone-time-changes-for-joint-prime-alphabets.md), eighteen midpoint passes on the doubled \((19,23)\) graph (\(n^2=3645^2=13{,}286{,}025\) intervals, base \((19^3 23^2)^2\)) were followed by eighteen coarsened monotone clock passes on \(65{,}536\) time cells without re-widening off-critical-path intervals between clock updates.

When a nondecreasing piecewise-linear integer clock \(T:[0,L]\to[0,T(L)]\) stretches congested time cells and contracts uncongested cells, mapped intervals \([T(a_i),T(b_i)]\) remain strictly positive and preserve every directed precedence inequality \(T(b_i)\le T(a_j)\), while off-critical-path intervals acquire fresh slack between \(T(b_i)\) and \(\min_{i\to j}T(a_j)\). Performing an exact forward/backward longest-path sweep, placing starts at integer midpoints \(s_i=\lfloor(A_i+L'-B_i-w_i)/2\rfloor\), and widening right endpoints to \(\min(\{L'\}\cup\{s_j:i\to j\})\) after each clock update harvests this newly created slack monotonically (\(w_i^{\mathrm{new}}\ge w_i>0\)) while preserving feasibility and longest-path span \(\le L'\).

Running \(24\) initial midpoint passes followed by \(40\) interleaved \(2^{20}\)-cell (\(1{,}048{,}576\)-cell, rate unit \(2^{30}\)) clock-and-midpoint passes at target power \(f=0.06813342\) reduces the final integer path span to
\[
  L'=99880985552219908807721053547992
\]
and raises the concavity moment on \((19,23)\) by \(+96.5812\) over the \(24\)-pass midpoint plateau. Grouping the \(13{,}286{,}025\) integer widths into \(11\)-bit relative dyadic concavity-chord buckets ([`work/nested_goal_interleaved_chords.txt`](../../work/nested_goal_interleaved_chords.txt), SHA-256 `1dd111dc9ebaf0bf8ed679beacc6bb7c06fd4fa611b84e52d6a8f98a9b7205bc`) preserves the full gain at compact size (\(2.10\text{ MB}\)).

*(Diagnostic note on \((5,43)\): constructing the analogous doubled \((5,43)\) graph on \(4913^2=24{,}137{,}569\) intervals over [`work/retimed_joint_prime_grid.txt`](../../work/retimed_joint_prime_grid.txt) hits zero widened intervals on the first midpoint pass and span \(10^{32}\) identically, because every critical outer transition separates both prime coordinates simultaneously; thus the single-layer \(4913\)-word retimed \((5,43)\) schedule already attains the exact product moment without chord-binning loss.)*

## 2. Coupling with the \(317\)-leaf binary first-return dictionary

On the \(2\)-adic coordinate, [Binary first-return intervals](binary-first-return-intervals.md) constructed a depth-\(23\) first-return dictionary from initial state \(1\) of the \(25\)-state binary automaton, consisting of \(317\) leaves (\(634\) return residue classes modulo \(4^{k_i+1}\)) obeying all \(31{,}056\) directed \(2\)-adic unit-square precedence inequalities in \([0,1]\). For any target exponent \(\alpha\) and binary moment power \(f_2\in(0,1)\), if
\[
  \sum_{i=1}^{317} 2\cdot 4^{-\alpha(k_i+1)} w_i^{f_2} > 1,
\]
induction on depth \(n\ge 24\) yields root-state \(f_2\)-moment \(V_n\gg 4^{\alpha n}\), replacing the \(25\)-state eigenvector inequality in the nine-component product proposition.

## 3. Exact rational budget at \(\alpha = 0.75807646554\)

At \(\alpha = \frac{37903823277}{50000000000} = 0.75807646554\), outward-rounded \(160\)-bit fixed-point logarithmic and Taylor power bounds certify the following strict component budgets \(10^{13}f_i\in\mathbb{Z}_{>0}\):

| Component | \(10^{13}f_i\) | Certified strict margin |
|---|---:|---:|
| \(3\) | `1819169596007` | \(\log\text{ margin}>1.307\times 10^{-13}\) |
| \(7\) | `857673472131` | \(\log\text{ margin}>1.138\times 10^{-13}\) |
| \(11\) | `1072021150846` | \(\log\text{ margin}>2.289\times 10^{-13}\) |
| \(31\) | `891344280480` | \(\log\text{ margin}>2.460\times 10^{-13}\) |
| \(59\) | `421402869013` | \(\log\text{ margin}>2.953\times 10^{-13}\) |
| \(103\) | `23630392979` | \(\log\text{ margin}>3.300\times 10^{-13}\) |
| \(5,43\) | `264953726515` | \(\log\text{ margin}>4.152\times 10^{-12}\) |
| \(19,23\) (interleaved doubled) | `681334666031` | \(\log\text{ margin}>6.920\times 10^{-12}\) |
| Binary (\(317\)-leaf return) | `1549234502385` | \(\text{return sum}-1>1.062\times 10^{-13}\) |

The nine rational budgets sum to
\[
  \sum_i f_i - \alpha = \frac{987}{10{,}000{,}000{,}000{,}000} > 0,
\]
improving the previous \(0.7580764615\) bound by \(+4.04\times 10^{-9}\) (and exceeding \(0.7580758319355759\) by \(+6.336\times 10^{-7}\)).

## 4. Standalone verification and regeneration

Verification uses only Python's standard library and runs in ~8 seconds from the repository root:

```powershell
python -B work/verify_combined_lower_bound.py
```

To regenerate [`work/nested_goal_interleaved_chords.txt`](../../work/nested_goal_interleaved_chords.txt) from scratch and run the \(28\)-instance explicit-edge audit:

```powershell
python -B work/prepare_nested_dag.py --exchanged
g++ -O3 -std=c++20 -o work/goal_nested_clock.exe work/search_nested_longest_paths.cpp
work/goal_nested_clock.exe work/nested_dag_graph.bin 24 work/nested_goal_interleaved_chords.txt interleaved-chords 40 1048576 11
python -B work/check_nested_repack_geometry.py work/naslund-5a83f417.tex work/goal_nested_clock.exe
```
