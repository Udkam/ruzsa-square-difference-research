# Homogeneous capacity functionals and ordered profinite supports

There is an exact scale-homogeneous averaging rule for interval capacities. If an optimizer for this rule has a support avoiding forward profinite squares at distinct times, then its time marginal is uniform. Overlapping rescalings also constrain the way its residue distribution varies in time. The support assumption is additional. In particular, absence of integer square gaps does not by itself pass to this support condition.

## Homogeneous averaging

For real \(x>0\) take \(D(x)\) to be the legal capacity on \([0,x)\cap\mathbb Z\), where legality excludes nonzero square distances. Write \(\sigma,\bar\sigma\) for the supremum of lower and infimum of upper uniform exponents, respectively. The uniform inequalities compare \(D(y)/D(x)\) to a constant times \((y/x)^s\) for all \(y\ge x\ge1\). These endpoints enclose both ordinary logarithmic exponents. The lower endpoint is positive by [uniform amplification](nested-interval-amplification.md). Fix \(\sigma\le s\le\bar\sigma\). On real measurable functions \(F\) bounded in absolute value by a constant times \(D\), there is a positive linear functional satisfying
\[
 \Phi(D)=1,\qquad\Phi(o(D))=0,\qquad \Phi(F(c\,\cdot))=c^s\Phi(F)\quad(c>0).
\]
The second equality refers to functions in this space with the indicated decay at infinity.

Put \(g(u)=e^{-su}D(e^u)\). On any interval of fixed length its values are uniformly comparable by monotonicity and partition into shorter integer intervals. There are intervals \([a_j,b_j]\), \(a_j\to\infty\), with
\[
 (g(a_j)+g(b_j))/\int_{a_j}^{b_j}g(u)\,du\longrightarrow0.
\]
Otherwise \(\int_a^b g\le K(g(a)+g(b))\) for all \(b>a\ge a_0\). If the tail integral is infinite, \(J(b)=\int_{a_0}^b g\) is then comparable to \(g(b)\) for large \(b\), using the last unit interval for the lower bound. Hence \(J'\gg J\) a.e., implying a uniform lower exponent strictly above \(s\). If the integral is finite, local comparability implies \(g(b)\to0\). Now \(J(a)=\int_a^\infty g\) is comparable to \(g(a)\) and \(J'\ll-J\) in the sense \(J'\le-cJ\) a.e. This gives an upper exponent strictly below \(s\). Bounded initial scales change only the constants. Both cases contradict the endpoints.

Take a weak-star cluster point of integration of \(e^{-su}F(e^u)\) over these intervals divided by \(\int g\), in the dual of the weighted supremum norm space. A fixed shift of the integration endpoints has negligible relative cost by local comparability. Substitution proves homogeneity simultaneously for all fixed \(c\).

## Residue capacities and schedules

Let \(G=\widehat{\mathbb Z}\), \(Q=\{w^2:w\in G\}\) including zero. For a clopen \(U\subset G\) define \(V(U)=\Phi(D_U)\), restricting the admissible integers to residues in \(U\). For compact \(C\) use the infimum over clopen neighborhoods. Every nonempty open set contains a cylinder of positive price. In fact a residue class modulo \(m\) has price
\[
 r(mr)^{-s},\qquad r=\operatorname{sf}(m).
\]
It splits into \(r\) classes modulo the square \(mr\). A square divisible by \(m\) must be divisible by \(mr\), so the classes contribute independently. Each has price \((mr)^{-s}\) by dilation, up to bounded rounding errors which vanish under \(\Phi\).

Place finitely many compact residue sets \(C_i\) on real time intervals \(I_i\subset[0,1]\). Require for distinct slots \(i,j\) that \(C_j-C_i\) miss \(Q\) whenever an interior time of \(I_i\) can precede an interior time of \(I_j\). Thus overlapping interiors require both directions. Then
\[
                       \sum_i |I_i|^s V(C_i)\le1.                    \tag{1}
\]
Enlarge all sets to clopen neighborhoods preserving the exclusions, by compactness. At length \(x\) put legal sets with those residues in the respective open intervals scaled by \(x\). Their individual capacities equal \(D_{U_i}(|I_i|x)+O(1)\), since translation by a multiple of a defining modulus aligns each interval up to bounded endpoint shifts. The exclusions prevent square gaps and overlap of points. Apply \(\Phi\) and homogeneity. Zero-length slots may be omitted.

## Optimizing measures

Suppose a probability measure \(\mu\) on \([0,1]\times G\) obeys
\[
             \mu(I\times C)\le |I|^s V(C)                              \tag{2}
\]
for closed intervals and compact residue sets. For example, choose measurably an optimizer \(A_x\) at each scale and represent by a measure the positive functional on continuous \(f\) given by
\[
 \Phi\left(x\mapsto\sum_{n\in A_x} f(n/x,n)\right).
\]
Its mass is 1. To check (2), first majorize continuous tests supported on a slightly enlarged time interval and clopen neighborhood by the corresponding restricted capacity as above, then take the infimum. This example does not ensure the next hypothesis.

Assume the support \(K\) has no pair \((t,z),(u,v)\) with \(t<u,\ v-z\in Q\). Write \(Z_I\) for the residue projection of \(K\) over \(I\), and \(Z_t=Z_{\{t\}}\). Since \(0\in Q\), time is a continuous function of the residue on the compact projection of \(K\).

For a partition into positive-length intervals \(I_i\), choose positive \(c_i\) with \(\sum c_i|I_i|=1\). Place the bins consecutively with new widths \(c_i|I_i|\). To use (1), trim original bins to disjoint compact subintervals and use the residue projections there. Apply (2) to each trimmed bin, then let trimming vanish. Time has no atoms by (2). Hence
\[
                     \sum_i c_i^s\mu(I_i\times G)\le1 .
\]
Equality at all \(c_i=1\) and the first derivative in every direction tangent to the width constraint show that \(\mu(I_i\times G)=|I_i|\). Thus time is Lebesgue uniform.

For \(s<1\) we have exactly \(V(Z_I)=|I|^{1-s}\) for each closed interval. The lower bound for positive length follows by (2). For the upper bound, keep the middle bin \(I\) intact and trim the complement away from its endpoints. By (2) the two complementary bins contribute at least their trimmed lengths to (1). Let trimming vanish. Singletons follow by inclusion in shrinking intervals.

Still assuming \(s<1\), let \(u\) be the first time with \((C-Z_u)\cap Q\ne\varnothing\), and \(v\) the last time with \((Z_v-C)\cap Q\ne\varnothing\), for any compact \(C\). Use 1 for missing first contact and 0 for missing last contact. Then
\[
                         V(C)\le ((v-u)_+)^{1-s}.                       \tag{3}
\]
For \(u<v\) replace the middle bin by \(C\) and repeat the upper bound proof. Otherwise place \(C\) on an arbitrarily short interval about a cut in \([v,u]\) (one-sided at an endpoint), trimming the two other intervals strictly away from the cut. Taking their lengths up to the complementary lengths gives the bound by sending the middle width to zero. Thus each nonempty cylinder has both contacts with \(u<v\). Shrinking cylinders to any given \(y\in G\) gives by compactness some \(u\le v\) and points \(z_u\in Z_u,z_v\in Z_v\) with \(y-z_u,z_v-y\in Q\). For \(y\) in the support projection the two extreme contact times coincide at its own time.

## A one-sided variation using overlaps

Disintegrate \(\mu=dt\,\mu_t\) and fix a clopen \(U\). If throughout an open time interval \(J\) there is no tie with
\[
                z\in Z_t\cap U,\quad v\in Z_t\setminus U,\quad v-z\in Q,
\]
then \(f(t)=\mu_t(U)\) has a nonincreasing representative on \(J\). If neither direction of contact occurs it is constant there a.e.

Take a nonnegative piecewise linear tent \(h\) supported compactly in \(J\cap(0,1)\). For small \(\epsilon>0\) move times of \(U\) by \(\psi(t)=t-\epsilon h(t)\), strictly increasing, leaving the other times fixed. Claim
\[
              \int_0^1 [\psi'(t)^s f(t)+1-f(t)]\,dt\le1.               \tag{4}
\]
Here are details to address coincident original times. On a compact neighborhood of the tent support inside \(J\), the excluded direction from \(U\) to its complement is absent even at sufficiently close distinct times, by compactness. Choose \(\epsilon\) with maximum displacement less than one third of this tolerance. Outside the tent keep unsplit bins. Inside it first discard arbitrarily small strips about the endpoints. Subdivide the remainder into bins on which \(\psi\) is affine, of mesh smaller than both one third of the tolerance and the minimum displacement there. Trim all bins to make them disjoint compact intervals. Split each moving bin \(I\) into \(Z_I\cap U\) scheduled on \(\psi(I)\) and \(Z_I\setminus U\) on \(I\).

Within a split bin the moved slot lies strictly earlier, and the near-tie exclusion applies. For different original bins, contacts in original order are excluded by the support hypothesis. A reversed order is possible only from moved \(U\) to unmoved complement at nearby original times, again excluded. Bins outside the tent are not crossed since \(\psi\) fixes the endpoints. Equation (1) thus applies, and (2) bounds the contribution of each slot from below by the original mass times the corresponding slope to power \(s\). Remove trimming and the endpoint strips to obtain (4).

The right derivative at zero gives \(\int h'f\ge0\). Tents comparing adjacent interval averages imply the asserted monotonicity by differentiation of integrals. Applying the result to the complement gives the constant case. In particular every open time interval must contain nontrivial equal-time contacts. Otherwise all conditional cylinder masses are constant a.e. there, so by a countable generating family the residue law is independent of time there. This contradicts time being a function of residue.

## Comparison across exponents

At \(s=1\), the exact price of one class modulo \(m\) is \(1/m\). Hence (2) on these classes and their union forces \(\mu\) to be the product of Lebesgue and profinite Haar measures. Its support violates ordered avoidance.

Suppose an ordered measure as above exists for \(\sigma<s<1\). For any \(\sigma\le t<s\) choose any homogeneous functional of exponent \(t\) and write \(V_t\) for its price, \(V_s=V\). Take the closed middle halves \(I_i\) of the \(k\) equal time bins. Then
\[
                  \frac1k\sum_i \frac{V_t(Z_{I_i})}{V_s(Z_{I_i})}
                       \le 2^{1-s} k^{t-s}.
\]
Indeed use (1) of exponent \(t\) scheduling these residue sets on the full consecutive bins of length \(1/k\). For the denominator use saturation at exponent \(s\). By clopen approximation there must thus be clopen sets \(U\) with arbitrarily small \(V_t(U)/V_s(U)\). In particular, comparison \(V_t\ge cV_s\) on all clopen sets with any uniform \(c>0\) would rule out an ordered optimizer at \(s\). Although single residue classes have \(V_t\ge V_s\), these capacities need not be additive on unions.

## Remaining gap

The [separated profinite couplings](profinite-square-couplings-at-positive-relative-capacity.md) allow the square sign to reverse relative to time. The variation above identifies necessary equal-time contacts even if all forward contacts at distinct times are absent. We do not know that a full-mass measure satisfying (2) has an ordered avoiding support, or that the displayed conditions would rule one out. They do not prove or disprove convergence.
