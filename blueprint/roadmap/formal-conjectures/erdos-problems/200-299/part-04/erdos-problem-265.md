---
declaration: theorem
origin: cited
lean: Erdos265.erdos_265, Erdos265.erdos_265.variants.limsup_gt_one, Erdos265.erdos_265.variants.super_exponential, Erdos265.erdos_265.variants.kovac_tao, Erdos265.erdos_265.variants.folklore_irrational, Erdos265.erdos_265.variants.folklore_upper_bound
statement: formalized
---

# Erdős Problem 265

> *References:*
> - [erdosproblems.com/265](https://www.erdosproblems.com/265)
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial
>   number theory*. Monographies de L'Enseignement Mathematique (1980).
> - [Er88c] Erdős, P., *On the irrationality of certain series: problems and results*.
>   New advances in transcendence theory (Durham, 1986) (1988), 102–109.
> - [KoTa24] Kovač, V. and Tao, T., *On several irrationality problems for Ahmes series*.
>   [arXiv:2406.17593](https://arxiv.org/abs/2406.17593) (2024).

*Quoted from [FormalConjectures/ErdosProblems/265.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/265.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/265](https://www.erdosproblems.com/265).

The file states 6 research or textbook statements: 2 open and 4 solved. It also has 1 test statement, counted here but not shown.

## `Erdos265.erdos_265`

Open: stated without proof.

> Let $1 \leq a_1 < a_2 < \cdots$ be an increasing sequence of integers. How fast can
> $a_n \to \infty$ grow if $\sum \frac{1}{a_n}$ and $\sum \frac{1}{a_n - 1}$ are both rational?
>
> Determine which functions $f$ can be eventual lower bounds for such a sequence.
> This records all attainable growth bounds without assuming that a fastest sequence exists.

```lean
theorem erdos_265 :
    ∀ f : ℕ → ℕ, f ∈ erdos_265.answer ↔
      ∃ a : ℕ → ℕ, IsRationalPairSequence a ∧ ∀ᶠ n in atTop, f n ≤ a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/265.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/265.lean#L61).

## `Erdos265.erdos_265.variants.limsup_gt_one`

Open: stated without proof.

> It remains open whether one can achieve $\limsup a_n^{1/2^n}>1$.
> The infinitely-often formulation also covers an infinite limsup.

```lean
theorem erdos_265.variants.limsup_gt_one :
    ∃ a : ℕ → ℕ, IsRationalPairSequence a ∧
      ∃ c : ℝ, 1 < c ∧ ∃ᶠ n in atTop, c ^ (2 ^ n) ≤ (a n : ℝ)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/265.lean, line 128](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/265.lean#L128).

## `Erdos265.erdos_265.variants.super_exponential`

Solved: stated here without proof.

> Erdős believed $a_n^{1/n}\to\infty$ to be possible.
> This follows from the doubly exponential construction of Kovač and Tao [KoTa24].

```lean
theorem erdos_265.variants.super_exponential :
    ∃ a : ℕ → ℕ, IsRationalPairSequence a ∧
      Tendsto (fun n : ℕ ↦ (a n : ℝ) ^ (1 / (n : ℝ))) atTop atTop
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/265.lean, line 136](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/265.lean#L136).

## `Erdos265.erdos_265.variants.kovac_tao`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000012](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000012).

> Kovač and Tao [KoTa24] proved that such a sequence can grow doubly exponentially:
> $a_n^{1/\beta^n}\to\infty$ for some $\beta>1$.

```lean
theorem erdos_265.variants.kovac_tao :
    ∃ β : ℝ, 1 < β ∧ ∃ a : ℕ → ℕ, IsRationalPairSequence a ∧
      Tendsto (fun n : ℕ ↦ (a n : ℝ) ^ (1 / (β ^ n))) atTop atTop
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/265.lean, line 145](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/265.lean#L145).

## `Erdos265.erdos_265.variants.folklore_irrational`

Solved: stated here without proof.

> A folklore result states that $\sum 1/a_n$ is irrational whenever
> $a_n^{1/2^n}\to\infty$.

```lean
theorem erdos_265.variants.folklore_irrational (a : ℕ → ℕ) (ha : StrictMono a)
    (h₀ : 1 ≤ a 0)
    (hg : Tendsto (fun n : ℕ ↦ (a n : ℝ) ^ (1 / (2 ^ n : ℝ))) atTop atTop) :
    Irrational (∑' n, (1 : ℝ) / (a n : ℝ))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/265.lean, line 153](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/265.lean#L153).

## `Erdos265.erdos_265.variants.folklore_upper_bound`

Solved: stated here without proof.

> Such a sequence cannot satisfy $a_n^{1/2^n}\to\infty$, by the folklore irrationality
> criterion.

```lean
theorem erdos_265.variants.folklore_upper_bound (a : ℕ → ℕ)
    (hg : Tendsto (fun n : ℕ ↦ (a n : ℝ) ^ (1 / (2 ^ n : ℝ))) atTop atTop) :
    ¬ IsRationalPairSequence a
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/265.lean, line 162](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/265.lean#L162).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/265.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/265.lean)
- [erdosproblems.com/265](https://www.erdosproblems.com/265)
