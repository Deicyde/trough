---
declaration: theorem
origin: cited
lean: Mathoverflow515540.mathoverflow_515540, Mathoverflow515540.mathoverflow_515540.variants.arbitrarily_small
statement: formalized
---

# Mathoverflow 515540

> For an integer $n \ge 2$, let
>
> $$a_n = \left\lfloor \frac{n}{\ln n} \right\rfloor \cdot (n \bmod \ln n),$$
>
> where $x \bmod y = x - \lfloor x / y \rfloor y$ for real $x$ and $y$.
> The author conjectures that $a_n < 1$ for infinitely many $n$. A stronger question is whether,
> for every $\varepsilon > 0$, there are infinitely many $n$ with $a_n < \varepsilon$.
>
> *References:*
> - [mathoverflow/515540](https://mathoverflow.net/questions/515540), asked by user
>   [*barak manos*](https://mathoverflow.net/users/27456/barak-manos).

*Quoted from [FormalConjectures/Mathoverflow/515540.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515540.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow515540.mathoverflow_515540`

Open: stated without proof.

> There are infinitely many integers $n \ge 2$ such that $a_n < 1$.

```lean
theorem mathoverflow_515540 : {n : ℕ | 2 ≤ n ∧ a n < 1}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515540.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515540.lean#L46).

## `Mathoverflow515540.mathoverflow_515540.variants.arbitrarily_small`

Open: stated without proof.

> Is it true that for every $\varepsilon > 0$ there are infinitely many integers $n \ge 2$
> such that $a_n < \varepsilon$?

```lean
theorem mathoverflow_515540.variants.arbitrarily_small :
    ∀ ε : ℝ, 0 < ε → {n : ℕ | 2 ≤ n ∧ a n < ε}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515540.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515540.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515540.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515540.lean)
- [mathoverflow/515540](https://mathoverflow.net/questions/515540)
