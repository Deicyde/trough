---
declaration: theorem
origin: cited
lean: Arxiv.«2603.14100».blunt_bunching_boundary_dimH_le_one
statement: formalized
---

# The boundary between blunt bunching and customization

> Completing the square in the profit functional (1.1) gives the minimization objective in
> the planar Rochet–Choné model.
>
> ## References
>
> * R. J. McCann, L. D. O'Brien, and C. Rankin, [On the Hausdorff dimension and singularities of the
>   monopolist's free boundary curve](https://arxiv.org/abs/2603.14100v2), §1.1, condition (e).

*Quoted from [FormalConjectures/Arxiv/2603.14100/BluntBunchingBoundary.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.14100/BluntBunchingBoundary.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2603.14100».blunt_bunching_boundary_dimH_le_one`

Open: stated without proof.

> Under assumptions (a)–(c) of §1.1, the part of the customization boundary in the
> blunt-bunching region has Hausdorff dimension at most one, as conjectured in condition (e).

```lean
theorem blunt_bunching_boundary_dimH_le_one (X : Set Plane) (hX : IsTypeDomain X)
    (hs : (frontier X \ smoothBoundary X).Finite) (u : Plane → ℝ)
    (hu : IsMinimizer X u) (hc : ContDiffOn ℝ 1 u (closure X))
    (hl : LocallyLipschitzOn (tameBunchingRegion X u) (gradientWithin u (closure X))) :
    dimH (bluntBunchingRegion X u ∩ frontier (customizationRegion X u)) ≤ 1
```

Category `research open`; AMS [28 Measure and integration](../../by-subject/part-01/28-measure-and-integration/README.md), [35 Partial differential equations](../../by-subject/part-02/35-partial-differential-equations/README.md), [49 Calculus of variations and optimal control; optimization](../../by-subject/part-02/49-calculus-of-variations-and-optimal-control-optim/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Arxiv/2603.14100/BluntBunchingBoundary.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.14100/BluntBunchingBoundary.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2603.14100/BluntBunchingBoundary.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.14100/BluntBunchingBoundary.lean)
- [On the Hausdorff dimension and singularities of the
  monopolist's free boundary curve](https://arxiv.org/abs/2603.14100v2)
