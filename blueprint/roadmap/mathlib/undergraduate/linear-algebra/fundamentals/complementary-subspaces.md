# Complementary subspaces

Mathlib states this as `Submodule.exists_isCompl`.

```lean
Submodule.exists_isCompl.{u_3, u_4} {K : Type u_3} {V : Type u_4} [DivisionRing K] [AddCommGroup V]
  [_root_.Module K V] (p : Submodule K V) : ∃ q, IsCompl p q
```

## Depends on

- [Rational number](../../../overview/general-algebra/numbers/rational-number.md)
- [Ring](../../../overview/general-algebra/rings/ring.md)
- [Sum of subspaces](sum-of-subspaces.md)

## Proof depends on

- [Existence of bases](existence-of-bases.md)
- [Kernel of a linear map](kernel-of-a-linear-map.md)

## Sources

- [Mathlib documentation: `Submodule.exists_isCompl`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/LinearAlgebra/Basis/VectorSpace.html#Submodule.exists_isCompl)
- [Source of `Submodule.exists_isCompl` in Mathlib/LinearAlgebra/Basis/VectorSpace.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/LinearAlgebra/Basis/VectorSpace.lean#L284)
- [Mathlib undergraduate list: Linear algebra › Fundamentals](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/undergrad.yaml#L13)
