---
declaration: theorem
origin: cited
lean: Erdos757.erdos_757, Erdos757.erdos_757.variants.lowerBound, Erdos757.erdos_757.variants.upperBound
statement: formalized
---

# Erdős Problem 757

> *References:*
>  - [erdosproblems.com/757](https://www.erdosproblems.com/757)
>  - [GyLe95] Gyárfás, András and Lehel, Jenő, Linear sets with five distinct differences among any
>     four elements. J. Combin. Theory Ser. B (1995), 108-118.
>  - [MaTa26] Ma, Jie and Tang, Quanyu, *Largest Sidon subsets in weak Sidon sets*.
>     [arXiv:2602.23282](https://arxiv.org/abs/2602.23282) (2026).

*Quoted from [FormalConjectures/ErdosProblems/757.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/757.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/757](https://www.erdosproblems.com/757).

The file states 3 research or textbook statements: 1 open and 2 solved.

## `Erdos757.erdos_757`

Open: stated without proof.

> What is the supremum of the set of admissible numbers?

```lean
theorem erdos_757 :
    erdos_757.answer = sSup {c | IsAdmissible c}
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/757.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/757.lean#L49).

## `Erdos757.erdos_757.variants.lowerBound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000017](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000017).

> The supremum is strictly larger than `1 / 2`, which is proved in [GyLe95].
> Ma and Tang [MaTa26] subsequently improved the lower bound to $9 / 17$.

```lean
theorem erdos_757.variants.lowerBound : 1 / (2 : ℝ) < sSup {c | IsAdmissible c}
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/757.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/757.lean#L57).

## `Erdos757.erdos_757.variants.upperBound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000017](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-30-000017).

> In [GyLe95], the authors also prove that the supremum is smaller than `3 / 5`.
> Ma and Tang [MaTa26] subsequently improved the upper bound to $4 / 7$.

```lean
theorem erdos_757.variants.upperBound : sSup {c | IsAdmissible c} < 3 / (5 : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/757.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/757.lean#L64).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/757.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/757.lean)
- [erdosproblems.com/757](https://www.erdosproblems.com/757)
