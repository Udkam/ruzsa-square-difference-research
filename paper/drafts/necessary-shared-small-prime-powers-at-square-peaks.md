# Necessary shared small-prime powers on certified integer peaks

Let \(a,b\) denote the ordinary lower and upper exponents. Fix a finite prime set \(S\) containing 2 with \(\tau_S<b\), using the [fixed-prime exponent](finite-prime-square-difference-exponents.md). Assume \(b>3/4\), as follows from [uniform amplification](nested-interval-amplification.md). For any \(\lambda<2b\) there are constants \(B,\kappa>0\) with the following property for all sufficiently large \(N\). We can take \(\kappa\) arbitrarily small after fixing \(B\).

Let \(A\subset[0,N)\cap\mathbb Z\) avoid integer square distances. Give each point \(x\) a list \(R_x\) of primes exceeding \(Y=(\log N)^B\) with product at most \(N^\lambda\). In addition give it an integer \(m_x\) of unrestricted size supported on primes \(\le Y\) outside \(S\). Allow **unbounded** precision at \(S\) and on the large primes. Call \(x<y\) good if \(y-x\) is a square in \(\mathbb Q_p\) at every \(p\in S\cup(R_x\cap R_y)\).

Let the conflict graph on \(A\) include a good pair whenever

1. its gap is a square modulo \(\gcd(m_x,m_y)\), or
2. \(\gcd(m_x,m_y)>N^\kappa\).

Then for sufficiently small \(\kappa>0\) its independence number is at most \(N^{b-2\kappa}\). In particular on a peak \(|A|=N^{b-o(1)}\), all but \(o(|A|)\) vertices have degree at least \(N^\kappa\). For a fully certified peak the first case is impossible. Thus **polynomial cost in shared small-prime powers on many otherwise good pairs is necessary outside every fixed prime set** if \(a<b\). The assertion concerns the product of the powers actually shared. It does not require high precision at any one prime.

## Old and rough primes together

First, any legal subset \(Z\) of size \(\ge N^{b-\eta}\) contains a good pair, for a sufficiently small fixed \(\eta>0\). Choose \(s\) with \(\max(3/4,\tau_S,\lambda/2)<s<b\). Maximize \(|Z\cap J|/n^s\) over square-step progressions \(J\) of \(n\) positions in the host, including the whole host. The quotient set \(Z'\) of a maximizing progression has size at least \(N^{b-s-\eta}n^s\), and every square-step progression of \(l\le n\) positions has relative mass \(\le(l/n)^s\). Trim if needed, since an interval of aligned progression positions containing a given subprogression inside the host can only shorten under trimming. Quotienting preserves legality. As \(D(n)\ll_\eta n^{b+\eta}\),
\[
          n\gg_\eta N^{(b-s-\eta)/(b-s+\eta)}.
\]
Consequently \(N^\lambda\le n^{2s-\epsilon}\) for a fixed \(\epsilon>0\) if \(\eta\) is small enough. If \(|Z|\ge N^{b-o(1)}\) the same argument with arbitrarily small fixed \(\eta\) gives \(n=N^{1-o(1)}\) and \(|Z'|=N^{b-o(1)}\).

By the compact product lemma there are chronologically ordered subsets of \(Z'\), each of fixed positive relative size, with every cross gap a local square throughout \(S\). The weak-limit argument is given at the end of the [clique theorem](sharp-size-of-directional-local-square-cliques.md). Apply the one-edge [private-list estimate](simultaneous-near-hits-on-private-prime-lists.md) to those subsets with their inherited rough lists, demanding positive unit squares in the quotient. In the sparse regime of that estimate the normalized count with **no** failures is \(1+o(1)\), since for its fixed \(c>0\)
\[
             \max_x\sum_{p\in R_x}p^{-c}\ll(\log N)Y^{-c}=o(1)
\]
on choosing \(B>1/c\). The class normalization costs only a fixed constant. Thus a positive gap passes all the common rough primes. Restoring the square step preserves local squareness even when some of those primes divide the step. This gives a good pair. On peaks it gives \(N^{2b-o(1)}\) such pairs, by the \(O(\log N/\log\log N)\) bound on the test count.

If \(b>\tau=\sup_S\tau_S\), choose \(s>\tau\). Then \(\eta,\epsilon\), the single-edge decay exponent \(c\), the cutoff \(B\) and the overlap exponent \(\kappa\) can all be chosen independently of \(S\) at fixed \(\lambda\). The rectangle mass and the threshold on \(N\) can depend on \(S\). The distinction matters when increasing the fixed list.

## The smaller powers

Set \(H=N^\kappa\). In an independent set of the conflict graph, every point with \(m_x>H\) may be assigned a divisor \(d_x\in(H,HY]\), by multiplying prime factors with repetitions until first crossing \(H\). Within any one divisor group no pair can be good, by the gcd threshold. Its size is less than \(N^{b-\eta}\). This accounts for at most \(HY N^{b-\eta}\) points. For \(m_x\le H\) select by a common uniform residue modulo the lcm of those periods, requiring each point to agree with it modulo its own period. Each point survives with probability at least \(1/H\). No surviving pair can be good since its positive gap is zero modulo the gcd. This accounts for at most \(H N^{b-\eta}\) points. Taking \(3\kappa<\eta\) proves the result. The degree conclusion follows by taking an independent set in the induced graph on vertices of degree below \(N^\kappa\) at a loss of at most \(1+N^\kappa\).

Equivalently, the independence statement is a cross-scale criterion. Suppose peak-sized legal sets admit such assignments with average degree \(N^{o(1)}\) at an overlap threshold \(N^{o(1)}\), for every fixed choice of the cutoff power \(B\) and with a fixed \(S,\lambda<2b\). Then \(b=\tau_S\), so \(a=b\). This extends the [private-period criterion](private-period-cost-in-physical-order.md) by allowing the large-prime precisions to overlap arbitrarily. It does not show that these assignments exist.

## A further comparison with exact certification

Suppose instead that all odd primes outside \(S\), including small ones, are given by private lists of product \(\le N^\lambda\), again at arbitrary precision. On any peak, the same progression and old-prime rectangles give at least \(N^{2b-o(1)}\) pairs square throughout \(S\), and at every common exterior prime except for primes of total log cost \(O(1+k^{1-c})\), where \(k\) bounds the exterior list lengths. Here use the general tuple estimate with one edge. In the original positions the product of *minimal* powers needed to detect all failures is also \(N^{o(1)}\) for at least this many pairs.

Indeed the quotient gap's part supported on the list of the first endpoint is \(N^{o(1)}\) for the required number of pairs. For a fixed list of \(k=O(\log N/\log\log N)\) primes, the sum of \(d^{-r}\) over all integers supported on the list is \(\prod_p(1-p^{-r})^{-1}=N^{o(1)}\) for every fixed \(r>0\), uniformly by distinctness. For a fixed first endpoint the probability of a nonzero gap divisible by any \(d\) is \(O(d^{-(2s-1)})\) by the square-step bound as in the [divisibility estimate](priced-prime-powers-and-directional-near-hits.md). Summing with \(r=(2s-1)/2\) over \(d\ge N^\zeta\) costs \(N^{-r\zeta+o(1)}\) for fixed \(\zeta>0\). This is negligible compared with the obtained subpower fraction. Diagonalize in \(\zeta\). The square step restored at the end is at most \(O(N/n)=N^{o(1)}\). For each failed exterior prime the detecting power is at most \(p^{v_p(y-x)+1}\). This proves the comparison.

There is no contradiction between a polynomial **shared** period and a subpower **detecting** period on a particular comparison. Different pairs can require entirely different parts of the same large period.
