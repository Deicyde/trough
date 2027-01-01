---
declaration: theorem
origin: cited
lean: Mathoverflow441001.mathoverflow_441001
statement: formalized
---

# Mathoverflow 441001

> Let $F_k$ denote the Fibonacci numbers, with $F_0 = 0$ and $F_1 = 1$. The author conjectures
> that for every integer $m > 4$ divisible by neither $2$ nor $3$, there exists a positive integer
> $n$ such that $F_{m+n} - F_n$ is prime.
>
> *References:*
> - [mathoverflow/441001](https://mathoverflow.net/questions/441001), asked by user
>   [*user967210*](https://mathoverflow.net/users/479380/user967210).
> - [A113188](https://oeis.org/A113188)

*Quoted from [FormalConjectures/Mathoverflow/441001.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/441001.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow441001.mathoverflow_441001`

Open: stated without proof.

> For every $m > 4$ divisible by neither $2$ nor $3$, there is a positive integer $n$ such that
> $F_{m+n} - F_n$ is prime.

```lean
theorem mathoverflow_441001 :
    ∀ m : ℕ, 4 < m → ¬ 2 ∣ m → ¬ 3 ∣ m →
      ∃ n : ℕ, 0 < n ∧ (Nat.fib (m + n) - Nat.fib n).Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/441001.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/441001.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/441001.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/441001.lean)
- [mathoverflow/441001](https://mathoverflow.net/questions/441001)
