# Lie bracket of vector field

The Lie bracket of two vector fields in a manifold.

```lean
VectorField.mlieBracket.{u_1, u_2, u_3, u_4} {𝕜 : Type u_1} [NontriviallyNormedField 𝕜]
  {H : Type u_2} [TopologicalSpace H] {E : Type u_3} [NormedAddCommGroup E] [NormedSpace 𝕜 E]
  (I : ModelWithCorners 𝕜 E H) {M : Type u_4} [TopologicalSpace M] [ChartedSpace H M]
  (V W : (x : M) → TangentSpace I x) (x₀ : M) : TangentSpace I x₀
```

## Depends on

- [Pullback of vector fields](pullback-of-vector-fields.md)

## Sources

- [Mathlib documentation: `VectorField.mlieBracket`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Geometry/Manifold/VectorField/LieBracket.html#VectorField.mlieBracket)
- [Source of `VectorField.mlieBracket` in Mathlib/Geometry/Manifold/VectorField/LieBracket.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/Geometry/Manifold/VectorField/LieBracket.lean#L72)
- [Mathlib overview: Geometry › Differentiable manifolds](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/overview.yaml#L451)
