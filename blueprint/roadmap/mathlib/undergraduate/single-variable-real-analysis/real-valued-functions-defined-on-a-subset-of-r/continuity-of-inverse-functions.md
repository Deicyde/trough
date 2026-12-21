# Continuity of inverse functions

An order isomorphism between two linear order `OrderTopology` spaces is a homeomorphism.

```lean
OrderIso.toHomeomorph.{u_1, u_2} {X : Type u_1} {Y : Type u_2} [Preorder X] [Preorder Y]
  [TopologicalSpace X] [TopologicalSpace Y] [OrderTopology X] [OrderTopology Y] (e : X ≃o Y) :
  X ≃ₜ Y
```

## Depends on

- [Homeomorphisms](../../topology/topology-and-metric-spaces/homeomorphisms.md)
- [Order topology](../../../overview/topology/topological-algebra/order-topology.md)

## Sources

- [Mathlib documentation: `OrderIso.toHomeomorph`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Order/MonotoneContinuity.html#OrderIso.toHomeomorph)
- [Source of `OrderIso.toHomeomorph` in Mathlib/Topology/Order/MonotoneContinuity.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Topology/Order/MonotoneContinuity.lean#L299)
- [Mathlib undergraduate list: Single Variable Real Analysis › Real-valued functions defined on a subset of $\R$](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/undergrad.yaml#L312)
