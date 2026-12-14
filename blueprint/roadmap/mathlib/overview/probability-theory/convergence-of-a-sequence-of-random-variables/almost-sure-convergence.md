# Almost sure convergence

The “almost everywhere” filter of co-null sets.

```lean
MeasureTheory.ae.{u_1, u_3} {α : Type u_1} {F : Type u_3} [FunLike F (Set α) ENNReal]
  [MeasureTheory.OuterMeasureClass F α] (μ : F) : Filter α
```

## Depends on

- [Infinite sum](../../topology/topological-algebra/infinite-sum.md)
- [Real number](../../general-algebra/numbers/real-number.md)

## Sources

- [Mathlib documentation: `MeasureTheory.ae`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/MeasureTheory/OuterMeasure/AE.html#MeasureTheory.ae)
- [Source of `MeasureTheory.ae` in Mathlib/MeasureTheory/OuterMeasure/AE.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/MeasureTheory/OuterMeasure/AE.lean#L49)
- [Mathlib overview: Probability Theory › Convergence of a sequence of random variables](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/overview.yaml#L416)
- [Mathlib undergraduate list: Probability Theory › Convergence of a sequence of random variables](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/undergrad.yaml#L579)
