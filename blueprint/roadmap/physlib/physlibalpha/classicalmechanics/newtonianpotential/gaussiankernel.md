---
declaration: module
origin: cited
lean: PhyslibAlpha.NewtonianPotential.integral_gaussian_mul_gaussian_eq, PhyslibAlpha.NewtonianPotential.integrable_exp_neg_mul_norm_sq, PhyslibAlpha.NewtonianPotential.integral_mul_mul_exp_nonneg
statement: formalized
proof: formalized
---

# The Gaussian kernel on `Space d` is positive semi-definite

The module `PhyslibAlpha.ClassicalMechanics.NewtonianPotential.GaussianKernel`, [PhyslibAlpha/ClassicalMechanics/NewtonianPotential/GaussianKernel.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/GaussianKernel.lean): 3 declarations, 3 with a docstring.

## i. Overview

> For an integrable `ρ` on `Space d` and `s > 0` the quadratic form of the Gaussian kernel is
> nonnegative: `0 ≤ ∫∫ ρ(x) ρ(y) exp (-s ‖x - y‖²) dx dy`. The proof writes the Gaussian kernel
> as a convolution square, which turns the quadratic form into the integral of a square.

## ii. Key results

> - `integral_gaussian_mul_gaussian_eq` : the convolution of two Gaussians is a Gaussian.
> - `integral_mul_mul_exp_nonneg` : the Gaussian kernel is positive semi-definite.

## iv. References

> - None.

## A. The convolution of two Gaussians

**`PhyslibAlpha.NewtonianPotential.integral_gaussian_mul_gaussian_eq`**, a lemma, [line 54](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/GaussianKernel.lean#L54).

> The convolution of two Gaussians is a Gaussian:
> `∫ exp (-α ‖x - w‖²) exp (-β ‖w - y‖²) dw = (π / (α + β))^(d/2) exp (-αβ/(α + β) ‖x - y‖²)`
> in `Space d`.

```lean
lemma integral_gaussian_mul_gaussian_eq {α β : ℝ} (hα : 0 < α) (hβ : 0 < β)
    (x y : Space d) :
    ∫ w : Space d, Real.exp (-(α * ‖x - w‖ ^ 2)) * Real.exp (-(β * ‖w - y‖ ^ 2)) =
      (Real.pi / (α + β)) ^ (d / 2 : ℝ) * Real.exp (-(α * β / (α + β) * ‖x - y‖ ^ 2))
```

## B. Positivity of the Gaussian quadratic form

**`PhyslibAlpha.NewtonianPotential.integrable_exp_neg_mul_norm_sq`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/GaussianKernel.lean#L91).

> A Gaussian is integrable on `Space d`.

```lean
lemma integrable_exp_neg_mul_norm_sq {b : ℝ} (hb : 0 < b) :
    Integrable (fun w : Space d => Real.exp (-b * ‖w‖ ^ 2))
```

**`PhyslibAlpha.NewtonianPotential.integral_mul_mul_exp_nonneg`**, a lemma, [line 100](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/GaussianKernel.lean#L100).

> The Gaussian kernel is positive semi-definite on integrable functions:
> `0 ≤ ∫∫ ρ(x) ρ(y) exp (-s ‖x - y‖²) dx dy` for `s > 0`.

```lean
lemma integral_mul_mul_exp_nonneg {ρ : Space d → ℝ} (hρ : Integrable ρ) {s : ℝ} (hs : 0 < s) :
    0 ≤ ∫ p : Space d × Space d, ρ p.1 * ρ p.2 * Real.exp (-(s * ‖p.1 - p.2‖ ^ 2))
```

## Depends on

- [The structure of a module on Space](../../../physlib/spaceandtime/space/part-01/module.md)

## Sources

- [PhyslibAlpha/ClassicalMechanics/NewtonianPotential/GaussianKernel.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/GaussianKernel.lean)
