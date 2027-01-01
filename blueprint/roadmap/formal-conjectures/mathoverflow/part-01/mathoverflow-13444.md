---
declaration: theorem
origin: cited
lean: Mathoverflow13444.mathoverflow_13444
statement: formalized
---

# Mathoverflow 13444

> Are there infinitely many primes $p$ such that $p^2$ divides $2^n + 3$ for some natural
> number $n$?
>
> *References:*
> - [mathoverflow/13444](https://mathoverflow.net/questions/13444), asked by user
>   [*user3645*](https://mathoverflow.net/users/3645/user3645).

*Quoted from [FormalConjectures/Mathoverflow/13444.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/13444.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow13444.mathoverflow_13444`

Open: stated without proof.

> Are there infinitely many primes whose square divides $2^n + 3$ for some $n \in \mathbb{N}$?

```lean
theorem mathoverflow_13444 :
    {p : ℕ | p.Prime ∧ ∃ n : ℕ, p ^ 2 ∣ 2 ^ n + 3}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/13444.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/13444.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/13444.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/13444.lean)
- [mathoverflow/13444](https://mathoverflow.net/questions/13444)
