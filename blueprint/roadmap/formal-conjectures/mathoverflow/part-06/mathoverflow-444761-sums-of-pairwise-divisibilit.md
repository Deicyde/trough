---
declaration: theorem
origin: cited
lean: Mathoverflow444761.mathoverflow_444761
statement: formalized
---

# Mathoverflow 444761: Sums of pairwise divisibility-incomparable strict partition numbers

> Let $q(n)$ be the number of partitions of $n$ into distinct positive integers.
> Zhi-Wei Sun conjectured that every positive integer is a sum of strict partition numbers
> $q_1,\ldots,q_k$ such that $q_i$ does not divide $q_j$ whenever $i\ne j$.
> Since every positive integer divides itself, the summands are necessarily distinct.
>
> *References:*
> - [mathoverflow/444761](https://mathoverflow.net/questions/444761).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A000009](https://oeis.org/A000009).

*Quoted from [FormalConjectures/Mathoverflow/444761.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/444761.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow444761.mathoverflow_444761`

Open: stated without proof.

> Every positive integer is a sum of strict partition numbers, none of which divides
> another one.

```lean
theorem mathoverflow_444761 :
    ∀ n : ℕ, 0 < n →
      ∃ S : Finset ℕ,
        (∀ s ∈ S, ∃ m : ℕ, 0 < m ∧ q m = s) ∧
        (∀ s ∈ S, ∀ t ∈ S, s ≠ t → ¬ s ∣ t) ∧
        ∑ s ∈ S, s = n
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/444761.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/444761.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/444761.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/444761.lean)
- [mathoverflow/444761](https://mathoverflow.net/questions/444761)
