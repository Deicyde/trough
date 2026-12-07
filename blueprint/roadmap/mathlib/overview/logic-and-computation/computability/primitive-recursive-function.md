# Primitive recursive function

`Primrec f` means `f` is primitive recursive (after
encoding its input and output as natural numbers).

```lean
Primrec.{u_1, u_2} {α : Type u_1} {β : Type u_2} [Primcodable α] [Primcodable β] (f : α → β) : Prop
```

## Depends on

- [Natural number](../../general-algebra/numbers/natural-number.md)

## Sources

- [Mathlib documentation: `Primrec`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Computability/Primrec/Basic.html#Primrec)
- [Source of `Primrec` in Mathlib/Computability/Primrec/Basic.lean](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/Mathlib/Computability/Primrec/Basic.lean#L172)
- [Mathlib overview: Logic and computation › Computability](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/docs/overview.yaml#L604)
