# Finite product of metric spaces

A finite product of metric spaces is a metric space, with the sup distance.

```lean
metricSpacePi.{v, u_2} {Y : Type v} {X : Y → Type u_2} [Fintype Y] [(b : Y) → MetricSpace (X b)] :
  MetricSpace ((b : Y) → X b)
```

## Depends on

- [Finite set](../../../overview/data-structures/sets/finite-set.md)
- [Metric space](../../../overview/topology/metric-spaces/metric-space.md)

## Sources

- [Mathlib documentation: `metricSpacePi`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/MetricSpace/Basic.html#metricSpacePi)
- [Source of `metricSpacePi` in Mathlib/Topology/MetricSpace/Basic.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/Topology/MetricSpace/Basic.lean#L173)
- [Mathlib undergraduate list: Topology › Topology and Metric Spaces](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/undergrad.yaml#L407)
