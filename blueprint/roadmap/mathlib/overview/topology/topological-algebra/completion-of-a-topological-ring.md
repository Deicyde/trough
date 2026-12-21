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
- [Source of `UniformSpace.Completion.ring` in Mathlib/Topology/Algebra/UniformRing.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Topology/Algebra/UniformRing.lean#L81)
- [Mathlib overview: Topology › Topological algebra](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/overview.yaml#L255)
