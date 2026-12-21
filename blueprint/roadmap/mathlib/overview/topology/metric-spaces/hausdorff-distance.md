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
- [Source of `Metric.hausdorffEDist` in Mathlib/Topology/MetricSpace/HausdorffDistance.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Topology/MetricSpace/HausdorffDistance.lean#L257)
- [Mathlib overview: Topology › Metric spaces](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/overview.yaml#L269)
