---
declaration: theorem
origin: cited
lean: Mathoverflow46444.mathoverflow_46444
statement: formalized
---

# Mathoverflow 46444

> Is there a natural number $n > 1$ such that the number of groups of order $n$, up to
> isomorphism, is exactly $n$?
>
> Conway, Dietrich and O'Brien call such a number group-perfect. The number $1$ is group-perfect,
> and their Conjecture 10.1 implies that there are no others.
>
> *References:*
> - [mathoverflow/46444](https://mathoverflow.net/questions/46444), asked by user
>   [*Glen M Wilson*](https://mathoverflow.net/users/4517/glen-m-wilson).
> - [CDO08] J. H. Conway, H. Dietrich and E. A. O'Brien, *Counting groups: gnus, moas and other
>   exotica*. The Mathematical Intelligencer 30 (2008), 6–15.
>   [PDF](https://www.math.auckland.ac.nz/~obrien/research/gnu.pdf)

*Quoted from [FormalConjectures/Mathoverflow/46444.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/46444.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow46444.mathoverflow_46444`

Open: stated without proof.

> Is there an $n > 1$ for which there are exactly $n$ isomorphism classes of groups of
> order $n$?

```lean
theorem mathoverflow_46444 :
    ∃ n : ℕ, 1 < n ∧ Erdos1160.g n = n
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Mathoverflow/46444.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/46444.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/46444.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/46444.lean)
- [mathoverflow/46444](https://mathoverflow.net/questions/46444)
