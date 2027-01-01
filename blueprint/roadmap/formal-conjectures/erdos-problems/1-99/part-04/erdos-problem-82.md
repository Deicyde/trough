---
declaration: theorem
origin: cited
lean: Erdos82.erdos_82, Erdos82.erdos_82.variants.F_upper_bound
statement: formalized
---

# Erdős Problem 82

> *Reference:* [erdosproblems.com/82](https://www.erdosproblems.com/82)

*Quoted from [FormalConjectures/ErdosProblems/82.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/82.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/82](https://www.erdosproblems.com/82).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos82.erdos_82`

Open: stated without proof.

> $F(n) / \log n \to \infty as n \to \infty$

```lean
theorem erdos_82 : Tendsto (fun n => F n / Real.log n) atTop atTop
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/82.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/82.lean#L53).

## `Erdos82.erdos_82.variants.F_upper_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000137&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000137&version=1).

> $F(n) \le O(n^{1/2} \ln ^ {3/4} n)$
>
> Theorem 1.4 from [AKS07]
>
> [AKS07] Alon, N. and Krivelevich, M. and Sudakov, B., Large nearly regular induced subgraphs. arXiv:0710.2106 (2007).

```lean
theorem erdos_82.variants.F_upper_bound :
    (fun n => (F n : ℝ)) =O[atTop] (fun n => Real.sqrt n * (Real.log n) ^ (3 / 4 : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/82.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/82.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/82.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/82.lean)
- [erdosproblems.com/82](https://www.erdosproblems.com/82)
