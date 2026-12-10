---
declaration: module
origin: cited
lean: SpaceTime.deriv_congr_nhds, SpaceTime.deriv_const_at, SpaceTime.deriv_add_at, SpaceTime.deriv_mul_at, SpaceTime.deriv_neg_at, SpaceTime.deriv_sum_at, SpaceTime.deriv_comp_coord, SpaceTime.deriv_apply_self
statement: formalized
proof: formalized
---

# Local spacetime partial derivatives

The module `PhyslibAlpha.SpaceAndTime.SpaceTime.Derivatives`, [PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean): 10 declarations, 10 with a docstring.

> Pointwise and neighborhood calculus rules for `SpaceTime.deriv` (`∂_ μ`) on `SpaceTime d`,
> including local Schwarz symmetry of mixed second partial derivatives for `C²` scalar fields.

## i. Overview

> On curved spacetime charts, metric fields are often regular only on an open coordinate domain
> rather than globally across all of `SpaceTime d`. This module supplies pointwise and neighborhood
> rules for `SpaceTime.deriv` (`∂_ μ`): local congruence on a neighborhood, vanishing on constants,
> linearity over addition and finite sums, the product rule, differentiability of first partial
> derivatives of `C²` fields, and local Schwarz symmetry `∂_ μ (∂_ ν f) = ∂_ ν (∂_ μ f)`.

## ii. Key results

> - `SpaceTime.deriv_congr_nhds` : agreement of partial derivatives for locally equal scalar fields.
> - `SpaceTime.deriv_const_at` : vanishing partial derivative of a constant scalar field.
> - `SpaceTime.deriv_add_at`, `SpaceTime.deriv_mul_at`, `SpaceTime.deriv_neg_at`,
>   `SpaceTime.deriv_sum_at` : pointwise sum, product, negation and finite-sum rules for
>   `SpaceTime.deriv`.
> - `SpaceTime.deriv_comp_coord`, `SpaceTime.deriv_apply_self` : the chain rule along a single
>   coordinate, and the Kronecker delta of a coordinate function.
> - `SpaceTime.deriv_differentiableAt` : differentiability of `∂_ μ f` for a locally `C²` field.
> - `SpaceTime.deriv_comm_at` : local Schwarz symmetry of mixed second partial derivatives.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 2, Sec. 2.2. [ref: wald\_1984\_general\_relativity]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 2, Manifolds
>   (https://arxiv.org/pdf/gr-qc/9712019#page=30). [ref: Carroll1997]

## A. Pointwise and neighborhood rules for spacetime derivatives

> Local algebraic, regularity, and symmetry properties of `SpaceTime.deriv` (`∂_ μ`) at a spacetime
> point.

**`SpaceTime.deriv_congr_nhds`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L65).

> Two scalar fields that agree in a neighborhood of a spacetime point have equal partial
> derivatives there.

```lean
lemma deriv_congr_nhds {d : ℕ} (μ : Fin 1 ⊕ Fin d) {f g : SpaceTime d → ℝ}
    {x : SpaceTime d} (hfg : f =ᶠ[nhds x] g) :
    ∂_ μ f x = ∂_ μ g x
```

**`SpaceTime.deriv_const_at`**, a lemma, [line 71](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L71).

> The spacetime partial derivative of a constant scalar field vanishes at every point.

```lean
lemma deriv_const_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) (c : ℝ) (x : SpaceTime d) :
    ∂_ μ (fun _ : SpaceTime d => c) x = 0
```

**`SpaceTime.deriv_add_at`**, a lemma, [line 76](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L76).

> Pointwise additivity of `SpaceTime.deriv` for differentiable scalar fields.

```lean
lemma deriv_add_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) {f g : SpaceTime d → ℝ} {x : SpaceTime d}
    (hf : DifferentiableAt ℝ f x) (hg : DifferentiableAt ℝ g x) :
    ∂_ μ (fun y => f y + g y) x = ∂_ μ f x + ∂_ μ g x
```

**`SpaceTime.deriv_mul_at`**, a lemma, [line 82](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L82).

> Pointwise Leibniz product rule for `SpaceTime.deriv` on differentiable scalar fields.

```lean
lemma deriv_mul_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) {f g : SpaceTime d → ℝ} {x : SpaceTime d}
    (hf : DifferentiableAt ℝ f x) (hg : DifferentiableAt ℝ g x) :
    ∂_ μ (fun y => f y * g y) x = ∂_ μ f x * g x + f x * ∂_ μ g x
```

**`SpaceTime.deriv_neg_at`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L89).

> Pointwise negation rule for `SpaceTime.deriv` on scalar fields.

```lean
lemma deriv_neg_at {d : ℕ} (μ : Fin 1 ⊕ Fin d) (f : SpaceTime d → ℝ) (x : SpaceTime d) :
    ∂_ μ (fun y => -f y) x = -∂_ μ f x
```

**`SpaceTime.deriv_sum_at`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L97).

> Pointwise linearity of `SpaceTime.deriv` over finite sums of differentiable scalar fields.

```lean
lemma deriv_sum_at {d : ℕ} {ι : Type*} [Fintype ι] (μ : Fin 1 ⊕ Fin d)
    (F : ι → SpaceTime d → ℝ) {x : SpaceTime d}
    (hF : ∀ i, DifferentiableAt ℝ (F i) x) :
    ∂_ μ (fun y => ∑ i, F i y) x = ∑ i, ∂_ μ (F i) x
```

**`SpaceTime.deriv_comp_coord`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L105).

> Chain rule along a single coordinate: if `φ` has derivative `φ'` at `x ν`, then
> `∂_μ (φ ∘ x_ν)` is `φ'` for `μ = ν` and vanishes otherwise.

```lean
lemma deriv_comp_coord {d : ℕ} (φ : ℝ → ℝ) (φ' : ℝ) (ν : Fin 1 ⊕ Fin d) (x : SpaceTime d)
    (hφ : HasDerivAt φ φ' (x ν)) (μ : Fin 1 ⊕ Fin d) :
    ∂_ μ (fun y : SpaceTime d => φ (y ν)) x = φ' * (if μ = ν then 1 else 0)
```

**`SpaceTime.deriv_apply_self`**, a lemma, [line 121](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L121).

> A coordinate function differentiates to the Kronecker delta in its own slot.

```lean
lemma deriv_apply_self {d : ℕ} (ν μ : Fin 1 ⊕ Fin d) (x : SpaceTime d) :
    ∂_ μ (fun y : SpaceTime d => y ν) x = if μ = ν then 1 else 0
```

**`SpaceTime.deriv_differentiableAt`**, a lemma, [line 128](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L128).

> A scalar field that is `C²` at a spacetime point has differentiable first partial derivatives
> there.

```lean
lemma deriv_differentiableAt {d : ℕ} (μ : Fin 1 ⊕ Fin d) {f : SpaceTime d → ℝ}
    {x : SpaceTime d} (hf : ContDiffAt ℝ 2 f x) :
    DifferentiableAt ℝ (∂_ μ f) x
```

**`SpaceTime.deriv_comm_at`**, a lemma, [line 136](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean#L136).

> Local Schwarz symmetry of mixed second spacetime partial derivatives for a locally `C²` scalar
> field: `∂_μ ∂_ν f = ∂_ν ∂_μ f`.

```lean
lemma deriv_comm_at {d : ℕ} (μ ν : Fin 1 ⊕ Fin d) {f : SpaceTime d → ℝ}
    {x : SpaceTime d} (hf : ContDiffAt ℝ 2 f x) :
    ∂_ μ (∂_ ν f) x = ∂_ ν (∂_ μ f) x
```

## Depends on

- [Derivatives on SpaceTime](../../../physlib/spaceandtime/spacetime/derivatives.md)

## Sources

- [PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/SpaceAndTime/SpaceTime/Derivatives.lean)
