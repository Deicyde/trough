# Derivation of tempered distributions

The partial derivative (or directional derivative) in the direction `m : E` as a
continuous linear map on tempered distributions.

```lean
TemperedDistribution.instLineDeriv.{u_3, u_4} {E : Type u_3} {F : Type u_4} [NormedAddCommGroup E]
  [NormedSpace ℝ E] [AddCommGroup F] [_root_.Module ℂ F] [TopologicalSpace F]
  [IsTopologicalAddGroup F] [ContinuousConstSMul ℂ F] :
  LineDeriv E (TemperedDistribution E F) (TemperedDistribution E F)
```

## Depends on

- [Tempered distributions](../../../overview/analysis/distribution-theory/tempered-distributions.md)

## Sources

- [Mathlib documentation: `TemperedDistribution.instLineDeriv`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/Distribution/TemperedDistribution.html#TemperedDistribution.instLineDeriv)
- [Source of `TemperedDistribution.instLineDeriv` in Mathlib/Analysis/Distribution/TemperedDistribution.lean](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/Mathlib/Analysis/Distribution/TemperedDistribution.lean#L362)
- [Mathlib undergraduate list: Distribution calculus › Tempered distributions](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/docs/undergrad.yaml#L615)
