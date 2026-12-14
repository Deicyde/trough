# Topological module

Class `ContinuousSMul M X` says that the scalar multiplication `(•) : M → X → X`
is continuous in both arguments. We use the same class for all kinds of multiplicative actions,
including \(semi\)modules and algebras.

```lean
ContinuousSMul.{u_1, u_2} (M : Type u_1) (X : Type u_2) [SMul M X] [TopologicalSpace M]
  [TopologicalSpace X] : Prop
```

## Depends on

- [Continuous function](../general-topology/part-01/continuous-function.md)

## Sources

- [Mathlib documentation: `ContinuousSMul`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Algebra/MulAction.html#ContinuousSMul)
- [Source of `ContinuousSMul` in Mathlib/Topology/Algebra/MulAction.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/Topology/Algebra/MulAction.lean#L43)
- [Mathlib overview: Topology › Topological algebra](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/overview.yaml#L256)
