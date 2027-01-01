---
declaration: theorem
origin: cited
lean: Mathoverflow462321.mathoverflow_462321
statement: formalized
---

# Mathoverflow 462321

> Consider the map on natural numbers that sends $n$ to $n/2$ if $n$ is even and to $5n + 1$ if
> $n$ is odd. Does the orbit of $7$ under this map tend to infinity?
>
> *References:*
> - [mathoverflow/462321](https://mathoverflow.net/questions/462321), asked by user
>   [*Riemann*](https://mathoverflow.net/users/394725/riemann).

*Quoted from [FormalConjectures/Mathoverflow/462321.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/462321.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow462321.mathoverflow_462321`

Open: stated without proof.

> Does the orbit of $7$ under the $5n + 1$ map tend to infinity?

```lean
theorem mathoverflow_462321 :
    Filter.Tendsto (fun k : ℕ => step^[k] 7) Filter.atTop Filter.atTop
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Mathoverflow/462321.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/462321.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/462321.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/462321.lean)
- [mathoverflow/462321](https://mathoverflow.net/questions/462321)
