# Hitting time

The infimum of times `t ∈ [t₀, t₁]` such that `f t ∈ A`, or `t₁` if there are none.

```lean
Function.hittingBtwn.{u_1, u_2} {ι : Type u_1} {E : Type u_2} [Preorder ι] [InfSet ι] (f : ι → E)
  (A : Set E) (t₀ t₁ : ι) : ι
```

## Depends on

- [Set](../../data-structures/sets/set.md)

## Sources

- [Mathlib documentation: `Function.hittingBtwn`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Dynamics/HittingTime.html#Function.hittingBtwn)
- [Source of `Function.hittingBtwn` in Mathlib/Dynamics/HittingTime.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/Dynamics/HittingTime.lean#L44)
- [Mathlib overview: Probability Theory › Stochastic Processes](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/overview.yaml#L426)
