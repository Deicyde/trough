# Strictly positive cone

The cone of strictly positive elements. This is also known as *strictly positive cone* in the
literature.

```lean
ConvexCone.positive.{u_2, u_4} (R : Type u_2) (M : Type u_4) [Semiring R] [PartialOrder R]
  [AddCommGroup M] [PartialOrder M] [IsOrderedAddMonoid M] [_root_.Module R M]
  [PosSMulStrictMono R M] : ConvexCone R M
```

## Depends on

- [Convex cone](convex-cone.md)
- [Integer](../../general-algebra/numbers/integer.md)
- [Module](../../linear-algebra/fundamentals/module.md)

## Sources

- [Mathlib documentation: `ConvexCone.positive`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Geometry/Convex/Cone/Basic.html#ConvexCone.positive)
- [Source of `ConvexCone.positive` in Mathlib/Geometry/Convex/Cone/Basic.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/Geometry/Convex/Cone/Basic.lean#L600)
- [Mathlib overview: Geometry › Convex geometry](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/overview.yaml#L491)
