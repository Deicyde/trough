# Uniform convergence norm (sup-norm)

Expressing uniform convergence on a set using `edist`.

```lean
EMetric.tendstoUniformlyOn_iff.{u, v, u_2} {Z : Type u} {Y : Type v} [PseudoEMetricSpace Z]
  {ι : Type u_2} {F : ι → Y → Z} {f : Y → Z} {p : Filter ι} {s : Set Y} :
  TendstoUniformlyOn F f p s ↔ ∀ ε > 0, ∀ᶠ (n : ι) in p, ∀ x ∈ s, edist (f x) (F n x) < ε
```

## Depends on

- [Real number](../../../overview/general-algebra/numbers/real-number.md)

## Sources

- [Mathlib documentation: `EMetric.tendstoUniformlyOn_iff`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/EMetricSpace/Basic.html#EMetric.tendstoUniformlyOn_iff)
- [Source of `EMetric.tendstoUniformlyOn_iff` in Mathlib/Topology/EMetricSpace/Basic.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/Topology/EMetricSpace/Basic.lean#L122)
- [Mathlib undergraduate list: Topology › Normed vector spaces on $\R$ and $\C$](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/undergrad.yaml#L431)
