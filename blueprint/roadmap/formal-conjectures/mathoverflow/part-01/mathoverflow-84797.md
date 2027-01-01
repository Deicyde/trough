---
declaration: theorem
origin: cited
lean: Mathoverflow84797.mathoverflow_84797
statement: formalized
---

# Mathoverflow 84797

> Are there infinitely many pairs of distinct Fibonacci numbers $F_j < F_k$ such that
> $F_k - F_j$ is a square? Here $F_0 = 0$, $F_1 = 1$, and the indices are nonnegative, as in the
> computations reported in the question. The Fibonacci numbers need not be consecutive.
>
> *References:*
> - [mathoverflow/84797](https://mathoverflow.net/questions/84797), asked by user
>   [*joro*](https://mathoverflow.net/users/12481/joro).

*Quoted from [FormalConjectures/Mathoverflow/84797.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/84797.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow84797.mathoverflow_84797`

Open: stated without proof.

> Are there infinitely many pairs $(j, k)$ such that $F_j < F_k$ and $F_k - F_j$ is a
> square?

```lean
theorem mathoverflow_84797 :
    {p : ℕ × ℕ | Nat.fib p.1 < Nat.fib p.2 ∧
      IsSquare (Nat.fib p.2 - Nat.fib p.1)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/84797.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/84797.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/84797.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/84797.lean)
- [mathoverflow/84797](https://mathoverflow.net/questions/84797)
