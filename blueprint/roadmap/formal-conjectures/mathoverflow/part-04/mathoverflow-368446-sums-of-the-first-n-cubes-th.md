---
declaration: theorem
origin: cited
lean: Mathoverflow368446.mathoverflow_368446
statement: formalized
---

# Mathoverflow 368446: Sums of the first $n$ cubes that are sums of two positive cubes

> The sum of the first $n$ cubes is the square of the $n$th triangular number. For example,
> the sum of the first two cubes is $1^3+2^3$. This file asks whether the sum of the first $n$
> cubes can be written as a sum of two positive cubes for infinitely many $n$.
>
> *References:*
> - [mathoverflow/368446](https://mathoverflow.net/questions/368446).
> - [OEIS A269839](https://oeis.org/A269839).
> - Asked by [*Alkan*](https://mathoverflow.net/users/161528/alkan).

*Quoted from [FormalConjectures/Mathoverflow/368446.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/368446.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow368446.mathoverflow_368446`

Open: stated without proof.

> Are there infinitely many positive integers $n$ such that
> $\sum_{k=1}^n k^3=x^3+y^3$ for some positive integers $x$ and $y$?

```lean
theorem mathoverflow_368446 :
    {n : ℕ | 0 < n ∧ ∃ x y : ℕ, 0 < x ∧ 0 < y ∧
      ∑ k ∈ Finset.Icc 1 n, k ^ 3 = x ^ 3 + y ^ 3}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/368446.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/368446.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/368446.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/368446.lean)
- [mathoverflow/368446](https://mathoverflow.net/questions/368446)
