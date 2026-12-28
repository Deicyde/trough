# Derivation of tempered distributions

The partial derivative \(or directional derivative\) in the direction `m : E` as a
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
- [Source of `TemperedDistribution.instLineDeriv` in Mathlib/Analysis/Distribution/TemperedDistribution.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/Analysis/Distribution/TemperedDistribution.lean#L363)
- [Mathlib undergraduate list: Distribution calculus › Tempered distributions](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/undergrad.yaml#L615)
