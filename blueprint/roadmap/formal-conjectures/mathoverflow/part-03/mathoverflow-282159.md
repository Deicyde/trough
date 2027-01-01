---
declaration: theorem
origin: cited
lean: Mathoverflow282159.mathoverflow_282159, Mathoverflow282159.mathoverflow_282159.variants.later_start
statement: formalized
---

# Mathoverflow 282159

> Is there a strictly increasing sequence of positive integers $c_1, c_2, c_3, \dots$ and an
> integer constant $d$ such that
>
> $$c_{n+1} = \frac{c_n (c_n + n + d)}{n}$$
>
> for all $n \ge 1$? The source also mentions the variant in which the sequence starts at some
> index $k > 1$.
>
> *References:*
> - [mathoverflow/282159](https://mathoverflow.net/questions/282159), asked by user
>   [*Ilya Bogdanov*](https://mathoverflow.net/users/17581/ilya-bogdanov).

*Quoted from [FormalConjectures/Mathoverflow/282159.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/282159.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow282159.mathoverflow_282159`

Open: stated without proof.

> Do there exist an integer $d$ and a strictly increasing sequence of positive integers satisfying
> $c_{n+1} = c_n (c_n + n + d) / n$ for all $n \ge 1$?

```lean
theorem mathoverflow_282159 :
    ∃ (d : ℤ) (c : ℕ → ℕ), (∀ (n : ℕ), 1 ≤ n → 0 < c n ∧ c n < c (n + 1)) ∧
      ∀ (n : ℕ), 1 ≤ n → (n : ℤ) * (c (n + 1) : ℤ) =
        (c n : ℤ) * ((c n : ℤ) + (n : ℤ) + d)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/282159.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/282159.lean#L41).

## `Mathoverflow282159.mathoverflow_282159.variants.later_start`

Open: stated without proof.

> Does such a sequence exist if it is allowed to start at an arbitrary index $k > 1$?

```lean
theorem mathoverflow_282159.variants.later_start :
    ∃ (k : ℕ) (d : ℤ) (c : ℕ → ℕ), 1 < k ∧ (∀ (n : ℕ), k ≤ n → 0 < c n ∧ c n < c (n + 1)) ∧
      ∀ (n : ℕ), k ≤ n → (n : ℤ) * (c (n + 1) : ℤ) =
        (c n : ℤ) * ((c n : ℤ) + (n : ℤ) + d)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/282159.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/282159.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/282159.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/282159.lean)
- [mathoverflow/282159](https://mathoverflow.net/questions/282159)
