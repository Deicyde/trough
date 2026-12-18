---
declaration: theorem
origin: cited
lean: Erdos243.erdos_243, Erdos243.erdos_243.variants.eventually_sylvester_of_sublinear_pos_var, Erdos243.erdos_243.variants.eventually_sylvester_or_exp_repulsion, Erdos243.erdos_243.variants.exists_rational_intFloor_add_const_iff_nonneg
statement: formalized
---

# Erdős Problem 243

> *Reference:* [erdosproblems.com/243](https://www.erdosproblems.com/243)

*Quoted from [FormalConjectures/ErdosProblems/243.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/243.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/243](https://www.erdosproblems.com/243).

The file states 4 research or textbook statements: 1 open and 3 solved.

## `Erdos243.erdos_243`

Open: stated without proof.

> Let $a_1 < a_2 < \dots$ be a sequence of integers such that
> $\lim_{n\to\infty} \frac{a_n}{a_{n-1}^2} = 1$ and $\sum \frac{1}{a_n} \in \mathbb{Q}$.
>
> Then, for all sufficiently large $n \ge 1$, $a_n = a_{n-1}^2 - a_{n-1} + 1$.

```lean
theorem erdos_243 (a : ℕ → ℕ) (ha₀ : StrictMono a)
    (ha₁ : Tendsto (fun n ↦ (a n : ℝ) / a (n - 1) ^ 2) atTop (𝓝 1))
    (ha₂ : Summable ((1 : ℚ) / a ·)) :
      ∀ᶠ n in atTop, a n = a (n - 1) ^ 2 - a (n - 1) + 1
```

Category `research open`; AMS [40 Sequences, series, summability](../../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/ErdosProblems/243.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/243.lean#L41).

## `Erdos243.erdos_243.variants.eventually_sylvester_of_sublinear_pos_var`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000039&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000039&version=1).

> Sublinear positive variation of the inverse product ratio forces eventual
> Sylvester rigidity, under the hypotheses of Erdős Problem 243.

```lean
theorem erdos_243.variants.eventually_sylvester_of_sublinear_pos_var
    (a : ℕ → ℕ) (ha : StrictMono a) (_hpos : ∀ n, 0 < a n)
    (htend : Tendsto (fun n => (a n : ℝ) / (a (n - 1) : ℝ) ^ 2) atTop (𝓝 1))
    (hsum : Summable (fun n => (1 : ℚ) / (a n : ℚ)))
    (N0 : ℕ)
    (hvar : ∀ M : ℕ, ∃ n, M ≤ n ∧ 0 < n ∧
      (M : ℚ) * (∑ k ∈ Finset.range n,
        max 0 ((∏ i ∈ Finset.range (k + 1), ((a (N0 + i) : ℚ) ^ 2 / (a (N0 + i + 1) : ℚ))) -
               (∏ i ∈ Finset.range k, ((a (N0 + i) : ℚ) ^ 2 / (a (N0 + i + 1) : ℚ))))) ≤ (n : ℚ)) :
    ∀ᶠ n in atTop, a n = a (n - 1) ^ 2 - a (n - 1) + 1
```

Category `research solved`; AMS [40 Sequences, series, summability](../../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/ErdosProblems/243.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/243.lean#L53).

## `Erdos243.erdos_243.variants.eventually_sylvester_or_exp_repulsion`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000039&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000039&version=1).

> Exponential repulsion dichotomy: under the hypotheses of Erdős Problem 243,
> either the sequence is eventually Sylvester, or
> $|a_{n+1}/a_n^2 - 1| > q^{-n}$ eventually for every rational $q > 1$.

```lean
theorem erdos_243.variants.eventually_sylvester_or_exp_repulsion
    (a : ℕ → ℕ) (ha : StrictMono a) (_hpos : ∀ n, 0 < a n)
    (htend : Tendsto (fun n => (a n : ℝ) / (a (n - 1) : ℝ) ^ 2) atTop (𝓝 1))
    (hsum : Summable (fun n => (1 : ℚ) / (a n : ℚ))) :
    (∀ᶠ n in atTop, a n = a (n - 1) ^ 2 - a (n - 1) + 1) ∨
    (∀ q : ℚ, 1 < q → ∀ᶠ n in atTop,
      (1 : ℚ) / q ^ n < |(a (n + 1) : ℚ) / (a n : ℚ) ^ 2 - 1|)
```

Category `research solved`; AMS [40 Sequences, series, summability](../../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/ErdosProblems/243.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/243.lean#L72).

## `Erdos243.erdos_243.variants.exists_rational_intFloor_add_const_iff_nonneg`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000039&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000039&version=1).

> Sharp floor-shift classification: for $c \ge 0$, there exist $\alpha > 1$
> with $\sum_n 1/\lfloor \alpha^{2^n} + c \rfloor$ rational (summable over
> $\mathbb{Q}$) if and only if $1/2 \le c < 3/2$.

```lean
theorem erdos_243.variants.exists_rational_intFloor_add_const_iff_nonneg
    (c : ℝ) (hc0 : 0 ≤ c) :
    (∃ α : ℝ, 1 < α ∧
      Summable (fun n : ℕ =>
        (1 : ℚ) / ((Int.floor (α ^ (2 ^ n) + c) : ℤ) : ℚ))) ↔
    1 / 2 ≤ c ∧ c < 3 / 2
```

Category `research solved`; AMS [40 Sequences, series, summability](../../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/ErdosProblems/243.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/243.lean#L88).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/243.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/243.lean)
- [erdosproblems.com/243](https://www.erdosproblems.com/243)
