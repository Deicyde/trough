---
declaration: theorem
origin: cited
lean: KeplerBouwkampConstant.kepler_bouwkamp_irrational
statement: formalized
---

# Kepler–Bouwkamp constant

> *References:*
> * [Wikipedia](https://en.wikipedia.org/wiki/Kepler%E2%80%93Bouwkamp_constant)
> * [OEIS A085365](https://oeis.org/A085365)

*Quoted from [FormalConjectures/Wikipedia/KeplerBouwkampConstant.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/KeplerBouwkampConstant.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `KeplerBouwkampConstant.kepler_bouwkamp_irrational`

Open: stated without proof.

> Is the Kepler–Bouwkamp constant $\prod_{k \ge 3} \cos(\pi / k)$ irrational? The constant is the
> limit of the partial products $\prod_{k = 3}^{N} \cos(\pi / k)$.

```lean
theorem kepler_bouwkamp_irrational :
    ∀ c : ℝ, Tendsto (fun N : ℕ ↦ ∏ k ∈ Finset.Icc 3 N, cos (π / k)) atTop (𝓝 c) →
      Irrational c
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/KeplerBouwkampConstant.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/KeplerBouwkampConstant.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/KeplerBouwkampConstant.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/KeplerBouwkampConstant.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Kepler%E2%80%93Bouwkamp_constant)
