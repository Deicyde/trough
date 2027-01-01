---
declaration: theorem
origin: cited
lean: Mathoverflow518195.mathoverflow_518195
statement: formalized
---

# Mathoverflow 518195: Convergence of the series of sines of Chebyshev's function

> Let $\psi(x)=\sum_{n\le x}\Lambda(n)$ be Chebyshev's function. The question asks whether
> $\sum_{n\ge2}\sin(\psi(n))/n$ converges. Convergence is expressed through the ordered partial
> sums, since the series need not converge absolutely.
>
> *References:*
> - [mathoverflow/518195](https://mathoverflow.net/questions/518195).
> - Asked by [*tianyi_ye*](https://mathoverflow.net/users/600188/tianyi-ye).

*Quoted from [FormalConjectures/Mathoverflow/518195.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518195.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow518195.mathoverflow_518195`

Open: stated without proof.

> Do the partial sums $\sum_{n=2}^{N}\sin(\psi(n))/n$ converge to a finite real limit?

```lean
theorem mathoverflow_518195 :
    ∃ L : ℝ, Filter.Tendsto
      (fun N : ℕ => ∑ n ∈ Finset.Icc 2 N, Real.sin (Chebyshev.psi (n : ℝ)) / (n : ℝ))
      Filter.atTop (nhds L)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [40 Sequences, series, summability](../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/Mathoverflow/518195.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518195.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/518195.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518195.lean)
- [mathoverflow/518195](https://mathoverflow.net/questions/518195)
