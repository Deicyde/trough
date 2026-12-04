---
declaration: theorem
origin: cited
lean: FlintCooksonHills.flint_hills_series_converges, FlintCooksonHills.cookson_hills_series_converges
statement: formalized
---

# Convergence of the Flint Hills and Cookson Hills series

> *References:*
> - [Wikipedia: Examples of numerical series](https://en.wikipedia.org/wiki/Series_(mathematics)#Examples_of_numerical_series)
> - [MathWorld: Flint Hills Series](https://mathworld.wolfram.com/FlintHillsSeries.html)
> - [Ale11] Alekseyev, *On convergence of the Flint Hills series*.
>   [arXiv:1104.5100](https://arxiv.org/abs/1104.5100)
> - [Mei22] Meiburg, *Bounds on irrationality measures and the Flint-Hills series*.
>   [arXiv:2208.13356](https://arxiv.org/abs/2208.13356)
> - [MathWorld: Cookson Hills Series](https://mathworld.wolfram.com/CooksonHillsSeries.html)
> - [OAI26] OpenAI, *The irrationality exponent of $\pi$ is 2*. OpenAI Math Release preprint (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf

*Quoted from [FormalConjectures/Wikipedia/FlintCooksonHills.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Wikipedia/FlintCooksonHills.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 1 test statement, counted here but not shown.

## `FlintCooksonHills.flint_hills_series_converges`

Solved: stated here without proof.

> The Flint Hills series summing $csc(n)^2 / n^3$ from $n=1$ to $\infty$ converges.
> (Note that we 0-index the series below.)
>
> Alekseyev [Ale11, Corollary 4] showed that convergence implies that the irrationality measure
> $\mu(\pi)$ is at most $5/2$; conversely, Meiburg [Mei22] showed that the series converges if
> $\mu(\pi) < 5/2$. OpenAI [OAI26] proved that $\mu(\pi) = 2$, and proved convergence in Lean.

```lean
theorem flint_hills_series_converges :
    Summable (fun n : ℕ =>
      1 / ((((n + 1) : ℝ)^3) * (Real.sin (n + 1)^2)))
```

Category `research solved`; AMS [40 Sequences, series, summability](../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/Wikipedia/FlintCooksonHills.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Wikipedia/FlintCooksonHills.lean#L48).

## `FlintCooksonHills.cookson_hills_series_converges`

Open: stated without proof.

> The Cookson Hills series summing $sec(n)^2 / n^3$ from $n=1$ to $\infty$ converges.

```lean
theorem cookson_hills_series_converges :
    Summable (fun n : ℕ =>
      1 / ((((n + 1) : ℝ)^3) * (Real.cos (n + 1)^2)))
```

Category `research open`; AMS [40 Sequences, series, summability](../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/Wikipedia/FlintCooksonHills.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Wikipedia/FlintCooksonHills.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/FlintCooksonHills.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Wikipedia/FlintCooksonHills.lean)
- [Wikipedia: Examples of numerical series](https://en.wikipedia.org/wiki/Series_%28mathematics%29#Examples_of_numerical_series)
