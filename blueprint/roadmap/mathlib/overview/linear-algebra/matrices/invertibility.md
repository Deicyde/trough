# Invertibility

The inverse of a square matrix, when it is invertible (and zero otherwise).

```lean
Matrix.inv.{u', v} {n : Type u'} {α : Type v} [Fintype n] [DecidableEq n] [CommRing α] :
  Inv (Matrix n n α)
```

## Depends on

- [Determinant](determinant.md)

## Sources

- [Mathlib documentation: `Matrix.inv`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/LinearAlgebra/Matrix/NonsingularInverse.html#Matrix.inv)
- [Source of `Matrix.inv` in Mathlib/LinearAlgebra/Matrix/NonsingularInverse.lean](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/Mathlib/LinearAlgebra/Matrix/NonsingularInverse.lean#L162)
- [Mathlib overview: Linear algebra › Matrices](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/docs/overview.yaml#L193)
- [Mathlib undergraduate list: Linear algebra › Matrices](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/docs/undergrad.yaml#L48)
