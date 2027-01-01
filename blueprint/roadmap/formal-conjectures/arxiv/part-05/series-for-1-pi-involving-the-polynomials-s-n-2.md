---
declaration: theorem
origin: cited
lean: Arxiv.«2505.02767».sun_series_one_eleventh, Arxiv.«2505.02767».sun_series_one_eighteenth
statement: formalized
---

# Series for $1 / \pi$ involving the polynomials $S_n^{(2)}(x)$

> Zhi-Wei Sun studies the polynomials
> $S_n^{(m)}(x) = \sum_{i,j=0}^n C(n,i)^m C(n,j)^m C(i+j,i) x^{i+j}$ and conjectures two series for
> $1 / \pi$ with $m = 2$.
>
> *Reference:* [arxiv/2505.02767](https://arxiv.org/abs/2505.02767)
> **A family of polynomials and related congruences and series**
> by *Zhi-Wei Sun*

*Quoted from [FormalConjectures/Arxiv/2505.02767/SunSeriesForOneOverPi.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2505.02767/SunSeriesForOneOverPi.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2505.02767».sun_series_one_eleventh`

Open: stated without proof.

> Sun's conjecture:
> $\sum_{k \ge 0} (7k + 1) S_k^{(2)}(1/11) / 9^k = 5445 / (104 \sqrt{39} \pi)$.

```lean
theorem sun_series_one_eleventh :
    HasSum (fun k : ℕ ↦ (7 * k + 1) * S 2 k (1 / 11) / 9 ^ k)
      (5445 / (104 * √39 * π))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [40 Sequences, series, summability](../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/Arxiv/2505.02767/SunSeriesForOneOverPi.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2505.02767/SunSeriesForOneOverPi.lean#L47).

## `Arxiv.«2505.02767».sun_series_one_eighteenth`

Open: stated without proof.

> Sun's conjecture:
> $\sum_{k \ge 0} (1365k + 181) S_k^{(2)}(1/18) / 16^k = 1377 / (\sqrt{2} \pi)$.

```lean
theorem sun_series_one_eighteenth :
    HasSum (fun k : ℕ ↦ (1365 * k + 181) * S 2 k (1 / 18) / 16 ^ k)
      (1377 / (√2 * π))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [40 Sequences, series, summability](../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/Arxiv/2505.02767/SunSeriesForOneOverPi.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2505.02767/SunSeriesForOneOverPi.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2505.02767/SunSeriesForOneOverPi.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2505.02767/SunSeriesForOneOverPi.lean)
- [arxiv/2505.02767](https://arxiv.org/abs/2505.02767)
