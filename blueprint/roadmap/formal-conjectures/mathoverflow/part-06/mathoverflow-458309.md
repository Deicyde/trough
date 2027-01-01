---
declaration: theorem
origin: cited
lean: Mathoverflow458309.mathoverflow_458309
statement: formalized
---

# Mathoverflow 458309

> Is there a semiprime strictly between $n^2$ and $(n+1)^2$ for every integer $n \geq 2$?
> A semiprime is a product of two primes, counted with multiplicity. The case $n = 1$ is excluded
> because the only integers strictly between $1$ and $4$ are the primes $2$ and $3$.
>
> *References:*
> - [mathoverflow/458309](https://mathoverflow.net/questions/458309), asked by user
>   [*Egehan Güneş*](https://mathoverflow.net/users/516524/egehan-g%c3%bcne%c5%9f).

*Quoted from [FormalConjectures/Mathoverflow/458309.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/458309.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow458309.mathoverflow_458309`

Open: stated without proof.

> For every $n \geq 2$, is there a semiprime strictly between $n^2$ and $(n+1)^2$?

```lean
theorem mathoverflow_458309 :
    ∀ n : ℕ, 2 ≤ n → ∃ m : ℕ, n ^ 2 < m ∧ m < (n + 1) ^ 2 ∧ m.IsSemiprime
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/458309.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/458309.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/458309.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/458309.lean)
- [mathoverflow/458309](https://mathoverflow.net/questions/458309)
