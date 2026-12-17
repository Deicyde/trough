---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Conformal.gComp_minkowski, GeneralRelativity.Metrics.Conformal.ginvComp_minkowski, GeneralRelativity.Metrics.Conformal.conformalShift, GeneralRelativity.Metrics.Conformal.christoffel_conformal_sq_shift, GeneralRelativity.Metrics.Conformal.shift_symm, GeneralRelativity.Metrics.Conformal.sum_g_mul_ginvGrad, GeneralRelativity.Metrics.Conformal.sum_g_mul_ginvGrad_vec, GeneralRelativity.Metrics.Conformal.sum_shift_diag
statement: formalized
proof: formalized
---

# Ricci curvature of a conformal rescaling

The module `PhyslibAlpha.Relativity.General.Metrics.Conformal.Ricci`, [PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean): 42 declarations, 42 with a docstring.

> The Ricci tensor of `φ² g`: the quadratic part coming from the shift of the connection, and the
> full formula for the conformally flat case `φ² η`

## i. Overview

> The Ricci tensor of a metric conformal to flat space is a second-order operator on the conformal
> factor. For `g̃ = φ² η` the trace of the Riemann tensor can be evaluated in closed form once the
> Christoffel symbols of `g̃` and their derivatives are known: the derivative terms contribute the
> quotient rule on `∂_σ φ / φ`, and the quadratic terms contribute the products of the conformal
> connection with itself. In four dimensions the result is
>
> `Ric_{σν} = -2 (φ ∂_σ∂_ν φ - 2 ∂_σ φ ∂_ν φ) / φ² - η_{σν} (φ □φ + η^{μτ}∂_μ φ ∂_τ φ) / φ²`,
>
> the trace of which is the Einstein–Fokker identity `R = -6 □φ / φ³` used by Nordström's scalar
> theory of gravity. This file continues `Metrics/Conformal/Christoffel.lean` and sits alongside
> `CoordinateMetric/Ricci.lean`, whose trace formula it evaluates.
>
> For a general metric `g` the connection of `φ² g` is that of `g` plus the shift
> `S^k_{ij} = δ^k_j ∂_i φ / φ + δ^k_i ∂_ j φ / φ - g_{ij} g^{kl} ∂_l φ / φ`. The products of two
> shifts in the trace formula are the quadratic part of the Ricci tensor of `φ² g`, and they collapse
> to the square of the gradient of `φ`, independently of `g`. The two remaining kinds of term, a
> shift paired with a connection of `g` and a derivative of the shift, are evaluated in closed form
> in the same section. All of this is the content of Section B.
>
> Every result of Sections B and C is stated for an arbitrary number `d` of spatial coordinates, so
> for `n = d + 1` spacetime dimensions: the trace of the shift over one index is `n`, the quadratic
> part is `(n - 2)` times `∂_σ φ ∂_ν φ / φ² - g_{σν} |∂φ|² / φ²`, and the two remaining parts carry
> the coefficients `(n - 2)` and `n - 1`. Tracing the general conformal Ricci tensor in the
> conformally flat case gives `R(φ² g) = -2 d □φ / φ³ + d (3 - d) |∂φ|² / φ⁴`, in which the second
> term vanishes exactly in four dimensions; that identity is the Einstein–Fokker identity
> `R = -6 □φ / φ³` used by Nordström's scalar theory of gravity. Section D collects the
> conformally flat case, where the base metric is `η`, as a corollary of those formulas rather than as
> a second computation.

## ii. Key results

> The physics comes first: the curvature of `φ² g` in the form a reader can check, then the flat case
> that carries the names of the literature, and the bookkeeping of the shift last.
>
> - `ricciComp_conformal_sq_hessian_of_const` : the Hessian form of the Ricci components of `φ² g`,
>   `-2 ∇_σ∇_ν φ / φ + 4 ∂_σ φ ∂_ν φ / φ² - g_{σν} □φ / φ - g_{σν} |∂φ|² / φ²`, for a base metric
>   constant near the point, so that the connection and the metric derivatives drop out.
> - `ricciScalar_conformal_sq_of_const`, `einsteinComp_conformal_sq_of_const` : its trace
>   `R(φ² g) = -2 d □φ / φ³ + d (3 - d) |∂φ|² / φ⁴`, which is the Einstein–Fokker identity in four
>   dimensions, and its trace reversal.
> - `ricciComp_conformal_sq_closed` : the conformal Ricci tensor for an arbitrary base metric, the
>   flat and constant-metric Hessian forms above being its special cases.
> - `ricciComp_minkowski_conformal_sq`, `ricciComp_minkowski_conformal_sq_hessian` : the Ricci
>   components of `φ² η`, in partial-derivative and in Hessian form, as the flat case of the
>   constant-metric result.
> - `ricciScalar_minkowski_conformal_sq` : the Einstein–Fokker identity `R = -6 □φ / φ³` for the
>   scalar curvature of `φ² η`, and `einsteinComp_minkowski_conformal_sq` : the Einstein tensor of
>   `φ² η` in Hessian form.
> - `gComp_minkowski`, `ginvComp_minkowski` : the components of `CoordinateMetric.minkowski` are those
>   of the Minkowski matrix, so the contractions of the flat metric are diagonal.
> - `conformalShift` : the shift of the Levi-Civita connection produced by `φ²`, and
>   `christoffel_conformal_sq_shift` : the connection of `φ² g` is that of `g` plus this shift.
> - `deriv_conformalShift` : the spacetime derivative of the shift, with the derivative of the
>   contracted gradient `∑ l, g^{kl} ∂_l φ / φ` split by the product rule.
> - `sum_shift_sq` : the quadratic part `∑_{ρl} (S^ρ_{ρl} S^l_{σν} - S^ρ_{νl} S^l_{ρσ})` of the Ricci
>   tensor of `φ² g` equals `(n - 2)(∂_σ φ ∂_ ν φ / φ² - g_{σν} g^{τρ} ∂_τ φ ∂_ρ φ / φ²)`, which
>   vanishes in two dimensions.
> - `sum_shift_cross` : the cross part of the Ricci tensor of `φ² g`, the terms linear in the shift,
>   `∑_{ρl} (S^ρ_{ρl} Γ^l_{σν} + Γ^ρ_{ρl} S^l_{σν} - S^ρ_{νl} Γ^l_{ρσ} - Γ^ρ_{νl} S^l_{ρσ})`.
> - `deriv_part_conformalShift` : the derivative part of the Ricci tensor of `φ² g`, the terms with
>   a derivative of the shift, `∑_ρ (∂_ρ S^ρ_{σν} - ∂_ν S^ρ_{ρσ})`, in terms of the second
>   derivatives of `φ` and the derivatives of the metric and its inverse.
> - `ricciComp_conformal_sq_general` : the Ricci tensor of `φ² g` is that of `g` plus the three
>   parts of the shift, which `ricciComp_conformal_sq_closed` then evaluates.

## iv. References

> * R. M. Wald, *General Relativity* (1984), App. D, the conformal transformation of the Ricci tensor.
>   [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3, The Riemann Tensor
>   (https://arxiv.org/pdf/gr-qc/9712019#page=83). [ref: Carroll1997]

## A. Components of the Minkowski metric

> The flat metric is constant, so its components are those of the Minkowski matrix, and the
> contractions of the flat metric keep only the diagonal entries.

**`GeneralRelativity.Metrics.Conformal.gComp_minkowski`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L127).

> The covariant components of the Minkowski metric are those of the Minkowski matrix.

```lean
lemma gComp_minkowski (x : SpaceTime 3) (μ ν : Fin 1 ⊕ Fin 3) :
    (CoordinateMetric.minkowski 3).gComp x μ ν = minkowskiMatrix μ ν
```

**`GeneralRelativity.Metrics.Conformal.ginvComp_minkowski`**, a lemma, [line 133](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L133).

> The contravariant components of the Minkowski metric are those of the Minkowski matrix.

```lean
lemma ginvComp_minkowski (x : SpaceTime 3) (μ ν : Fin 1 ⊕ Fin 3) :
    (CoordinateMetric.minkowski 3).ginvComp x μ ν = minkowskiMatrix μ ν
```

## B. The connection shift of `φ² g`

> The general conformal Ricci tensor is computed by writing the connection of `φ² g` as that of `g`
> plus a shift `S` built from `∂φ / φ`. The products of two shifts are the quadratic part of the
> Ricci tensor, and they collapse to the square of the gradient of the factor.

**`GeneralRelativity.Metrics.Conformal.conformalShift`**, a def, [line 150](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L150).

> The shift of the Levi-Civita connection produced by the conformal factor `φ²`:
> `S^k_{ij} = δ^k_j ∂_i φ / φ + δ^k_i ∂_ j φ / φ - g_{ij} g^{kl} ∂_l φ / φ`.

```lean
noncomputable def conformalShift {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (k i j : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.Metrics.Conformal.christoffel_conformal_sq_shift`**, a lemma, [line 157](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L157).

> The Christoffel symbols of `φ² g` are those of `g` plus the conformal shift of the factor
> `φ`.

```lean
lemma christoffel_conformal_sq_shift {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) (hφ : φ x ≠ 0) (hφD : DifferentiableAt ℝ φ x)
    (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x) (k i j : Fin 1 ⊕ Fin d) :
    (conformal C (fun y => φ y ^ 2)).christoffel x k i j =
      C.christoffel x k i j + conformalShift C φ x k i j
```

**`GeneralRelativity.Metrics.Conformal.shift_symm`**, a lemma, [line 167](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L167).

> The conformal shift is symmetric in its two lower indices.

```lean
lemma shift_symm {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (k i j : Fin 1 ⊕ Fin d) : conformalShift C φ x k i j = conformalShift C φ x k j i
```

**`GeneralRelativity.Metrics.Conformal.sum_g_mul_ginvGrad`**, a lemma, [line 174](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L174).

> A covariant index of the shift contracted with the metric gives the gradient of the factor:
> `∑ ρ, g_{ρl} g^{ρm} ∂_m φ / φ = ∂_l φ / φ`.

```lean
lemma sum_g_mul_ginvGrad {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (hx : x ∈ C.domain) (l : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d,
        C.gComp x ρ l * (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)))
      = ∂_ l φ x / φ x
```

**`GeneralRelativity.Metrics.Conformal.sum_g_mul_ginvGrad_vec`**, a lemma, [line 205](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L205).

> The gradient contracted with the metric and the inverse metric: `∑ l, g\_\{νl} g^\{lm} ∂\_m φ / φ
> = ∂\_ν φ / φ`.

```lean
lemma sum_g_mul_ginvGrad_vec {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) (ν : Fin 1 ⊕ Fin d) :
    (∑ l : Fin 1 ⊕ Fin d,
        C.gComp x ν l * (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x l m * (∂_ m φ x / φ x)))
      = ∂_ ν φ x / φ x
```

**`GeneralRelativity.Metrics.Conformal.sum_shift_diag`**, a lemma, [line 215](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L215).

> The trace of the shift over its upper and first lower index,
> `∑ ρ, S^ρ_{ρl} = (d + 1) ∂_l φ / φ`, whose coefficient is the number `1 + d` of coordinates.

```lean
lemma sum_shift_diag {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (hx : x ∈ C.domain) (l : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, conformalShift C φ x ρ ρ l) = ((d : ℝ) + 1) * (∂_ l φ x / φ x)
```

**`GeneralRelativity.Metrics.Conformal.sum_grad_mul_shift`**, a lemma, [line 234](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L234).

> The gradient of the factor contracted with the shift:
> `∑ l, ∂_l φ / φ · S^l_{ρσ} = 2 (∂_ρ φ / φ)(∂_σ φ / φ) - g_{ρσ} (∂φ)²`.

```lean
lemma sum_grad_mul_shift {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (ρ σ : Fin 1 ⊕ Fin d) :
    (∑ l : Fin 1 ⊕ Fin d, (∂_ l φ x / φ x) * conformalShift C φ x l ρ σ) =
      2 * (∂_ ρ φ x / φ x) * (∂_ σ φ x / φ x)
        - C.gComp x ρ σ *
            (∑ ρ : Fin 1 ⊕ Fin d,
              (∂_ ρ φ x / φ x) * (∑ m : Fin 1 ⊕ Fin d,
                C.ginvComp x ρ m * (∂_ m φ x / φ x)))
```

**`GeneralRelativity.Metrics.Conformal.sum_g_mul_shift`**, a lemma, [line 267](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L267).

> The metric contracted with the shift:
> `∑ l, g_{νl} S^l_{ρσ} = g_{νσ} ∂_ρ φ / φ + g_{νρ} ∂_σ φ / φ - g_{ρσ} ∂_ν φ / φ`.

```lean
lemma sum_g_mul_shift {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (hx : x ∈ C.domain) (ν ρ σ : Fin 1 ⊕ Fin d) :
    (∑ l : Fin 1 ⊕ Fin d, C.gComp x ν l * conformalShift C φ x l ρ σ) =
      C.gComp x ν σ * (∂_ ρ φ x / φ x) + C.gComp x ν ρ * (∂_ σ φ x / φ x)
        - C.gComp x ρ σ * (∂_ ν φ x / φ x)
```

**`GeneralRelativity.Metrics.Conformal.sum_g_ginv_mul_deriv`**, a lemma, [line 293](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L293).

> The inverse metric contracted with the metric and a covector: `∑_{ρl} g_{ρσ} g^{ρl} Y_l = Y_σ`.

```lean
lemma sum_g_ginv_mul_deriv {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) (hx : x ∈ C.domain)
    (σ : Fin 1 ⊕ Fin d) (Y : Fin 1 ⊕ Fin d → ℝ) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
        C.gComp x ρ σ * (C.ginvComp x ρ l * Y l)) = Y σ
```

**`GeneralRelativity.Metrics.Conformal.conformalShift_apply`**, a lemma, [line 316](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L316).

> The shift expanded at a fixed upper index.

```lean
lemma conformalShift_apply {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (k i j : Fin 1 ⊕ Fin d) :
    conformalShift C φ x k i j =
      (if k = j then ∂_ i φ x / φ x else 0) + (if k = i then ∂_ j φ x / φ x else 0)
        - C.gComp x i j * (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x k m * (∂_ m φ x / φ x))
```

**`GeneralRelativity.Metrics.Conformal.sum_shift_sq_left`**, a lemma, [line 325](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L325).

> The first half of the quadratic part of the conformal Ricci tensor,
> `∑_{ρl} S^ρ_{ρl} S^l_{νσ}`, reduced with the trace of the shift.

```lean
lemma sum_shift_sq_left {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (hx : x ∈ C.domain) (ν σ : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
        conformalShift C φ x ρ ρ l * conformalShift C φ x l ν σ) =
      2 * ((d : ℝ) + 1) * ((∂_ σ φ x / φ x) * (∂_ ν φ x / φ x))
        - ((d : ℝ) + 1) * C.gComp x ν σ * (∑ ρ : Fin 1 ⊕ Fin d, (∂_ ρ φ x / φ x) *
            (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)))
```

**`GeneralRelativity.Metrics.Conformal.sum_shift_sq_inner`**, a lemma, [line 348](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L348).

> The inner sum `∑_l S^ρ_{νl} S^l_{ρσ}` of the second half of the quadratic part, split
> into a diagonal term and the terms in the gradient and the metric.

```lean
lemma sum_shift_sq_inner {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (hx : x ∈ C.domain) (ν σ : Fin 1 ⊕ Fin d) (ρ : Fin 1 ⊕ Fin d) :
    (∑ l : Fin 1 ⊕ Fin d, conformalShift C φ x ρ ν l * conformalShift C φ x l ρ σ) =
      (∂_ ν φ x / φ x) * conformalShift C φ x ρ ρ σ
        + (if ρ = ν then 2 * (∂_ ρ φ x / φ x) * (∂_ σ φ x / φ x)
            - C.gComp x ρ σ * (∑ r : Fin 1 ⊕ Fin d, (∂_ r φ x / φ x) *
              (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x r m * (∂_ m φ x / φ x))) else 0)
        - (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)) *
            (C.gComp x ν σ * (∂_ ρ φ x / φ x) + C.gComp x ν ρ * (∂_ σ φ x / φ x)
              - C.gComp x ρ σ * (∂_ ν φ x / φ x))
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvGrad_mul_shift_row`**, a lemma, [line 386](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L386).

> The gradient cross terms of the quadratic part of the conformal Ricci tensor: the contracted
> gradient `∑_m g^{ρm} ∂_m φ / φ` against the shift row
> `g_{νσ} ∂_ρ φ / φ + g_{νρ} ∂_σ φ / φ - g_{ρσ} ∂_ν φ / φ` collapses, by the inverse-metric identity,
> to the metric times the squared gradient.

```lean
lemma sum_ginvGrad_mul_shift_row {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) (ν σ : Fin 1 ⊕ Fin d) :
(∑ ρ : Fin 1 ⊕ Fin d,
    (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)) *
      (C.gComp x ν σ * (∂_ ρ φ x / φ x) + C.gComp x ν ρ * (∂_ σ φ x / φ x)
        - C.gComp x ρ σ * (∂_ ν φ x / φ x)))
    = C.gComp x ν σ * (∑ ρ : Fin 1 ⊕ Fin d, (∂_ ρ φ x / φ x) *
          (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)))
        + (∂_ σ φ x / φ x) * (∂_ ν φ x / φ x)
        - (∂_ ν φ x / φ x) * (∂_ σ φ x / φ x)
```

**`GeneralRelativity.Metrics.Conformal.sum_shift_sq_right`**, a lemma, [line 445](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L445).

> The second half of the quadratic part of the conformal Ricci tensor,
> `∑_{ρl} S^ρ_{νl} S^l_{ρσ}`, summed over the outer index.

```lean
lemma sum_shift_sq_right {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (hx : x ∈ C.domain) (ν σ : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
        conformalShift C φ x ρ ν l * conformalShift C φ x l ρ σ) =
      ((d : ℝ) + 3) * ((∂_ σ φ x / φ x) * (∂_ ν φ x / φ x))
        - 2 * C.gComp x ν σ * (∑ ρ : Fin 1 ⊕ Fin d, (∂_ ρ φ x / φ x) *
            (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)))
```

**`GeneralRelativity.Metrics.Conformal.sum_shift_sq`**, a lemma, [line 470](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L470).

> The quadratic part `∑_{ρl} (S^ρ_{ρl} S^l_{νσ} - S^ρ_{νl} S^l_{ρσ})` of the conformal Ricci
> tensor is `(n - 2)` times the gradient terms, and so vanishes in two dimensions.

```lean
lemma sum_shift_sq {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (hx : x ∈ C.domain) (σ ν : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
        (conformalShift C φ x ρ ρ l * conformalShift C φ x l ν σ
          - conformalShift C φ x ρ ν l * conformalShift C φ x l ρ σ))
      = ((d : ℝ) - 1) * ((∂_ σ φ x / φ x) * (∂_ ν φ x / φ x)
          - C.gComp x σ ν * (∑ ρ : Fin 1 ⊕ Fin d, (∂_ ρ φ x / φ x) *
              (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x))))
```

**`GeneralRelativity.Metrics.Conformal.deriv_conformalShift`**, a lemma, [line 483](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L483).

> Derivative of the conformal connection shift.

```lean
lemma deriv_conformalShift {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (hφ : φ x ≠ 0) (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x)
    (hgd : ∀ a b, DifferentiableAt ℝ (fun y => C.ginvComp y a b) x)
    (h2 : ∀ a, DifferentiableAt ℝ (fun y => ∂_ a φ y) x) (hφD : DifferentiableAt ℝ φ x)
    (μ k i j : Fin 1 ⊕ Fin d) :
    ∂_ μ (fun y => conformalShift C φ y k i j) x =
      (if k = j then
          (∂_ μ (fun y => ∂_ i φ y) x * φ x - ∂_ i φ x * ∂_ μ φ x) / φ x ^ 2
        else 0)
      + (if k = i then
          (∂_ μ (fun y => ∂_ j φ y) x * φ x - ∂_ j φ x * ∂_ μ φ x) / φ x ^ 2
        else 0)
      - (∂_ μ (fun y => C.gComp y i j) x * (∑ l, C.ginvComp x k l * (∂_ l φ x / φ x))
          + C.gComp x i j * ∑ l, (∂_ μ (fun y => C.ginvComp y k l) x * (∂_ l φ x / φ x)
              + C.ginvComp x k l *
                ((∂_ μ (fun y => ∂_ l φ y) x * φ x - ∂_ l φ x * ∂_ μ φ x) / φ x ^ 2)))
```

**`GeneralRelativity.Metrics.Conformal.sum_shift_cross_left`**, a lemma, [line 539](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L539).

> First cross sum: the contracted shift at a lower index.

```lean
lemma sum_shift_cross_left {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (σ ν : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
        C.christoffel x ρ ρ l * conformalShift C φ x l σ ν) =
      (∑ ρ : Fin 1 ⊕ Fin d, C.christoffel x ρ ρ ν * (∂_ σ φ x / φ x))
        + (∑ ρ : Fin 1 ⊕ Fin d, C.christoffel x ρ ρ σ * (∂_ ν φ x / φ x))
        - C.gComp x σ ν * (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
            C.christoffel x ρ ρ l * (∑ m : Fin 1 ⊕ Fin d,
              C.ginvComp x l m * (∂_ m φ x / φ x)))
```

**`GeneralRelativity.Metrics.Conformal.sum_shift_cross_diag`**, a lemma, [line 578](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L578).

> Second cross sum: the diagonal of the shift against the remaining connection.

```lean
lemma sum_shift_cross_diag {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (hx : x ∈ C.domain) (σ ν : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
        conformalShift C φ x ρ ρ l * C.christoffel x l σ ν) =
      ((d : ℝ) + 1) * (∑ l : Fin 1 ⊕ Fin d, (∂_ l φ x / φ x) * C.christoffel x l σ ν)
```

**`GeneralRelativity.Metrics.Conformal.sum_shift_cross_mixed`**, a lemma, [line 593](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L593).

> Third cross sum: a lower index of the shift against the remaining connection.

```lean
lemma sum_shift_cross_mixed {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (σ ν : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
        C.christoffel x ρ σ l * conformalShift C φ x l ρ ν) =
      (∑ ρ : Fin 1 ⊕ Fin d, (∂_ ρ φ x / φ x) * C.christoffel x ρ σ ν)
        + (∑ ρ : Fin 1 ⊕ Fin d, C.christoffel x ρ σ ρ * (∂_ ν φ x / φ x))
        - (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d, C.christoffel x ρ σ l *
            C.gComp x ρ ν * (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x l m * (∂_ m φ x / φ x)))
```

**`GeneralRelativity.Metrics.Conformal.sum_shift_cross_swapped`**, a lemma, [line 643](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L643).

> Fourth cross sum: a lower index of the shift against the remaining connection, swapped.

```lean
lemma sum_shift_cross_swapped {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (σ ν : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
        conformalShift C φ x ρ σ l * C.christoffel x l ρ ν) =
      (∑ ρ : Fin 1 ⊕ Fin d, C.christoffel x ρ ρ ν * (∂_ σ φ x / φ x))
        + (∑ l : Fin 1 ⊕ Fin d, (∂_ l φ x / φ x) * C.christoffel x l σ ν)
        - (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d, C.gComp x σ l *
            (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)) *
            C.christoffel x l ρ ν)
```

**`GeneralRelativity.Metrics.Conformal.sum_shift_cross`**, a lemma, [line 696](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L696).

> The cross part of the conformal Ricci tensor, in closed form.

```lean
lemma sum_shift_cross {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (hx : x ∈ C.domain) (σ ν : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
        (C.christoffel x ρ ρ l * conformalShift C φ x l σ ν
          + conformalShift C φ x ρ ρ l * C.christoffel x l σ ν
          - C.christoffel x ρ σ l * conformalShift C φ x l ρ ν
          - conformalShift C φ x ρ σ l * C.christoffel x l ρ ν)) =
      ((d : ℝ) - 1) * (∑ l : Fin 1 ⊕ Fin d, (∂_ l φ x / φ x) * C.christoffel x l σ ν)
        - C.gComp x σ ν * (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
            C.christoffel x ρ ρ l * (∑ m : Fin 1 ⊕ Fin d,
              C.ginvComp x l m * (∂_ m φ x / φ x)))
        + (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d, C.christoffel x ρ σ l *
            C.gComp x ρ ν * (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x l m * (∂_ m φ x / φ x)))
        + (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d, C.gComp x σ l *
            (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)) *
            C.christoffel x l ρ ν)
```

**`GeneralRelativity.Metrics.Conformal.sum_deriv_conformalShift_first`**, a lemma, [line 736](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L736).

> The derivative part of the conformal Ricci tensor, first half: the sum of the derivatives
> `∑ ρ, ∂_ρ S^ρ_{σν}` of the shift over its first lower index.

```lean
lemma sum_deriv_conformalShift_first {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hφ : φ x ≠ 0)
    (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x)
    (hgd : ∀ a b, DifferentiableAt ℝ (fun y => C.ginvComp y a b) x)
    (h2 : ∀ a, DifferentiableAt ℝ (fun y => ∂_ a φ y) x) (hφD : DifferentiableAt ℝ φ x)
    (σ ν : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∂_ ρ (fun y => conformalShift C φ y ρ σ ν) x) =
      ((∂_ ν (fun y => ∂_ σ φ y) x * φ x - ∂_ σ φ x * ∂_ ν φ x) / φ x ^ 2
        + (∂_ σ (fun y => ∂_ ν φ y) x * φ x - ∂_ ν φ x * ∂_ σ φ x) / φ x ^ 2)
      - (∑ ρ : Fin 1 ⊕ Fin d, ∂_ ρ (fun y => C.gComp y σ ν) x *
          (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)))
      - C.gComp x σ ν *
          ((∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
              ∂_ ρ (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x))
            + (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d, C.ginvComp x ρ l *
                ((∂_ ρ (fun y => ∂_ l φ y) x * φ x - ∂_ l φ x * ∂_ ρ φ x) / φ x ^ 2)))
```

**`GeneralRelativity.Metrics.Conformal.sum_deriv_conformalShift_second`**, a lemma, [line 778](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L778).

> The derivative part of the conformal Ricci tensor, second half: the sum of the derivatives
> `∑ ρ, ∂_ν S^ρ_{ρσ}` of the shift over its upper and second lower index.

```lean
lemma sum_deriv_conformalShift_second {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) (hφ : φ x ≠ 0)
    (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x)
    (hgd : ∀ a b, DifferentiableAt ℝ (fun y => C.ginvComp y a b) x)
    (h2 : ∀ a, DifferentiableAt ℝ (fun y => ∂_ a φ y) x) (hφD : DifferentiableAt ℝ φ x)
    (σ ν : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∂_ ν (fun y => conformalShift C φ y ρ ρ σ) x) =
      ((d : ℝ) + 1) * ((∂_ ν (fun y => ∂_ σ φ y) x * φ x - ∂_ σ φ x * ∂_ ν φ x) / φ x ^ 2)
      - (∑ ρ : Fin 1 ⊕ Fin d, ∂_ ν (fun y => C.gComp y ρ σ) x *
          (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)))
      - (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
          C.gComp x ρ σ * (∂_ ν (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x)))
```

**`GeneralRelativity.Metrics.Conformal.deriv_part_conformalShift`**, a lemma, [line 836](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L836).

> The derivative part of the Ricci tensor of `φ² g`, the terms with a derivative of the
> connection shift: `∑_ρ (∂_ρ S^ρ_{σν} - ∂_ν S^ρ_{ρσ})`. It holds the second derivatives of `φ`
> and the derivatives of the metric and its inverse.

```lean
lemma deriv_part_conformalShift {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) (hφ : φ x ≠ 0)
    (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x)
    (hgd : ∀ a b, DifferentiableAt ℝ (fun y => C.ginvComp y a b) x)
    (h2 : ∀ a, DifferentiableAt ℝ (fun y => ∂_ a φ y) x) (hφD : DifferentiableAt ℝ φ x)
    (σ ν : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d,
        (∂_ ρ (fun y => conformalShift C φ y ρ σ ν) x
          - ∂_ ν (fun y => conformalShift C φ y ρ ρ σ) x)) =
      ((∂_ σ (fun y => ∂_ ν φ y) x * φ x - ∂_ ν φ x * ∂_ σ φ x) / φ x ^ 2
        - (d : ℝ) * ((∂_ ν (fun y => ∂_ σ φ y) x * φ x - ∂_ σ φ x * ∂_ ν φ x) / φ x ^ 2))
      - (∑ ρ : Fin 1 ⊕ Fin d, ∂_ ρ (fun y => C.gComp y σ ν) x *
          (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)))
      + (∑ ρ : Fin 1 ⊕ Fin d, ∂_ ν (fun y => C.gComp y ρ σ) x *
          (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)))
      - C.gComp x σ ν *
          ((∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
              ∂_ ρ (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x))
            + (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d, C.ginvComp x ρ l *
                ((∂_ ρ (fun y => ∂_ l φ y) x * φ x - ∂_ l φ x * ∂_ ρ φ x) / φ x ^ 2)))
      + (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
          C.gComp x ρ σ * (∂_ ν (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x)))
```

## C. The general conformal Ricci tensor

> With the connection of `φ² g` written as that of `g` plus the shift, the trace formula splits the
> Ricci components into four parts: those of `g`, the derivative part, the cross part and the
> quadratic part. Substituting the closed forms of the three shift parts evaluates the Ricci tensor
> of `φ² g` in terms of the conformal factor, the metric and the derivatives of both.

**`GeneralRelativity.Metrics.Conformal.conformalShift_differentiableAt`**, a lemma, [line 875](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L875).

> The conformal connection shift is differentiable wherever its ingredients are.

```lean
lemma conformalShift_differentiableAt {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hφ : φ x ≠ 0)
    (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x)
    (hgd : ∀ a b, DifferentiableAt ℝ (fun y => C.ginvComp y a b) x)
    (h2 : ∀ a, DifferentiableAt ℝ (fun y => ∂_ a φ y) x) (hφD : DifferentiableAt ℝ φ x)
    (k i j : Fin 1 ⊕ Fin d) : DifferentiableAt ℝ (fun y => conformalShift C φ y k i j) x
```

**`GeneralRelativity.Metrics.Conformal.deriv_christoffel_conformal_sq_shift`**, a lemma, [line 898](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L898).

> The connection of `φ² g` is that of `g` plus the shift, so the derivative of a component of
> the conformal connection splits into the derivative of the component of `g` and the derivative of
> the shift.

```lean
lemma deriv_christoffel_conformal_sq_shift {d : ℕ} (C : CoordinateMetric d)
    (φ : SpaceTime d → ℝ) (x : SpaceTime d) (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ a b, ContDiffAt ℝ 2 (fun y => C.gComp y a b) x)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) (μ k i j : Fin 1 ⊕ Fin d) :
    ∂_ μ (fun y => (conformal C (fun z => φ z ^ 2)).christoffel y k i j) x =
      ∂_ μ (fun y => C.christoffel y k i j) x
        + ∂_ μ (fun y => conformalShift C φ y k i j) x
```

**`GeneralRelativity.Metrics.Conformal.christoffel_conformal_sq_mul`**, a lemma, [line 931](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L931).

> The product of two components of the conformal connection `Γ(φ² g) = Γ(g) + S`: expanding
> both products leaves the product of the components of `g`, the two cross terms and the product of
> the shifts.

```lean
lemma christoffel_conformal_sq_mul {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) (hφ : φ x ≠ 0) (hφD : DifferentiableAt ℝ φ x)
    (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x) (ρ l ν σ : Fin 1 ⊕ Fin d) :
    (conformal C (fun z => φ z ^ 2)).christoffel x ρ ρ l *
        (conformal C (fun z => φ z ^ 2)).christoffel x l ν σ
      - (conformal C (fun z => φ z ^ 2)).christoffel x ρ ν l *
        (conformal C (fun z => φ z ^ 2)).christoffel x l ρ σ
    = (C.christoffel x ρ ρ l * C.christoffel x l ν σ
        - C.christoffel x ρ ν l * C.christoffel x l ρ σ)
      + (C.christoffel x ρ ρ l * conformalShift C φ x l ν σ
          + conformalShift C φ x ρ ρ l * C.christoffel x l ν σ
          - C.christoffel x ρ ν l * conformalShift C φ x l ρ σ
          - conformalShift C φ x ρ ν l * C.christoffel x l ρ σ)
      + (conformalShift C φ x ρ ρ l * conformalShift C φ x l ν σ
          - conformalShift C φ x ρ ν l * conformalShift C φ x l ρ σ)
```

**`GeneralRelativity.Metrics.Conformal.ricci_pair_conformal_sq`**, a lemma, [line 952](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L952).

> The Ricci contribution of a fixed outer index for `φ² g`: the derivative part and the product
> part of the shift at the outer index `ρ` add up to the corresponding parts of the Ricci tensor of
> `g` plus the derivative and product parts of the shift.

```lean
lemma ricci_pair_conformal_sq {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ a b, ContDiffAt ℝ 2 (fun y => C.gComp y a b) x)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) (ρ ν σ : Fin 1 ⊕ Fin d) :
    (∂_ ρ (fun y => (conformal C (fun z => φ z ^ 2)).christoffel y ρ ν σ) x
        - ∂_ ν (fun y => (conformal C (fun z => φ z ^ 2)).christoffel y ρ ρ σ) x)
      + ∑ l : Fin 1 ⊕ Fin d,
          ((conformal C (fun z => φ z ^ 2)).christoffel x ρ ρ l *
              (conformal C (fun z => φ z ^ 2)).christoffel x l ν σ
            - (conformal C (fun z => φ z ^ 2)).christoffel x ρ ν l *
              (conformal C (fun z => φ z ^ 2)).christoffel x l ρ σ)
    = ((∂_ ρ (fun y => C.christoffel y ρ ν σ) x
          - ∂_ ν (fun y => C.christoffel y ρ ρ σ) x)
        + ∑ l : Fin 1 ⊕ Fin d,
            (C.christoffel x ρ ρ l * C.christoffel x l ν σ
              - C.christoffel x ρ ν l * C.christoffel x l ρ σ))
      + (∂_ ρ (fun y => conformalShift C φ y ρ ν σ) x
          - ∂_ ν (fun y => conformalShift C φ y ρ ρ σ) x)
      + (∑ l : Fin 1 ⊕ Fin d,
          (C.christoffel x ρ ρ l * conformalShift C φ x l ν σ
            + conformalShift C φ x ρ ρ l * C.christoffel x l ν σ
            - C.christoffel x ρ ν l * conformalShift C φ x l ρ σ
            - conformalShift C φ x ρ ν l * C.christoffel x l ρ σ))
      + (∑ l : Fin 1 ⊕ Fin d,
          (conformalShift C φ x ρ ρ l * conformalShift C φ x l ν σ
            - conformalShift C φ x ρ ν l * conformalShift C φ x l ρ σ))
```

**`GeneralRelativity.Metrics.Conformal.ricciComp_conformal_sq_general`**, a lemma, [line 992](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L992).

> The Ricci tensor of `φ² g` is that of `g` plus the derivative, cross and quadratic parts of
> the conformal connection shift:
> `Ric\_\{σν}(φ² g) = Ric\_\{σν}(g) + ∑\_ρ (∂\_ρ S^ρ\_\{σν} - ∂\_ν S^ρ\_\{ρσ})
> + ∑\_\{ρl} (S^ρ\_\{ρl} S^l\_\{νσ} - S^ρ\_\{νl} S^l\_\{ρσ})` together with the terms linear in the shift.

```lean
lemma ricciComp_conformal_sq_general {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ a b, ContDiffAt ℝ 2 (fun y => C.gComp y a b) x)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) (σ ν : Fin 1 ⊕ Fin d) :
    (conformal C (fun y => φ y ^ 2)).ricciComp x σ ν =
      C.ricciComp x σ ν
        + (∑ ρ : Fin 1 ⊕ Fin d, (∂_ ρ (fun y => conformalShift C φ y ρ σ ν) x
            - ∂_ ν (fun y => conformalShift C φ y ρ ρ σ) x))
        + (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
            (C.christoffel x ρ ρ l * conformalShift C φ x l ν σ
              + conformalShift C φ x ρ ρ l * C.christoffel x l ν σ
              - C.christoffel x ρ ν l * conformalShift C φ x l ρ σ
              - conformalShift C φ x ρ ν l * C.christoffel x l ρ σ))
        + (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
            (conformalShift C φ x ρ ρ l * conformalShift C φ x l ν σ
              - conformalShift C φ x ρ ν l * conformalShift C φ x l ρ σ))
```

**`GeneralRelativity.Metrics.Conformal.ricciComp_conformal_sq_closed`**, a lemma, [line 1025](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L1025).

> The general conformal Ricci tensor: the Ricci components of `φ² g` in terms of the conformal
> factor, the metric, and the first and second derivatives of both.

```lean
lemma ricciComp_conformal_sq_closed {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ a b, ContDiffAt ℝ 2 (fun y => C.gComp y a b) x)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) (σ ν : Fin 1 ⊕ Fin d) :
    (conformal C (fun y => φ y ^ 2)).ricciComp x σ ν =
      C.ricciComp x σ ν
        + (((∂_ σ (fun y => ∂_ ν φ y) x * φ x - ∂_ ν φ x * ∂_ σ φ x) / φ x ^ 2
              - (d : ℝ) * ((∂_ ν (fun y => ∂_ σ φ y) x * φ x - ∂_ σ φ x * ∂_ ν φ x) / φ x ^ 2))
            - (∑ ρ : Fin 1 ⊕ Fin d, ∂_ ρ (fun y => C.gComp y σ ν) x *
                (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)))
            + (∑ ρ : Fin 1 ⊕ Fin d, ∂_ ν (fun y => C.gComp y ρ σ) x *
                (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)))
            - C.gComp x σ ν *
                ((∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
                    ∂_ ρ (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x))
                  + (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d, C.ginvComp x ρ l *
                      ((∂_ ρ (fun y => ∂_ l φ y) x * φ x - ∂_ l φ x * ∂_ ρ φ x) / φ x ^ 2)))
            + (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
                C.gComp x ρ σ * (∂_ ν (fun y => C.ginvComp y ρ l) x * (∂_ l φ x / φ x))))
        + (((d : ℝ) - 1) * (∑ l : Fin 1 ⊕ Fin d, (∂_ l φ x / φ x) * C.christoffel x l ν σ)
            - C.gComp x ν σ * (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
                C.christoffel x ρ ρ l * (∑ m : Fin 1 ⊕ Fin d,
                  C.ginvComp x l m * (∂_ m φ x / φ x)))
            + (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d, C.christoffel x ρ ν l *
                C.gComp x ρ σ * (∑ m : Fin 1 ⊕ Fin d,
                  C.ginvComp x l m * (∂_ m φ x / φ x)))
            + (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d, C.gComp x ν l *
                (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x)) *
                C.christoffel x l ρ σ))
        + (((d : ℝ) - 1) * (∂_ σ φ x / φ x) * (∂_ ν φ x / φ x)
            - ((d : ℝ) - 1) * C.gComp x σ ν * (∑ ρ : Fin 1 ⊕ Fin d, (∂_ ρ φ x / φ x) *
                (∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x))))
```

**`GeneralRelativity.Metrics.Conformal.sum_ginvComp_secondDeriv_div`**, a lemma, [line 1074](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L1074).

> The contraction of the inverse metric with the second derivative of `φ` over `φ`, split into
> its two parts: term by term `g^{ρl} (∂_ρ∂_l φ φ - ∂_l φ ∂_ρ φ) / φ²` is
> `g^{ρl} ∂_ρ∂_l φ / φ - g^{ρl} ∂_ρ φ ∂_l φ / φ²`, so the contraction is the d'Alembertian over `φ`
> minus the contracted gradient over `φ²`.

```lean
lemma sum_ginvComp_secondDeriv_div {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d, C.ginvComp x ρ l *
        ((∂_ ρ (fun y => ∂_ l φ y) x * φ x - ∂_ l φ x * ∂_ ρ φ x) / φ x ^ 2))
      = (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
          C.ginvComp x ρ l * ∂_ ρ (fun y => ∂_ l φ y) x) / φ x
        - (∑ ρ : Fin 1 ⊕ Fin d, ∑ l : Fin 1 ⊕ Fin d,
            C.ginvComp x ρ l * ∂_ ρ φ x * ∂_ l φ x) / φ x ^ 2
```

**`GeneralRelativity.Metrics.Conformal.sum_grad_mul_ginvGrad`**, a lemma, [line 1094](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L1094).

> The contracted gradient against itself: `∑_ρ ∂_ρ φ / φ (∑_m g^{ρm} ∂_m φ / φ)` is the
> contracted gradient over `φ²`, the inverse metric being symmetric.

```lean
lemma sum_grad_mul_ginvGrad {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) :
    (∑ ρ : Fin 1 ⊕ Fin d, ∂_ ρ φ x / φ x *
        ∑ m : Fin 1 ⊕ Fin d, C.ginvComp x ρ m * (∂_ m φ x / φ x))
      = (∑ μ : Fin 1 ⊕ Fin d, ∑ τ : Fin 1 ⊕ Fin d,
          C.ginvComp x μ τ * ∂_ μ φ x * ∂_ τ φ x) / φ x ^ 2
```

**`GeneralRelativity.Metrics.Conformal.ricciComp_conformal_sq_hessian_of_const`**, a lemma, [line 1118](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L1118).

> The Hessian form of the conformal Ricci tensor in `d + 1` dimensions, for a base metric that is
> constant near the point: the connection and the derivatives of the metric vanish, leaving the
> covariant Hessian, the d'Alembertian and the square of the gradient of `φ`, with the number
> `n = d + 1` of coordinates in the coefficients,
> `Ric\_\{σν}(φ² g) = Ric\_\{σν}(g) - (n - 2) ∇\_σ∇\_ν φ / φ + 2 (n - 2) ∂\_σ φ ∂\_ν φ / φ² - g\_\{σν} □φ / φ
> - (n - 3) g\_\{σν} |∂φ|² / φ²`. In four dimensions this is the classical
> `- 2 ∇_σ∇_ν φ / φ + 4 ∂_σ φ ∂_ν φ / φ² - g_{σν} □φ / φ - g_{σν} |∂φ|² / φ²`.

```lean
lemma ricciComp_conformal_sq_hessian_of_const {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hdom : C.domain ∈ nhds x) (hg : ∀ᶠ y in nhds x, C.g y = C.g x)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) (σ ν : Fin 1 ⊕ Fin d) :
    (conformal C (fun y => φ y ^ 2)).ricciComp x σ ν =
      C.ricciComp x σ ν
        - ((d : ℝ) - 1) * (C.covariantHessian φ x σ ν / φ x)
        + 2 * ((d : ℝ) - 1) * (∂_ σ φ x / φ x) * (∂_ ν φ x / φ x)
        - C.gComp x σ ν * (C.covariantDalembertian φ x / φ x)
        - ((d : ℝ) - 2) * C.gComp x σ ν *
            ((∑ μ : Fin 1 ⊕ Fin d, ∑ τ : Fin 1 ⊕ Fin d,
            C.ginvComp x μ τ * ∂_ μ φ x * ∂_ τ φ x) / φ x ^ 2)
```

**`GeneralRelativity.Metrics.Conformal.ricciScalar_term_conformal_sq`**, a lemma, [line 1167](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L1167).

> The summand of the trace of `φ² g` over a constant metric: the inverse conformal metric
> `φ^{-2} g^{σν}` times the Hessian form of the Ricci components is a sum of four terms, each a power
> of `φ` times `g^{σν}` contracted with a Hessian, a gradient product, the metric or the squared
> gradient.

```lean
lemma ricciScalar_term_conformal_sq {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hφ : φ x ≠ 0) (σ ν : Fin 1 ⊕ Fin d) :
    (φ x ^ 2)⁻¹ * C.ginvComp x σ ν *
        (0 - ((d : ℝ) - 1) * (C.covariantHessian φ x σ ν / φ x)
          + 2 * ((d : ℝ) - 1) * (∂_ σ φ x / φ x) * (∂_ ν φ x / φ x)
          - C.gComp x σ ν * (C.covariantDalembertian φ x / φ x)
          - ((d : ℝ) - 2) * C.gComp x σ ν *
              ((∑ μ : Fin 1 ⊕ Fin d, ∑ τ : Fin 1 ⊕ Fin d,
                C.ginvComp x μ τ * ∂_ μ φ x * ∂_ τ φ x) / φ x ^ 2))
      = - ((d : ℝ) - 1) / φ x ^ 3 * (C.ginvComp x σ ν * C.covariantHessian φ x σ ν)
        + 2 * ((d : ℝ) - 1) / φ x ^ 4 *
            (C.ginvComp x σ ν * (∂_ σ φ x * ∂_ ν φ x))
        - C.covariantDalembertian φ x / φ x ^ 3 *
            (C.ginvComp x σ ν * C.gComp x σ ν)
        - ((d : ℝ) - 2) / φ x ^ 4 * (C.ginvComp x σ ν * C.gComp x σ ν) *
            (∑ μ : Fin 1 ⊕ Fin d, ∑ τ : Fin 1 ⊕ Fin d,
              C.ginvComp x μ τ * ∂_ μ φ x * ∂_ τ φ x)
```

**`GeneralRelativity.Metrics.Conformal.ricciScalar_conformal_sq_of_const`**, a lemma, [line 1192](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L1192).

> The scalar curvature of `φ² g` in `d + 1` dimensions for a base metric that is constant near
> the point: tracing the Hessian form leaves `R(φ² g) = -2 d □φ / φ³ + d (3 - d) |∂φ|² / φ⁴`. The
> `d` in the coefficient of `□φ` is the trace of the identity, `1 + d` from the inverse metric less
> one from the Hessian, and the `|∂φ|²` terms combine to `d (3 - d)`, which vanishes exactly in four
> dimensions: at `d = 3` this is the Einstein–Fokker identity `R(φ² g) = -6 □φ / φ³`.

```lean
lemma ricciScalar_conformal_sq_of_const {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hdom : C.domain ∈ nhds x) (hg : ∀ᶠ y in nhds x, C.g y = C.g x)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) :
    (conformal C (fun y => φ y ^ 2)).ricciScalar x =
      - 2 * (d : ℝ) * C.covariantDalembertian φ x / φ x ^ 3
        + ((d : ℝ) * (3 - (d : ℝ))) *
            ((∑ μ : Fin 1 ⊕ Fin d, ∑ τ : Fin 1 ⊕ Fin d,
              C.ginvComp x μ τ * ∂_ μ φ x * ∂_ τ φ x) / φ x ^ 4)
```

**`GeneralRelativity.Metrics.Conformal.einsteinComp_conformal_sq_of_const`**, a lemma, [line 1249](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L1249).

> The Einstein tensor of `φ² g` in Hessian form in `d + 1` dimensions, for a base metric constant
> near the point: half the conformal Ricci scalar cancels most of the `g_{σν}` terms, leaving
> `G\_\{σν} = - (n - 2) ∇\_σ∇\_ν φ / φ + 2 (n - 2) ∂\_σ φ ∂\_ ν φ / φ² + (n - 2) g\_\{σν} □φ / φ
> + (n - 2)(n - 5) / 2 g\_\{σν} |∂φ|² / φ²` for `n = d + 1`.

```lean
lemma einsteinComp_conformal_sq_of_const {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hdom : C.domain ∈ nhds x) (hg : ∀ᶠ y in nhds x, C.g y = C.g x)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) (σ ν : Fin 1 ⊕ Fin d) :
    (conformal C (fun y => φ y ^ 2)).einsteinComp x σ ν =
      - ((d : ℝ) - 1) * (C.covariantHessian φ x σ ν / φ x)
        + 2 * ((d : ℝ) - 1) * (∂_ σ φ x / φ x) * (∂_ ν φ x / φ x)
        + ((d : ℝ) - 1) * (C.gComp x σ ν * (C.covariantDalembertian φ x / φ x))
        + (((d : ℝ) - 1) * ((d : ℝ) - 4) / 2) * C.gComp x σ ν *
            ((∑ μ : Fin 1 ⊕ Fin d, ∑ τ : Fin 1 ⊕ Fin d,
            C.ginvComp x μ τ * ∂_ μ φ x * ∂_ τ φ x) / φ x ^ 2)
```

## D. The conformally flat case from the constant-metric form

> The flat metric is constant, so the formulas of sections B and C — which ask only that the base
> metric be constant near the point — give the conformally flat case with no further computation. The
> only rewrites needed are the Ricci tensor of `η`, which vanishes, `□φ` written as the flat
> `minkowskiDalembertian`, and the covariant Hessian of the flat metric written as the second partial
> derivatives.

**`GeneralRelativity.Metrics.Conformal.ricciComp_minkowski_conformal_sq`**, a lemma, [line 1282](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L1282).

> The Ricci components of the conformally flat metric `φ² η`:
> `Ric_{σν} = -2 (φ ∂_σ∂_ν φ - 2 ∂_σ φ ∂_ν φ) / φ² - η_{σν} (φ □φ + η^{μτ}∂_μ φ ∂_τ φ) / φ²`. This
> is the constant-metric form with the flat metric, whose Ricci tensor vanishes and whose covariant
> Hessian is the matrix of second partial derivatives.

```lean
lemma ricciComp_minkowski_conformal_sq (φ : SpaceTime 3 → ℝ) (x : SpaceTime 3)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) (σ ν : Fin 1 ⊕ Fin 3) :
    (conformal (CoordinateMetric.minkowski 3) (fun z => φ z ^ 2)).ricciComp x σ ν =
      (-(2 : ℝ) * (φ x * ∂_ σ (fun y => ∂_ ν φ y) x - 2 * ∂_ σ φ x * ∂_ ν φ x)
        - (CoordinateMetric.minkowski 3).gComp x σ ν *
            (φ x * minkowskiDalembertian φ x
              + ∑ μ : Fin 1 ⊕ Fin 3, ∑ τ : Fin 1 ⊕ Fin 3,
                  (CoordinateMetric.minkowski 3).ginvComp x μ τ * ∂_ μ φ x * ∂_ τ φ x))
        / φ x ^ 2
```

**`GeneralRelativity.Metrics.Conformal.ricciComp_minkowski_conformal_sq_hessian`**, a lemma, [line 1308](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L1308).

> The Ricci components of `φ² η` in Hessian form, with the covariant Hessian `∇_σ∇_ν φ` of the
> conformal factor in place of its second partials: the flat case of
> `ricciComp_conformal_sq_hessian_of_const`.

```lean
lemma ricciComp_minkowski_conformal_sq_hessian (φ : SpaceTime 3 → ℝ) (x : SpaceTime 3)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) (σ ν : Fin 1 ⊕ Fin 3) :
    (conformal (CoordinateMetric.minkowski 3) (fun z => φ z ^ 2)).ricciComp x σ ν =
      -2 * ((CoordinateMetric.minkowski 3).covariantHessian φ x σ ν / φ x)
        + 4 * (∂_ σ φ x / φ x) * (∂_ ν φ x / φ x)
        - (CoordinateMetric.minkowski 3).gComp x σ ν * (minkowskiDalembertian φ x / φ x)
        - (CoordinateMetric.minkowski 3).gComp x σ ν *
            ((∑ μ : Fin 1 ⊕ Fin 3, ∑ τ : Fin 1 ⊕ Fin 3,
              (CoordinateMetric.minkowski 3).ginvComp x μ τ * ∂_ μ φ x * ∂_ τ φ x) / φ x ^ 2)
```

**`GeneralRelativity.Metrics.Conformal.ricciScalar_minkowski_conformal_sq`**, a lemma, [line 1332](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L1332).

> The Einstein–Fokker identity: the scalar curvature of `φ² η` is `R = -6 □φ / φ³`, the flat case
> of `ricciScalar_conformal_sq_of_const`, in which the coefficient `d (3 - d)` of the gradient term
> vanishes.

```lean
lemma ricciScalar_minkowski_conformal_sq (φ : SpaceTime 3 → ℝ) (x : SpaceTime 3)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) :
    (conformal (CoordinateMetric.minkowski 3) (fun z => φ z ^ 2)).ricciScalar x =
      -6 * minkowskiDalembertian φ x / φ x ^ 3
```

**`GeneralRelativity.Metrics.Conformal.einsteinComp_minkowski_conformal_sq`**, a lemma, [line 1348](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean#L1348).

> The Einstein tensor of `φ² η` in Hessian form, half the Ricci scalar cancelling most of the
> `η_{σν}` terms: the flat case of `einsteinComp_conformal_sq_of_const`.

```lean
lemma einsteinComp_minkowski_conformal_sq (φ : SpaceTime 3 → ℝ) (x : SpaceTime 3)
    (hφ : φ x ≠ 0) (hc2 : ContDiffAt ℝ 2 φ x) (σ ν : Fin 1 ⊕ Fin 3) :
    (conformal (CoordinateMetric.minkowski 3) (fun z => φ z ^ 2)).einsteinComp x σ ν =
      -2 * ((CoordinateMetric.minkowski 3).covariantHessian φ x σ ν / φ x)
        + 4 * (∂_ σ φ x / φ x) * (∂_ ν φ x / φ x)
        + 2 * ((CoordinateMetric.minkowski 3).gComp x σ ν * (minkowskiDalembertian φ x / φ x))
        - (CoordinateMetric.minkowski 3).gComp x σ ν *
            ((∑ μ : Fin 1 ⊕ Fin 3, ∑ τ : Fin 1 ⊕ Fin 3,
              (CoordinateMetric.minkowski 3).ginvComp x μ τ * ∂_ μ φ x * ∂_ τ φ x) / φ x ^ 2)
```

## Depends on

- [Einstein tensor of a coordinate metric](../part-01/coordinatemetric-einstein.md)
- [The Minkowski d'Alembertian of a scalar field](../part-01/coordinatemetric-minkowskidalembertian.md)
- [Conformal rescalings of a coordinate metric](metrics-conformal-basic.md)

## Proof depends on

- [Permutations and collapses of finite sums](../../../mathematics/part-02/formathlib/finset.md)
- [Christoffel symbols of a conformally rescaled metric](metrics-conformal-christoffel.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Ricci.lean)
