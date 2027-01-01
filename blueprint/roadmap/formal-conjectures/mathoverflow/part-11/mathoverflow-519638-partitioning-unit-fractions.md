---
declaration: theorem
origin: cited
lean: Mathoverflow519638.mathoverflow_519638
statement: formalized
---

# Mathoverflow 519638: Partitioning unit fractions into additive triples

> The question is whether the set $\{1/n : n\ge4\}$ can be partitioned into triples satisfying
> $x+y=z$. Starting at $4$ is necessary: including $1/2$ or $1/3$ makes such a partition
> impossible.
>
> *References:*
> - [mathoverflow/519638](https://mathoverflow.net/questions/519638).
> - Asked by [*Philip Weiss*](https://mathoverflow.net/users/477593/philip-weiss).

*Quoted from [FormalConjectures/Mathoverflow/519638.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519638.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow519638.mathoverflow_519638`

Open: stated without proof.

> Can $\{1/n : n\ge4\}$ be partitioned into triples $\{x,y,z\}$ satisfying $x+y=z$?
> The triples are represented by their denominators. In a triple of distinct unit fractions, the
> largest fraction must be the sum of the other two.

```lean
theorem mathoverflow_519638 :
    ∃ P : Set (Finset ℕ),
      (∀ T ∈ P, ∃ u v w : ℕ, 4 ≤ u ∧ u < v ∧ v < w ∧ T = {u, v, w} ∧
        (1 : ℚ) / v + 1 / w = 1 / u) ∧
      (∀ T ∈ P, ∀ U ∈ P, T ≠ U → Disjoint T U) ∧
      (∀ n : ℕ, 4 ≤ n → ∃ T ∈ P, n ∈ T)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519638.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519638.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519638.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519638.lean)
- [mathoverflow/519638](https://mathoverflow.net/questions/519638)
