---
declaration: theorem
origin: cited
lean: Mathoverflow366273.mathoverflow_366273, Mathoverflow366273.mathoverflow_366273.variants.infinitely_many
statement: formalized
---

# Mathoverflow 366273

> Alkan conjectures that every even integer, positive or negative, can be represented as
> $x^2(x-1)+y^2(y-1)+z^2(z-1)$ with integers $x,y,z$. He also conjectures that every even
> integer has infinitely many such representations.
>
> *References:*
> - [mathoverflow/366273](https://mathoverflow.net/questions/366273), asked by user
>   [*Alkan*](https://mathoverflow.net/users/161528/alkan).
> - [A336205](https://oeis.org/A336205)

*Quoted from [FormalConjectures/Mathoverflow/366273.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/366273.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow366273.mathoverflow_366273`

Open: stated without proof.

> Every even integer is $x^2(x-1)+y^2(y-1)+z^2(z-1)$ for some integers $x,y,z$.

```lean
theorem mathoverflow_366273 :
    ∀ k : ℤ, Even k → ∃ x y z : ℤ,
      k = x ^ 2 * (x - 1) + y ^ 2 * (y - 1) + z ^ 2 * (z - 1)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/366273.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/366273.lean#L39).

## `Mathoverflow366273.mathoverflow_366273.variants.infinitely_many`

Open: stated without proof.

> Every even integer has infinitely many representations as
> $x^2(x-1)+y^2(y-1)+z^2(z-1)$ with integers $x,y,z$.

```lean
theorem mathoverflow_366273.variants.infinitely_many :
    ∀ k : ℤ, Even k → {t : ℤ × ℤ × ℤ |
      k = t.1 ^ 2 * (t.1 - 1) + t.2.1 ^ 2 * (t.2.1 - 1) +
        t.2.2 ^ 2 * (t.2.2 - 1)}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/366273.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/366273.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/366273.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/366273.lean)
- [mathoverflow/366273](https://mathoverflow.net/questions/366273)
