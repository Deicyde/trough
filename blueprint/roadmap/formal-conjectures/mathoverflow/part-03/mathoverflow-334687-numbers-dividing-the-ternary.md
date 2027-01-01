---
declaration: theorem
origin: cited
lean: Mathoverflow334687.mathoverflow_334687, Mathoverflow334687.mathoverflow_334687.variants.odd
statement: formalized
---

# Mathoverflow 334687: Numbers dividing the ternary interpretation of their binary digits

> For a natural number $x$, let $f(x)$ be the number obtained by writing $x$ in base $2$ and
> interpreting the same digits in base $3$. For example, $5 = 101_2$ and $f(5) = 101_3 = 10$.
> This file asks whether there are infinitely many positive $x$ dividing $f(x)$, and whether
> there are infinitely many odd such $x$.
>
> *References:*
> - [mathoverflow/334687](https://mathoverflow.net/questions/334687).
> - [OEIS A062845](https://oeis.org/A062845).
> - Asked by [*Dimiter Skordev*](https://mathoverflow.net/users/28215/dimiter-skordev).

*Quoted from [FormalConjectures/Mathoverflow/334687.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/334687.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow334687.mathoverflow_334687`

Open: stated without proof.

> Are there infinitely many positive integers $x$ such that $x$ divides $f(x)$?

```lean
theorem mathoverflow_334687 :
    {x : ℕ | 0 < x ∧ x ∣ binaryToTernary x}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/334687.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/334687.lean#L50).

## `Mathoverflow334687.mathoverflow_334687.variants.odd`

Open: stated without proof.

> Are there infinitely many odd positive integers $x$ such that $x$ divides $f(x)$?

```lean
theorem mathoverflow_334687.variants.odd :
    {x : ℕ | 0 < x ∧ Odd x ∧ x ∣ binaryToTernary x}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/334687.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/334687.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/334687.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/334687.lean)
- [mathoverflow/334687](https://mathoverflow.net/questions/334687)
