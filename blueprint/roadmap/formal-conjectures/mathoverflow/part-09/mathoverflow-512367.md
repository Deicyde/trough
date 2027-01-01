---
declaration: theorem
origin: cited
lean: Mathoverflow512367.mathoverflow_512367
statement: formalized
---

# Mathoverflow 512367

> Are there integers $n\ge 2$ and $x,y,z\ge 2$ satisfying
>
> $$x^{x^n}y^{y^n}=z^{z^n}?$$
>
> For $n=1$, nontrivial solutions exist. The equation is equivalent to asking whether
> $X^XY^Y=Z^Z$ has a solution in which $X$, $Y$, and $Z$ are all perfect $n$th powers.
>
> *References:*
> - [mathoverflow/512367](https://mathoverflow.net/questions/512367), asked by user
>   [*ikegaku*](https://mathoverflow.net/users/573123/ikegaku).

*Quoted from [FormalConjectures/Mathoverflow/512367.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/512367.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow512367.mathoverflow_512367`

Open: stated without proof.

> Are there integers $n\ge 2$ and $x,y,z\ge 2$ such that
> $x^{x^n}y^{y^n}=z^{z^n}$?

```lean
theorem mathoverflow_512367 :
    ∃ n x y z : ℕ, 2 ≤ n ∧ 2 ≤ x ∧ 2 ≤ y ∧ 2 ≤ z ∧
      x ^ (x ^ n) * y ^ (y ^ n) = z ^ (z ^ n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/512367.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/512367.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/512367.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/512367.lean)
- [mathoverflow/512367](https://mathoverflow.net/questions/512367)
