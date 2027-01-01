---
declaration: theorem
origin: cited
lean: Erdos212.erdos_212
statement: formalized
---

# Erdős Problem 212

> *Reference:* [erdosproblems.com/212](https://www.erdosproblems.com/212)

*Quoted from [FormalConjectures/ErdosProblems/212.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/212.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/212](https://www.erdosproblems.com/212).

The file states 1 research or textbook statement: 1 solved.

## `Erdos212.erdos_212`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000062](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000062).

> Is there a dense subset of ℝ^2 such that all pairwise distances
> are rational?
>
> The answer is no: Guillabert gave a Lean proof, registered as
> [PALOMAR-2026-12-19-000062](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000062).

```lean
theorem erdos_212 :
    ¬ ∃ u : Set ℂ, Dense u ∧ u.Pairwise fun c₁ c₂ => dist c₁ c₂ ∈ Set.range Rat.cast
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/212.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/212.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/212.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/212.lean)
- [erdosproblems.com/212](https://www.erdosproblems.com/212)
