---
declaration: theorem
origin: cited
lean: Mathoverflow446580.mathoverflow_446580
statement: formalized
---

# Mathoverflow 446580: Even numbers as two squares and two fourth powers

> Is every even integer $n > 44$ that is not divisible by $8$ of the form
> $x^2 + y^2 + z^4 + t^4$ for integers $x, y, z, t$? The question reports that this holds up to
> $10^7$. Zero is allowed for each of $x, y, z, t$.
>
> *References:*
> - [mathoverflow/446580](https://mathoverflow.net/questions/446580).
> - Asked by [*joro*](https://mathoverflow.net/users/12481/joro).

*Quoted from [FormalConjectures/Mathoverflow/446580.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/446580.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow446580.mathoverflow_446580`

Open: stated without proof.

> Is every even integer greater than $44$ and not divisible by $8$ the sum of two squares
> and two fourth powers?

```lean
theorem mathoverflow_446580 :
    ∀ n : ℕ, 44 < n → Even n → ¬ 8 ∣ n →
      ∃ x y z t : ℤ, (n : ℤ) = x ^ 2 + y ^ 2 + z ^ 4 + t ^ 4
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/446580.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/446580.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/446580.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/446580.lean)
- [mathoverflow/446580](https://mathoverflow.net/questions/446580)
