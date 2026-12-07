# Square-Difference-Free Sets: Local Avoidance, Phase Transitions, and Lean 4 Formalizations

Research repository on Ruzsa's (1984) growth-exponent problem for square-difference-free sets, combining analytic/combinatorial preprints, Lean 4 (`v4.36.0` / Mathlib) formalizations, and standalone integer/rational verification certificates.

- **Status of Ruzsa's main problem:** Whether $\lim_{N\to\infty} \frac{\log D(N)}{\log N}$ exists remains **open** ($a := \liminf \log_N D(N)$, $b := \limsup \log_N D(N)$).
- **License:** Apache-2.0 (`LICENSE`).

---

## Key Results in This Repository

### 1. Simultaneous Local Square-Difference Avoidance (18-page Preprint)
- **PDF & LaTeX:** [`paper/submission/local-square-avoidance/manuscript.pdf`](paper/submission/local-square-avoidance/manuscript.pdf) · [`manuscript.tex`](paper/submission/local-square-avoidance/manuscript.tex)
- **Seven theorems in ZFC:**
  1. **Fixed finite prime sets (`Theorem 1.1`):** For every finite set of primes $S$, $\lim_{N\to\infty} \frac{\log F_S(N)}{\log N} = \tau_S$ exists and equals the supremum of explicit modular-dyadic layout exponents ($\tau_{\{5\}}=\log_{25}10$, $\tau_{\{3\}}=\log_{18}6$).
  2. **Uniform predecessor compression (`Theorem 1.2`):** Non-asymptotic upper bound for the abstract digit-packing capacity $H_S(\log N) \ge F_S(N)$, proving $\lim_{N\to\infty} \log_N F_{\{p \le y(N)\}}(N) = \tau_* := \sup_{S\text{ finite}} \tau_S$ whenever $y(N)\to\infty$ with $y(N)\log(2+y(N)) = o(\log N)$.
  3. **Sharp phase transition of abstract local packings (`Theorem 1.3`):** Permutation-lifted residue codes $\Phi_{p,\pi_p}(x) = \pi_p(x\bmod p) + p\lfloor x/p\rfloor$ force $\liminf \log_N H_{S_N}(\log N) \ge \min(1, \theta\log 2)$ once $|S_N \cap \{p \equiv 1 \bmod 4\}| \sim \theta \log N$, and $N \le H_{S_N}(\log N) < 2N$ (strict-budget $H_{S_N}^<(\log 2^r) = 2^r$) once $\theta > 2/\log 2$ (in particular for $S_N=\{p \le (\log N)^B\}$, $B>1$).
  4. **Moving-cutoff bridge & subpower clique collapse (`Theorem 1.4`):** Uniformly for $1 \le H \le N$, $B_{S_N}(N,H) = (N/H)^{\tau_*} D(H) N^{o(1)}$; unconditionally via Heath-Brown's (1995) quadratic character large sieve, integer-square-free local-square cliques satisfy $J_{\{p \le (\log N)^B\}}^-(N) \ll_{B,\varepsilon} N^{2/B+\varepsilon}$ and $J_{\{p \le Y(N)\}}^-(N) = N^{o(1)}$ whenever $\frac{\log Y(N)}{\log\log N} \to \infty$.
  5. **Negative-Gauss sign cells & the Ankeny threshold (`Theorem 1.5`):** Arbitrary subsets admit $e^H$-cell decompositions into purely negative-real prime Gauss certificates ($G_{b/p} = -1/\sqrt{p} < 0$, $F_\sigma \equiv 1$ on $Z_\sigma$) with $(-\Re G_\theta)_+$-norm $O(\sqrt{(\log H)/H}) \to 0$; moreover, subset-normalized prime-band restriction blows up at every sub-Ankeny scale $Q = 2(\log n)^A$ ($1 \le A < 2$).
  6. **Bounded pseudosquare witnesses & sharp kernel elimination (`Theorem 1.6`):** Smooth multiplicative large-sieve reduction $D(N) = F_{\{p \le N^\varepsilon\} \cup T_\varepsilon(N)}(N)$ with $|T_\varepsilon(N)| \le \lceil 2/\rho(2/\varepsilon)\rceil = O_\varepsilon(1)$ unconditionally ($T_\varepsilon(N)=\varnothing$ for $\varepsilon > \frac{1}{4\sqrt{e}}$ by Burgess and at $c_0(\log N)^2$ under GRH), paired with sharp $(2M-1)|A'| \ge |A| D(M)$ quotient-shift kernel elimination.
  7. **Certified all-scale lower bound (`Theorem 1.7`):** $\tau_* \ge \tau_{S_0} \ge 0.75807646554$ and $D(XM) \gg X^{0.75807646554} D(M)$ for all $X, M \ge 1$ via word exchanges, $40$ interleaved $2^{20}$-cell integer-clock and midpoint-widening sweeps on doubled $(19,23)$, endpoint retiming on $(5,43)$, and a $317$-leaf binary first-return dictionary.

### 2. Certified All-Scale Lower Bound: $a \ge 0.75807646554$
- **Writeup:** [`paper/drafts/interleaved-retiming-and-binary-return-amplification.md`](paper/drafts/interleaved-retiming-and-binary-return-amplification.md) · [`monotone-time-changes-for-joint-prime-alphabets.md`](paper/drafts/monotone-time-changes-for-joint-prime-alphabets.md)
- **Result:** Combines interleaved midpoint slack-widening and $2^{20}$-cell monotone integer retiming on the doubled $(19,23)$ graph ($13{,}286{,}025$ intervals), the retimed $(5,43)$ schedule, and the $317$-leaf binary first-return dictionary, certifying in exact integer/rational arithmetic that for all $X, M \ge 1$,
  $$D(XM) \gg X^{0.75807646554} D(M), \qquad \liminf_{N\to\infty} \frac{\log D(N)}{\log N} \ge 0.75807646554$$
  (exact rational budget surplus $987 / 10^{13}$ over $\alpha = 37903823277 / 50000000000$, improving on $0.7580758319355759$ by $+6.336\times 10^{-7}$).

### 3. Selected Structural Notes & Counterexamples (`paper/drafts/`)
- [`bounded-pseudosquare-witnesses-and-kernel-elimination.md`](paper/drafts/bounded-pseudosquare-witnesses-and-kernel-elimination.md): Unconditional $O_\varepsilon(1)$ witness reduction $D(N) = F_{\{p\le N^\varepsilon\}\cup T_\varepsilon(N)}(N)$ (`|T_\varepsilon(N)| \le \lceil 2/\rho(2/\varepsilon)\rceil$) via smooth multiplicative large sieve, plus sharp $(2M-1)|A'| \ge |A|D(M)$ quotient-shift kernel elimination formalized in [`MathlibResearch/KernelElimination.lean`](MathlibResearch/KernelElimination.lean).
- [`prescribed-smooth-capacity-under-all-square-window-bounds.md`](paper/drafts/prescribed-smooth-capacity-under-all-square-window-bounds.md): Hereditary families obeying all square-step progression window bounds whose logarithmic growth exponent still oscillates across prescribed intervals $[a,b] \subset (\tau_*, 1)$.
- [`homogeneous-counterexample.md`](paper/drafts/homogeneous-counterexample.md): Failure of pure homogeneous kernel convergence without arithmetic structure.
- [`infinite-near-extremizer.md`](paper/drafts/infinite-near-extremizer.md) & [`recurrent-patterns.md`](paper/drafts/recurrent-patterns.md): Infinite square-difference-free sets simultaneously approaching finite scale extremizers up to polylogarithmic factors (source in [`paper/submission/square-difference-free-sets/manuscript.tex`](paper/submission/square-difference-free-sets/manuscript.tex)).

---

## Quick Verification & Build Commands

### A. Python Standard-Library Certificates (seconds, no third-party packages required)

```powershell
# 1. Verify the 0.75807646554 combined lower-bound rational budget certificate (~8s)
python -B work/verify_combined_lower_bound.py

# 2. Verify smooth large-sieve witness reduction and sharp kernel elimination (~2s)
python -B work/check_kernel_elimination_and_smooth_sieve.py

# 3. Verify permutation-lifted valuations, H_S(log 32)=32 / H_S(log 64)=64 witnesses, pseudosquares, and D(50)=14 negative-Gauss sign cells (~3s)
python -B work/check_permutation_lifted_and_sign_cells.py
```

*(Full regeneration of `work/nested_goal_interleaved_chords.txt` from the $13{,}286{,}025$-interval DAG via `work/search_nested_longest_paths.cpp` is documented in [`interleaved-retiming-and-binary-return-amplification.md`](paper/drafts/interleaved-retiming-and-binary-return-amplification.md).)*

### B. Lean 4 Formalizations (`v4.36.0` + Mathlib)

Toolchain and exact Mathlib commit are pinned in [`lean-toolchain`](lean-toolchain) and [`lake-manifest.json`](lake-manifest.json). All modules in [`MathlibResearch/`](MathlibResearch/) use only standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

```powershell
lake exe cache get
lake build MathlibResearch
lake env lean MathlibResearch/MovingCutoffEquivalence.lean
lake env lean MathlibResearch/PermutationLiftedPackings.lean
lake env lean MathlibResearch/KernelElimination.lean
```

Key Lean entry points:
- [`MathlibResearch/MovingCutoffEquivalence.lean`](MathlibResearch/MovingCutoffEquivalence.lean): Exact $5$-adic moving-cutoff recursion $C_5(25N,H)=10C_5(N,H)$, asymptotic local exponent limit $\lim_{N\to\infty}\frac{\log F_{\{5\}}(N)}{\log N}=\frac{\log 10}{\log 25}$, and logical equivalence (`↔`) between Ruzsa's `GrowthExponentExists` conjecture and moving-cutoff convergence (including $H(N)=\lfloor\sqrt{N}\rfloor$).
- [`MathlibResearch/KernelElimination.lean`](MathlibResearch/KernelElimination.lean): Residue-quotient characterization of $c$-scaled square avoidance, sharp $(2M-1)|A'| \ge |A| D(M)$ simultaneous quotient-shift elimination, iterated multi-kernel elimination, and odd $p$-adic multiplicity witnesses.
- [`MathlibResearch/PermutationLiftedPackings.lean`](MathlibResearch/PermutationLiftedPackings.lean): Exact preservation of $p^k$-divisibility and $p^k$-congruence cylinders under $\Phi_{p,\pi}$, shared dyadic time-bin inequality $2^j(y-x)<N$, and two-center common-kernel uniqueness.
- [`MathlibResearch/Extremal.lean`](MathlibResearch/Extremal.lean), [`GrowthExponent.lean`](MathlibResearch/GrowthExponent.lean), [`PowerScaleGrowth.lean`](MathlibResearch/PowerScaleGrowth.lean), [`NearMultiplicativity.lean`](MathlibResearch/NearMultiplicativity.lean): Extremal function $D(N)$, all-scale ranked amplification, and cross-scale convergence criteria.
- [`MathlibResearch/Base16Upper.lean`](MathlibResearch/Base16Upper.lean), [`Transfer205.lean`](MathlibResearch/Transfer205.lean), [`ModularSix.lean`](MathlibResearch/ModularSix.lean), [`DigitPositionExample.lean`](MathlibResearch/DigitPositionExample.lean): Certified finite modular capacities and explicit counterexamples.

---

## 中文导览（Repository Overview in Chinese）

本仓库围绕 Ruzsa（1984）提出的**无平方差集合增长指数收敛性问题**（对 $D(N)=\max\{|A|:A\subseteq\{0,\dots,N-1\},\ \forall x<y\in A,\ y-x\neq k^2\}$，$\lim_{N\to\infty}\frac{\log D(N)}{\log N}$ 是否存在）整理理论预印本、数值下界证书与 Lean 4 形式化证明：

- **主猜想状态**：原极限是否存在目前**仍未解决**（仓库严格区分已证明的无条件定理与仍开放的跨尺度主问题）。
- **核心理论稿件**：[`paper/submission/local-square-avoidance/manuscript.pdf`](paper/submission/local-square-avoidance/manuscript.pdf)（18 页英文论文，涵盖固定有限素数集增长指数存在性 $\tau_S$、一致前驱压缩界 $\tau_*$、置换提升锐相变、移动核截断桥接与大筛次幂坍缩 $J_{\{p\le Y(N)\}}^-(N)=N^{o(1)}$、负实 Gauss 符号胞腔与 Ankeny 阈值爆破、无条件平滑筛 $O_\varepsilon(1)$ 伪平方见证约化与核消除，以及经严格有理核验的全尺度下界 $\tau_*\ge 0.75807646554$）。
- **全尺度下界证书**：[`paper/drafts/interleaved-retiming-and-binary-return-amplification.md`](paper/drafts/interleaved-retiming-and-binary-return-amplification.md) 与论文第 8 节证明并精确有理核验 $D(XM)\gg X^{0.75807646554}D(M)$，给出 $\liminf_{N\to\infty}\frac{\log D(N)}{\log N}\ge 0.75807646554$。
- **Lean 4 形式化库**：[`MathlibResearch.lean`](MathlibResearch.lean) 汇总全部本地模块，固定于 `leanprover/lean4:v4.36.0`。

## AI Disclosure

Large language models and agentic coding assistants (OpenAI GPT/Codex and Google DeepMind Antigravity) contributed substantially to mathematical exploration, proof derivation, Lean 4 formalization, finite verification scripts, and manuscript drafting in this repository; see [`paper/submission/manuscript-brief.md`](paper/submission/manuscript-brief.md) and Section 9 of [`manuscript.tex`](paper/submission/local-square-avoidance/manuscript.tex).
