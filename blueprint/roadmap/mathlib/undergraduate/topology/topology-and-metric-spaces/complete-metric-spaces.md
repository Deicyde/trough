# Complete metric spaces

A pseudo-metric space is complete iff every Cauchy sequence converges.

```lean
Metric.complete_of_cauchySeq_tendsto.{u} {X : Type u} [PseudoMetricSpace X] :
  (∀ (u : ℕ → X), CauchySeq u → ∃ a, Filter.Tendsto u Filter.atTop (nhds a)) → CompleteSpace X
```

## Depends on

- [Bornology](../../../overview/analysis/topological-vector-spaces/bornology.md)
- [Completeness](../../../overview/topology/uniform-notions/completeness.md)
- [Order](../../single-variable-real-analysis/real-numbers/order.md)

## Sources

- [Mathlib documentation: `Metric.complete_of_cauchySeq_tendsto`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/MetricSpace/Cauchy.html#Metric.complete_of_cauchySeq_tendsto)
- [Source of `Metric.complete_of_cauchySeq_tendsto` in Mathlib/Topology/MetricSpace/Cauchy.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/Topology/MetricSpace/Cauchy.lean#L48)
- [Mathlib undergraduate list: Topology › Topology and Metric Spaces](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/undergrad.yaml#L420)
