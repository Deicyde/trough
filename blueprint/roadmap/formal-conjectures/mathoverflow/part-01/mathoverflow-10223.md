---
declaration: theorem
origin: cited
lean: Mathoverflow10223.mathoverflow_10223
statement: formalized
---

# Mathoverflow 10223

> Is there an integer $n$ with infinitely many representations $n = 2q - p$, where $p$ and $q$
> are primes?
>
> The Hardy–Littlewood prime tuples conjecture implies that every odd $n$ has infinitely many
> such representations. The case $n = -1$ is closely related to Sophie Germain primes.
>
> *References:*
> - [mathoverflow/10223](https://mathoverflow.net/questions/10223), asked by user
>   [*Manuel Silva*](https://mathoverflow.net/users/1019/manuel-silva).

*Quoted from [FormalConjectures/Mathoverflow/10223.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/10223.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow10223.mathoverflow_10223`

Open: stated without proof.

> Is there an integer $n$ such that $n = 2q - p$ for infinitely many pairs of primes
> $(p,q)$?

```lean
theorem mathoverflow_10223 :
    ∃ n : ℤ, {x : ℕ × ℕ | x.1.Prime ∧ x.2.Prime ∧
      n = 2 * (x.2 : ℤ) - (x.1 : ℤ)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/10223.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/10223.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/10223.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/10223.lean)
- [mathoverflow/10223](https://mathoverflow.net/questions/10223)
