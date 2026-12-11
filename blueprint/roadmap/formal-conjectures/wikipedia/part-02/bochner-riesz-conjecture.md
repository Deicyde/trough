---
declaration: theorem
origin: cited
lean: BochnerRiesz.bochner_riesz_conjecture, BochnerRiesz.bochner_riesz_conjecture₃
statement: formalized
---

# Bochner-Riesz conjecture

> Given $\delta\in\mathbb{R}$, the Bochner-Riesz Mean is defined as
> $B_\delta f(x) = \int_{\mathbb{R}^n} e^{2\pi i x\cdot\xi} (1 - |\xi|^2)_+^\delta
> \widehat{f}(\xi)d\xi$ for a Schwartz function $f: {\mathbb{R}^n} \to \mathbb{C}$.
> The Bochner-Riesz conjecture states that this
> extends to a bounded operator in $L^p({\mathbb{R}^n})$ for $1\lt p\lt \infty$ if and only if
> $\delta > \max\{0, n|1/2 - 1/p|- 1/2\}$.
> It is known that $\delta > \max\{0, n|1/2 - 1/p|- 1/2\}$ implies $L^p$-boundedness, so only
> the other direction is stated in here. Since the Schwartz space is dense in $L^p({\mathbb{R}^n})$
> for $1\lt p\lt \infty$, then it suffices to prove that it is bounded operator for such functions.
> The cases $n=1$, $n=2$ have already been solved, and [OpenAI](https://github.com/openai/math/tree/main/preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026)
> claims to have solved case $n=3$.
>
> *Reference:* [source](https://en.wikipedia.org/wiki/Bochner%E2%80%93Riesz_mean)

*Quoted from [FormalConjectures/Wikipedia/BochnerRieszConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/BochnerRieszConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 1 test statement, counted here but not shown.

## `BochnerRiesz.bochner_riesz_conjecture`

Open: stated without proof.

> Bochner-Riesz conjecture.
> For $4\le n$, $1\lt p\lt \infty$, and $\delta > \max\{0, n|1/2 - 1/p|- 1/2\}$,  there is a constant
> $C > 0$, such that for any Schwartz map $f: {\mathbb{R}^n} \to \mathbb{C}$, we have
> $\|B_\delta f(x)\|_{L^p} \le C\|f(x)\|_{L^p}$.

```lean
theorem bochner_riesz_conjecture {n : ℕ} {δ : ℝ} {p : NNReal} (hp : 1 < p)
  (hn : 4 ≤ n) (hδ : δ > max (n * |1/2 - 1/(p:ℝ)| - 1/2) 0) :
  ∃ C : NNReal, C > 0 ∧ ∀ f : SchwartzMap (EuclideanSpace ℝ (Fin n)) ℂ,
  eLpNorm (bochnerRieszMean δ f) p ≤ C * eLpNorm f p
```

Category `research open`; AMS [42 Harmonic analysis on Euclidean spaces](../../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md). Declared in [FormalConjectures/Wikipedia/BochnerRieszConjecture.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/BochnerRieszConjecture.lean#L77).

## `BochnerRiesz.bochner_riesz_conjecture₃`

Open: stated without proof.

> Bochner-Riesz conjecture.
> For $1\lt p\lt \infty$, and $\delta > \max\{0, n|1/2 - 1/p|- 1/2\}$, there is a constant
> $C > 0$, such that for any Schwartz map $f: {\mathbb{R}^3} \to \mathbb{C}$, we have
> $\|B_\delta f(x)\|_{L^p} \le C\|f(x)\|_{L^p}$. This has been claimed by [OpenAI](https://github.com/openai/math/tree/main/preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026)

```lean
theorem bochner_riesz_conjecture₃ {δ : ℝ} {p : NNReal} (hp : 1 < p)
  (hδ : δ > max (3 * |1/2 - 1/(p:ℝ)| - 1/2) 0) :
  ∃ C : NNReal, C > 0 ∧ ∀ f : SchwartzMap (EuclideanSpace ℝ (Fin 3)) ℂ,
  eLpNorm (bochnerRieszMean δ f) p ≤ C * eLpNorm f p
```

Category `research open`; AMS [42 Harmonic analysis on Euclidean spaces](../../by-subject/part-02/42-harmonic-analysis-on-euclidean-spaces/README.md). Declared in [FormalConjectures/Wikipedia/BochnerRieszConjecture.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/BochnerRieszConjecture.lean#L89).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/BochnerRieszConjecture.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/BochnerRieszConjecture.lean)
- [source](https://en.wikipedia.org/wiki/Bochner%E2%80%93Riesz_mean)
