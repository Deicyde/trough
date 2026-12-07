# Derivative of a composition of functions (Analysis)

The chain rule.

```lean
HasFDerivAt.comp.{u_1, u_2, u_3, u_4} {𝕜 : Type u_1} [NontriviallyNormedField 𝕜] {E : Type u_2}
  [AddCommGroup E] [TopologicalSpace E] [_root_.Module 𝕜 E] {F : Type u_3} [AddCommGroup F]
  [TopologicalSpace F] [_root_.Module 𝕜 F] [ContinuousAdd F] [ContinuousSMul 𝕜 F] {G : Type u_4}
  [AddCommGroup G] [TopologicalSpace G] [_root_.Module 𝕜 G] [ContinuousAdd G] [ContinuousSMul 𝕜 G]
  {f : E → F} {f' : E →L[𝕜] F} (x : E) [ContinuousAdd E] [ContinuousSMul 𝕜 E] {g : F → G}
  {g' : F →L[𝕜] G} (hg : HasFDerivAt g g' (f x)) (hf : HasFDerivAt f f' x) :
  HasFDerivAt (g ∘ f) (g' ∘SL f') x
```

## Depends on

- [Differentiable function between normed vector spaces](differentiable-function-between-normed-vector-sp.md)
- [Topological module](../../topology/topological-algebra/topological-module.md)

## Sources

- [Mathlib documentation: `HasFDerivAt.comp`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/Calculus/FDeriv/Comp.html#HasFDerivAt.comp)
- [Source of `HasFDerivAt.comp` in Mathlib/Analysis/Calculus/FDeriv/Comp.lean](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/Mathlib/Analysis/Calculus/FDeriv/Comp.lean#L102)
- [Mathlib overview: Analysis › Differentiability](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/docs/overview.yaml#L308)
