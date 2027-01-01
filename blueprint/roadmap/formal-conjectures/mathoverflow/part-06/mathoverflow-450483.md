---
declaration: theorem
origin: cited
lean: Mathoverflow450483.mathoverflow_450483
statement: formalized
---

# Mathoverflow 450483

> Do there exist rational numbers $x,y,z$ such that
>
> $$z^3-z=x^4+y^4\ne 0?$$
>
> This is equation (b) of the source. Grechuk lists the corresponding homogeneous equation
> $x^4+y^4+z^3t-zt^3=0$ among the open problems on the existence of integer solutions with all
> variables nonzero.
>
> *References:*
> - [mathoverflow/450483](https://mathoverflow.net/questions/450483), asked by user
>   [*Bogdan Grechuk*](https://mathoverflow.net/users/89064/bogdan-grechuk).
> - [Gr26] Bogdan Grechuk, *A systematic approach to Diophantine equations: open problems*,
>   [arXiv:2404.08518](https://arxiv.org/abs/2404.08518), version 13, December 2026, Table 3.

*Quoted from [FormalConjectures/Mathoverflow/450483.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/450483.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow450483.mathoverflow_450483`

Open: stated without proof.

> Do there exist rational numbers $x,y,z$ with $z^3-z=x^4+y^4\ne 0$?

```lean
theorem mathoverflow_450483 :
    ∃ x y z : ℚ, z ^ 3 - z = x ^ 4 + y ^ 4 ∧ x ^ 4 + y ^ 4 ≠ 0
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Mathoverflow/450483.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/450483.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/450483.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/450483.lean)
- [mathoverflow/450483](https://mathoverflow.net/questions/450483)
