# Rank of a matrix

The rank of a matrix is the rank of its image.

```lean
Matrix.rank.{um, un, uR} {m : Type um} {n : Type un} {R : Type uR} [Semiring R] (A : Matrix m n R) :
  ℕ
```

## Depends on

- [Cardinal](../../../overview/logic-and-computation/set-theory/cardinals/cardinal.md)
- [Generating sets](../fundamentals/generating-sets.md)
- [Linear independence](../fundamentals/linear-independence.md)
- [Ring-valued matrix](../../../overview/linear-algebra/matrices/ring-valued-matrix.md)

## Sources

- [Mathlib documentation: `Matrix.rank`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/LinearAlgebra/Matrix/Rank.html#Matrix.rank)
- [Source of `Matrix.rank` in Mathlib/LinearAlgebra/Matrix/Rank.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/LinearAlgebra/Matrix/Rank.lean#L134)
- [Mathlib undergraduate list: Linear algebra › Matrices](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/undergrad.yaml#L46)
