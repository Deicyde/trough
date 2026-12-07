# Completion of a topological ring

Mathlib states this as `UniformSpace.Completion.ring`.

```lean
UniformSpace.Completion.ring.{u_1} {α : Type u_1} [Ring α] [UniformSpace α] [IsTopologicalRing α]
  [IsUniformAddGroup α] : Ring (UniformSpace.Completion α)
```

## Depends on

- [Completion of an abelian topological group](completion-of-an-abelian-topological-group.md)
- [Ring](../../general-algebra/rings/ring.md)
- [Topological ring](topological-ring.md)

## Sources

- [Mathlib documentation: `UniformSpace.Completion.ring`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Algebra/UniformRing.html#UniformSpace.Completion.ring)
- [Source of `UniformSpace.Completion.ring` in Mathlib/Topology/Algebra/UniformRing.lean](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/Mathlib/Topology/Algebra/UniformRing.lean#L84)
- [Mathlib overview: Topology › Topological algebra](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/docs/overview.yaml#L255)
