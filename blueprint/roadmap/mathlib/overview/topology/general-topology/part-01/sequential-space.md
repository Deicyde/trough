# Sequential space

A topological space is said to be a *sequential space* if any sequentially closed set in this
space is closed. This condition is weaker than being a Fréchet-Urysohn space.

```lean
SequentialSpace.{u_1} (X : Type u_1) [TopologicalSpace X] : Prop
```

## Depends on

- [Limit of a map with respect to filters](limit-of-a-map-with-respect-to-filters.md)
- [Natural number](../../../general-algebra/numbers/natural-number.md)
- [Topological space](topological-space.md)

## Sources

- [Mathlib documentation: `SequentialSpace`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Defs/Sequences.html#SequentialSpace)
- [Source of `SequentialSpace` in Mathlib/Topology/Defs/Sequences.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Topology/Defs/Sequences.lean#L92)
- [Mathlib overview: Topology › General topology](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/overview.yaml#L226)
