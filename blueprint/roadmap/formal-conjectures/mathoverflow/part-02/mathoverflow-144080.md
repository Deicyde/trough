---
declaration: theorem
origin: cited
lean: Mathoverflow144080.mathoverflow_144080
statement: formalized
---

# Mathoverflow 144080

> Is $\liminf_{n \to \infty} |n \sin n| = 0$, where $n$ runs over the natural numbers?
> Equivalently, does $n / \pi$ come within $o(1/n)$ of an integer for infinitely many $n$?
> Dirichlet's approximation theorem gives the weaker bound $O(1/n)$.
>
> *References:*
> - [mathoverflow/144080](https://mathoverflow.net/questions/144080), asked by user
>   [*Y.X*](https://mathoverflow.net/users/40932/y-x).
> - [mathoverflow/52059](https://mathoverflow.net/questions/52059), the same question.

*Quoted from [FormalConjectures/Mathoverflow/144080.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/144080.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow144080.mathoverflow_144080`

Open: stated without proof.

> Is the limit inferior of $|n \sin n|$ equal to zero?

```lean
theorem mathoverflow_144080 :
    Filter.liminf (fun n : ℕ => |(n : ℝ) * Real.sin (n : ℝ)|) Filter.atTop = 0
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [40 Sequences, series, summability](../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/Mathoverflow/144080.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/144080.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/144080.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/144080.lean)
- [mathoverflow/144080](https://mathoverflow.net/questions/144080)
