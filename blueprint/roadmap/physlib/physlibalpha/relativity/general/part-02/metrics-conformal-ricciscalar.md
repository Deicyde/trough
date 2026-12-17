---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Conformal.sum_raised_mul, GeneralRelativity.Metrics.Conformal.sum_ginvComp_mul_deriv_gComp_self, GeneralRelativity.Metrics.Conformal.sum_ginvComp_deriv_deriv_eq, GeneralRelativity.Metrics.Conformal.sum_raised_div_deriv_ginv, GeneralRelativity.Metrics.Conformal.sum_ginvComp_gComp_mul_const, GeneralRelativity.Metrics.Conformal.sum_ginvComp_grad_div, GeneralRelativity.Metrics.Conformal.sum_grad_div_sq, GeneralRelativity.Metrics.Conformal.sum_ginvComp_hess_div
statement: formalized
proof: formalized
---

# The scalar curvature of a conformal rescaling

The module `PhyslibAlpha.Relativity.General.Metrics.Conformal.RicciScalar`, [PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean): 28 declarations, 28 with a docstring.

> The scalar curvature of `φ² g` for an arbitrary base metric `g`.

## i. Overview

> For a metric `φ² g` conformal to an arbitrary metric `g`, the scalar curvature is a second-order
> operator on the conformal factor, with coefficients fixed by the dimension: writing `n = d + 1` for
> the number of spacetime dimensions, tracing the conformal Ricci tensor gives
>
> `R(φ² g) = φ⁻² (R - 2 d □φ / φ + d (3 - d) |∂φ|² / φ²)`,
>
> where `R`, `□φ` and `|∂φ|²` are the scalar curvature, the d'Alembertian and the squared gradient of
> `φ` with respect to the base metric `g`. In four dimensions the coefficient `d (3 - d)` of the
> gradient term vanishes, leaving `R = -6 □φ / φ³`, the Einstein–Fokker identity used by Nordström's
> scalar theory of gravity. With `g` flat this is the same identity that
> `Metrics/Conformal/Ricci.lean` proves for `φ² η` by a direct computation.
>
> The trace is carried out on the closed form of the conformal Ricci tensor: the derivative part,
> the cross part and the quadratic part of the connection shift each contribute to the trace, and the
> contracted Christoffel symbol `∑_{σν} g^{σν} Γ^l_{σν} = -∑_σ ∂_σ g^{lσ} - ∑_{λb} g^{lλ} Γ^b_{λb}`
> turns the connection terms into the d'Alembertian and into the divergence of the inverse metric.
> Section A evaluates the traces of the individual parts, and Section B assembles them.

## ii. Key results

> - `ricciScalar_conformal_sq` : the scalar curvature of `φ² g` for an arbitrary base metric,
>   `R(φ² g) = φ⁻² (R - 2 d □φ / φ + d (3 - d) |∂φ|² / φ²)`.
> - `ricciScalar_conformal_sq_three` : the same identity in four dimensions, where the gradient term
>   drops out: `R(φ² g) = φ⁻² (R - 6 □φ / φ)`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), App. D, the conformal transformation of the scalar
>   curvature and its flat case `R(φ² η) = -6 □φ / φ³`. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13.
>   [ref: mtw\_1973\_gravitation]

## A. Traces of the parts of the conformal Ricci tensor

> Each part of the closed form of the conformal Ricci tensor is traced against the inverse metric of
> the base metric: the derivative part, the cross part and the quadratic part of the connection shift
> each contribute, together with the terms in the contracted connection.

**`GeneralRelativity.Metrics.Conformal.sum_raised_mul`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L78).

> Reindexing: a raised gradient contracted with a covector.

```lean
lemma sum_raised_mul (C : CoordinateMetric d) {x : SpaceTime d} (hx : x ∈ C.domain)
    (Y Z : Fin 1 ⊕ Fin d → ℝ) :
    (∑ ρ, (∑ m, C.ginvComp x ρ m * Y m) * Z ρ)
      = ∑ m, Y m * (∑ ρ, C.ginvComp x m ρ * Z ρ)
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_mul_deriv_gComp_self`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L95).

> The derivative of the inverse metric against the metric in the direction of the summed index
> vanishes: `∑_{σν} g^{σν} ∂_ν g_{ρσ} = -∑_{σν} ∂_ν g^{σν} g_{ρσ}`.

```lean
lemma sum_ginvComp_mul_deriv_gComp_self {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (hdom : C.domain ∈ nhds x)
    (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x)
    (hgd : ∀ a b, DifferentiableAt ℝ (fun y => C.ginvComp y a b) x)
    (ρ : Fin 1 ⊕ Fin d) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν * ∂_ ν (fun y => C.gComp y ρ σ) x) =
      -∑ σ, ∑ ν, ∂_ ν (fun y => C.ginvComp y σ ν) x * C.gComp x ρ σ
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_deriv_deriv_eq`**, a lemma, [line 134](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L134).

> The trace of the second partial derivatives is the d'Alembertian plus the connection
> contraction: `∑_{σν} g^{σν} ∂_σ∂_ν φ = □φ + ∑_ρ (∑_{σν} g^{σν} Γ^ρ_{σν}) ∂_ρ φ`.

```lean
lemma sum_ginvComp_deriv_deriv_eq {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν * ∂_ σ (fun y => ∂_ ν φ y) x) =
      C.covariantDalembertian φ x
        + ∑ ρ, (∑ σ, ∑ ν, C.ginvComp x σ ν * C.christoffel x ρ σ ν) * ∂_ ρ φ x
```

**`GeneralRelativity.Metrics.Conformal.sum_raised_div_deriv_ginv`**, a lemma, [line 166](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L166).

> The raised gradient contracted with the derivative of the inverse metric collapses to the
> divergence `∑_l (∂_l φ / φ) ∑_σ ∂_σ g^{σl}`.

```lean
lemma sum_raised_div_deriv_ginv {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hdom : C.domain ∈ nhds x) :
    (∑ ρ, (∑ m, C.ginvComp x ρ m * (∂_ m φ x / φ x)) *
        (∑ σ, ∑ ν, ∂_ ν (fun y => C.ginvComp y σ ν) x * C.gComp x ρ σ))
      = ∑ l, ∑ σ, (∂_ l φ x / φ x) * ∂_ σ (fun y => C.ginvComp y σ l) x
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_gComp_mul_const`**, a lemma, [line 228](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L228).

> The metric traced against the inverse metric with a constant weight: `∑_{σν} g^{σν} g_{σν} Y`
> `= (d + 1) Y`.

```lean
lemma sum_ginvComp_gComp_mul_const {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hx : x ∈ C.domain) (Y : ℝ) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν * (C.gComp x σ ν * Y)) = ((d : ℝ) + 1) * Y
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_grad_div`**, a lemma, [line 239](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L239).

> The gradient of the factor traced against the inverse metric:
> `∑_{σν} g^{σν} (∂_σ φ / φ)(∂_ν φ / φ) = (∑_{σν} g^{σν} ∂_σ φ ∂_ν φ) / φ²`.

```lean
lemma sum_ginvComp_grad_div {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν * ((∂_ σ φ x / φ x) * (∂_ ν φ x / φ x))) =
      (∑ σ, ∑ ν, C.ginvComp x σ ν * (∂_ σ φ x * ∂_ ν φ x)) / φ x ^ 2
```

**`GeneralRelativity.Metrics.Conformal.sum_grad_div_sq`**, a lemma, [line 253](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L253).

> The square of the log-gradient traced against the inverse metric:
> `∑_ρ (∂_ρ φ / φ)(∑_m g^{ρm} ∂_m φ / φ) = (∑ g^{σν} ∂_σ φ ∂_ν φ) / φ²`.

```lean
lemma sum_grad_div_sq {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) :
    (∑ ρ, (∂_ ρ φ x / φ x) * (∑ m, C.ginvComp x ρ m * (∂_ m φ x / φ x))) =
      (∑ σ, ∑ ν, C.ginvComp x σ ν * (∂_ σ φ x * ∂_ ν φ x)) / φ x ^ 2
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_hess_div`**, a lemma, [line 268](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L268).

> The Hessian part of the shift traced against the inverse metric:
> `∑_{ρl} g^{ρl} (∂_ρ∂_l φ · φ - ∂_l φ ∂_ρ φ) / φ² = (φ H - |∂φ|²) / φ²`.

```lean
lemma sum_ginvComp_hess_div {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) :
    (∑ ρ, ∑ l, C.ginvComp x ρ l *
        ((∂_ ρ (fun y => ∂_ l φ y) x * φ x - ∂_ l φ x * ∂_ ρ φ x) / φ x ^ 2)) =
      (φ x * (∑ ρ, ∑ l, C.ginvComp x ρ l * ∂_ ρ (fun y => ∂_ l φ y) x)
          - ∑ ρ, ∑ l, C.ginvComp x ρ l * (∂_ ρ φ x * ∂_ l φ x)) / φ x ^ 2
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_conformal_hessian_part`**, a lemma, [line 299](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L299).

> The trace of the second-derivative part of the conformal Ricci tensor.

```lean
lemma sum_ginvComp_conformal_hessian_part {d : ℕ} (C : CoordinateMetric d)
    (φ : SpaceTime d → ℝ) (x : SpaceTime d) (hc2 : ContDiffAt ℝ 2 φ x) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν *
        ((∂_ σ (fun y => ∂_ ν φ y) x * φ x - ∂_ ν φ x * ∂_ σ φ x) / φ x ^ 2
          - (d : ℝ) * ((∂_ ν (fun y => ∂_ σ φ y) x * φ x - ∂_ σ φ x * ∂_ ν φ x) / φ x ^ 2)))
      = (1 - (d : ℝ)) *
          ((φ x * (∑ σ, ∑ ν, C.ginvComp x σ ν * ∂_ σ (fun y => ∂_ ν φ y) x)
            - ∑ σ, ∑ ν, C.ginvComp x σ ν * (∂_ σ φ x * ∂_ ν φ x)) / φ x ^ 2)
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_deriv_gComp_grad`**, a lemma, [line 340](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L340).

> The derivative-of-the-metric part of the conformal Ricci tensor traced against the inverse
> metric: `-∑_{σν} g^{σν} ∑_ρ ∂_ρ g_{σν} ∂^ρφ / φ` collapses to the contracted connection.

```lean
lemma sum_ginvComp_deriv_gComp_grad {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hdom : C.domain ∈ nhds x) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν *
        (-(∑ ρ : Fin 1 ⊕ Fin d, ∂_ ρ (fun y => C.gComp y σ ν) x *
            (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)))))
      = -2 * (∑ l, (∂_ l φ x / φ x) *
          (∑ ρ, C.ginvComp x l ρ * (∑ a, C.christoffel x a ρ a)))
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_deriv_gComp_vec_grad`**, a lemma, [line 399](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L399).

> The vertical part of the derivative of the shift traced against the inverse metric.

```lean
lemma sum_ginvComp_deriv_gComp_vec_grad {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ a b, ContDiffAt ℝ 2 (fun y => C.gComp y a b) x) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν *
        (∑ ρ : Fin 1 ⊕ Fin d, ∂_ ν (fun y => C.gComp y ρ σ) x *
          (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x))))
      = -∑ ρ, ∑ l, ∂_ ρ (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x)
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_gComp_mixed`**, a lemma, [line 454](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L454).

> The metric traced with a free index: `∑_{σν} g^{σν} g_{ρσ} F_ν = F_ρ`.

```lean
lemma sum_ginvComp_gComp_mixed {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hx : x ∈ C.domain) (ρ : Fin 1 ⊕ Fin d) (F : Fin 1 ⊕ Fin d → ℝ) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν * C.gComp x ρ σ * F ν) = F ρ
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_gComp_mixed'`**, a lemma, [line 476](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L476).

> The metric traced with the other free index: `∑_{σν} g^{σν} g_{νl} F_σ = F_l`.

```lean
lemma sum_ginvComp_gComp_mixed' {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hx : x ∈ C.domain) (l : Fin 1 ⊕ Fin d) (F : Fin 1 ⊕ Fin d → ℝ) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν * C.gComp x ν l * F σ) = F l
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_gComp_const_neg`**, a lemma, [line 494](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L494).

> The metric traced against the inverse metric with a constant weight: `∑_{σν} g^{σν} g_{σν} Y`
> `= (d + 1) Y`, in the sign convention of the conformal shift.

```lean
lemma sum_ginvComp_gComp_const_neg {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hx : x ∈ C.domain) (Y : ℝ) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν * (-C.gComp x σ ν * Y)) = -(((d : ℝ) + 1) * Y)
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_conformal_grad_sq`**, a lemma, [line 507](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L507).

> The trace of the quadratic gradient part of the conformal Ricci tensor.

```lean
lemma sum_ginvComp_conformal_grad_sq {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν * (((d : ℝ) - 1) * (∂_ σ φ x / φ x) * (∂_ ν φ x / φ x)))
      = ((d : ℝ) - 1) *
          ((∑ σ, ∑ ν, C.ginvComp x σ ν * (∂_ σ φ x * ∂_ ν φ x)) / φ x ^ 2)
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_gComp_grad_div`**, a lemma, [line 525](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L525).

> The trace of the quadratic `g_{σν}` part of the conformal Ricci tensor.

```lean
lemma sum_ginvComp_gComp_grad_div {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν *
        (-((d : ℝ) - 1) * C.gComp x σ ν *
          (∑ ρ, (∂_ ρ φ x / φ x) * (∑ m, C.ginvComp x ρ m * (∂_ m φ x / φ x)))))
      = -((d : ℝ) - 1) * (((d : ℝ) + 1) *
          ((∑ σ, ∑ ν, C.ginvComp x σ ν * (∂_ σ φ x * ∂_ ν φ x)) / φ x ^ 2))
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_conformal_christoffel`**, a lemma, [line 544](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L544).

> The trace of the diagonal part of the connection shift.

```lean
lemma sum_ginvComp_conformal_christoffel {d : ℕ} (C : CoordinateMetric d)
    (φ : SpaceTime d → ℝ) (x : SpaceTime d) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν *
        (((d : ℝ) - 1) * (∑ l, (∂_ l φ x / φ x) * C.christoffel x l ν σ)))
      = ((d : ℝ) - 1) * (∑ l, (∂_ l φ x / φ x) *
          (∑ σ, ∑ ν, C.ginvComp x σ ν * C.christoffel x l σ ν))
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_gComp_christoffel`**, a lemma, [line 591](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L591).

> The trace of the `g_{σν}` part of the diagonal connection shift.

```lean
lemma sum_ginvComp_gComp_christoffel {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν *
        (-C.gComp x ν σ * (∑ ρ, ∑ l, C.christoffel x ρ ρ l *
          (∑ m, C.ginvComp x l m * (∂_ m φ x / φ x)))))
      = -(((d : ℝ) + 1) * (∑ l, (∂_ l φ x / φ x) *
          (∑ ρ, C.ginvComp x l ρ * (∑ a, C.christoffel x a ρ a))))
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_christoffel_vert`**, a lemma, [line 632](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L632).

> The trace of the third connection term of the conformal Ricci tensor.

```lean
lemma sum_ginvComp_christoffel_vert {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν *
        (∑ ρ, ∑ l, C.christoffel x ρ ν l * C.gComp x ρ σ *
          (∑ m, C.ginvComp x l m * (∂_ m φ x / φ x))))
      = ∑ l, (∂_ l φ x / φ x) *
          (∑ ρ, C.ginvComp x l ρ * (∑ a, C.christoffel x a ρ a))
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_christoffel_horiz`**, a lemma, [line 678](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L678).

> The trace of the fourth connection term of the conformal Ricci tensor.

```lean
lemma sum_ginvComp_christoffel_horiz {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν *
        (∑ ρ, ∑ l, C.gComp x ν l * (∑ m, C.ginvComp x ρ m * (∂_ m φ x / φ x)) *
          C.christoffel x l ρ σ))
      = ∑ l, (∂_ l φ x / φ x) *
          (∑ ρ, C.ginvComp x l ρ * (∑ a, C.christoffel x a ρ a))
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_shift_vert`**, a lemma, [line 722](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L722).

> The fourth part of the derivative of the shift traced against the inverse metric.

```lean
lemma sum_ginvComp_shift_vert {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν *
        (∑ ρ, ∑ l, C.gComp x ρ σ *
          (∂_ ν (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x))))
      = ∑ ρ, ∑ l, ∂_ ρ (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x)
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_deriv_deriv_eq_dalembertian`**, a lemma, [line 756](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L756).

> The trace of the second partial derivatives is the d'Alembertian plus the raised connection
> contraction.

```lean
lemma sum_ginvComp_deriv_deriv_eq_dalembertian {d : ℕ} (C : CoordinateMetric d)
    (φ : SpaceTime d → ℝ) (x : SpaceTime d) (hφ : φ x ≠ 0) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν * ∂_ σ (fun y => ∂_ ν φ y) x) =
      C.covariantDalembertian φ x
        + φ x * (∑ l, (∂_ l φ x / φ x) *
            (∑ σ, ∑ ν, C.ginvComp x σ ν * C.christoffel x l σ ν))
```

**`GeneralRelativity.Metrics.Conformal.sum_deriv_ginv_order`**, a lemma, [line 775](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L775).

> The divergence of the inverse metric in either order of summation.

```lean
lemma sum_deriv_ginv_order {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) :
    (∑ l, ∑ σ, (∂_ l φ x / φ x) * ∂_ σ (fun y => C.ginvComp y σ l) x)
      = ∑ ρ, ∑ l, ∂_ ρ (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x)
```

**`GeneralRelativity.Metrics.Conformal.summand_ginvComp_ricciComp_conformal_sq`**, a lemma, [line 785](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L785).

> The summand of the trace of the conformal Ricci tensor over a base metric: `g^{σν}` times a
> Ricci component of `φ² g` expands, by the closed form of that component, into the fourteen terms
> whose sums are evaluated separately.

```lean
lemma summand_ginvComp_ricciComp_conformal_sq {d : ℕ} (C : CoordinateMetric d)
    (φ : SpaceTime d → ℝ) (x : SpaceTime d) (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ a b, ContDiffAt ℝ 2 (fun y => C.gComp y a b) x)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) (σ ν : Fin 1 ⊕ Fin d) :
    C.ginvComp x σ ν * (conformal C (fun y => φ y ^ 2)).ricciComp x σ ν
      = C.ginvComp x σ ν * C.ricciComp x σ ν
        + C.ginvComp x σ ν * (((∂_ σ (fun y => ∂_ ν φ y) x * φ x - ∂_ ν φ x * ∂_ σ φ x) / φ x ^ 2
            - (d : ℝ) * ((∂_ ν (fun y => ∂_ σ φ y) x * φ x - ∂_ σ φ x * ∂_ ν φ x) / φ x ^ 2)))
        + C.ginvComp x σ ν * (-(∑ ρ : Fin 1 ⊕ Fin d, ∂_ ρ (fun y => C.gComp y σ ν) x *
            (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x))))
        + C.ginvComp x σ ν * (∑ ρ : Fin 1 ⊕ Fin d, ∂_ ν (fun y => C.gComp y ρ σ) x *
            (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)))
        + C.ginvComp x σ ν * (-C.gComp x σ ν *
            (∑ ρ, ∑ l, ∂_ ρ (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x)))
        + C.ginvComp x σ ν * (-C.gComp x σ ν * (∑ ρ, ∑ l, C.ginvComp x ρ l *
            ((∂_ ρ (fun y => ∂_ l φ y) x * φ x - ∂_ l φ x * ∂_ ρ φ x) / φ x ^ 2)))
        + C.ginvComp x σ ν * (∑ ρ, ∑ l, C.gComp x ρ σ *
            (∂_ ν (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x)))
        + C.ginvComp x σ ν * (((d : ℝ) - 1) *
            (∑ l, (∂_ l φ x / φ x) * C.christoffel x l ν σ))
        + C.ginvComp x σ ν * (-C.gComp x ν σ * (∑ ρ, ∑ l, C.christoffel x ρ ρ l *
            (∑ m, C.ginvComp x l m * (∂_ m φ x / φ x))))
        + C.ginvComp x σ ν * (∑ ρ, ∑ l, C.christoffel x ρ ν l * C.gComp x ρ σ *
            (∑ m, C.ginvComp x l m * (∂_ m φ x / φ x)))
        + C.ginvComp x σ ν * (∑ ρ, ∑ l, C.gComp x ν l *
            (∑ m, C.ginvComp x ρ m * (∂_ m φ x / φ x)) * C.christoffel x l ρ σ)
        + C.ginvComp x σ ν * (((d : ℝ) - 1) * (∂_ σ φ x / φ x) * (∂_ ν φ x / φ x))
        + C.ginvComp x σ ν * (-((d : ℝ) - 1) * C.gComp x σ ν *
            (∑ ρ, (∂_ ρ φ x / φ x) * (∑ m, C.ginvComp x ρ m * (∂_ m φ x / φ x))))
```

**`GeneralRelativity.Metrics.Conformal.sum_grad_christoffel_trace`**, a lemma, [line 822](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L822).

> The contracted Christoffel trace of the conformal Ricci scalar: `∑_l (∂_l φ / φ)` times the
> trace `∑_{σν} g^{σν} Γ^l_{σν}` is minus the divergence of the inverse metric minus the trace
> contracted with `g^{lρ} Γ^a_{ρa}`, the identity `∑\_\{σa} g^\{σν} Γ^l\_\{σν} = -∂\_σ g^\{σl} -
> g^\{lρ} Γ^a\_\{ρa}` summed against the gradient.

```lean
lemma sum_grad_christoffel_trace {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ a b, ContDiffAt ℝ 2 (fun y => C.gComp y a b) x) :
    (∑ l, (∂_ l φ x / φ x) * (∑ σ, ∑ ν, C.ginvComp x σ ν * C.christoffel x l σ ν))
      = - (∑ ρ, ∑ l, ∂_ ρ (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x))
        - ∑ l, (∂_ l φ x / φ x) * (∑ ρ, C.ginvComp x l ρ * (∑ a, C.christoffel x a ρ a))
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_ricciComp_conformal_sq`**, a lemma, [line 857](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L857).

> The trace of the conformal Ricci tensor against the base inverse metric, in closed form.

```lean
lemma sum_ginvComp_ricciComp_conformal_sq {d : ℕ} (C : CoordinateMetric d)
    (φ : SpaceTime d → ℝ) (x : SpaceTime d) (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ a b, ContDiffAt ℝ 2 (fun y => C.gComp y a b) x)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) :
    (∑ σ, ∑ ν, C.ginvComp x σ ν * (conformal C (fun y => φ y ^ 2)).ricciComp x σ ν)
      = C.ricciScalar x - 2 * (d : ℝ) * C.covariantDalembertian φ x / φ x
        + ((d : ℝ) * (3 - (d : ℝ))) *
            ((∑ μ, ∑ τ, C.ginvComp x μ τ * ∂_ μ φ x * ∂_ τ φ x) / φ x ^ 2)
```

## B. The conformal scalar curvature

> Summing the traces of the parts of the conformal Ricci tensor gives the scalar curvature of `φ² g`.
> The contracted Christoffel symbols turn the connection terms into the d'Alembertian of `φ`, and
> the gradient terms combine into the coefficient `d (3 - d)` of `|∂φ|² / φ²`.

**`GeneralRelativity.Metrics.Conformal.ricciScalar_conformal_sq`**, a lemma, [line 921](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L921).

> The scalar curvature of `φ² g` for an arbitrary base metric in `d + 1` dimensions:
> `R(φ² g) = φ⁻² (R - 2 d □φ / φ + d (3 - d) |∂φ|² / φ²)`.

```lean
lemma ricciScalar_conformal_sq {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ a b, ContDiffAt ℝ 2 (fun y => C.gComp y a b) x)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) :
    (conformal C (fun y => φ y ^ 2)).ricciScalar x =
      (φ x ^ 2)⁻¹ * (C.ricciScalar x - 2 * (d : ℝ) * C.covariantDalembertian φ x / φ x
        + ((d : ℝ) * (3 - (d : ℝ))) *
            ((∑ μ, ∑ τ, C.ginvComp x μ τ * ∂_ μ φ x * ∂_ τ φ x) / φ x ^ 2))
```

**`GeneralRelativity.Metrics.Conformal.ricciScalar_conformal_sq_three`**, a lemma, [line 941](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean#L941).

> The Einstein–Fokker identity in four dimensions: the scalar curvature of `φ² g` is
> `φ⁻² (R - 6 □φ / φ)`.

```lean
lemma ricciScalar_conformal_sq_three (C : CoordinateMetric 3) (φ : SpaceTime 3 → ℝ)
    (x : SpaceTime 3) (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ a b, ContDiffAt ℝ 2 (fun y => C.gComp y a b) x)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) :
    (conformal C (fun y => φ y ^ 2)).ricciScalar x =
      (φ x ^ 2)⁻¹ * (C.ricciScalar x - 6 * C.covariantDalembertian φ x / φ x)
```

## Depends on

- [The covariant Hessian of a scalar field](../part-01/coordinatemetric-hessian.md)
- [Ricci scalar of a coordinate metric](../part-01/coordinatemetric-ricciscalar.md)
- [Conformal rescalings of a coordinate metric](metrics-conformal-basic.md)

## Proof depends on

- [Ricci curvature of a conformal rescaling](metrics-conformal-ricci.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/RicciScalar.lean)
