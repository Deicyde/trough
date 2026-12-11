---
declaration: theorem
origin: cited
lean: Erdos881.erdos_881, Erdos881.erdos_881.variants.two, Erdos881.erdos_881.variants.two_of_basis
statement: formalized
---

# Erdős Problem 881

> *Reference:* [erdosproblems.com/881](https://www.erdosproblems.com/881)

*Quoted from [FormalConjectures/ErdosProblems/881.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/881.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/881](https://www.erdosproblems.com/881).

The file states 3 research or textbook statements: 3 solved.

## `Erdos881.erdos_881`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000121&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000121&version=1).

> Let `A ⊂ ℕ` be an additive basis of order `k` which is minimal in the sense that
> if `B ⊂ A` is any infinite set, then `A \ B` is not a basis of order `k`.
>
> Must there exist an infinite `B ⊂ A` such that `A \ B`
> is an additive basis of order `k + 1`?
>
> The answer is no: there is a minimal basis `A` of order `17` such that `A \ B` is not a basis of
> order `18` for any infinite `B ⊂ A`.

```lean
theorem erdos_881 :
    ¬ ∀ (k : ℕ) (A : Set ℕ),
      IsMinimalAsymptoticAddBasisOfOrder k A →
        ∃ (B : Set ℕ), B ⊆ A ∧ B.Infinite ∧
          (A \ B).IsAsymptoticAddBasisOfOrder (k + 1)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/881.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/881.lean#L58).

## `Erdos881.erdos_881.variants.two`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-09-000017](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-09-000017).

> The case `k = 2` has a positive answer.

```lean
theorem erdos_881.variants.two :
    ∀ A : Set ℕ, IsMinimalAsymptoticAddBasisOfOrder 2 A →
      ∃ B : Set ℕ, B ⊆ A ∧ B.Infinite ∧ (A \ B).IsAsymptoticAddBasisOfOrder 3
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/881.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/881.lean#L70).

## `Erdos881.erdos_881.variants.two_of_basis`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-09-000017](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-09-000017).

> The case `k = 2` holds without minimality: every asymptotic additive basis of order `2` contains
> an infinite set whose removal leaves an asymptotic additive basis of order `3`.

```lean
theorem erdos_881.variants.two_of_basis :
    ∀ A : Set ℕ, A.IsAsymptoticAddBasisOfOrder 2 →
      ∃ B : Set ℕ, B ⊆ A ∧ B.Infinite ∧ (A \ B).IsAsymptoticAddBasisOfOrder 3
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/881.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/881.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/881.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/881.lean)
- [erdosproblems.com/881](https://www.erdosproblems.com/881)
