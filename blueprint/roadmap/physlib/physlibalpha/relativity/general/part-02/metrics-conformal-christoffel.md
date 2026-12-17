---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Conformal.conformalChristoffelCorrection, GeneralRelativity.Metrics.Conformal.christoffel_conformal, GeneralRelativity.Metrics.Conformal.sum_ginv_mul_gComp, GeneralRelativity.Metrics.Conformal.deriv_sq, GeneralRelativity.Metrics.Conformal.correction_sq, GeneralRelativity.Metrics.Conformal.christoffel_conformal_sq, GeneralRelativity.Metrics.Conformal.christoffel_conformal_sq_of_const, GeneralRelativity.Metrics.Conformal.deriv_partial_div
statement: formalized
proof: formalized
---

# Christoffel symbols of a conformally rescaled metric

The module `PhyslibAlpha.Relativity.General.Metrics.Conformal.Christoffel`, [PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean): 9 declarations, 9 with a docstring; 1 private, not shown.

> The Levi-Civita connection of `g̃ = f g` in terms of the connection of `g` and the derivatives of
> the conformal factor

## i. Overview

> The Levi-Civita connection is not a conformal invariant: rescaling `g̃ = f g` changes the
> Christoffel symbols by terms built from `∂_μ f / f`. Differentiating the rescaled components
> `g̃_{μν} = f g_{μν}` with the Leibniz rule splits the Christoffel symbols of `g̃` into those of `g`
> plus a correction in which the conformal factor appears exactly once, and in which the inverse
> metric contracts the derivatives of that factor. For `f = φ²` this is the classical conformal
> connection formula `Γ̃^k\_\{ij} = Γ^k\_\{ij} + δ^k\_i ∂\_j φ / φ + δ^k\_j ∂\_i φ / φ - g\_\{ij} g^\{kl}
> ∂\_l φ / φ` of a conformally flat metric, the connection used in Nordström's theory.

## ii. Key results

> - `christoffel_conformal` : the Christoffel symbols of `f g` as those of `g` plus a correction
>   linear in `∂_μ f / f`
> - `christoffel_conformal_sq` : the classical formula
>   `Γ̃^k_{ij} = Γ^k_{ij} + δ^k_i ∂_j φ / φ + δ^k_j ∂_i φ / φ - g_{ij} g^{kl} ∂_l φ / φ` for `φ² g`
> - `christoffel_conformal_sq_of_const` : the same formula over a base metric constant near the point,
>   where the connection of `g` drops out

## iv. References

> * R. M. Wald, *General Relativity* (1984), App. D, the conformal transformation of the connection
>   `Γ̃^k_{ij}`. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 13.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3
>   (https://arxiv.org/pdf/gr-qc/9712019#page=66). [ref: Carroll1997]

## A. The conformal connection

> Rescaling the metric by a scalar factor rescales the derivatives of its components, and the
> Leibniz rule separates the contribution of the original metric from that of the factor.

### A.1. The correction term

> The correction to the Christoffel symbols is the inverse metric contracted against the derivatives
> of the conformal factor with the indices shifted by the metric.

**`GeneralRelativity.Metrics.Conformal.conformalChristoffelCorrection`**, a def, [line 84](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean#L84).

> The correction to the Christoffel symbols produced by the conformal factor `f`: the inverse
> metric `g^{kl}` contracted against `∂_i f g_{jl} + ∂_j f g_{il} - ∂_l f g_{ij}`, divided by `2 f`.
> This is the conformal connection term of `g̃ = f g`.

```lean
noncomputable def conformalChristoffelCorrection {d : ℕ} (C : CoordinateMetric d)
    (f : SpaceTime d → ℝ) (x : SpaceTime d) (k i j : Fin 1 ⊕ Fin d) : ℝ
```

### A.2. The Christoffel symbols of a conformally rescaled metric

> The connection of `f g` is the connection of `g` plus the correction, and the two terms come from
> differentiating the product `f g_{μν}`.

**`GeneralRelativity.Metrics.Conformal.christoffel_conformal`**, a lemma, [line 110](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean#L110).

> The Christoffel symbols of a conformally rescaled metric `g̃ = f g` are those of `g` plus the
> conformal correction, which is linear in the derivatives of the conformal factor.

```lean
lemma christoffel_conformal {d : ℕ} (C : CoordinateMetric d) (f : SpaceTime d → ℝ)
    (x : SpaceTime d) (hf : f x ≠ 0) (hfD : DifferentiableAt ℝ f x)
    (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x) (k i j : Fin 1 ⊕ Fin d) :
    (conformal C f).christoffel x k i j =
      C.christoffel x k i j + conformalChristoffelCorrection C f x k i j
```

**`GeneralRelativity.Metrics.Conformal.sum_ginv_mul_gComp`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean#L147).

> Contracting the inverse metric against a covariant row of the metric gives the Kronecker delta:
> `∑ l, g^{μl} g_{νl} = δ^μ_ν` on the regular domain.

```lean
lemma sum_ginv_mul_gComp {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hx : x ∈ C.domain) (μ ν : Fin 1 ⊕ Fin d) :
    (∑ l : Fin 1 ⊕ Fin d, C.ginvComp x μ l * C.gComp x ν l) =
      if μ = ν then 1 else 0
```

**`GeneralRelativity.Metrics.Conformal.deriv_sq`**, a lemma, [line 159](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean#L159).

> Derivative of a squared scalar field: `∂_a (φ ^ 2) = 2 φ ∂_a φ`.

```lean
lemma deriv_sq {d : ℕ} (φ : SpaceTime d → ℝ) (x : SpaceTime d) (hφD : DifferentiableAt ℝ φ x)
    (a : Fin 1 ⊕ Fin d) :
    ∂_ a (fun y => φ y ^ 2) x = 2 * φ x * ∂_ a φ x
```

**`GeneralRelativity.Metrics.Conformal.correction_sq`**, a lemma, [line 167](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean#L167).

> The conformal correction of `g̃ = φ² g` written with the factor pulled out of the sum.

```lean
lemma correction_sq {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (hφ : φ x ≠ 0) (hφD : DifferentiableAt ℝ φ x) (k i j : Fin 1 ⊕ Fin d) :
    conformalChristoffelCorrection C (fun y => φ y ^ 2) x k i j =
      (φ x)⁻¹ *
        ∑ l : Fin 1 ⊕ Fin d, C.ginvComp x k l *
          (∂_ i φ x * C.gComp x j l + ∂_ j φ x * C.gComp x i l - ∂_ l φ x * C.gComp x i j)
```

**`GeneralRelativity.Metrics.Conformal.christoffel_conformal_sq`**, a lemma, [line 191](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean#L191).

> The classical conformal connection formula: the Christoffel symbols of `g̃ = φ² g` are those of
> `g` plus the derivatives of the conformal factor,
> `Γ̃^k_{ij} = Γ^k_{ij} + δ^k_i ∂_j φ / φ + δ^k_j ∂_i φ / φ - g_{ij} g^{kl} ∂_l φ / φ`.

```lean
lemma christoffel_conformal_sq {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) (hφ : φ x ≠ 0) (hφD : DifferentiableAt ℝ φ x)
    (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x) (k i j : Fin 1 ⊕ Fin d) :
    (conformal C (fun y => φ y ^ 2)).christoffel x k i j =
      C.christoffel x k i j + (if k = j then ∂_ i φ x / φ x else 0)
        + (if k = i then ∂_ j φ x / φ x else 0)
        - C.gComp x i j * (∑ l : Fin 1 ⊕ Fin d, C.ginvComp x k l * (∂_ l φ x / φ x))
```

**`GeneralRelativity.Metrics.Conformal.christoffel_conformal_sq_of_const`**, a lemma, [line 227](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean#L227).

> The conformal Christoffel symbols of `φ² g` over a base metric that is constant near `x`, so
> that the base connection vanishes: `Γ̃^k\_\{ij} = δ^k\_j ∂\_i φ / φ + δ^k\_i ∂\_ j φ / φ
> - g\_\{ij} g^\{kl} ∂\_l φ / φ`.

```lean
lemma christoffel_conformal_sq_of_const {d : ℕ} (C : CoordinateMetric d) (φ : SpaceTime d → ℝ)
    (x : SpaceTime d) (hx : x ∈ C.domain) (hφ : φ x ≠ 0) (hφD : DifferentiableAt ℝ φ x)
    (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x)
    (hconst : ∀ᶠ y in nhds x, C.g y = C.g x) (k i j : Fin 1 ⊕ Fin d) :
    (conformal C (fun y => φ y ^ 2)).christoffel x k i j =
      (if k = j then ∂_ i φ x / φ x else 0) + (if k = i then ∂_ j φ x / φ x else 0)
        - C.gComp x i j * (∑ l : Fin 1 ⊕ Fin d, C.ginvComp x k l * (∂_ l φ x / φ x))
```

**`GeneralRelativity.Metrics.Conformal.deriv_partial_div`**, a lemma, [line 239](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean#L239).

> Derivative of a partial derivative of the conformal factor divided by the factor itself,
> `∂_ μ (∂_ a φ / φ)`, the elementary piece of the derivative of the conformal connection.

```lean
lemma deriv_partial_div {d : ℕ} (μ a : Fin 1 ⊕ Fin d) (φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (hφ : φ x ≠ 0) (h2 : DifferentiableAt ℝ (fun y => ∂_ a φ y) x)
    (hφD : DifferentiableAt ℝ φ x) :
    ∂_ μ (fun y => ∂_ a φ y / φ y) x =
      (∂_ μ (fun y => ∂_ a φ y) x * φ x - ∂_ a φ x * ∂_ μ φ x) / φ x ^ 2
```

**`GeneralRelativity.Metrics.Conformal.deriv_ite_zero`**, a lemma, [line 247](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean#L247).

> Derivative of a function that vanishes unless a fixed proposition holds.

```lean
lemma deriv_ite_zero {d : ℕ} (μ : Fin 1 ⊕ Fin d) (P : Prop) [Decidable P]
    {g : SpaceTime d → ℝ} {x : SpaceTime d} :
    ∂_ μ (fun y => if P then g y else 0) x = if P then ∂_ μ g x else 0
```

## Depends on

- [Coordinate Christoffel symbols](../part-01/coordinatemetric-christoffel.md)
- [Conformal rescalings of a coordinate metric](metrics-conformal-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Conformal/Christoffel.lean)
