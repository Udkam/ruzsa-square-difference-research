# A zero lower tail for genuine long semiprime affine conflicts

Let $A_0\subset I_n$ be any prescribed full-interval square-difference-free extremizer. Fix $\varepsilon>0$, and take $Q$ to be the longest initial prime product, omitting 3 but including 2, with $Q\le(\log n)^{\varepsilon/8}$. For all sufficiently large $n$ put
$$
                        W=Q^2n,\qquad A=Q^2A_0\subset I_W.
$$
This preserves every old low-seed point, and $S=|A|=D(n)\ge D(W)/Q^2$ by ordinary interval partition. Thus the enlarged seed has the same growth exponent as the exact capacity at the original width, and loses at most a power of the logarithm against the exact enlarged capacity. It need not itself be an exact $I_W$ extremizer.

For a genuine high seed $B\subset I_W$ and integer $W\le m\le16W$, count the actual square edges in $A+mB$ restricted to high gaps
$$
                       h=b'-b=3p\in[W/4,3W/4],\qquad
                 p\equiv3\pmod4\text{ prime}.                       \tag{1}
$$
Call the count $F_m$. No point deletions or phase changes are applied in defining $F_m$. The induced genuine square graph still includes edges at other high gaps, which this count does not measure.

## Almost every unshifted coefficient has zero selected conflicts

Take any prime $\ell\mid Q$. For large $n$, every gap (1) is coprime to $\ell$, since $\ell\ne3$ and the prime $p\asymp W$ is much larger than the prime factors of $Q$. If $v_\ell(m)=1$, then every potential mixed difference
$$
                            mh+(a'-a)
$$
has $\ell$-adic valuation exactly one, because $\ell^2\mid a'-a$. Consequently $F_m=0$ on every such slope. The fraction of slopes missing all these guards is
$$
                   \prod_{\ell\mid Q}(1-1/\ell+1/\ell^2)
                        +O(Q^2/W)=o(1).                                \tag{2}
$$
Indeed, forbidding valuation one omits exactly $\ell-1$ residues modulo $\ell^2$. The Chinese remainder theorem gives the claimed proportion on full periods, with the displayed error from the partial period. The product tends to zero by the divergence of the reciprocals of primes, since the omitted prime 3 is fixed and the initial product runs through longer prefixes. In particular for any valid $B$, almost every slope has zero counted edges. This concerns the unshifted integer coefficient, not a modular approximation of the output graph.

## The genuine mean remains at the previous lower-bound order

For any prescribed full-interval high extremizer at width $W$, take a genuine $o(D(W))$ edit $B$ with at least $\gg_\varepsilon D(W)^2/(\log W)^{1+\varepsilon/2}$ directed high pairs of type (1), as in the semiprime planting theorem. For each such actual $h$, the same conductor estimate gives
$$
         R_A(h)\ge S^2-\sqrt h\,T_h(A)=(1-o(1))S^2 .                  \tag{3}
$$
This remains valid for the dilated low seed: the $h\asymp W$ residue fibres in $I_W$ contain only $O(1)$ positions, and $S\gg W^\gamma/Q^2\gg\sqrt W$ from uniform amplification with $\gamma>1/2$. Nothing in (3) requires a low exact extremizer at the enlarged width. [Conductor estimate and genuine high-seed planting](conductor-square-root-energy-and-semiprime-high-gaps.md)

For each ordered low pair of difference $d$, the allowable roots $r$ for $r^2=mh+d$ as $m$ ranges from $W$ to $16W$ occupy an interval containing a full system of residues modulo $h$. This uses $h\in[W/4,3W/4]$ and $|d|<W$. Every root of $d$ modulo $h$ therefore gives an actual slope and an actual square edge. Summing (3) over the high pairs yields
$$
 \frac1{15W+1}\sum_{m=W}^{16W} F_m
       \gg_\varepsilon \frac{S^2 D(W)^2}{W(\log W)^{1+\varepsilon/2}}
       \gg_\varepsilon \frac{D(W)^4}{W(\log W)^{1+\varepsilon}}.     \tag{4}
$$
Here $Q^4\le(\log n)^{\varepsilon/2}$. Equations (2) and (4) hold for the same seeds and the same unshifted edge count. Thus this precise logarithmic-order first moment can coexist with a lower tail identically zero on a proportion tending to one. The dilation costs only $W/n\le(\log n)^{\varepsilon/4}$ in width.

## Phases at most three kill every counted edge at any slope

For any chosen integer $m\in[W,16W]$ set
$$
                         s_b=((2-m)b)\bmod4\in\{0,1,2,3\}
                         \qquad(b\in B).
$$
Place the whole copy $A+mb+s_b$ in row $b$. Every row is legal and the rows are disjoint and correctly ordered, since their internal span is at most $W-Q^2$ and $m\ge W$. For every selected gap (1), the physical difference satisfies
$$
                mh+(a'-a)+(s_{b'}-s_b)\equiv2h\equiv2\pmod4,
$$
so no selected edge survives. This uses one phase per row, not one correction per edge. It preserves all input labels and applies even to the slopes supporting the unshifted mean in (4).

These statements exclude a uniform positive lower tail for the selected long $3p$ edges on peak-sized, fully retained inputs once subpower dilation or these small phases are permitted. They leave open whether unscaled exact low extrema at the same width have positive lower tails, and whether enough other square-gap types remain to obstruct a fully legal product. The high seed update used for (4) is the existing genuine perturbation theorem, rather than an assertion that every untouched high extremizer already has such gaps.

The integer verifier uses $n=23,Q=10,W=2300$. It preserves all ten points of an exact low seed and independently checks 200 genuine high points. Their 224 selected high pairs occupy 13 different $3p$ gaps. The exact unshifted edge total is 77,322 over 34,501 slopes, of which 33,277 have zero counted edges. The candidate-root sums were compared with direct physical pair counting at selected slopes, and the phase law was checked for every coefficient residue modulo four. [Integer verifier](../../work/check_zero_lower_tail_semiprime_affine.py)
