---
declaration: module
origin: cited
lean: Space.integral_mul_deriv_schwartzMap, Space.integrable_norm_sq_deriv_schwartzMap
statement: formalized
proof: formalized
---

# Integration by parts on space

The module `Physlib.SpaceAndTime.Space.Integrals.IntegrationByParts`, [Physlib/SpaceAndTime/Space/Integrals/IntegrationByParts.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/IntegrationByParts.lean): 2 declarations, 2 with a docstring.

## i. Overview

> For a function `g` of temperate growth and a Schwartz map `ψ` on `Space d`, the integral of
> `g ∂ᵢψ` equals minus the integral of `(∂ᵢ g) ψ`. There are no boundary terms since `g ψ` decays
> at infinity.

## ii. Key results

> - `integral_mul_deriv_schwartzMap` : `∫ g ∂ᵢψ = -∫ (∂ᵢ g) ψ`.
> - `integrable_norm_sq_deriv_schwartzMap` : `‖∂ᵢψ‖²` is integrable.

## iv. References

> * None.

## A. Integration by parts against a Schwartz map

**`Space.integral_mul_deriv_schwartzMap`**, a lemma, [line 49](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/IntegrationByParts.lean#L49).

> Integration by parts for a space derivative of a Schwartz map against a function of
> temperate growth: `∫ g ∂ᵢψ = -∫ (∂ᵢ g) ψ`.

```lean
lemma integral_mul_deriv_schwartzMap {d : ℕ} (i : Fin d) {g : Space d → ℂ}
    (hg : g.HasTemperateGrowth) (ψ : SchwartzMap (Space d) ℂ) :
    ∫ x, g x * ∂[i] ψ x = -∫ x, ∂[i] g x * ψ x
```

**`Space.integrable_norm_sq_deriv_schwartzMap`**, a lemma, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/IntegrationByParts.lean#L62).

> The square of the norm of a space derivative of a Schwartz map is integrable.

```lean
lemma integrable_norm_sq_deriv_schwartzMap {d : ℕ} (i : Fin d) (ψ : SchwartzMap (Space d) ℂ) :
    Integrable (fun x => ‖∂[i] ψ x‖ ^ 2)
```

## Depends on

- [Derivatives on Space](../part-01/derivatives-basic.md)

## Sources

- [Physlib/SpaceAndTime/Space/Integrals/IntegrationByParts.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/IntegrationByParts.lean)
