---
declaration: theorem
origin: cited
lean: Mathoverflow511361.mathoverflow_511361
statement: formalized
---

# Mathoverflow 511361

> For every integer $n > 1$, there exists a prime $p$ with $2n < p < 4n$ such that $p - 2n$ is
> also prime.
>
> *References:*
> - [mathoverflow/511361](https://mathoverflow.net/questions/511361), asked by user
>   [*Hugo Cuellar*](https://mathoverflow.net/users/591861/hugo-cuellar).

*Quoted from [FormalConjectures/Mathoverflow/511361.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511361.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow511361.mathoverflow_511361`

Open: stated without proof.

> For every integer $n > 1$, some prime $p$ strictly between $2n$ and $4n$ differs from $2n$
> by a prime.

```lean
theorem mathoverflow_511361 :
    ∀ n : ℕ, 1 < n → ∃ p : ℕ, p.Prime ∧ 2 * n < p ∧ p < 4 * n ∧ (p - 2 * n).Prime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/511361.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511361.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/511361.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511361.lean)
- [mathoverflow/511361](https://mathoverflow.net/questions/511361)
