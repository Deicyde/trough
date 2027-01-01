---
declaration: theorem
origin: cited
lean: Mathoverflow432432.mathoverflow_432432
statement: formalized
---

# Mathoverflow 432432: Powerful values of $z^3+1$

> An integer is powerful if every prime dividing it also has its square dividing it.
> Schinzel and Tijdeman conjectured that an integer polynomial with at least three simple zeros
> takes powerful values at only finitely many integers. The polynomial $z^3+1$ takes powerful
> values at $z=-1,0,2,23$. Bogdan Grechuk asked whether there are any other such integers.
>
> Here an integer is powerful when its absolute value is powerful. This agrees with the divisibility
> definition, and includes $0$, which is divisible by every integer.
>
> *References:*
> - [mathoverflow/432432](https://mathoverflow.net/questions/432432).
> - Asked by [*Bogdan Grechuk*](https://mathoverflow.net/users/89064/bogdan-grechuk).
> - A. Schinzel and R. Tijdeman, *On the equation $y^m=P(x)$*, Acta Arithmetica 31 (1976), 199–204.

*Quoted from [FormalConjectures/Mathoverflow/432432.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/432432.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow432432.mathoverflow_432432`

Open: stated without proof.

> Is there an integer $z$ other than $-1$, $0$, $2$ and $23$ such that $z^3+1$ is powerful?

```lean
theorem mathoverflow_432432 :
    ∃ z : ℤ, z ≠ -1 ∧ z ≠ 0 ∧ z ≠ 2 ∧ z ≠ 23 ∧ (z ^ 3 + 1).natAbs.Powerful
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/432432.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/432432.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/432432.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/432432.lean)
- [mathoverflow/432432](https://mathoverflow.net/questions/432432)
