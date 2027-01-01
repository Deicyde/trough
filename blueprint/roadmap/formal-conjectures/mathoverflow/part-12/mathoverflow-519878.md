---
declaration: theorem
origin: cited
lean: Mathoverflow519878.mathoverflow_519878
statement: formalized
---

# Mathoverflow 519878

> For $n \ge 2$, let $P(n)$ and $p(n)$ be the largest and smallest prime factors of $n$, and define
>
> $$f(n) = n + P(n) - p(n).$$
>
> The fixed points of $f$ are exactly the prime powers. Does iterating $f$ from any $n \ge 2$
> eventually reach a prime power?
>
> *References:*
> - [mathoverflow/519878](https://mathoverflow.net/questions/519878), asked by user
>   [*Top Market*](https://mathoverflow.net/users/606587/top-market).
> - [Mathematics Stack Exchange 5158860](https://math.stackexchange.com/questions/5158860)
> - [OEIS A403963](https://oeis.org/A403963)

*Quoted from [FormalConjectures/Mathoverflow/519878.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519878.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow519878.mathoverflow_519878`

Open: stated without proof.

> For every $n \ge 2$, does some iterate of $f$ applied to $n$ give a prime power?

```lean
theorem mathoverflow_519878 :
    ∀ n : ℕ, 2 ≤ n → ∃ k : ℕ, IsPrimePow (f^[k] n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519878.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519878.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519878.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519878.lean)
- [mathoverflow/519878](https://mathoverflow.net/questions/519878)
