# Varignon's theorem

**Varignon's theorem**: the midpoints of the sides of the quadrilateral `p₁ p₂ p₃ p₄` form a
parallelogram. The statement says that the two diagonals of this parallelogram have the same
midpoint. See [https://en.wikipedia.org/wiki/Varignon%27s\_theorem](https://en.wikipedia.org/wiki/Varignon%27s_theorem) and
[https://teorth.github.io/equational\_theories/implications/?934154](https://teorth.github.io/equational_theories/implications/?934154).

```lean
midpoint_midpoint_midpoint_rotate.{u_1, u_2, u_4} (R : Type u_1) {V : Type u_2} {P : Type u_4}
  [Ring R] [Invertible 2] [AddCommGroup V] [_root_.Module R V] [AddTorsor V P] (p₁ p₂ p₃ p₄ : P) :
  midpoint R (midpoint R p₁ p₂) (midpoint R p₃ p₄) =
    midpoint R (midpoint R p₂ p₃) (midpoint R p₄ p₁)
```

## Depends on

- [Affine function](../../../overview/geometry/affine-and-euclidean-geometry/affine-function.md)
- [Invertible elements](../../../undergraduate/ring-theory/divisibility-in-integral-domains/invertible-elements.md)

## Sources

- [Mathlib documentation: `midpoint_midpoint_midpoint_rotate`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/LinearAlgebra/AffineSpace/Midpoint.html#midpoint_midpoint_midpoint_rotate)
- [Source of `midpoint_midpoint_midpoint_rotate` in Mathlib/LinearAlgebra/AffineSpace/Midpoint.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/LinearAlgebra/AffineSpace/Midpoint.lean#L242)
- [1000+ theorems list: Q1896455](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/1000.yaml#L1932)
- [1000+ theorems project: Q1896455](https://1000-plus.github.io/all.html?length=-1#Q1896455)
- [Wikipedia: Varignon's theorem](https://en.wikipedia.org/wiki/Varignon's_theorem)
- [Wikidata: Q1896455](https://www.wikidata.org/wiki/Q1896455)
