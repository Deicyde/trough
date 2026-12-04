---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateCurvature.coordDeriv, GeneralRelativity.CoordinateCurvature.coordDeriv_eq_deriv_update, GeneralRelativity.CoordinateCurvature.coordDeriv_of_hasDerivAt, GeneralRelativity.CoordinateCurvature.coordDeriv_const_slice, GeneralRelativity.CoordinateCurvature.coordDeriv_const, GeneralRelativity.CoordinateCurvature.coordDeriv_congr, GeneralRelativity.CoordinateCurvature.coordDeriv_eq_of_slice_eq, GeneralRelativity.CoordinateCurvature.coordDeriv_congr_nhds
statement: formalized
proof: formalized
---

# Coordinate partial derivatives

The module `PhyslibAlpha.Mathematics.Calculus.CoordDeriv`, [PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean): 22 declarations, 22 with a docstring.

> Coordinate-axis partial derivatives `coordDeriv μ f x` on `Fin n → ℝ`, with algebraic and
> regularity API and Schwarz mixed-derivative symmetry.

## i. Overview

> On a coordinate chart `Fin n → ℝ`, `CoordinateCurvature.coordDeriv μ f x` is Mathlib's line
> derivative `lineDeriv ℝ f x (Pi.single μ 1)`: the derivative of the single-variable slice
> `s ↦ f (Function.update x μ s)` at `x μ`. This module supplies the slice form of that derivative,
> linearity, the quotient rule, neighbourhood congruence, `C³ → C²` regularity of coordinate
> derivatives and Schwarz symmetry.

## ii. Key results

> - `CoordinateCurvature.coordDeriv` : coordinate partial derivative `∂_μ f(x)`, Mathlib's line
>   derivative along the coordinate direction `Pi.single μ 1`.
> - `CoordinateCurvature.coordDeriv_eq_deriv_update` : the coordinate derivative as the derivative
>   of the single-variable slice.
> - `CoordinateCurvature.coordDeriv_eq_fderiv` : directional Fréchet-derivative form.
> - `CoordinateCurvature.coordDeriv_congr_nhds` : agreement on a neighbourhood.
> - `CoordinateCurvature.coordDeriv_comm` : Schwarz mixed-derivative symmetry.
> - `CoordinateCurvature.contDiffAt_coordDeriv` : a `C³` field has `C²` coordinate derivatives.
> - `CoordinateCurvature.coordDeriv_differentiableAt` : a `C²` field has differentiable coordinate
>   derivatives.
> - `CoordinateCurvature.hasDerivAt_sin_sq` : the derivative of the trigonometric slice
>   `t ↦ sin² t`.
> - `CoordinateCurvature.coordDeriv_add`, `CoordinateCurvature.coordDeriv_mul`,
>   `CoordinateCurvature.coordDeriv_div`, `CoordinateCurvature.coordDeriv_neg` : the
>   algebraic rules.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3 (Sec. 3.1). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 8 & Ch. 13.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 3 (Sec. 3.1)
>   (https://arxiv.org/pdf/gr-qc/9712019#page=57). [ref: Carroll1997]

## A. Coordinate partial derivatives and derivative API

> Coordinate partial derivatives along basis axes `μ : Fin n` evaluate directional derivatives
> `∂_μ f(x)` and preserve `C³ → C²` regularity and mixed-derivative symmetry.

**`GeneralRelativity.CoordinateCurvature.coordDeriv`**, a def, [line 82](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L82).

> The partial derivative of a scalar field along a coordinate axis: Mathlib's line derivative
> along the coordinate direction `Pi.single μ 1`, i.e. the derivative of the single-variable slice
> `s ↦ f (Function.update x μ s)` at `x μ`.

```lean
noncomputable def coordDeriv {n : ℕ} (μ : Fin n) (f : (Fin n → ℝ) → ℝ) (x : Fin n → ℝ) : ℝ
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_eq_deriv_update`**, a lemma, [line 87](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L87).

> The coordinate derivative is the derivative of the single-variable slice
> `s ↦ f (Function.update x μ s)` at `x μ`.

```lean
lemma coordDeriv_eq_deriv_update {n : ℕ} (μ : Fin n) (f : (Fin n → ℝ) → ℝ) (x : Fin n → ℝ) :
    coordDeriv μ f x = deriv (fun s : ℝ => f (Function.update x μ s)) (x μ)
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_of_hasDerivAt`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L101).

> If the coordinate slice `s ↦ f (Function.update x μ s)` has derivative `d` at `x μ`, then
> `coordDeriv μ f x = d`.

```lean
lemma coordDeriv_of_hasDerivAt {n : ℕ} (μ : Fin n) {f : (Fin n → ℝ) → ℝ} {x : Fin n → ℝ} {d : ℝ}
    (h : HasDerivAt (fun s => f (Function.update x μ s)) d (x μ)) :
    coordDeriv μ f x = d
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_const_slice`**, a lemma, [line 108](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L108).

> If the coordinate slice `s ↦ f (Function.update x μ s)` is constant, then `coordDeriv μ f x`
> vanishes.

```lean
lemma coordDeriv_const_slice {n : ℕ} (μ : Fin n) {f : (Fin n → ℝ) → ℝ} {x : Fin n → ℝ} (c : ℝ)
    (h : ∀ s, f (Function.update x μ s) = c) :
    coordDeriv μ f x = 0
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_const`**, a lemma, [line 115](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L115).

> The coordinate partial derivative of a constant field vanishes.

```lean
lemma coordDeriv_const {n : ℕ} (μ : Fin n) (c : ℝ) (x : Fin n → ℝ) :
    coordDeriv μ (fun _ => c) x = 0
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_congr`**, a lemma, [line 121](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L121).

> `coordDeriv` depends only on the pointwise values of the field.

```lean
lemma coordDeriv_congr {n : ℕ} (μ : Fin n) {f g : (Fin n → ℝ) → ℝ} (x : Fin n → ℝ)
    (h : ∀ y, f y = g y) : coordDeriv μ f x = coordDeriv μ g x
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_eq_of_slice_eq`**, a lemma, [line 128](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L128).

> `coordDeriv` along `μ` equals the ordinary derivative of the slice, once the
> slice is rewritten to a single-variable function `g`.

```lean
lemma coordDeriv_eq_of_slice_eq {n : ℕ} {μ : Fin n} {f : (Fin n → ℝ) → ℝ} {x : Fin n → ℝ}
    {g : ℝ → ℝ} (h : (fun s => f (Function.update x μ s)) = g) :
    coordDeriv μ f x = deriv g (x μ)
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_congr_nhds`**, a lemma, [line 134](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L134).

> Agreement of partial derivatives for locally equal functions on a neighborhood of `x`.

```lean
lemma coordDeriv_congr_nhds {n : ℕ} (μ : Fin n) {f g : (Fin n → ℝ) → ℝ} (x : Fin n → ℝ)
    (hfg : f =ᶠ[nhds x] g) : coordDeriv μ f x = coordDeriv μ g x
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_eq_fderiv`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L140).

> Partial derivative along axis `μ` equals directional Fréchet derivative along
> `Pi.single μ 1`.

```lean
lemma coordDeriv_eq_fderiv {n : ℕ} {f : (Fin n → ℝ) → ℝ} {x : Fin n → ℝ} {μ : Fin n}
    (hf : DifferentiableAt ℝ f x) :
    coordDeriv μ f x = fderiv ℝ f x (Pi.single μ 1)
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_comm`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L147).

> Schwarz symmetry of mixed second coordinate partial derivatives for `ContDiffAt ℝ 2`
> fields.

```lean
lemma coordDeriv_comm {n : ℕ} {f : (Fin n → ℝ) → ℝ} {x : Fin n → ℝ} (μ ν : Fin n)
    (hf : ContDiffAt ℝ 2 f x) :
    coordDeriv μ (coordDeriv ν f) x = coordDeriv ν (coordDeriv μ f) x
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_add`**, a lemma, [line 177](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L177).

> Linearity of `coordDeriv` under pointwise addition of differentiable coordinate slices.

```lean
lemma coordDeriv_add {n : ℕ} (μ : Fin n) {f g : (Fin n → ℝ) → ℝ} (x : Fin n → ℝ)
    (hf : DifferentiableAt ℝ (fun s => f (Function.update x μ s)) (x μ))
    (hg : DifferentiableAt ℝ (fun s => g (Function.update x μ s)) (x μ)) :
    coordDeriv μ (fun y => f y + g y) x = coordDeriv μ f x + coordDeriv μ g x
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_sub`**, a lemma, [line 185](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L185).

> Linearity of `coordDeriv` under pointwise subtraction of differentiable coordinate slices.

```lean
lemma coordDeriv_sub {n : ℕ} (μ : Fin n) {f g : (Fin n → ℝ) → ℝ} (x : Fin n → ℝ)
    (hf : DifferentiableAt ℝ (fun s => f (Function.update x μ s)) (x μ))
    (hg : DifferentiableAt ℝ (fun s => g (Function.update x μ s)) (x μ)) :
    coordDeriv μ (fun y => f y - g y) x = coordDeriv μ f x - coordDeriv μ g x
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_const_mul`**, a lemma, [line 193](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L193).

> Linearity of `coordDeriv` under constant scalar multiplication.

```lean
lemma coordDeriv_const_mul {n : ℕ} (μ : Fin n) (c : ℝ) {f : (Fin n → ℝ) → ℝ} (x : Fin n → ℝ) :
    coordDeriv μ (fun y => c * f y) x = c * coordDeriv μ f x
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_sum`**, a lemma, [line 199](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L199).

> Linearity of `coordDeriv` over finite `Fin m` sums of differentiable slices.

```lean
lemma coordDeriv_sum {n m : ℕ} (μ : Fin n) (F : Fin m → (Fin n → ℝ) → ℝ) (x : Fin n → ℝ)
    (hF : ∀ k, DifferentiableAt ℝ (fun s => F k (Function.update x μ s)) (x μ)) :
    coordDeriv μ (fun y => ∑ k : Fin m, F k y) x = ∑ k : Fin m, coordDeriv μ (F k) x
```

**`GeneralRelativity.CoordinateCurvature.contDiffAt_coordDeriv`**, a lemma, [line 209](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L209).

> A `C³` scalar field has `C²` coordinate partial derivatives.

```lean
lemma contDiffAt_coordDeriv {n : ℕ} {f : (Fin n → ℝ) → ℝ} {x : Fin n → ℝ} (μ : Fin n)
    (hf : ContDiffAt ℝ 3 f x) : ContDiffAt ℝ 2 (coordDeriv μ f) x
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_differentiableAt`**, a lemma, [line 221](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L221).

> A `C²` scalar field has differentiable coordinate partial derivatives.

```lean
lemma coordDeriv_differentiableAt {n : ℕ} {f : (Fin n → ℝ) → ℝ} {x : Fin n → ℝ} (μ : Fin n)
    (hf : ContDiffAt ℝ 2 f x) :
    DifferentiableAt ℝ (fun y => coordDeriv μ f y) x
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_neg`**, a lemma, [line 233](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L233).

> The coordinate derivative of a negated field is the negation of its coordinate
> derivative.

```lean
lemma coordDeriv_neg {n : ℕ} (μ : Fin n) (f : (Fin n → ℝ) → ℝ) (x : Fin n → ℝ) :
    coordDeriv μ (fun y => -f y) x = -coordDeriv μ f x
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_mul`**, a lemma, [line 240](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L240).

> Leibniz rule for `coordDeriv` under pointwise multiplication of differentiable
> slices.

```lean
lemma coordDeriv_mul {n : ℕ} (μ : Fin n) {f g : (Fin n → ℝ) → ℝ} (x : Fin n → ℝ)
    (hf : DifferentiableAt ℝ (fun s => f (Function.update x μ s)) (x μ))
    (hg : DifferentiableAt ℝ (fun s => g (Function.update x μ s)) (x μ)) :
    coordDeriv μ (fun y => f y * g y) x =
      coordDeriv μ f x * g x + f x * coordDeriv μ g x
```

**`GeneralRelativity.CoordinateCurvature.coordDeriv_div`**, a lemma, [line 249](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L249).

> Quotient rule for `coordDeriv` under pointwise division of differentiable slices.

```lean
lemma coordDeriv_div {n : ℕ} (μ : Fin n) {f g : (Fin n → ℝ) → ℝ} (x : Fin n → ℝ)
    (hf : DifferentiableAt ℝ (fun s => f (Function.update x μ s)) (x μ))
    (hg : DifferentiableAt ℝ (fun s => g (Function.update x μ s)) (x μ)) (hg0 : g x ≠ 0) :
    coordDeriv μ (fun y => f y / g y) x =
      (coordDeriv μ f x * g x - f x * coordDeriv μ g x) / g x ^ 2
```

**`GeneralRelativity.CoordinateCurvature.hasDerivAt_update_slice`**, a lemma, [line 261](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L261).

> A differentiable field on `ℝⁿ` admits `HasDerivAt` along each coordinate slice, with
> derivative `coordDeriv`.

```lean
lemma hasDerivAt_update_slice {n : ℕ} {f : (Fin n → ℝ) → ℝ} {x : Fin n → ℝ} (μ : Fin n)
    (hf : DifferentiableAt ℝ f x) :
    HasDerivAt (fun s => f (Function.update x μ s)) (coordDeriv μ f x) (x μ)
```

**`GeneralRelativity.CoordinateCurvature.hasDerivAt_sin_sq`**, a lemma, [line 272](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L272).

> The derivative of the trigonometric slice `t ↦ sin² t`: `(sin² t)' = 2 sin t cos t`.
> This is the identity a coordinate derivative needs when it runs along an angular
> direction.

```lean
lemma hasDerivAt_sin_sq (θ : ℝ) :
    HasDerivAt (fun t : ℝ => Real.sin t ^ 2) (2 * Real.sin θ * Real.cos θ) θ
```

**`GeneralRelativity.CoordinateCurvature.slice_differentiableAt`**, a lemma, [line 277](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean#L277).

> A differentiable field on `ℝⁿ` has differentiable coordinate slices.

```lean
lemma slice_differentiableAt {n : ℕ} {f : (Fin n → ℝ) → ℝ} {x : Fin n → ℝ} (μ : Fin n)
    (hf : DifferentiableAt ℝ f x) :
    DifferentiableAt ℝ (fun s => f (Function.update x μ s)) (x μ)
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Calculus/CoordDeriv.lean)
