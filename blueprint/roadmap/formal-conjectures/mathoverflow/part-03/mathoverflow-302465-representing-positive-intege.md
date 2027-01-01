---
declaration: theorem
origin: cited
lean: Mathoverflow302465.mathoverflow_302465
statement: formalized
---

# Mathoverflow 302465: Representing positive integers as a refinement of four squares

> Zhi-Wei Sun asked whether every positive integer $n$ can be written as
> $n=w^2+x^2(1+2y^2+2z^2)$ with integers $w,x,y,z$ and $x\ne 0$.
> Since $2y^2+2z^2=(y+z)^2+(y-z)^2$, a positive answer implies Lagrange's four-square theorem.
>
> *References:*
> - [mathoverflow/302465](https://mathoverflow.net/questions/302465).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A275738](https://oeis.org/A275738).
> - [Z.-W. Sun, Refining Lagrange's four-square theorem](https://arxiv.org/abs/1604.06723).

*Quoted from [FormalConjectures/Mathoverflow/302465.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/302465.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow302465.mathoverflow_302465`

Open: stated without proof.

> Can every positive integer $n$ be written as $w^2+x^2(1+2y^2+2z^2)$ with
> $w,x,y,z\in\mathbb Z$ and $x\ne 0$?

```lean
theorem mathoverflow_302465 :
    ∀ n : ℕ, 0 < n → ∃ w x y z : ℤ,
      x ≠ 0 ∧ (n : ℤ) = w ^ 2 + x ^ 2 * (1 + 2 * y ^ 2 + 2 * z ^ 2)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/302465.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/302465.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/302465.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/302465.lean)
- [mathoverflow/302465](https://mathoverflow.net/questions/302465)
