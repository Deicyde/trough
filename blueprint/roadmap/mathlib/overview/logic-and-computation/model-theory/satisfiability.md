# Satisfiability

A theory is satisfiable if a structure models it.

```lean
FirstOrder.Language.Theory.IsSatisfiable.{u, v} {L : FirstOrder.Language} (T : L.Theory) : Prop
```

## Depends on

- [First-order formula](first-order-formula.md)
- [First-order structure](first-order-structure.md)

## Sources

- [Mathlib documentation: `FirstOrder.Language.Theory.IsSatisfiable`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/ModelTheory/Satisfiability.html#FirstOrder.Language.Theory.IsSatisfiable)
- [Source of `FirstOrder.Language.Theory.IsSatisfiable` in Mathlib/ModelTheory/Satisfiability.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/ModelTheory/Satisfiability.lean#L63)
- [Mathlib overview: Logic and computation › Model theory](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/overview.yaml#L639)
