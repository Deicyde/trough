---
declaration: theorem
origin: cited
lean: Mathoverflow376778.mathoverflow_376778
statement: formalized
---

# Mathoverflow 376778: Consecutive integers that are products of Fibonacci numbers

> Let $\mathcal{M}$ be the set of positive integers that can be written as a product of Fibonacci
> numbers $F_k$ with $k \ge 1$, allowing repetitions. There are infinitely many triples of
> consecutive integers in $\mathcal{M}$. This file asks about runs of four or more consecutive
> integers in $\mathcal{M}$.
>
> *References:*
> - [mathoverflow/376778](https://mathoverflow.net/questions/376778).
> - [OEIS A065108](https://oeis.org/A065108).
> - Asked by [*user38141*](https://mathoverflow.net/users/168895/user38141).

*Quoted from [FormalConjectures/Mathoverflow/376778.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/376778.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow376778.mathoverflow_376778`

Open: stated without proof.

> Are there infinitely many runs of four consecutive positive integers, each of which is a
> product of Fibonacci numbers?

```lean
theorem mathoverflow_376778 :
    {n : ℕ | 0 < n ∧ ∀ j : ℕ, j < 4 → IsFibonacciProduct (n + j)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/376778.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/376778.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/376778.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/376778.lean)
- [mathoverflow/376778](https://mathoverflow.net/questions/376778)
