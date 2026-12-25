---
declaration: theorem
origin: cited
lean: Erdos398.erdos_398
statement: formalized
---

# Erdős Problem 398

> *References:*
>  - [erdosproblems.com/398](https://www.erdosproblems.com/398)
>  - [Ta26] F. Tariolle, _A Lean Proof of the Brocard–Ramanujan Conjecture_.
>    [arXiv:2612.26449](https://arxiv.org/abs/2612.26449) (2026).
>  - [Wikipedia: Brocard's problem](https://en.wikipedia.org/wiki/Brocard%27s_problem)

*Quoted from [FormalConjectures/ErdosProblems/398.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/398.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/398](https://www.erdosproblems.com/398).

The file states 1 research or textbook statement: 1 solved.

## `Erdos398.erdos_398`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000178&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000178&version=1).

> **Brocard's Problem**
> Are the only solutions to
> $n! + 1 = m^2$
> when $n=4,5,7$?
>
> Tariolle [Ta26] proved this in Lean 4.

```lean
theorem erdos_398 : {n | ∃ m, n ! + 1 = m ^ 2} = {4, 5, 7}
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/398.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/398.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/398.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/398.lean)
- [erdosproblems.com/398](https://www.erdosproblems.com/398)
