# Topological group

A topological group is a group in which the multiplication and inversion operations are
continuous.

When you declare an instance that does not already have a `UniformSpace` instance,
you should also provide an instance of `UniformSpace` and `IsUniformGroup` using
`IsTopologicalGroup.rightUniformSpace` and `isUniformGroup_of_commGroup`.

```lean
IsTopologicalGroup.{u_4} (G : Type u_4) [TopologicalSpace G] [Group G] : Prop
```

## Depends on

- [Continuous function](../general-topology/part-01/continuous-function.md)
- [Group](../../general-algebra/group-theory/part-01/group.md)
- [Integer](../../general-algebra/numbers/integer.md)

## Sources

- [Mathlib documentation: `IsTopologicalGroup`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Algebra/Group/Defs.html#IsTopologicalGroup)
- [Source of `IsTopologicalGroup` in Mathlib/Topology/Algebra/Group/Defs.lean](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/Mathlib/Topology/Algebra/Group/Defs.lean#L103)
- [Mathlib overview: Topology › Topological algebra](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/docs/overview.yaml#L251)
