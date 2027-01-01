---
declaration: theorem
origin: cited
lean: Mathoverflow518397.mathoverflow_518397
statement: formalized
---

# Mathoverflow 518397

> Partition the sequence of primes into consecutive blocks of lengths $2, 3, 4, \ldots$:
> $(2,3)$, $(5,7,11)$, $(13,17,19,23)$, and so on. For the block $(p_1, \ldots, p_n)$ with
> $n \geq 3$, let $M$ be the matrix whose entry $m_{ij}$ is $1$ if $p_j$ divides $2^{p_i-1}-1$
> and $0$ otherwise. It is conjectured that $\det M = 1$ for every such block.
>
> *References:*
> - [mathoverflow/518397](https://mathoverflow.net/questions/518397), asked by user
>   [*MaximkaRpeka123*](https://mathoverflow.net/users/561042/maximkarpeka123).

*Quoted from [FormalConjectures/Mathoverflow/518397.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518397.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow518397.mathoverflow_518397`

Open: stated without proof.

> The determinant of $M$ is $1$ for every block of length at least $3$.

```lean
theorem mathoverflow_518397 : ∀ n : ℕ, 3 ≤ n → (M n).det = 1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Mathoverflow/518397.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518397.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/518397.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518397.lean)
- [mathoverflow/518397](https://mathoverflow.net/questions/518397)
