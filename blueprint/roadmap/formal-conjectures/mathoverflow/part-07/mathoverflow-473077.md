---
declaration: theorem
origin: cited
lean: Mathoverflow473077.mathoverflow_473077
statement: formalized
---

# Mathoverflow 473077

> Consider the map on natural numbers that sends $n$ to $n/2$ if $n$ is even and to $7n + 1$ if
> $n$ is odd. Does the orbit of $7$ under this map tend to infinity?
>
> *References:*
> - [mathoverflow/473077](https://mathoverflow.net/questions/473077), asked by user
>   [*pie*](https://mathoverflow.net/users/505532/pie).

*Quoted from [FormalConjectures/Mathoverflow/473077.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/473077.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow473077.mathoverflow_473077`

Open: stated without proof.

> Does the orbit of $7$ under the $7n + 1$ map tend to infinity?

```lean
theorem mathoverflow_473077 :
    Filter.Tendsto (fun k : ℕ => step^[k] 7) Filter.atTop Filter.atTop
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Mathoverflow/473077.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/473077.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/473077.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/473077.lean)
- [mathoverflow/473077](https://mathoverflow.net/questions/473077)
