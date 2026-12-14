# Pointed cone

A pointed cone is a submodule of a module with scalars restricted to being nonnegative.

```lean
PointedCone.{u_5, u_6} (R : Type u_5) (E : Type u_6) [Semiring R] [PartialOrder R] [IsOrderedRing R]
  [AddCommMonoid E] [_root_.Module R E] : Type u_6
```

## Depends on

- [Module](../../linear-algebra/fundamentals/module.md)
- [Ordered ring](../../general-algebra/rings/ordered-ring.md)

## Sources

- [Mathlib documentation: `PointedCone`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Geometry/Convex/Cone/Pointed.html#PointedCone)
- [Source of `PointedCone` in Mathlib/Geometry/Convex/Cone/Pointed.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/Geometry/Convex/Cone/Pointed.lean#L33)
- [Mathlib overview: Geometry › Convex geometry](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/overview.yaml#L491)
