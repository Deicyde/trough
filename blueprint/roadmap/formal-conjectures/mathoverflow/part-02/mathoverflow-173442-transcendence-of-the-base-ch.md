---
declaration: theorem
origin: cited
lean: Mathoverflow173442.mathoverflow_173442
statement: formalized
---

# Mathoverflow 173442: Transcendence of the base-changed decimal expansion of $\sqrt{2}$

> Let $d_1, d_2, d_3, \ldots$ be the decimal digits of $\sqrt{2} = 1.41421\ldots$ after the decimal
> point. For an integer $b > 10$, let $\theta_b = \sum_{k \geq 1} d_k b^{-k}$ be the number whose
> base-$b$ expansion has the same digits. This file asks whether $\theta_b$ is transcendental.
>
> Since the digit string of $\sqrt{2}$ is not eventually periodic, $\theta_b$ is irrational, and it
> uses only the digits $0, \ldots, 9$, so it is not normal in base $b$.
>
> *References:*
> - [mathoverflow/173442](https://mathoverflow.net/questions/173442).
> - [mathoverflow/173414](https://mathoverflow.net/questions/173414).

*Quoted from [FormalConjectures/Mathoverflow/173442.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/173442.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow173442.mathoverflow_173442`

Open: stated without proof.

> For every integer $b > 10$, is $\theta_b$ transcendental?

```lean
theorem mathoverflow_173442 :
    ∀ b : ℕ, 10 < b → Transcendental ℚ (theta b)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/173442.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/173442.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/173442.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/173442.lean)
- [mathoverflow/173442](https://mathoverflow.net/questions/173442)
