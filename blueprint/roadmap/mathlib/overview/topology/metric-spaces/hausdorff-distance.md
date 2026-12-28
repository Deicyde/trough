# Hausdorff distance

The Hausdorff edistance between two sets is the smallest `r` such that each set
is contained in the `r`-neighborhood of the other one

```lean
Metric.hausdorffEDist.{u} {X : Type u} [PseudoEMetricSpace X] (s t : Set X) : ENNReal
```

## Depends on

- [Real number](../../general-algebra/numbers/real-number.md)

## Sources

- [Mathlib documentation: `Metric.hausdorffEDist`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/MetricSpace/HausdorffDistance.html#Metric.hausdorffEDist)
- [Source of `Metric.hausdorffEDist` in Mathlib/Topology/MetricSpace/HausdorffDistance.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/Topology/MetricSpace/HausdorffDistance.lean#L257)
- [Mathlib overview: Topology › Metric spaces](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/overview.yaml#L269)
