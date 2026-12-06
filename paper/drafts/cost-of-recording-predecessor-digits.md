# A lower bound for the cost of recording predecessor digits

Consider the precise grouping rule of
[predecessor compression](predecessor-compression-of-local-square-codes.md).
It chooses coordinatewise minimal thresholds covering all incoming
comparisons, takes a cheapest exposed predecessor per active threshold,
and scans them up to cumulative maximum cost \((\log N)/2\) or exhaustion.
At each strict maximum in a prime coordinate it records the position
and the digit of the current point there.

There are lists \(S\) and legal sets in \([0,N)\cap\mathbb Z\) with
\(\log\prod_{p\in S}p=o(\log N)\) for which **every choice** of the
thresholds, predecessors and scan orders gives at least
\(\lfloor N^{1/10000}\rfloor\) distinct records of the full grouping
data. The orders may be chosen separately for every point, after seeing
the whole set. A subset consisting of all the marked points below
already needs that many different data values when predecessors are
taken in the original set.

This is a limitation of the fixed grouping rule on arbitrary input
sets. The marked clusters are sparse and have a simple partition by
one prime. One can adjoin a set of size at least \(F_S(N)/26\).
It gives no obstruction to first thinning the set and recomputing the
predecessors, or to an improved estimate for \(F_S(N)\).

## A matrix of valuations

Take \(k\to\infty\) distinct primes \(p_j\equiv3\bmod4\) of comparable
logarithms, with \(\max_j\log p_j\le2\min_j\log p_j\). For instance the
prime number theorem in arithmetic progressions supplies at least
\(k\) such primes in \([k^2,2k^2]\) for all sufficiently large \(k\).
Write
\[
 P=\prod_{j=1}^k p_j,\quad R=\lfloor\sqrt{\log k}\rfloor,\quad
 N=P^R,\quad L=\log N,\quad q=\lfloor R/32\rfloor,\quad m=2^q.
\]
The full list \(S\) also includes the prime 5.

There is a matrix \(v_{ij}\) of nonnegative even integers, \(1\le i,j\le k\),
with \(v_{ii}=4R\) and all off-diagonal entries at most \(4R-2\),
having the following properties.

1. Each row has cost \(\sum_j v_{ij}\log p_j\le6\log P\).
2. In any ordered tuple \(I\) of \(m\) distinct rows, write
   \(a_j(I)=\max_{i\in I}v_{ij}\). Then
   \(\sum_j a_j(I)\log p_j\le L/4\).
3. Scan the tuple in order. Let \(D_j(I)\) be the set of **positive**
   values attained as strict new maxima in column \(j\), starting at 0.
   Then
   \[
       \sum_j |D_j(I)|\log p_j\ \ge\ L/1024.                    \tag{1}
   \]

To prove this, fill the off-diagonal entries independently with
\(2\min(G,2R-1)\), where \(\mathbb P(G\ge t)=2^{-t}\) for nonnegative
integers \(t\). For concentration use weights
\(w_j=(\log p_j)/\log P\), so \(\sum_j w_j=1,\ \max_j w_j\le2/k\).
In a given row the expected weighted sum is at most
\(2+8R/k\). Since each entry is at most \(4R\), Hoeffding's inequality
bounds the chance of violating property 1 by \(\exp(-c k/R^2)\)
for an absolute \(c>0\) and large \(k\).

Fix \(I\). In the columns with \(j\notin I\), the expected maximum is
at most \(2q+2\), by summing the tail bound
\(\min(1,m2^{-t})\) over \(t\ge1\). The other columns contribute at
most \(8Rm/k\) to the weighted sum. Thus the expected weighted sum of
maxima is at most \(R/8\) for large \(k\). For \(j\notin I\) and
\(1\le t\le q\), the probability that \(2t\) occurs as a positive
strict record is
\[
 \tfrac12\bigl(1-(1-2^{-t})^m\bigr)\ge\tfrac14 .
\]
Indeed the first draw reaching \(2t\), if it exists, equals \(2t\)
with conditional probability \(1/2\). Hence the expected weighted
record count is at least \((1-2m/k)q/4\ge R/512\) for large \(k\).
Both sums are over independent columns and their unweighted summands
lie in \([0,4R]\). Hoeffding's inequality gives failure probabilities
\(\le\exp(-c' k)\) for properties 2 and 3 at this tuple, with an
absolute \(c'>0\). Since \(m\log k=o(k)\), a union bound over at most
\(k^m\) tuples and \(k\) rows proves the claim.

## Realizing the valuations with signed comparisons

Put
\[
 h=\left\lfloor\frac{L}{100\log25}\right\rfloor,\qquad W=25^h.
\]
Construct positive distances \(d_i\in[3N/5,7N/10]\) by the congruences
\[
 \frac{d_i}{p_j^{v_{ij}}}\equiv
 \begin{cases}-1& j=i,\\1&j\ne i\end{cases}\pmod {p_j},
 \qquad d_i/W\equiv1\pmod5.
\]
Each quotient is required to be integral. The resulting CRT modulus
has logarithm at most \(7\log P+\log(5W)<L/4\) for large \(k\), so the
required interval contains a solution. Also take \(d_*\) in the same
interval with \(d_*\equiv1\bmod p_j\) for every \(j\) and
\(d_*/W\equiv3\bmod5\), again requiring an integral quotient.

For a marked center \(x\in[9N/10,N)\cap\mathbb Z\) take the cluster
\[
               \{x\}\ \cup\ \{x-d_i:1\le i\le k\}\ \cup\ \{x-d_*\}.
\]
All its predecessors lie strictly earlier than \(x\), across the
first time bit. The edge \(x-d_i\to x\) is rejected only at \(p_i\),
at position \(4R\). The edge \(x-d_*\to x\) is rejected only at 5,
at position \(2h\). On \(d_i-d_j\) with \(i\ne j\), the smaller
valuation at \(p_i\) comes from \(d_j\), so the unit of the difference
there is \(-1\). Interchanging \(i,j\) gives a rejection at \(p_j\)
for the other direction. Both signs of \(d_i-d_*\) give nonsquare
unit \(\pm2\) at 5 after dividing by \(W\). These checks prove legality
and distinctness within the cluster. The reversed edges out of \(x\)
also have prime rejections. For \(-d_i\) every \(p_j,\ j\ne i\)
rejects. For \(-d_*\) all \(p_j\) reject, as does 5.

Assign a different residue modulo \(W\) to each cluster, chosen from
the \(2^h\) base-25 words using digits 0 and 2. Require the center
to have its assigned residue. All points in the cluster share it.
In either direction, every edge between clusters is rejected at 5
at a position at most \(2h-2\). Indeed its first different base-25
digit gives unit \(\pm2\bmod5\) after removing an even valuation.

At every center the unique minimal thresholds are therefore
\[
 T_{\rm time}=-1,\qquad T_{p_j}=4R,\qquad T_5=2h.
\]
The designated incoming edges inside the cluster force these prime
entries, and the entries cover all incoming edges without using time.
Decreasing any one prime entry by 1 exposes just its designated edge.
In particular even a later point from another cluster cannot provide
a cheaper predecessor. If one were to require protection also for the
outgoing edges at the same thresholds, the reversed-edge checks above
show that lowering a single threshold still exposes no additional
edge for \(k\ge3\).

## Distinct records in one set

No predecessor at a center has cost \(\ge L/2\). Each has first
time position 0 and its cost at 5 is \(\log W\le L/100\).
By property 2 the scan must reach at least \(m\) of the moving-prime
rows, in any order, before stopping. The extra row indexed by 5 has
position 0 in every moving-prime column, so it suppresses none of
the positive records in (1).

Take \(J=\lfloor N^{1/10000}\rfloor\) different cluster residues with
units digit 0 in base 25. They are available since \(2^{h-1}\ge J\)
for large \(k\). Choose each center
independently and uniformly from the integers in \([9N/10,N)\) with
its prescribed residue. Two centers giving identical grouping data
would have the same ordered tuple \(I\) of the first \(m\) moving
rows, and equal digits in column \(j\) at every position of \(D_j(I)\).

For a fixed tuple \(I\), condition on the first center. The relevant
digits at the second center are periodic modulo
\[
 U=\prod_j p_j^{a_j(I)+1}\le \exp(L/4+\log P).
\]
Their prescribed values have density exactly
\(\prod_j p_j^{-|D_j(I)|}\le e^{-L/1024}\) in a full period. The
center candidates for a given assigned residue are a progression
of step \(W\), coprime to \(U\), with at least \(N/(11W)\) positions.
This exceeds \(U\), so the probability of matching is at most
\(2e^{-L/1024}\), by covering the progression by full periods.
The union bound \(2J^2 k^m e^{-L/1024}=o(1)\) proves the existence
of centers with no such match for any tuple.

The full list has \(\log(5P)/L\to0\). Nevertheless the full grouping
data separate every two of the \(J\) centers in this one legal set.
Thus merely optimizing the scan order, or losslessly encoding those
same data more efficiently, cannot give a subpower bound on the
number of classes under the product condition alone.

For a larger example one may adjoin \(2+25B\), with \(B\) an optimal
local set on \([0,\lfloor N/25\rfloor)\cap\mathbb Z\). It has size at least
\(F_S(N)/26\) for large \(N\), by partitioning \([0,N)\cap\mathbb Z\)
into at most 26 intervals of that length or less. Every comparison
between a new point and a cluster is rejected at position 0 at 5 in
both directions, so the proof at the centers is unchanged. The
extra classes need not carry a substantial fraction of the mass.
