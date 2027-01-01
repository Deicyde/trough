---
declaration: theorem
origin: cited
lean: Mathoverflow519933.mathoverflow_519933
statement: formalized
---

# Mathoverflow 519933

> A normal magic square of order $n$ is an $n \times n$ array containing each of the integers
> $1, 2, \dots, n^2$ exactly once, in which every row, every column and both main diagonals have the
> same sum. The conjecture asserts that for every normal magic square of order at least $3$, at
> least one row, column or main diagonal satisfies one of four conditions:
> 1. it contains two consecutive integers;
> 2. it contains three distinct integers in arithmetic progression;
> 3. it contains three distinct integers $a, b, c$ with $a + b = c$;
> 4. it contains four distinct integers $a, b, c, d$ with $a + b = c + d$.
>
> The author reports that there are no counterexamples for orders $3$ through $9$.
>
> *References:*
> - [mathoverflow/519933](https://mathoverflow.net/questions/519933), asked by user
>   [*Tatsunori Irie*](https://mathoverflow.net/users/606714/tatsunori-irie).

*Quoted from [FormalConjectures/Mathoverflow/519933.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519933.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow519933.mathoverflow_519933`

Open: stated without proof.

> Every normal magic square of order at least $3$ has a row, a column or a main diagonal
> satisfying at least one of the four conditions.

```lean
theorem mathoverflow_519933 :
    ∀ n : ℕ, 3 ≤ n → ∀ M : Matrix (Fin n) (Fin n) ℕ, IsNormalMagicSquare M →
      (∃ i, SatisfiesCondition (Finset.univ.image (fun j => M i j))) ∨
      (∃ j, SatisfiesCondition (Finset.univ.image (fun i => M i j))) ∨
      SatisfiesCondition (Finset.univ.image (fun i => M i i)) ∨
      SatisfiesCondition (Finset.univ.image (fun i => M i (Fin.rev i)))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519933.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519933.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519933.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519933.lean)
- [mathoverflow/519933](https://mathoverflow.net/questions/519933)
