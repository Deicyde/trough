---
declaration: module
origin: cited
lean: SpaceTime.deriv_congr_nhds, SpaceTime.deriv_const_at, SpaceTime.deriv_add_at, SpaceTime.deriv_mul_at, SpaceTime.deriv_const_mul_at, SpaceTime.deriv_neg_at, SpaceTime.deriv_sum_at, SpaceTime.deriv_comp_coord
statement: formalized
proof: formalized
---

# Local spacetime partial derivatives

The module `PhyslibAlpha.SpaceAndTime.SpaceTime.Derivatives`, [PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean): 19 declarations, 19 with a docstring.

> Pointwise and neighborhood calculus rules for `SpaceTime.deriv` (`∂_ μ`) on `SpaceTime d`,
> including local Schwarz symmetry of mixed second partial derivatives for `C²` scalar fields.

## i. Overview

> On curved spacetime charts, metric fields are often regular only on an open coordinate domain
> rather than globally across all of `SpaceTime d`. This module supplies pointwise and neighborhood
> rules for `SpaceTime.deriv` (`∂_ μ`): local congruence on a neighborhood, vanishing on constants,
> linearity over addition and finite sums, the product rule, differentiability of first partial
> derivatives of `C²` fields, and local Schwarz symmetry `∂_ μ (∂_ ν f) = ∂_ ν (∂_ μ f)`. Section B
> records the same facts for the coordinate functions themselves, which are the evaluation
> functionals of `SpaceTime d` and so carry their own smoothness.

## ii. Key results

> - `SpaceTime.deriv_congr_nhds` : agreement of partial derivatives for locally equal scalar fields.
> - `SpaceTime.deriv_const_at` : vanishing partial derivative of a constant scalar field.
> - `SpaceTime.deriv_add_at`, `SpaceTime.deriv_mul_at`, `SpaceTime.deriv_const_mul_at`,
>   `SpaceTime.deriv_neg_at`, `SpaceTime.deriv_sum_at` : pointwise sum, product, constant-multiple,
>   negation and finite-sum rules for `SpaceTime.deriv`.
> - `SpaceTime.deriv_deriv_add_at` : the same sum rule one derivative higher, for `C²` fields.
> - `SpaceTime.deriv_comp_coord`, `SpaceTime.deriv_apply_self` : the chain rule along a single
>   coordinate, and the Kronecker delta of a coordinate function.
> - `SpaceTime.deriv_comp_coord_pair` : the two-coordinate chain rule.
> - `SpaceTime.deriv_sub_at`, `SpaceTime.deriv_const_mul_at` : the pointwise difference rule and
>   scaling by a constant.
> - `SpaceTime.deriv_inv_at`, `SpaceTime.deriv_div_at` : the pointwise inverse and quotient rules.
> - `SpaceTime.deriv_differentiableAt` : differentiability of `∂_ μ f` for a locally `C²` field.
> - `SpaceTime.deriv_comm_at` : local Schwarz symmetry of mixed second partial derivatives.
> - `SpaceTime.differentiableAt_coord`, `SpaceTime.contDiff_coord`, `SpaceTime.contDiffAt_coord` :
>   every coordinate of a spacetime is differentiable everywhere and smooth to every order.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 2, Sec. 2.2. [ref: wald\_1984\_general\_relativity]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 2, Manifolds
>   (https://arxiv.org/pdf/gr-qc/9712019#page=30). [ref: Carroll1997]

## A. Pointwise and neighborhood rules for spacetime derivatives

> Local algebraic, regularity, and symmetry properties of `SpaceTime.deriv` (`∂_ μ`) at a spacetime
> point.

**`SpaceTime.deriv_congr_nhds`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L75).

> Two scalar fields that agree in a neighborhood of a spacetime point have equal partial
> derivatives there.

```lean
lemma deriv_congr_nhds {d : ℕ} (μ : Fin 1 ⊕ Fin d) {f g : SpaceTime d → ℝ}
    {x : SpaceTime d} (hfg : f =ᶠ[nhds x] g) :
    ∂_ μ f x = ∂_ μ g x
```

**`SpaceTime.deriv_const_at`**, a lemma, [line 81](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L81).

> The spacetime partial derivative of a constant scalar field vanishes at every point.

```lean
lemma deriv_const_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) (c : ℝ) (x : SpaceTime d) :
    ∂_ μ (fun _ : SpaceTime d => c) x = 0
```

**`SpaceTime.deriv_add_at`**, a lemma, [line 86](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L86).

> Pointwise additivity of `SpaceTime.deriv` for differentiable scalar fields.

```lean
lemma deriv_add_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) {f g : SpaceTime d → ℝ} {x : SpaceTime d}
    (hf : DifferentiableAt ℝ f x) (hg : DifferentiableAt ℝ g x) :
    ∂_ μ (fun y => f y + g y) x = ∂_ μ f x + ∂_ μ g x
```

**`SpaceTime.deriv_mul_at`**, a lemma, [line 92](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L92).

> Pointwise Leibniz product rule for `SpaceTime.deriv` on differentiable scalar fields.

```lean
lemma deriv_mul_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) {f g : SpaceTime d → ℝ} {x : SpaceTime d}
    (hf : DifferentiableAt ℝ f x) (hg : DifferentiableAt ℝ g x) :
    ∂_ μ (fun y => f y * g y) x = ∂_ μ f x * g x + f x * ∂_ μ g x
```

**`SpaceTime.deriv_const_mul_at`**, a lemma, [line 99](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L99).

> Pointwise constant-multiple rule for `SpaceTime.deriv` on scalar fields.

```lean
lemma deriv_const_mul_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) (c : ℝ) {f : SpaceTime d → ℝ}
    {x : SpaceTime d} (hf : DifferentiableAt ℝ f x) :
    ∂_ μ (fun y => c * f y) x = c * ∂_ μ f x
```

**`SpaceTime.deriv_neg_at`**, a lemma, [line 108](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L108).

> Pointwise negation rule for `SpaceTime.deriv` on scalar fields.

```lean
lemma deriv_neg_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) (f : SpaceTime d → ℝ) (x : SpaceTime d) :
    ∂_ μ (fun y => -f y) x = -∂_ μ f x
```

**`SpaceTime.deriv_sum_at`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L116).

> Pointwise linearity of `SpaceTime.deriv` over finite sums of differentiable scalar fields.

```lean
lemma deriv_sum_at {d : ℕ} {ι : Type*} [Fintype ι] (μ : Fin 1 ⊕ Fin d)
    (F : ι → SpaceTime d → ℝ) {x : SpaceTime d}
    (hF : ∀ i, DifferentiableAt ℝ (F i) x) :
    ∂_ μ (fun y => ∑ i, F i y) x = ∑ i, ∂_ μ (F i) x
```

**`SpaceTime.deriv_comp_coord`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L124).

> Chain rule along a single coordinate: if `φ` has derivative `φ'` at `x ν`, then
> `∂_μ (φ ∘ x_ν)` is `φ'` for `μ = ν` and vanishes otherwise.

```lean
lemma deriv_comp_coord {d : ℕ} (φ : ℝ → ℝ) (φ' : ℝ) (ν : Fin 1 ⊕ Fin d) (x : SpaceTime d)
    (hφ : HasDerivAt φ φ' (x ν)) (μ : Fin 1 ⊕ Fin d) :
    ∂_ μ (fun y : SpaceTime d => φ (y ν)) x = φ' * (if μ = ν then 1 else 0)
```

**`SpaceTime.deriv_apply_self`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L140).

> A coordinate function differentiates to the Kronecker delta in its own slot.

```lean
lemma deriv_apply_self {d : ℕ} (ν μ : Fin 1 ⊕ Fin d) (x : SpaceTime d) :
    ∂_ μ (fun y : SpaceTime d => y ν) x = if μ = ν then 1 else 0
```

**`SpaceTime.deriv_comp_coord_pair`**, a lemma, [line 148](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L148).

> Two-coordinate chain rule: a scalar field that depends on two chart coordinates has partial
> derivative the sum of its two one-variable partial derivatives, each supported on the direction of
> the coordinate it differentiates.

```lean
lemma deriv_comp_coord_pair {d : ℕ} (F : ℝ → ℝ → ℝ) (ν ν' : Fin 1 ⊕ Fin d) (x : SpaceTime d)
    (hνν' : ν ≠ ν')
    (hf : DifferentiableAt ℝ (fun y : SpaceTime d => F (y ν) (y ν')) x)
    (μ : Fin 1 ⊕ Fin d) :
    ∂_ μ (fun y : SpaceTime d => F (y ν) (y ν')) x =
      (if μ = ν then _root_.deriv (fun s : ℝ => F s (x ν')) (x ν) else 0) +
        (if μ = ν' then _root_.deriv (fun t : ℝ => F (x ν) t) (x ν') else 0)
```

**`SpaceTime.deriv_differentiableAt`**, a lemma, [line 225](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L225).

> A scalar field that is `C²` at a spacetime point has differentiable first partial derivatives
> there.

```lean
lemma deriv_differentiableAt {d : ℕ} (μ : Fin 1 ⊕ Fin d) {f : SpaceTime d → ℝ}
    {x : SpaceTime d} (hf : ContDiffAt ℝ 2 f x) :
    DifferentiableAt ℝ (∂_ μ f) x
```

**`SpaceTime.deriv_deriv_add_at`**, a lemma, [line 233](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L233).

> Adding two `C²` scalar fields commutes with a repeated partial derivative, `∂_μ ∂_μ (f + g)`,
> where the inner sum only holds on a neighbourhood of the point.

```lean
lemma deriv_deriv_add_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) {f g : SpaceTime d → ℝ} {x : SpaceTime d}
    (hf : ContDiffAt ℝ 2 f x) (hg : ContDiffAt ℝ 2 g x) :
    ∂_ μ (∂_ μ (fun y => f y + g y)) x = ∂_ μ (∂_ μ f) x + ∂_ μ (∂_ μ g) x
```

**`SpaceTime.deriv_comm_at`**, a lemma, [line 246](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L246).

> Local Schwarz symmetry of mixed second spacetime partial derivatives for a locally `C²` scalar
> field: `∂_μ ∂_ν f = ∂_ν ∂_μ f`.

```lean
lemma deriv_comm_at {d : ℕ} (μ ν : Fin 1 ⊕ Fin d) {f : SpaceTime d → ℝ}
    {x : SpaceTime d} (hf : ContDiffAt ℝ 2 f x) :
    ∂_ μ (∂_ ν f) x = ∂_ ν (∂_ μ f) x
```

**`SpaceTime.deriv_sub_at`**, a lemma, [line 261](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L261).

> Pointwise difference rule for `SpaceTime.deriv` on differentiable scalar fields.

```lean
lemma deriv_sub_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) {f g : SpaceTime d → ℝ} {x : SpaceTime d}
    (hf : DifferentiableAt ℝ f x) (hg : DifferentiableAt ℝ g x) :
    ∂_ μ (fun y => f y - g y) x = ∂_ μ f x - ∂_ μ g x
```

**`SpaceTime.deriv_inv_at`**, a lemma, [line 272](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L272).

> Pointwise inverse rule for `SpaceTime.deriv`: the derivative of `φ⁻¹` is `-∂φ · (φ⁻¹)²`,
> obtained by differentiating the identity `φ · φ⁻¹ = 1`.

```lean
lemma deriv_inv_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) {φ : SpaceTime d → ℝ} {x : SpaceTime d}
    (hφD : DifferentiableAt ℝ φ x) (hφ : φ x ≠ 0) :
    ∂_ μ (fun y => (φ y)⁻¹) x = -∂_ μ φ x * (φ x)⁻¹ * (φ x)⁻¹
```

**`SpaceTime.deriv_div_at`**, a lemma, [line 288](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L288).

> Pointwise quotient rule for `SpaceTime.deriv`:
> `∂_ μ (f / g) = (∂_ μ f · g - f · ∂_ μ g) / g²` for a nonvanishing denominator.

```lean
lemma deriv_div_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) {f g : SpaceTime d → ℝ} {x : SpaceTime d}
    (hf : DifferentiableAt ℝ f x) (hg : DifferentiableAt ℝ g x) (hgx : g x ≠ 0) :
    ∂_ μ (fun y => f y / g y) x = (∂_ μ f x * g x - f x * ∂_ μ g x) / g x ^ 2
```

## B. The coordinates of a spacetime as smooth functions

> A coordinate is the evaluation functional of the module `SpaceTime d`, which is a continuous linear
> map, so its differentiability and its smoothness need no chart and no hypothesis. A chart that
> reads its profile and its scales through a coordinate obtains these statements by unfolding its own
> coordinate definition, which is such an evaluation by definition.

**`SpaceTime.differentiableAt_coord`**, a lemma, [line 314](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L314).

> Every coordinate of a spacetime is differentiable everywhere.

```lean
lemma differentiableAt_coord {d : ℕ} (ν : Fin 1 ⊕ Fin d) (x : SpaceTime d) :
    DifferentiableAt ℝ (fun y : SpaceTime d => y ν) x
```

**`SpaceTime.contDiff_coord`**, a lemma, [line 319](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L319).

> Every coordinate of a spacetime is smooth to every order.

```lean
lemma contDiff_coord {d : ℕ} (ν : Fin 1 ⊕ Fin d) (n : ℕ) :
    ContDiff ℝ n (fun y : SpaceTime d => y ν)
```

**`SpaceTime.contDiffAt_coord`**, a lemma, [line 324](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L324).

> Every coordinate of a spacetime is smooth to every order at every point.

```lean
lemma contDiffAt_coord {d : ℕ} (ν : Fin 1 ⊕ Fin d) (n : ℕ) (x : SpaceTime d) :
    ContDiffAt ℝ n (fun y : SpaceTime d => y ν) x
```

## Depends on

- [Derivatives on SpaceTime](../../../physlib/spaceandtime/spacetime/derivatives.md)

## Sources

- [PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean)
