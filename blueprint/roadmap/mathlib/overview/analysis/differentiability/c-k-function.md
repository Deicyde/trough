# $C^k$ function

A function is continuously differentiable up to `n` if it admits derivatives up to
order `n`, which are continuous. Contrary to the case of definitions in domains \(where derivatives
might not be unique\) we do not need to localize the definition in space or time.
The parameter `n` belongs to `ℕ∞ω` \(accessible in the `ContDiff` scope\), i.e. it can be a natural
number, `∞`, or `ω`. Note that bare `⊤` \(as `⊤ : WithTop ℕ∞`\) elaborates to `ω` \(analytic\),
whereas `C^∞` smoothness is `(⊤ : ℕ∞)` \(or `∞` with `open scoped ContDiff`\). In particular,
writing `ContDiff ℝ ⊤ f` together with `HasCompactSupport f` on a connected non-compact space
forces `f = 0`.

For `n = ω`, we require the function to be analytic. The precise
definition we give \(all the derivatives should be analytic\) is more involved to work around issues
when the space is not complete, but it is equivalent when the space is complete.

```lean
ContDiff.{u, uE, uF} (𝕜 : Type u) [NontriviallyNormedField 𝕜] {E : Type uE} [NormedAddCommGroup E]
  [NormedSpace 𝕜 E] {F : Type uF} [NormedAddCommGroup F] [NormedSpace 𝕜 F] (n : WithTop ℕ∞)
  (f : E → F) : Prop
```

## Depends on

- [Analytic function](analytic-function.md)
- [Differentiable function between normed vector spaces](differentiable-function-between-normed-vector-sp.md)
- [Norm of a continuous linear map](../normed-vector-spaces-banach-spaces/norm-of-a-continuous-linear-map.md)

## Sources

- [Mathlib documentation: `ContDiff`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/Calculus/ContDiff/Defs.html#ContDiff)
- [Source of `ContDiff` in Mathlib/Analysis/Calculus/ContDiff/Defs.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/Analysis/Calculus/ContDiff/Defs.lean#L1058)
- [Mathlib overview: Analysis › Differentiability](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/overview.yaml#L313)
- [Mathlib undergraduate list: Single Variable Real Analysis › Differentiability](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/undergrad.yaml#L321)
- [Mathlib undergraduate list: Multivariable calculus › Differential calculus](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/undergrad.yaml#L465)
