---
declaration: module
origin: cited
lean: ProbabilisticTheory.Classical.simplexEquiv, ProbabilisticTheory.Classical.simplexEquiv_apply
statement: formalized
proof: formalized
---

# The normal states of a finite classical system form a simplex

The module `Physlib.ProbabilisticTheory.Classical.Simplex`, [Physlib/ProbabilisticTheory/Classical/Simplex.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Simplex.lean): 2 declarations, 2 with a docstring.

> Every normal state of a finite classical system is a convex sum of Dirac states in exactly one way.

## i. Overview

> A probability vector `t` assigns each configuration `x` a weight `tₓ ≥ 0` with `∑ₓ tₓ = 1`. On a
> finite configuration space it gives the normal state `∑ₓ tₓ δₓ`. Every normal state arises from
> exactly one probability vector. The normal states thus form a simplex whose vertices are the Dirac
> states.

## ii. Key results

> - `ProbabilisticTheory.Classical.simplexEquiv` : every normal state is the convex sum `∑ₓ tₓ δₓ`
>   of Dirac states for exactly one probability vector `t`.

## iv. References

> * None.

## A. The normal states form a simplex

**`ProbabilisticTheory.Classical.simplexEquiv`**, a def, [line 50](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Simplex.lean#L50).

> Every normal state is the convex sum `∑ₓ tₓ δₓ` of Dirac states for exactly one family of
> weights `tₓ ≥ 0` with `∑ₓ tₓ = 1`. The normal states form a simplex whose vertices are the Dirac
> states.

```lean
noncomputable def simplexEquiv :
    Convexity.StdSimplex ℝ X ≃ {ω : State (measurable X) // ω.IsNormal}
```

**`ProbabilisticTheory.Classical.simplexEquiv_apply`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Simplex.lean#L75).

> The normal state of a probability vector `t` is the convex sum `∑ₓ tₓ δₓ` of Dirac states.

```lean
lemma simplexEquiv_apply (t : Convexity.StdSimplex ℝ X) (f : Observables (measurable X)) :
    (simplexEquiv t).1 f = ∑ x, t.weights x * dirac _ x f
```

## Depends on

- [Normal classical states](normalstate.md)

## Sources

- [Physlib/ProbabilisticTheory/Classical/Simplex.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ProbabilisticTheory/Classical/Simplex.lean)
