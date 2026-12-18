---
declaration: theorem
origin: cited
lean: WilfNumericalSemigroupConjecture.wilf_numerical_semigroup_conjecture, WilfNumericalSemigroupConjecture.wilf_conjecture_embedding_dim_le_three, WilfNumericalSemigroupConjecture.wilf_numerical_semigroup_conjecture.variants.strict_asymptotic_density_gap, WilfNumericalSemigroupConjecture.wilf_numerical_semigroup_conjecture.variants.finite_counterexamples_fixed_embedding_dim
statement: formalized
---

# Wilf's Conjecture on Numerical Semigroups

> An additive submonoid $S \le \mathbb{N}$ with finite complement $G(S) = \mathbb{N} \setminus S$
> forms a *numerical semigroup*. Write
> $c(S) = \min\{c \in \mathbb{N} : \forall m \ge c,\, m \in S\}$
> for its conductor, $n(S) = |S \cap [0, c(S))| = c(S) - |G(S)|$ for the count of sporadic elements
> below $c(S)$, and $e(S) = |S_{>0} \setminus (S_{>0} + S_{>0})|$ for its embedding dimension (the
> size of its unique minimal generating set).
>
> Herbert S. Wilf [Wi78] conjectured that $c(S) \le e(S) \cdot n(S)$ holds for all numerical
> semigroups $S$ (equivalently $e(S) \ge (F(S) + 1) / (F(S) + 1 - |G(S)|)$ when $S \subsetneq
> \mathbb{N}$ has largest gap $F(S) = c(S) - 1$, as stated on Wikipedia's Coin problem page).
> Fröberg, Gottlieb, and Häggkvist [FGH87, Theorem 20] proved the inequality whenever $e(S) \le 3$
> (sourced directly from [FGH87]); the general case remains open.
>
> *References:*
> - [Wi78] H. S. Wilf, *A circle-of-lights algorithm for the "money-changing problem"*, Amer. Math.
>   Monthly **85** (1978), no. 7, 562–565, DOI: `10.1080/00029890.1978.11994639`.
> - [FGH87] R. Fröberg, C. Gottlieb, and R. Häggkvist, *On numerical semigroups*, Semigroup Forum
>   **35** (1987), no. 1, 63–83, DOI: `10.1007/BF02573091`.
> - [Wikipedia: Coin problem — Wilf's conjecture](https://en.wikipedia.org/wiki/Coin_problem#Wilf%27s_conjecture)

*Quoted from [FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 2 test statements, counted here but not shown.

## `WilfNumericalSemigroupConjecture.wilf_numerical_semigroup_conjecture`

Open: stated without proof.

> **Wilf's Conjecture** [Wi78]: Every numerical semigroup $S \le \mathbb{N}$ obeys
> $c(S) \le e(S) \cdot n(S)$.

```lean
theorem wilf_numerical_semigroup_conjecture {S : AddSubmonoid ℕ} (hS : IsNumericalSemigroup S) :
    conductor S ≤ embeddingDim S * sporadicCount S
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean, line 97](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean#L97).

## `WilfNumericalSemigroupConjecture.wilf_conjecture_embedding_dim_le_three`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000048](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000048).

> **Fröberg–Gottlieb–Häggkvist Theorem** [FGH87, Theorem 20]: Every numerical semigroup
> $S \le \mathbb{N}$ with embedding dimension $e(S) \le 3$ satisfies $c(S) \le e(S) \cdot n(S)$.

```lean
theorem wilf_conjecture_embedding_dim_le_three {S : AddSubmonoid ℕ} (hS : IsNumericalSemigroup S)
    (he : embeddingDim S ≤ 3) :
    conductor S ≤ embeddingDim S * sporadicCount S
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean, line 106](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean#L106).

## `WilfNumericalSemigroupConjecture.wilf_numerical_semigroup_conjecture.variants.strict_asymptotic_density_gap`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000023&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000023&version=1).

> **Strict asymptotic Wilf density gap**: for every embedding dimension $e \ge 3$, there exist
> $\delta > 0$ and a conductor cutoff $C \in \mathbb{N}$ such that every numerical semigroup
> $S \le \mathbb{N}$ with $e(S) = e$, multiplicity $m(S) > e$ (every positive element of $S$
> exceeds $e$), and $c(S) > C$ satisfies $n(S) / c(S) > 1 / e + \delta$. The multiplicity
> condition $m(S) > e$ is sharp because the boundary family
> $\langle e, k e + 1, \dots, k e + e - 1 \rangle$ has $m(S) = e$, $c(S) = k e \to \infty$, and
> $n(S) / c(S) = 1 / e$. The linked Lean 4 proof (accompanying
> [hexagon:2612.01240v1](https://hexagonmath.org/2612.01240v1)) gives explicit rational
> constants $\delta(e)$ and $C(e)$, also resolving Zhai's limiting density question
> ([arXiv:1111.2779](https://arxiv.org/abs/1111.2779), Section 5, Question 1) in the negative.

```lean
theorem wilf_numerical_semigroup_conjecture.variants.strict_asymptotic_density_gap
    (e : ℕ) (he : 3 ≤ e) :
    ∃ δ > (0 : ℝ), ∃ C : ℕ, ∀ S : AddSubmonoid ℕ,
      IsNumericalSemigroup S → embeddingDim S = e →
      (∀ x ∈ S, 0 < x → e < x) → C < conductor S →
      1 / (e : ℝ) + δ < (sporadicCount S : ℝ) / (conductor S : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean, line 126](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean#L126).

## `WilfNumericalSemigroupConjecture.wilf_numerical_semigroup_conjecture.variants.finite_counterexamples_fixed_embedding_dim`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000023&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000023&version=1).

> **Finiteness of counterexamples at fixed embedding dimension**: for every $e \in \mathbb{N}$,
> only finitely many numerical semigroups $S \le \mathbb{N}$ of embedding dimension $e(S) = e$
> violate Wilf's inequality $c(S) \le e(S) \cdot n(S)$. The linked Lean 4 proof (accompanying
> [hexagon:2612.01240v1](https://hexagonmath.org/2612.01240v1)) deduces this from
> `wilf_numerical_semigroup_conjecture.variants.strict_asymptotic_density_gap` together with the
> boundary case $m(S) = e(S)$ and the cases $e \le 2$.

```lean
theorem wilf_numerical_semigroup_conjecture.variants.finite_counterexamples_fixed_embedding_dim
    (e : ℕ) :
    {S : AddSubmonoid ℕ | IsNumericalSemigroup S ∧ embeddingDim S = e ∧
      embeddingDim S * sporadicCount S < conductor S}.Finite
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean, line 145](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean#L145).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean)
- [Wikipedia: Coin problem — Wilf's conjecture](https://en.wikipedia.org/wiki/Coin_problem#Wilf%27s_conjecture)
