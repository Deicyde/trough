---
declaration: theorem
origin: cited
lean: Mathoverflow418058.mathoverflow_418058
statement: formalized
---

# Mathoverflow 418058: Representing $12n+5$ as $2x^2+5y^2+9z^2+xyz$

> Zhi-Wei Sun asked whether every natural number of the form $12n+5$ can be written as
> $2x^2+5y^2+9z^2+xyz$ with nonnegative integers $x,y,z$. Sun expected a positive answer and
> verified it for all $n\le 10^6$.
>
> *References:*
> - [mathoverflow/418058](https://mathoverflow.net/questions/418058).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).

*Quoted from [FormalConjectures/Mathoverflow/418058.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/418058.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow418058.mathoverflow_418058`

Open: stated without proof.

> Can every number $12n+5$, with $n\ge 0$, be written as $2x^2+5y^2+9z^2+xyz$
> with nonnegative integers $x,y,z$?

```lean
theorem mathoverflow_418058 :
    ∀ n : ℕ, ∃ x y z : ℕ, 12 * n + 5 = 2 * x ^ 2 + 5 * y ^ 2 + 9 * z ^ 2 + x * y * z
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/418058.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/418058.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/418058.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/418058.lean)
- [mathoverflow/418058](https://mathoverflow.net/questions/418058)
