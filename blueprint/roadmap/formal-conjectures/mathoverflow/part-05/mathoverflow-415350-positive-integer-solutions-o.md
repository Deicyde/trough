---
declaration: theorem
origin: cited
lean: Mathoverflow415350.mathoverflow_415350
statement: formalized
---

# Mathoverflow 415350: Positive integer solutions of $x^3 + 1 = (x - k) y^3$

> Are there positive integers $x, y, k$ such that $x^3 + 1 = (x - k) y^3$?
>
> The closest example found by the asker is $19^3 + 1 = 20 \cdot 7^3$, where the factor $20$
> exceeds $19$. Comments note that $y$ cannot be a prime power in any solution (Tom De Medts),
> and that there are no solutions with $1 \leq k \leq 30000$ (castor). The related equation
> $x^3 - 1 = (x - k) y^3$ does have the solution $18^3 - 1 = 17 \cdot 7^3$.
>
> *References:*
> - [mathoverflow/415350](https://mathoverflow.net/questions/415350).

*Quoted from [FormalConjectures/Mathoverflow/415350.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/415350.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow415350.mathoverflow_415350`

Open: stated without proof.

> Are there positive integers $x, y, k$ with $k < x$ such that
> $x^3 + 1 = (x - k) y^3$?

```lean
theorem mathoverflow_415350 :
    ∃ x y k : ℕ, 0 < x ∧ 0 < y ∧ 0 < k ∧ k < x ∧ x ^ 3 + 1 = (x - k) * y ^ 3
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/415350.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/415350.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/415350.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/415350.lean)
- [mathoverflow/415350](https://mathoverflow.net/questions/415350)
