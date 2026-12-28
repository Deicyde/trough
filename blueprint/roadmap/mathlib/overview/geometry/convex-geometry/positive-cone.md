# Positive cone

The convex cone of nonnegative elements in an ordered module. This is also known as **positive
cone** in the literature, but we use `nonneg` for consistency with `PointedCone.nonneg` and other
cone types.

```lean
ConvexCone.nonneg.{u_2, u_4} (R : Type u_2) (M : Type u_4) [Semiring R] [PartialOrder R]
  [AddCommMonoid M] [PartialOrder M] [IsOrderedAddMonoid M] [_root_.Module R M] [PosSMulMono R M] :
  ConvexCone R M
```

## Depends on

- [Convex cone](convex-cone.md)
- [Module](../../linear-algebra/fundamentals/module.md)

## Sources

- [Mathlib documentation: `ConvexCone.nonneg`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Geometry/Convex/Cone/Basic.html#ConvexCone.nonneg)
- [Source of `ConvexCone.nonneg` in Mathlib/Geometry/Convex/Cone/Basic.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/Geometry/Convex/Cone/Basic.lean#L565)
- [Mathlib overview: Geometry › Convex geometry](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/overview.yaml#L490)
