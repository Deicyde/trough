---
declaration: theorem
origin: cited
lean: Erdos117.erdos_117, Erdos117.erdos_117.variants.lecomte_exact, Erdos117.erdos_117.variants.lecomte_small
statement: formalized
---

# Erdős Problem 117

> *References:*
> - [erdosproblems.com/117](https://www.erdosproblems.com/117)
> - [Ne76] B. H. Neumann, *A problem of Paul Erdős on groups*. J. Austral. Math. Soc. Ser. A 21
>   (1976), 467-472.
> - [Py87] L. Pyber, *The number of pairwise non-commuting elements and the index of the centre in a
>   finite group*. J. London Math. Soc. (2) 35 (1987), 287-295.
> - [Le26] G. Lecomte, *Abelian covers and the index of the centre in a group*.
>   [arXiv:2611.15068](https://arxiv.org/abs/2611.15068) (2026).

*Quoted from [FormalConjectures/ErdosProblems/117.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/117.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/117](https://www.erdosproblems.com/117).

The file states 3 research or textbook statements: 3 solved. It also has 2 test statements and 5 API statements, counted here but not shown.

## `Erdos117.erdos_117`

Solved: stated here without proof.

> Let `h(n)` be minimal such that any group `G` in which every subset of size strictly greater than
> `n` contains two distinct commuting elements can be covered by at most `h(n)` abelian subgroups.
> Estimate `h(n)` as well as possible.
>
> Pyber [Py87] proved exponential lower and upper bounds `c₁^n ≤ h(n) ≤ c₂^n` for `n ≥ 3`.

```lean
theorem erdos_117 : ∃ c₁ c₂ : ℝ, 1 < c₁ ∧ 1 < c₂ ∧
    ∀ n : ℕ, 3 ≤ n → c₁ ^ n ≤ (erdos117H n : ℝ) ∧ (erdos117H n : ℝ) ≤ c₂ ^ n
```

Category `research solved`; AMS [20 Group theory and generalizations](../../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/ErdosProblems/117.lean, line 210](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/117.lean#L210).

## `Erdos117.erdos_117.variants.lecomte_exact`

Solved: stated here without proof.

> Lecomte [Le26] completely determined `h(n)` for all `n ≥ 9`:
> `h(n) = 2 ^ ⌊(n - 1) / 2⌋ + 1`.

```lean
theorem erdos_117.variants.lecomte_exact (n : ℕ) (hn : 9 ≤ n) :
    erdos117H n = 2 ^ ((n - 1) / 2) + 1
```

Category `research solved`; AMS [20 Group theory and generalizations](../../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/ErdosProblems/117.lean, line 219](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/117.lean#L219).

## `Erdos117.erdos_117.variants.lecomte_small`

Solved: stated here without proof.

> Lecomte [Le26] also determined the exact small values of `h(n)`:
> `h(n) = n` for `3 ≤ n ≤ 6`, and `h(7) = h(8) = 10`.

```lean
theorem erdos_117.variants.lecomte_small :
    (∀ n : ℕ, 3 ≤ n → n ≤ 6 → erdos117H n = n) ∧ erdos117H 7 = 10 ∧ erdos117H 8 = 10
```

Category `research solved`; AMS [20 Group theory and generalizations](../../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/ErdosProblems/117.lean, line 228](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/117.lean#L228).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/117.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/117.lean)
- [erdosproblems.com/117](https://www.erdosproblems.com/117)
