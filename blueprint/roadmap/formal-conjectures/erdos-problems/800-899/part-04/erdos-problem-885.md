---
declaration: theorem
origin: cited
lean: Erdos885.erdos_885, Erdos885.erdos_885.variants.k_eq_2, Erdos885.erdos_885.variants.k_eq_3, Erdos885.erdos_885.variants.k_eq_4
statement: formalized
---

# Erdős Problem 885

> *References:*
> - [erdosproblems.com/885](https://www.erdosproblems.com/885)
> - [ErRo97] Erdős, P. and Rosenfeld, M., The factor-difference set of integers. (1997)
> - [Ji99] Jiménez-Urroz, J., A note on a conjecture of Erdős and {R}osenfeld. (1999)
> - [Br19] Bremner, A., On a problem of Erdős related to common factor differences. (2019)

*Quoted from [FormalConjectures/ErdosProblems/885.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/885.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/885](https://www.erdosproblems.com/885).

The file states 4 research or textbook statements: 4 solved. It also has 2 API statements, counted here but not shown.

## `Erdos885.erdos_885`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000014](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000014).

> Is it true that, for every $k \geq 1$, there exist integers $N_1 < \dots < N_k$ such that
> $|\cap_i D(N_i)| \geq k$?
>
> The answer is no: Guillabert gave a Lean proof, registered as
> [PALOMAR-2026-12-09-000014](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000014).

```lean
theorem erdos_885 : ¬ ∀ k ≥ 1,
    ∃ Ns : Finset ℕ,
      (∀ n ∈ Ns, 1 ≤ n) ∧
      Ns.card = k ∧
      (⋂ n ∈ Ns, factorDifferenceSet n).ncard ≥ k
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/885.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/885.lean#L70).

## `Erdos885.erdos_885.variants.k_eq_2`

Proved here.

> Erdős and Rosenfeld [ErRo97] proved this is true for $k=2$.

```lean
theorem erdos_885.variants.k_eq_2 :
    ∃ Ns : Finset ℕ,
      (∀ n ∈ Ns, 1 ≤ n) ∧
      Ns.card = 2 ∧
      (⋂ n ∈ Ns, factorDifferenceSet n).ncard ≥ 2
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/885.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/885.lean#L81).

## `Erdos885.erdos_885.variants.k_eq_3`

Proved here.

> Jiménez-Urroz [Ji99] proved this for $k=3$.

```lean
theorem erdos_885.variants.k_eq_3 :
    ∃ Ns : Finset ℕ,
      (∀ n ∈ Ns, 1 ≤ n) ∧
      Ns.card = 3 ∧
      (⋂ n ∈ Ns, factorDifferenceSet n).ncard ≥ 3
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/885.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/885.lean#L105).

## `Erdos885.erdos_885.variants.k_eq_4`

Proved here.

> Bremner [Br19] proved this for $k=4$.

```lean
theorem erdos_885.variants.k_eq_4 :
    ∃ Ns : Finset ℕ,
      (∀ n ∈ Ns, 1 ≤ n) ∧
      Ns.card = 4 ∧
      (⋂ n ∈ Ns, factorDifferenceSet n).ncard ≥ 4
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/885.lean, line 135](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/885.lean#L135).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/885.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/885.lean)
- [erdosproblems.com/885](https://www.erdosproblems.com/885)
