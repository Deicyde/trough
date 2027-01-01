---
declaration: theorem
origin: cited
lean: Mathoverflow470571.mathoverflow_470571
statement: formalized
---

# Mathoverflow 470571

> For a natural number $m$, let $J(m) = (2^{m-1}-1) \bmod m^2$, taking the least nonnegative
> residue. It is conjectured that $J(n^2+1) < J(n^4+1)$ for every positive even integer $n$.
> This implies that $n^4+1$ is never a Wieferich prime for such $n$.
>
> *References:*
> - [mathoverflow/470571](https://mathoverflow.net/questions/470571), asked by user
>   [*joro*](https://mathoverflow.net/users/12481/joro).

*Quoted from [FormalConjectures/Mathoverflow/470571.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/470571.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow470571.mathoverflow_470571`

Open: stated without proof.

> For every positive even integer $n$, $J(n^2+1) < J(n^4+1)$.

```lean
theorem mathoverflow_470571 :
    ∀ n : ℕ, 0 < n → Even n → J (n ^ 2 + 1) < J (n ^ 4 + 1)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/470571.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/470571.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/470571.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/470571.lean)
- [mathoverflow/470571](https://mathoverflow.net/questions/470571)
