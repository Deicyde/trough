---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric.covariantHessian, GeneralRelativity.CoordinateMetric.covariantHessian_def, GeneralRelativity.CoordinateMetric.deriv_deriv_eq_covariantHessian_add, GeneralRelativity.CoordinateMetric.covariantHessian_symm, GeneralRelativity.CoordinateMetric.covariantDalembertian, GeneralRelativity.CoordinateMetric.covariantDalembertian_def, GeneralRelativity.CoordinateMetric.covariantHessian_const, GeneralRelativity.CoordinateMetric.covariantDalembertian_const
statement: formalized
proof: formalized
---

# The covariant Hessian of a scalar field

The module `PhyslibAlpha.Relativity.General.CoordinateMetric.Hessian`, [PhyslibAlpha/Relativity/General/CoordinateMetric/Hessian.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Hessian.lean): 8 declarations, 8 with a docstring.

> The second covariant derivative of a scalar field and its contraction with the inverse metric, the
> d'Alembertian

## i. Overview

> The second partial derivatives of a scalar field are not components of a tensor, since the
> connection contributes to how they change between charts. Their covariant version,
> `∇_σ∇_ν φ = ∂_σ∂_ν φ - Γ^ρ_{σν} ∂_ρ φ`, is a tensor, symmetric because the connection is torsion
> free and the partial derivatives commute. Contracting it with the inverse metric gives the
> d'Alembertian `□φ = g^{σν} ∇_σ∇_ν φ`, the curved-space wave operator that appears in the conformal
> Ricci tensor and, in the conformally flat case, in Nordström's field equation.
>
> For a metric that is constant in a neighbourhood of the point the connection vanishes, so the
> covariant Hessian is the matrix of second partial derivatives and the d'Alembertian is the flat
> contraction. These are the forms used by `CoordinateMetric/MinkowskiDalembertian.lean`.

## ii. Key results

> - `CoordinateMetric.covariantHessian` : the covariant Hessian `∇_σ∇_ν φ`, and
>   `deriv_deriv_eq_covariantHessian_add` : its relation to the second partial derivatives.
> - `CoordinateMetric.covariantHessian_symm` : symmetry in the two derivative indices.
> - `CoordinateMetric.covariantDalembertian` : the d'Alembertian `g^{σν} ∇_σ∇_ν φ` of a scalar.
> - `CoordinateMetric.covariantHessian_const`, `covariantDalembertian_const` : the second partial
>   derivatives for a metric that is constant in a neighbourhood.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3, Sec. 3.2. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13.
>   [ref: mtw\_1973\_gravitation]

## A. The covariant Hessian

> The connection correction removes the chart dependence of the second partial derivatives, and the
> inverse metric contracts the result into a scalar.

### A.1. Definition and symmetry

> The correction is the contraction of the connection with the gradient of the field, and the
> symmetry of the covariant Hessian is the symmetry of the connection in its lower indices.

**`GeneralRelativity.CoordinateMetric.covariantHessian`**, a def, [line 83](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Hessian.lean#L83).

> The covariant Hessian of a scalar field: `∇_σ∇_ν φ = ∂_σ∂_ν φ - Γ^ρ_{σν} ∂_ρ φ`, the second
> partial derivatives corrected by the connection.

```lean
noncomputable def covariantHessian {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (σ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.CoordinateMetric.covariantHessian_def`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Hessian.lean#L89).

> Component form of the covariant Hessian:
> `∇_σ∇_ν φ = ∂_σ∂_ν φ - ∑ ρ, Γ^ρ_{σν} ∂_ρ φ`.

```lean
lemma covariantHessian_def {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (σ ν : Fin 1 ⊕ Fin d) :
    C.covariantHessian φ x σ ν =
      ∂_ σ (fun y => ∂_ ν φ y) x - ∑ ρ : Fin 1 ⊕ Fin d, C.christoffel x ρ σ ν * ∂_ ρ φ x
```

**`GeneralRelativity.CoordinateMetric.deriv_deriv_eq_covariantHessian_add`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Hessian.lean#L97).

> The second partial derivatives as the covariant Hessian plus the connection correction:
> `∂_σ∂_ν φ = ∇_σ∇_ν φ + ∑ ρ, Γ^ρ_{σν} ∂_ρ φ`.

```lean
lemma deriv_deriv_eq_covariantHessian_add {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (σ ν : Fin 1 ⊕ Fin d) :
    ∂_ σ (fun y => ∂_ ν φ y) x =
      C.covariantHessian φ x σ ν + ∑ ρ : Fin 1 ⊕ Fin d, C.christoffel x ρ σ ν * ∂_ ρ φ x
```

**`GeneralRelativity.CoordinateMetric.covariantHessian_symm`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Hessian.lean#L107).

> The covariant Hessian of a twice continuously differentiable scalar is symmetric in its two
> derivative indices, by the symmetry of the connection and the commutation of the partial
> derivatives.

```lean
lemma covariantHessian_symm {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    {x : SpaceTime d} (hφ : ContDiffAt ℝ 2 φ x) (σ ν : Fin 1 ⊕ Fin d) :
    C.covariantHessian φ x σ ν = C.covariantHessian φ x ν σ
```

### A.2. The d'Alembertian

> The inverse metric contracts the covariant Hessian into the curved-space wave operator.

**`GeneralRelativity.CoordinateMetric.covariantDalembertian`**, a def, [line 125](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Hessian.lean#L125).

> The d'Alembertian of a scalar field: the inverse metric contracted against the covariant
> Hessian, `□φ = ∑ σ ν, g^{σν} ∇_σ∇_ν φ`.

```lean
noncomputable def covariantDalembertian {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) : ℝ
```

**`GeneralRelativity.CoordinateMetric.covariantDalembertian_def`**, a lemma, [line 130](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Hessian.lean#L130).

> Component form of the d'Alembertian: `□φ = ∑ σ ν, g^{σν} ∇_σ∇_ν φ`.

```lean
lemma covariantDalembertian_def {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) :
    C.covariantDalembertian φ x =
      ∑ σ : Fin 1 ⊕ Fin d, ∑ ν : Fin 1 ⊕ Fin d,
        C.ginvComp x σ ν * C.covariantHessian φ x σ ν
```

## B. Metrics constant near a point

> If the metric is constant in a neighbourhood of the point, the connection vanishes there, so the
> covariant Hessian is the matrix of second partial derivatives.

**`GeneralRelativity.CoordinateMetric.covariantHessian_const`**, a lemma, [line 148](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Hessian.lean#L148).

> For a metric that is constant in a neighbourhood of the point, the covariant Hessian is the
> matrix of second partial derivatives.

```lean
lemma covariantHessian_const {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hg : ∀ᶠ y in nhds x, C.g y = C.g x) (σ ν : Fin 1 ⊕ Fin d) :
    C.covariantHessian φ x σ ν = ∂_ σ (fun y => ∂_ ν φ y) x
```

**`GeneralRelativity.CoordinateMetric.covariantDalembertian_const`**, a lemma, [line 156](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Hessian.lean#L156).

> For a metric that is constant in a neighbourhood of the point, the d'Alembertian is the
> inverse metric contracted against the second partial derivatives.

```lean
lemma covariantDalembertian_const {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hg : ∀ᶠ y in nhds x, C.g y = C.g x) :
    C.covariantDalembertian φ x =
      ∑ σ : Fin 1 ⊕ Fin d, ∑ ν : Fin 1 ⊕ Fin d,
        C.ginvComp x σ ν * ∂_ σ (fun y => ∂_ ν φ y) x
```

## Depends on

- [Coordinate Christoffel symbols](coordinatemetric-christoffel.md)

## Sources

- [PhyslibAlpha/Relativity/General/CoordinateMetric/Hessian.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/CoordinateMetric/Hessian.lean)
