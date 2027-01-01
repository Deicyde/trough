---
declaration: theorem
origin: cited
lean: Mathoverflow446469.mathoverflow_446469.parts.i, Mathoverflow446469.mathoverflow_446469.parts.ii
statement: formalized
---

# Mathoverflow 446469: Odd integers as two squares and two fourth powers

> Is every odd integer greater than $599$ of the form $x^2 + y^2 + z^4 + t^4$ with integers
> $x, y, z, t$? The asker also asks whether every positive integer congruent to $1$ modulo $4$
> has this form. The question reports that both statements were checked up to $10^8$.
> Zero is allowed for each of $x, y, z, t$.
>
> *References:*
> - [mathoverflow/446469](https://mathoverflow.net/questions/446469).
> - Asked by [*joro*](https://mathoverflow.net/users/12481/joro).

*Quoted from [FormalConjectures/Mathoverflow/446469.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/446469.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow446469.mathoverflow_446469.parts.i`

Open: stated without proof.

> Is every positive integer congruent to $1$ modulo $4$ the sum of two integer squares and
> two integer fourth powers?

```lean
theorem mathoverflow_446469.parts.i :
    ∀ a : ℕ, ∃ x y z t : ℤ, (4 * a + 1 : ℤ) = x ^ 2 + y ^ 2 + z ^ 4 + t ^ 4
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/446469.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/446469.lean#L41).

## `Mathoverflow446469.mathoverflow_446469.parts.ii`

Open: stated without proof.

> Is every odd integer greater than $599$ the sum of two integer squares and two integer
> fourth powers?

```lean
theorem mathoverflow_446469.parts.ii :
    ∀ a : ℕ, 299 < a →
      ∃ x y z t : ℤ, (2 * a + 1 : ℤ) = x ^ 2 + y ^ 2 + z ^ 4 + t ^ 4
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/446469.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/446469.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/446469.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/446469.lean)
- [mathoverflow/446469](https://mathoverflow.net/questions/446469)
