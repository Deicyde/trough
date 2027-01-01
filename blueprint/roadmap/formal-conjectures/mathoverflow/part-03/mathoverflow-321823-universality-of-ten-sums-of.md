---
declaration: theorem
origin: cited
lean: Mathoverflow321823.mathoverflow_321823
statement: formalized
---

# Mathoverflow 321823: Universality of ten sums of three quadratic polynomials

> Zhi-Wei Sun conjectured that ten specific sums
> $\frac{x(ax+b)}{2}+\frac{y(cy+d)}{2}+\frac{z(ez+f)}{2}$ represent every natural number
> when $x,y,z$ range over the natural numbers.
>
> *References:*
> - [mathoverflow/321823](https://mathoverflow.net/questions/321823).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - Zhi-Wei Sun, *Universal sums of three quadratic polynomials*,
>   [arXiv:1502.03056](https://arxiv.org/abs/1502.03056), Conjecture 1.2.

*Quoted from [FormalConjectures/Mathoverflow/321823.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/321823.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow321823.mathoverflow_321823`

Open: stated without proof.

> All ten tuples listed by Sun are universal over $\mathbb{N}$.

```lean
theorem mathoverflow_321823 :
    ∀ t ∈ ([
      (4, 0, 2, 0, 1, 3), (4, 0, 2, 0, 1, 5), (4, 0, 2, 6, 1, 1),
      (4, 0, 2, 6, 2, 0), (4, 4, 2, 0, 1, 3), (4, 8, 2, 0, 1, 1),
      (4, 8, 2, 0, 1, 3), (4, 12, 2, 0, 1, 1), (6, 0, 2, 0, 1, 3),
      (6, 6, 2, 0, 1, 3)] : List (ℤ × ℤ × ℤ × ℤ × ℤ × ℤ)),
      IsUniversal t
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/321823.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/321823.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/321823.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/321823.lean)
- [mathoverflow/321823](https://mathoverflow.net/questions/321823)
