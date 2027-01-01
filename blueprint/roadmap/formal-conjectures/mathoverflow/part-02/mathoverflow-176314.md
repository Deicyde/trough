---
declaration: theorem
origin: cited
lean: Mathoverflow176314.mathoverflow_176314
statement: formalized
---

# Mathoverflow 176314

> Is there an integer $k$ that cannot be written as $k = x^4 + y^4 - z^3$ with integers
> $x, y, z$ (possibly negative)? The source shows that there is no local obstruction modulo any
> nonzero integer.
>
> *References:*
> - [mathoverflow/176314](https://mathoverflow.net/questions/176314), asked by user
>   [*zeb*](https://mathoverflow.net/users/2363/zeb).

*Quoted from [FormalConjectures/Mathoverflow/176314.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/176314.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow176314.mathoverflow_176314`

Open: stated without proof.

> Is there an integer that is not the sum of two fourth powers minus a cube?

```lean
theorem mathoverflow_176314 :
    ∃ k : ℤ, ∀ x y z : ℤ, x ^ 4 + y ^ 4 ≠ z ^ 3 + k
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/176314.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/176314.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/176314.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/176314.lean)
- [mathoverflow/176314](https://mathoverflow.net/questions/176314)
