---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric.minkowskiDalembertian, GeneralRelativity.CoordinateMetric.minkowskiDalembertian_def, GeneralRelativity.CoordinateMetric.minkowskiDalembertian_eq_covariantDalembertian
statement: formalized
proof: formalized
---

# The Minkowski d'Alembertian of a scalar field

The module `PhyslibAlpha.Relativity.General.CoordinateMetric.MinkowskiDalembertian`, [PhyslibAlpha/Relativity/General/CoordinateMetric/MinkowskiDalembertian.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/MinkowskiDalembertian.lean): 3 declarations, 3 with a docstring.

> The wave operator `□φ = η^{μν} ∂_μ ∂_ν φ` of flat spacetime, the kinetic operator of a massless
> scalar

## i. Overview

> In flat spacetime the wave operator is the contraction of the inverse Minkowski metric with the
> matrix of second partial derivatives of the field, `□φ = η^{μν} ∂_μ ∂_ν φ`. It is the operator that
> appears in the massless Klein-Gordon equation and, in Nordström's scalar theory of gravity, on the
> right-hand side of the field equation `R = -6 □φ / φ³` obtained from the conformal metric `φ² η`.

## ii. Key results

> - `minkowskiDalembertian` : the wave operator `η^{μν} ∂_μ ∂_ν φ` of flat spacetime
> - `minkowskiDalembertian_eq_covariantDalembertian` : the flat wave operator is the invariant
>   contraction `g^{μν} ∇_μ∇_ν φ` of a constant metric, so a formula stated with the covariant
>   contraction specializes to the flat one

## iv. References

> * R. M. Wald, *General Relativity* (1984), App. D. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13.
>   [ref: mtw\_1973\_gravitation]

## A. The wave operator

> The d'Alembertian contracts the inverse Minkowski metric against the second partial derivatives of
> the field.

### A.1. Definition

> The contraction is taken with the inverse metric of `CoordinateMetric.minkowski`, so the operator
> is the flat-spacetime Laplacian with the signature `(-, +, …, +)`.

**`GeneralRelativity.CoordinateMetric.minkowskiDalembertian`**, a def, [line 75](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/MinkowskiDalembertian.lean#L75).

> The Minkowski d'Alembertian `□φ = η^{μν} ∂_μ ∂_ν φ` of a scalar field: the inverse Minkowski
> metric contracted against the second partial derivatives of `φ`.

```lean
noncomputable def minkowskiDalembertian {d : ℕ} (φ : SpaceTime d → ℝ) (x : SpaceTime d) : ℝ
```

### A.2. Component form

> The definition is already in components, so the evaluation lemma is the definition itself.

**`GeneralRelativity.CoordinateMetric.minkowskiDalembertian_def`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/MinkowskiDalembertian.lean#L88).

> Component form of the Minkowski d'Alembertian: `□φ = ∑ μ ν, η^{μν} ∂_μ ∂_ν φ`.

```lean
lemma minkowskiDalembertian_def {d : ℕ} (φ : SpaceTime d → ℝ) (x : SpaceTime d) :
    minkowskiDalembertian φ x =
      ∑ μ : Fin 1 ⊕ Fin d, ∑ ν : Fin 1 ⊕ Fin d,
        (CoordinateMetric.minkowski d).ginvComp x μ ν * ∂_ μ (fun y => ∂_ ν φ y) x
```

**`GeneralRelativity.CoordinateMetric.minkowskiDalembertian_eq_covariantDalembertian`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/MinkowskiDalembertian.lean#L97).

> The flat d'Alembertian is the covariant one of the Minkowski metric: the flat metric is
> constant, so its connection vanishes and the covariant Hessian is the matrix of second partial
> derivatives.

```lean
lemma minkowskiDalembertian_eq_covariantDalembertian {d : ℕ} (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) :
    minkowskiDalembertian φ x = (CoordinateMetric.minkowski d).covariantDalembertian φ x
```

## Depends on

- [The covariant Hessian of a scalar field](coordinatemetric-hessian.md)

## Sources

- [PhyslibAlpha/Relativity/General/CoordinateMetric/MinkowskiDalembertian.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/MinkowskiDalembertian.lean)
