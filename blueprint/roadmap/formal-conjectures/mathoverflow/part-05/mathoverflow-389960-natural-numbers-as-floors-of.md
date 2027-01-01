---
declaration: theorem
origin: cited
lean: Mathoverflow389960.mathoverflow_389960, Mathoverflow389960.mathoverflow_389960.variants.general
statement: formalized
---

# Mathoverflow 389960: Natural numbers as floors of weighted sums of four cubes

> Zhi-Wei Sun conjectured that every natural number $n$, including $0$, can be written as
>
> $$n=\left\lfloor\frac{a^3+b^3}{2}+\frac{c^3+d^3}{6}\right\rfloor$$
>
> with natural numbers $a,b,c,d$ satisfying $a\ge\max\{b,1\}$ and $c\ge\max\{d,1\}$.
> The OEIS records verification for all $n$ up to $10^5$.
>
> *References:*
> - [mathoverflow/389960](https://mathoverflow.net/questions/389960).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A343326](https://oeis.org/A343326).

*Quoted from [FormalConjectures/Mathoverflow/389960.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/389960.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow389960.mathoverflow_389960`

Open: stated without proof.

> Every natural number is the floor of $(a^3+b^3)/2+(c^3+d^3)/6$ for natural numbers
> $a,b,c,d$ with $a\ge\max\{b,1\}$ and $c\ge\max\{d,1\}$.

```lean
theorem mathoverflow_389960 :
    ∀ n : ℕ, ∃ a b c d : ℕ,
      max b 1 ≤ a ∧ max d 1 ≤ c ∧
      (n : ℤ) = ⌊((a : ℚ) ^ 3 + (b : ℚ) ^ 3) / 2 +
        ((c : ℚ) ^ 3 + (d : ℚ) ^ 3) / 6⌋
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/389960.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/389960.lean#L41).

## `Mathoverflow389960.mathoverflow_389960.variants.general`

Open: stated without proof.

> Is there any pair of positive integers $m,n$ such that every natural number is the floor
> of $(a^3+b^3)/m+(c^3+d^3)/n$ for some natural numbers $a,b,c,d$?

```lean
theorem mathoverflow_389960.variants.general :
    ∃ m n : ℕ, 0 < m ∧ 0 < n ∧
      ∀ N : ℕ, ∃ a b c d : ℕ,
        (N : ℤ) = ⌊((a : ℚ) ^ 3 + (b : ℚ) ^ 3) / (m : ℚ) +
          ((c : ℚ) ^ 3 + (d : ℚ) ^ 3) / (n : ℚ)⌋
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/389960.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/389960.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/389960.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/389960.lean)
- [mathoverflow/389960](https://mathoverflow.net/questions/389960)
