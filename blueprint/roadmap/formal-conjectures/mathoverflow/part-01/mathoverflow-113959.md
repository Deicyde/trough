---
declaration: theorem
origin: cited
lean: Mathoverflow113959.mathoverflow_113959
statement: formalized
---

# Mathoverflow 113959

> Let $a(n)$ be the largest proper divisor of $n \ge 2$, and define
> $f(n) = n + a(n) - 1$. The fixed points of $f$ are exactly the primes. Does iterating $f$
> starting from any $n \ge 2$ eventually reach a prime?
>
> *References:*
> - [mathoverflow/113959](https://mathoverflow.net/questions/113959), asked by user
>   [*Rodrigo A. Pérez*](https://mathoverflow.net/users/13923/rodrigo-a-p%c3%a9rez).
> - [OEIS A166250](https://oeis.org/A166250)

*Quoted from [FormalConjectures/Mathoverflow/113959.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/113959.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow113959.mathoverflow_113959`

Open: stated without proof.

> For every $n \ge 2$, does some iterate of $f$ applied to $n$ give a prime?

```lean
theorem mathoverflow_113959 :
    ∀ n : ℕ, 2 ≤ n → ∃ k : ℕ, (f^[k] n).Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Mathoverflow/113959.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/113959.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/113959.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/113959.lean)
- [mathoverflow/113959](https://mathoverflow.net/questions/113959)
