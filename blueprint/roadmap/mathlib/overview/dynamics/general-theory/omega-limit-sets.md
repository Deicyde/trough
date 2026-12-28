# Omega-limit sets

The ω-limit of a set `s` under `ϕ` with respect to a filter `f` is `⋂ u ∈ f, cl (ϕ u s)`.

```lean
omegaLimit.{u_1, u_2, u_3} {τ : Type u_1} {α : Type u_2} {X : Type u_3} [TopologicalSpace X]
  (f : Filter τ) (ϕ : τ → α → X) (s : Set α) : Set X
```

## Depends on

- [Closure](../../topology/general-topology/part-01/closure.md)
- [Filter](../../topology/general-topology/part-01/filter.md)

## Sources

- [Mathlib documentation: `omegaLimit`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Dynamics/OmegaLimit.html#omegaLimit)
- [Source of `omegaLimit` in Mathlib/Dynamics/OmegaLimit.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/Dynamics/OmegaLimit.lean#L48)
- [Mathlib overview: Dynamics › General theory](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/overview.yaml#L564)
