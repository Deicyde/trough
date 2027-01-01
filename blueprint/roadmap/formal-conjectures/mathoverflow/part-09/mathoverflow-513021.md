---
declaration: theorem
origin: cited
lean: Mathoverflow513021.mathoverflow_513021
statement: formalized
---

# Mathoverflow 513021

> Is $(x, y, z) = (2, 1, 3)$ the unique solution in positive integers to
> $x^z + y^y = z^x$ with $x > 1$ and $z > 1$?
>
> The known solution satisfies $2^3 + 1^1 = 3^2 = 9$. The constraints on $x$ and $z$ exclude the
> family $(1, y, 1 + y^y)$.
>
> *References:*
> - [mathoverflow/513021](https://mathoverflow.net/questions/513021).

*Quoted from [FormalConjectures/Mathoverflow/513021.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/513021.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow513021.mathoverflow_513021`

Open: stated without proof.

> Is $(2, 1, 3)$ the only solution in positive integers to $x^z + y^y = z^x$ with
> $x > 1$ and $z > 1$?

```lean
theorem mathoverflow_513021 :
    ∀ x y z : ℕ, 1 < x → 0 < y → 1 < z →
      x ^ z + y ^ y = z ^ x → x = 2 ∧ y = 1 ∧ z = 3
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/513021.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/513021.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/513021.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/513021.lean)
- [mathoverflow/513021](https://mathoverflow.net/questions/513021)
