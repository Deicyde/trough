# Path connectedness

A set `F` is path connected if it contains a point that can be joined to all other in `F`.

```lean
IsPathConnected.{u_1} {X : Type u_1} [TopologicalSpace X] (F : Set X) : Prop
```

## Depends on

- [Bornology](../../../overview/analysis/topological-vector-spaces/bornology.md)
- [Continuous function](../../../overview/topology/general-topology/part-01/continuous-function.md)
- [Order](../../single-variable-real-analysis/real-numbers/order.md)

## Sources

- [Mathlib documentation: `IsPathConnected`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Connected/PathConnected.html#IsPathConnected)
- [Source of `IsPathConnected` in Mathlib/Topology/Connected/PathConnected.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Topology/Connected/PathConnected.lean#L408)
- [Mathlib undergraduate list: Topology › Topology and Metric Spaces](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/undergrad.yaml#L416)
