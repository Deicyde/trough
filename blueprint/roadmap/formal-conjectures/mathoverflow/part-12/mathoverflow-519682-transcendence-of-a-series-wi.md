---
declaration: theorem
origin: cited
lean: Mathoverflow519682.mathoverflow_519682
statement: formalized
---

# Mathoverflow 519682: Transcendence of a series with double-exponential denominators

> Let $b$ be a nonzero algebraic number. Consider the complex series
>
> $$\sum_{n\ge0}\frac{b^n}{\prod_{j=0}^{n-1}(2^{2^n}-2^{2^j})},$$
>
> where the product for $n=0$ is empty and equals $1$. The series is expected to be
> transcendental.
>
> *References:*
> - [mathoverflow/519682](https://mathoverflow.net/questions/519682).
> - Asked by [*joaopa*](https://mathoverflow.net/users/33128/joaopa).

*Quoted from [FormalConjectures/Mathoverflow/519682.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519682.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow519682.mathoverflow_519682`

Open: stated without proof.

> For every nonzero algebraic number $b\in\mathbb C$, the sum
> $\sum_{n\ge0} b^n/\prod_{j=0}^{n-1}(2^{2^n}-2^{2^j})$ is transcendental over $\mathbb Q$.

```lean
theorem mathoverflow_519682 :
    ∀ b : ℂ, IsAlgebraic ℚ b → b ≠ 0 → Transcendental ℚ (∑' n : ℕ, term b n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519682.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519682.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519682.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519682.lean)
- [mathoverflow/519682](https://mathoverflow.net/questions/519682)
