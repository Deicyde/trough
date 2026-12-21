# Completion of an abelian topological group

Mathlib states this as `UniformSpace.Completion.instAddCommGroup`.

```lean
UniformSpace.Completion.instAddCommGroup.{u_3} {α : Type u_3} [UniformSpace α] [AddCommGroup α]
  [IsUniformAddGroup α] : AddCommGroup (UniformSpace.Completion α)
```

## Depends on

- [Completion](../uniform-notions/completion.md)
- [Integer](../../general-algebra/numbers/integer.md)

## Sources

- [Mathlib documentation: `UniformSpace.Completion.instAddCommGroup`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Algebra/GroupCompletion.html#UniformSpace.Completion.instAddCommGroup)
- [Source of `UniformSpace.Completion.instAddCommGroup` in Mathlib/Topology/Algebra/GroupCompletion.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Topology/Algebra/GroupCompletion.lean#L184)
- [Mathlib overview: Topology › Topological algebra](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/overview.yaml#L252)
