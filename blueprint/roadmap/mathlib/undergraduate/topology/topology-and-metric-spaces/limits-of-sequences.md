# Limits of sequences

Mathlib states this as `Metric.tendsto_atTop`.

```lean
Metric.tendsto_atTop.{u, v} {X : Type u} {Y : Type v} [PseudoMetricSpace X] [Nonempty Y]
  [SemilatticeSup Y] {u : Y → X} {a : X} :
  Filter.Tendsto u Filter.atTop (nhds a) ↔ ∀ ε > 0, ∃ N, ∀ n ≥ N, dist (u n) a < ε
```

## Depends on

- [Bornology](../../../overview/analysis/topological-vector-spaces/bornology.md)
- [Order](../../single-variable-real-analysis/real-numbers/order.md)

## Proof depends on

- [Ball](../../../overview/topology/metric-spaces/ball.md)
- [Field $\R$ of real numbers](../../ring-theory/field-theory/field-r-of-real-numbers.md)
- [Ordered ring](../../../overview/general-algebra/rings/ordered-ring.md)

## Sources

- [Mathlib documentation: `Metric.tendsto_atTop`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/MetricSpace/Pseudo/Defs.html#Metric.tendsto_atTop)
- [Source of `Metric.tendsto_atTop` in Mathlib/Topology/MetricSpace/Pseudo/Defs.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Topology/MetricSpace/Pseudo/Defs.lean#L948)
- [Mathlib undergraduate list: Topology › Topology and Metric Spaces](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/undergrad.yaml#L408)
