# Connected components

The connected component of a point is the maximal connected set
that contains this point.

```lean
connectedComponent.{u} {X : Type u} [TopologicalSpace X] (x : X) : Set X
```

## Depends on

- [Topological space](../../../overview/topology/general-topology/part-01/topological-space.md)

## Sources

- [Mathlib documentation: `connectedComponent`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Connected/Basic.html#connectedComponent)
- [Source of `connectedComponent` in Mathlib/Topology/Connected/Basic.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Topology/Connected/Basic.lean#L490)
- [Mathlib undergraduate list: Topology › Topology and Metric Spaces](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/undergrad.yaml#L415)
