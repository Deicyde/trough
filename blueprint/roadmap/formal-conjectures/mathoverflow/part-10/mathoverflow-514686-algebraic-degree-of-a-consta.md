---
declaration: theorem
origin: cited
lean: Mathoverflow514686.mathoverflow_514686
statement: formalized
---

# Mathoverflow 514686: Algebraic degree of a constant defined by a logarithmic cosine integral

> Let $n>1$ be an odd integer and let $\alpha_n>1$ be the real number satisfying
>
> $$\int_0^\pi \log(\alpha_n+\cos^n x)\,dx=0.$$
>
> The conjecture states that $[\mathbb{Q}(\alpha_n):\mathbb{Q}]=\binom{n-1}{(n-1)/2}$.
> The condition $\alpha_n>1$ is recorded in the source and ensures that the logarithm is evaluated
> on positive real numbers. For $\alpha>1$ the integral is strictly increasing in $\alpha$, so there
> is at most one such constant.
>
> *References:*
> - [mathoverflow/514686](https://mathoverflow.net/questions/514686).
> - Asked by [*John C*](https://mathoverflow.net/users/577809/john-c).

*Quoted from [FormalConjectures/Mathoverflow/514686.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/514686.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow514686.mathoverflow_514686`

Open: stated without proof.

> For every odd $n>1$, the real number $\alpha>1$ defined by
> $\int_0^\pi\log(\alpha+\cos^n x)\,dx=0$ has degree $\binom{n-1}{(n-1)/2}$ over $\mathbb{Q}$.

```lean
theorem mathoverflow_514686 (n : ℕ) (hn : 1 < n) (hodd : Odd n) (α : ℝ) (hα : 1 < α)
    (hint : (∫ x in (0 : ℝ)..Real.pi, Real.log (α + Real.cos x ^ n)) = 0) :
    Module.finrank ℚ (IntermediateField.adjoin ℚ {α}) = (n - 1).choose ((n - 1) / 2)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [33 Special functions](../../by-subject/part-02/33-special-functions/README.md). Declared in [FormalConjectures/Mathoverflow/514686.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/514686.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/514686.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/514686.lean)
- [mathoverflow/514686](https://mathoverflow.net/questions/514686)
