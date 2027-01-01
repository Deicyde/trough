---
declaration: theorem
origin: cited
lean: Mathoverflow507351.mathoverflow_507351
statement: formalized
---

# Mathoverflow 507351

> Let $\sigma_2(n)$ be the sum of the squares of the divisors of $n$. For an integer $n \geq 2$,
> let $A = \sigma_2(|n - \sigma_2(n)|)$. It is conjectured that whenever $\sqrt{A-1}$ is an
> integer, that integer is prime.
>
> *References:*
> - [mathoverflow/507351](https://mathoverflow.net/questions/507351), asked by user
>   [*Craw Craw*](https://mathoverflow.net/users/499349/craw-craw).

*Quoted from [FormalConjectures/Mathoverflow/507351.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/507351.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow507351.mathoverflow_507351`

Open: stated without proof.

> If $A - 1$ is the square of a natural number $k$, then $k$ is prime.

```lean
theorem mathoverflow_507351 :
    ∀ n : ℕ, 2 ≤ n → ∀ k : ℕ, (A n : ℤ) - 1 = (k : ℤ) ^ 2 → k.Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/507351.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/507351.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/507351.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/507351.lean)
- [mathoverflow/507351](https://mathoverflow.net/questions/507351)
