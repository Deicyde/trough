# Module

A module is a generalization of vector spaces to a scalar semiring.
It consists of a scalar semiring `R` and an additive monoid of "vectors" `M`,
connected by a "scalar multiplication" operation `r • x : M`
\(where `r : R` and `x : M`\) with some natural associativity and
distributivity axioms similar to those on a ring.

```lean
_root_.Module.{u, v} (R : Type u) (M : Type v) [Semiring R] [AddCommMonoid M] : Type (max u v)
```

## Depends on

- [Group action](../../general-algebra/group-theory/part-01/group-action.md)
- [Natural number](../../general-algebra/numbers/natural-number.md)

## Sources

- [Mathlib documentation: `Module`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/Module/Defs.html#Module)
- [Source of `Module` in Mathlib/Algebra/Module/Defs.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/Algebra/Module/Defs.lean#L51)
- [Mathlib overview: Linear algebra › Fundamentals](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/overview.yaml#L169)
- [Mathlib overview: Linear algebra › Fundamentals](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/overview.yaml#L172)
- [Mathlib undergraduate list: Linear algebra › Fundamentals](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/undergrad.yaml#L7)
