---
declaration: theorem
origin: cited
lean: Mathoverflow519687.mathoverflow_519687
statement: formalized
---

# Mathoverflow 519687: Existence of the binary digit frequency of the square root of two

> Let $\sqrt{2}-1=0.b_1b_2b_3\ldots$ be the binary expansion. It is unknown whether the average
> $\frac1N\sum_{n=1}^N b_n$ converges to any real number. Convergence to $\frac12$ would mean that
> $\sqrt{2}$ is simply normal in base $2$, but the question asks only whether some limit exists.
>
> *References:*
> - [mathoverflow/519687](https://mathoverflow.net/questions/519687).
> - Asked by [*DURGA SHANKAR AAKODIA*](https://mathoverflow.net/users/583400/durga-shankar-aakodia).
> - [Va17] J. Vandehey, *On the binary digits of $\sqrt{2}$*,
>   [arXiv:1711.01722](https://arxiv.org/abs/1711.01722) (2017).

*Quoted from [FormalConjectures/Mathoverflow/519687.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519687.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow519687.mathoverflow_519687`

Open: stated without proof.

> Does the frequency of the digit $1$ among the first $N$ binary digits of $\sqrt{2}-1$
> converge to a finite limit?

```lean
theorem mathoverflow_519687 :
    ∃ d : ℝ, Tendsto
      (fun N : ℕ =>
        (∑ k ∈ Finset.range N, (NormalNumber.digitSeq 2 (Real.sqrt 2 - 1) k : ℝ)) / (N : ℝ))
      atTop (𝓝 d)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519687.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519687.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519687.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519687.lean)
- [mathoverflow/519687](https://mathoverflow.net/questions/519687)
