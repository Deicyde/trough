---
declaration: theorem
origin: cited
lean: Mathoverflow461569.mathoverflow_461569, Mathoverflow461569.mathoverflow_461569.variants.finite, Mathoverflow461569.mathoverflow_461569.variants.digit_sum_seven
statement: formalized
---

# Mathoverflow 461569: Squares whose decimal digits sum to nine

> Let $f(m)$ denote the sum of the decimal digits of $m$. Is there an integer $n > 375501$
> with $f(n^2) = 9$ that is not of any of the forms
>
> $$10k, \qquad 10^a + 10^b + 1, \qquad 5 \cdot 10^a + 1, \qquad 10^a + 5,$$
>
> where $k > 0$ and $a \ge b \ge 0$? A further question asks whether there are only finitely many
> such nontrivial $n$.
>
> *References:*
> - [mathoverflow/461569](https://mathoverflow.net/questions/461569).
> - Asked by [*Lingling Tong*](https://mathoverflow.net/users/520102/lingling-tong).
> - [OEIS A384094](https://oeis.org/A384094).
> - [OEIS A384095](https://oeis.org/A384095).
> - [OEIS A215614](https://oeis.org/A215614).

*Quoted from [FormalConjectures/Mathoverflow/461569.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/461569.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open.

## `Mathoverflow461569.mathoverflow_461569`

Open: stated without proof.

> Is there an integer $n > 375501$ outside the excluded families such that the decimal digits
> of $n^2$ sum to $9$?

```lean
theorem mathoverflow_461569 :
    ∃ n : ℕ, 375501 < n ∧ digitSum (n ^ 2) = 9 ∧ ¬ IsExcluded n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/461569.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/461569.lean#L56).

## `Mathoverflow461569.mathoverflow_461569.variants.finite`

Open: stated without proof.

> Are there only finitely many positive integers $n$ outside the excluded families such that
> the decimal digits of $n^2$ sum to $9$?

```lean
theorem mathoverflow_461569.variants.finite :
    {n : ℕ | 0 < n ∧ digitSum (n ^ 2) = 9 ∧ ¬ IsExcluded n}.Finite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/461569.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/461569.lean#L63).

## `Mathoverflow461569.mathoverflow_461569.variants.digit_sum_seven`

Open: stated without proof.

> Are there only finitely many positive integers $n$ not divisible by $10$ such that the
> decimal digits of $n^2$ sum to $7$?

```lean
theorem mathoverflow_461569.variants.digit_sum_seven :
    {n : ℕ | 0 < n ∧ ¬ 10 ∣ n ∧ digitSum (n ^ 2) = 7}.Finite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/461569.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/461569.lean#L70).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/461569.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/461569.lean)
- [mathoverflow/461569](https://mathoverflow.net/questions/461569)
