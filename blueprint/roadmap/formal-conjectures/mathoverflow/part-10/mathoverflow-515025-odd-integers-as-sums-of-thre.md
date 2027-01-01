---
declaration: theorem
origin: cited
lean: Mathoverflow515025.mathoverflow_515025
statement: formalized
---

# Mathoverflow 515025: Odd integers as sums of three primes with bounded gaps

> Let $B$ be the set of primes $p$ for which there is another prime $q\ne p$ with
> $|p-q|\le 246$. The bounded-gap theorem implies that $B$ is infinite.
> The question is whether every sufficiently large odd natural number is a sum of three elements
> of $B$. Repetitions are allowed.
>
> *References:*
> - [mathoverflow/515025](https://mathoverflow.net/questions/515025).
> - Asked by [*Daniel Tinebra*](https://mathoverflow.net/users/567776/daniel-tinebra).

*Quoted from [FormalConjectures/Mathoverflow/515025.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515025.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow515025.mathoverflow_515025`

Open: stated without proof.

> Is every sufficiently large odd natural number a sum of three primes from $B$?

```lean
theorem mathoverflow_515025 :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N → Odd N →
      ∃ p₁ ∈ B, ∃ p₂ ∈ B, ∃ p₃ ∈ B, N = p₁ + p₂ + p₃
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515025.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515025.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515025.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515025.lean)
- [mathoverflow/515025](https://mathoverflow.net/questions/515025)
