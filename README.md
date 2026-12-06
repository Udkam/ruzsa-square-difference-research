# Square-Difference-Free Sets: Local Avoidance, Phase Transitions, and Lean 4 Formalizations

Research repository on Ruzsa's (1984) growth-exponent problem for square-difference-free sets, combining analytic/combinatorial preprints, Lean 4 (`v4.36.0` / Mathlib) formalizations, and standalone integer/rational verification certificates.

- **Status of Ruzsa's main problem:** Whether $\lim_{N\to\infty} \frac{\log D(N)}{\log N}$ exists remains **open** ($a := \liminf \log_N D(N)$, $b := \limsup \log_N D(N)$).
- **License:** Apache-2.0 (`LICENSE`).

---

## Key Results in This Repository

### 1. Simultaneous Local Square-Difference Avoidance (13-page Preprint)
- **PDF & LaTeX:** [`paper/submission/local-square-avoidance/manuscript.pdf`](paper/submission/local-square-avoidance/manuscript.pdf) · [`manuscript.tex`](paper/submission/local-square-avoidance/manuscript.tex)
- **Five unconditional theorems in ZFC:**
  1. **Fixed finite prime sets (`Theorem 1.1`):** For every finite set of primes $S$, $\lim_{N\to\infty} \frac{\log F_S(N)}{\log N} = \tau_S$ exists and equals the supremum of explicit modular-dyadic layout exponents ($\tau_{\{5\}}=\log_{25}10$, $\tau_{\{3\}}=\log_{18}6$).
  2. **Uniform predecessor compression (`Theorem 1.2`):** Non-asymptotic upper bound for the abstract digit-packing capacity $H_S(\log N) \ge F_S(N)$, proving $\lim_{N\to\infty} \log_N F_{\{p \le y(N)\}}(N) = \tau_* := \sup_{S\text{ finite}} \tau_S$ whenever $y(N)\to\infty$ with $y(N)\log(2+y(N)) = o(\log N)$.
  3. **Sharp phase transition of abstract local packings (`Theorem 1.3`):** Permutation-lifted residue codes $\Phi_{p,\pi_p}(x) = \pi_p(x\bmod p) + p\lfloor x/p\rfloor$ force $\liminf \log_N H_{S_N}(\log N) \ge \min(1, \theta\log 2)$ once $|S_N \cap \{p \equiv 1 \bmod 4\}| \sim \theta \log N$, and $N \le H_{S_N}(\log N) < 2N$ (strict-budget $H_{S_N}^<(\log 2^r) = 2^r$) once $\theta > 2/\log 2$ (in particular for $S_N=\{p \le (\log N)^B\}$, $B>1$).
  4. **Moving-cutoff bridge & subpower clique collapse (`Theorem 1.4`):** Uniformly for $1 \le H \le N$, $B_{S_N}(N,H) = (N/H)^{\tau_*} D(H) N^{o(1)}$; unconditionally via Heath-Brown's (1995) quadratic character large sieve, integer-square-free local-square cliques satisfy $J_{\{p \le (\log N)^B\}}^-(N) \ll_{B,\varepsilon} N^{2/B+\varepsilon}$ and $J_{\{p \le Y(N)\}}^-(N) = N^{o(1)}$ whenever $\frac{\log Y(N)}{\log\log N} \to \infty$.
  5. **Negative-Gauss sign cells & the Ankeny threshold (`Theorem 1.5`):** Arbitrary subsets admit $e^H$-cell decompositions into purely negative-real prime Gauss certificates ($G_{b/p} = -1/\sqrt{p} < 0$, $F_\sigma \equiv 1$ on $Z_\sigma$) with $(-\Re G_\theta)_+$-norm $O(\sqrt{(\log H)/H}) \to 0$; moreover, subset-normalized prime-band restriction blows up at every sub-Ankeny scale $Q = 2(\log n)^A$ ($1 \le A < 2$).

### 2. Certified All-Scale Lower Bound: $a \ge 0.7580764615$
- **Writeup:** [`paper/drafts/monotone-time-changes-for-joint-prime-alphabets.md`](paper/drafts/monotone-time-changes-for-joint-prime-alphabets.md)
- **Result:** Applies an exact monotone integer change of time to the $(5,43)$ schedule and the full doubled $(19,23)$ graph ($13{,}286{,}025$ intervals), certifying in exact integer/rational arithmetic that for all $X, M \ge 1$,
  $$D(XM) \gg X^{0.7580764615} D(M), \qquad \liminf_{N\to\infty} \frac{\log D(N)}{\log N} \ge 0.7580764615$$
  (with rational budget surplus $48259 / 10^{13}$ over $\alpha = 1516152923 / 2000000000$, improving on $0.7580758319355759$).

### 3. Selected Structural Notes & Counterexamples (`paper/drafts/`)
- [`prescribed-smooth-capacity-under-all-square-window-bounds.md`](paper/drafts/prescribed-smooth-capacity-under-all-square-window-bounds.md): Hereditary families obeying all square-step progression window bounds whose logarithmic growth exponent still oscillates across prescribed intervals $[a,b] \subset (\tau_*, 1)$.
- [`homogeneous-counterexample.md`](paper/drafts/homogeneous-counterexample.md): Failure of pure homogeneous kernel convergence without arithmetic structure.
- [`infinite-near-extremizer.md`](paper/drafts/infinite-near-extremizer.md) & [`recurrent-patterns.md`](paper/drafts/recurrent-patterns.md): Infinite square-difference-free sets simultaneously approaching finite scale extremizers up to polylogarithmic factors (source in [`paper/submission/square-difference-free-sets/manuscript.tex`](paper/submission/square-difference-free-sets/manuscript.tex)).

---

## Quick Verification & Build Commands

### A. Python Standard-Library Certificates (seconds, no third-party packages required)

```powershell
# 1. Verify the 0.7580764615 lower-bound rational budget certificate (~3s)
python -B work/phased_interval_retiming.py --alternate-chords work/nested_goal_retimed_chords.txt --alpha 0.7580764615

# 2. Verify the standalone (5,43) monotone endpoint map certificate at 0.7580764250805 (~3s)
python -B work/phased_interval_retiming.py

# 3. Verify permutation-lifted valuations, H_S(log 32)=32 / H_S(log 64)=64 witnesses, pseudosquares, and D(50)=14 negative-Gauss sign cells (~3s)
python -B work/check_permutation_lifted_and_sign_cells.py
```

*(Full regeneration of `work/nested_goal_retimed_chords.txt` from the $13{,}286{,}025$-interval DAG via `work/search_nested_longest_paths.cpp` is documented at the end of [`monotone-time-changes-for-joint-prime-alphabets.md`](paper/drafts/monotone-time-changes-for-joint-prime-alphabets.md).)*

### B. Lean 4 Formalizations (`v4.36.0` + Mathlib)

Toolchain and exact Mathlib commit are pinned in [`lean-toolchain`](lean-toolchain) and [`lake-manifest.json`](lake-manifest.json). All modules in [`MathlibResearch/`](MathlibResearch/) use only standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

```powershell
lake exe cache get
lake build MathlibResearch
lake env lean MathlibResearch/PermutationLiftedPackings.lean
```

Key Lean entry points:
- [`MathlibResearch/PermutationLiftedPackings.lean`](MathlibResearch/PermutationLiftedPackings.lean): Exact preservation of $p^k$-divisibility and $p^k$-congruence cylinders under $\Phi_{p,\pi}$, shared dyadic time-bin inequality $2^j(y-x)<N$, and two-center common-kernel uniqueness.
- [`MathlibResearch/Extremal.lean`](MathlibResearch/Extremal.lean), [`GrowthExponent.lean`](MathlibResearch/GrowthExponent.lean), [`PowerScaleGrowth.lean`](MathlibResearch/PowerScaleGrowth.lean), [`NearMultiplicativity.lean`](MathlibResearch/NearMultiplicativity.lean): Extremal function $D(N)$, all-scale ranked amplification, and cross-scale convergence criteria.
- [`MathlibResearch/Base16Upper.lean`](MathlibResearch/Base16Upper.lean), [`Transfer205.lean`](MathlibResearch/Transfer205.lean), [`ModularSix.lean`](MathlibResearch/ModularSix.lean), [`DigitPositionExample.lean`](MathlibResearch/DigitPositionExample.lean): Certified finite modular capacities and explicit counterexamples.

---

## 中文导览（Repository Overview in Chinese）

本仓库围绕 Ruzsa（1984）提出的**无平方差集合增长指数收敛性问题**（对 $D(N)=\max\{|A|:A\subseteq\{0,\dots,N-1\},\ \forall x<y\in A,\ y-x\neq k^2\}$，$\lim_{N\to\infty}\frac{\log D(N)}{\log N}$ 是否存在）整理理论预印本、数值下界证书与 Lean 4 形式化证明：

- **主猜想状态**：原极限是否存在目前**仍未解决**（仓库严格区分已证明的无条件定理与仍开放的跨尺度主问题）。
- **核心理论稿件**：[`paper/submission/local-square-avoidance/manuscript.pdf`](paper/submission/local-square-avoidance/manuscript.pdf)（13 页英文论文，给出固定有限素数集增长指数存在性 $\tau_S$、一致前驱压缩界 $\tau_*$、抽象局部打包在 $y(N)\asymp(\log N)\log\log N$ 处的置换提升锐相变、移动无平方因子核截断桥接与大筛局部团次幂坍缩 $J_{\{p\le Y(N)\}}^-(N)=N^{o(1)}$，以及负实 Gauss 符号胞腔与 Ankeny 阈值爆破）。
- **全尺度下界证书**：[`paper/drafts/monotone-time-changes-for-joint-prime-alphabets.md`](paper/drafts/monotone-time-changes-for-joint-prime-alphabets.md) 证明并精确有理核验 $D(XM)\gg X^{0.7580764615}D(M)$，给出 $\liminf_{N\to\infty}\frac{\log D(N)}{\log N}\ge 0.7580764615$。
- **Lean 4 形式化库**：[`MathlibResearch.lean`](MathlibResearch.lean) 汇总全部本地模块，固定于 `leanprover/lean4:v4.36.0`。

## AI Disclosure

Large language models and agentic coding assistants (OpenAI GPT/Codex and Google DeepMind Antigravity) contributed substantially to mathematical exploration, proof derivation, Lean 4 formalization, finite verification scripts, and manuscript drafting in this repository; see [`paper/submission/manuscript-brief.md`](paper/submission/manuscript-brief.md) and Section 7 of [`manuscript.tex`](paper/submission/local-square-avoidance/manuscript.tex).
