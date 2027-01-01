---
declaration: theorem
origin: cited
lean: Mathoverflow258097.mathoverflow_258097
statement: formalized
---

# Mathoverflow 258097

> Let $H_n = 1 + \frac{1}{2} + \dots + \frac{1}{n}$ be the $n$-th harmonic number. Are there
> infinitely many positive integers $n$ such that the fractional part of $H_n$ is less than
> $\frac{1}{n^2}$?
>
> *References:*
> - [mathoverflow/258097](https://mathoverflow.net/questions/258097), asked by user
>   [*math110*](https://mathoverflow.net/users/38620/math110).

*Quoted from [FormalConjectures/Mathoverflow/258097.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/258097.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow258097.mathoverflow_258097`

Open: stated without proof.

> Are there infinitely many $n \ge 1$ for which $\{H_n\} < \frac{1}{n^2}$?

```lean
theorem mathoverflow_258097 :
    {n : ℕ | 1 ≤ n ∧ Int.fract (harmonic n : ℝ) < 1 / (n : ℝ) ^ 2}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/258097.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/258097.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/258097.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/258097.lean)
- [mathoverflow/258097](https://mathoverflow.net/questions/258097)
