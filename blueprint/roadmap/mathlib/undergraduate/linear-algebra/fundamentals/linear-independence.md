# Linear independence

`LinearIndependent R v` states the family of vectors `v` is linearly independent over `R`.

```lean
LinearIndependent.{u', u_2, u_4} {ι : Type u'} (R : Type u_2) {M : Type u_4} (v : ι → M)
  [Semiring R] [AddCommMonoid M] [_root_.Module R M] : Prop
```

## Depends on

- [Finitely supported function](../../../overview/data-structures/maps/finitely-supported-function.md)
- [Linear map](../../../overview/linear-algebra/fundamentals/linear-map.md)

## Sources

- [Mathlib documentation: `LinearIndependent`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/LinearAlgebra/LinearIndependent/Defs.html#LinearIndependent)
- [Source of `LinearIndependent` in Mathlib/LinearAlgebra/LinearIndependent/Defs.lean](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/Mathlib/LinearAlgebra/LinearIndependent/Defs.lean#L96)
- [Mathlib undergraduate list: Linear algebra › Fundamentals](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/docs/undergrad.yaml#L14)
