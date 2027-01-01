---
declaration: theorem
origin: cited
lean: Erdos155.erdos_155, Erdos155.erdos_155.variants.sqrt_increment
statement: formalized
---

# Erdős Problem 155

> *Reference:* [erdosproblems.com/155](https://www.erdosproblems.com/155)

*Quoted from [FormalConjectures/ErdosProblems/155.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/155.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/155](https://www.erdosproblems.com/155).

The file states 2 research or textbook statements: 2 open. It also has 1 API statement, counted here but not shown.

## `Erdos155.erdos_155`

Open: stated without proof.

> Is it true that for every $k \geq 1$ we have
>
> $$
> F(N + k) \leq F(N) + 1
> $$
>
> for all sufficiently large $N$?

```lean
theorem erdos_155 : ∀ k ≥ 1, ∀ᶠ N in atTop, F (N + k) ≤ F N + 1
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/155.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/155.lean#L45).

## `Erdos155.erdos_155.variants.sqrt_increment`

Open: stated without proof.

> This may even hold with $k\approx \epsilon N^{1/2}$.
>
> Is there a fixed $\epsilon > 0$ such that, for all sufficiently large $N$,
> $F(N+k)\leq F(N)+1$ for every integer $1\leq k\leq\epsilon\sqrt N$?

```lean
theorem erdos_155.variants.sqrt_increment :
    ∃ ε : ℝ, 0 < ε ∧ ∀ᶠ N : ℕ in atTop,
      ∀ k : ℕ, 1 ≤ k → (k : ℝ) ≤ ε * Real.sqrt N → F (N + k) ≤ F N + 1
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/155.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/155.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/155.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/155.lean)
- [erdosproblems.com/155](https://www.erdosproblems.com/155)
