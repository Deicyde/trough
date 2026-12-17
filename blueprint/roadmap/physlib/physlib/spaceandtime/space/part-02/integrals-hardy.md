---
declaration: module
origin: cited
lean: Space.add_conj_integral_mul_deriv, Space.deriv_hardyField, Space.sum_deriv_hardyField, Space.sum_sq_hardyField, Space.hardy_component_le, Space.hardy_inequality_regularized, Space.lintegral_inv_norm_sq_mul_norm_sq_le, Space.integrable_inv_norm_sq_mul_norm_sq
statement: formalized
proof: formalized
---

# The Hardy inequality

The module `Physlib.SpaceAndTime.Space.Integrals.Hardy`, [Physlib/SpaceAndTime/Space/Integrals/Hardy.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/Hardy.lean): 9 declarations, 6 with a docstring.

## i. Overview

> For `d ≥ 3` and a Schwartz map `ψ` on `Space d`, the function `|ψ|²/‖x‖²` is integrable and
> `∫ |ψ|²/‖x‖² ≤ (2/(d-2))² ∑ᵢ ∫ |∂ᵢψ|²`.
>
> In quantum mechanics this bounds the Coulomb potential `1/‖x‖` by the kinetic energy, which is
> the analytic input for the essential self-adjointness of the hydrogen Hamiltonian.
>
> The proof uses the vector field `x/(‖x‖² + ε²)`, which is smooth of temperate growth. Integration
> by parts against `ψ̄ ψ` relates its divergence `d/s - 2‖x‖²/s²` (with `s = ‖x‖² + ε²`) to the
> derivatives of `ψ`, and a pointwise estimate `2ab ≤ ta² + b²/t` gives the inequality with
> `‖x‖² + ε²` in place of `‖x‖²`. The limit `ε → 0` follows from Fatou's lemma.

## ii. Key results

> - `Space.add_conj_integral_mul_deriv` : for real `g` of temperate growth,
>   `z + conj z = -∫ (∂ᵢ g) |ψ|²` with `z = ∫ g ψ̄ ∂ᵢψ`.
> - `Space.hardy_inequality_regularized` : the inequality with `‖x‖² + ε²`.
> - `Space.integrable_inv_norm_sq_mul_norm_sq` : `|ψ|²/‖x‖²` is integrable for `d ≥ 3`.
> - `Space.hardy_inequality` : the Hardy inequality for `d ≥ 3`.

## iv. References

> - M. Reed, B. Simon, *Methods of Modern Mathematical Physics II*, Section X.2.
> - E. H. Lieb, M. Loss, *Analysis*, Section 2.20 (sharp Hardy constant).

## A. The basic identity

**`Space.add_conj_integral_mul_deriv`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/Hardy.lean#L66).

> Identity behind the Hardy inequality: for real `g` of temperate growth,
> `z + conj z = -∫ (∂ᵢ g) |ψ|²` with `z = ∫ g ψ̄ ∂ᵢψ`.

```lean
lemma add_conj_integral_mul_deriv (i : Fin d) {g : Space d → ℂ}
    (hg : g.HasTemperateGrowth) (hreal : ∀ x, (starRingEnd ℂ) (g x) = g x)
    (ψ : 𝓢(Space d, ℂ)) :
    (∫ x, g x * (starRingEnd ℂ) (ψ x) * ∂[i] ψ x) +
      (starRingEnd ℂ) (∫ x, g x * (starRingEnd ℂ) (ψ x) * ∂[i] ψ x) =
      -∫ x, ∂[i] g x * ((‖ψ x‖ ^ 2 : ℝ) : ℂ)
```

## B. The regularized vector field

**`Space.deriv_hardyField`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/Hardy.lean#L90).

```lean
lemma deriv_hardyField (ε : ℝˣ) (i : Fin d) (x : Space d) :
    ∂[i] (fun x : Space d => x i * (‖x‖ ^ 2 + (ε : ℝ) ^ 2)⁻¹) x =
      (‖x‖ ^ 2 + (ε : ℝ) ^ 2)⁻¹ - 2 * x i ^ 2 * ((‖x‖ ^ 2 + (ε : ℝ) ^ 2) ^ 2)⁻¹
```

**`Space.sum_deriv_hardyField`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/Hardy.lean#L102).

```lean
lemma sum_deriv_hardyField (ε : ℝˣ) (x : Space d) :
    ∑ i, ∂[i] (fun x : Space d => x i * (‖x‖ ^ 2 + (ε : ℝ) ^ 2)⁻¹) x =
      d * (‖x‖ ^ 2 + (ε : ℝ) ^ 2)⁻¹ - 2 * ‖x‖ ^ 2 * ((‖x‖ ^ 2 + (ε : ℝ) ^ 2) ^ 2)⁻¹
```

**`Space.sum_sq_hardyField`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/Hardy.lean#L107).

```lean
lemma sum_sq_hardyField (ε : ℝ) (x : Space d) :
    ∑ i, (x i * (‖x‖ ^ 2 + ε ^ 2)⁻¹) ^ 2 = ‖x‖ ^ 2 * ((‖x‖ ^ 2 + ε ^ 2)⁻¹) ^ 2
```

## C. The Hardy inequality

**`Space.hardy_component_le`**, a lemma, [line 118](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/Hardy.lean#L118).

> Bound for a single component of the regularized Hardy field.

```lean
lemma hardy_component_le (ε : ℝˣ) (i : Fin d) (ψ : 𝓢(Space d, ℂ)) {t : ℝ} (ht : 0 < t) :
    ∫ x, ∂[i] (fun x : Space d => x i * (‖x‖ ^ 2 + (ε : ℝ) ^ 2)⁻¹) x * ‖ψ x‖ ^ 2 ≤
      t * (∫ x, (x i * (‖x‖ ^ 2 + (ε : ℝ) ^ 2)⁻¹) ^ 2 * ‖ψ x‖ ^ 2) +
        t⁻¹ * ∫ x, ‖∂[i] ψ x‖ ^ 2
```

**`Space.hardy_inequality_regularized`**, a lemma, [line 152](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/Hardy.lean#L152).

> **Regularized Hardy inequality** for `d ≥ 3`: for `ε ≠ 0`,
> `∫ |ψ|²/(‖x‖² + ε²) ≤ (2/(d-2))² ∑ᵢ ∫ |∂ᵢψ|²`.

```lean
lemma hardy_inequality_regularized (ε : ℝˣ) (hd : 3 ≤ d) (ψ : 𝓢(Space d, ℂ)) :
    ∫ x, (‖x‖ ^ 2 + (ε : ℝ) ^ 2)⁻¹ * ‖ψ x‖ ^ 2 ≤
      4 / ((d : ℝ) - 2) ^ 2 * ∑ i, ∫ x, ‖∂[i] ψ x‖ ^ 2
```

**`Space.lintegral_inv_norm_sq_mul_norm_sq_le`**, a lemma, [line 188](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/Hardy.lean#L188).

> Fatou's lemma applied to the regularized Hardy inequality as `ε → 0`.

```lean
lemma lintegral_inv_norm_sq_mul_norm_sq_le (hd : 3 ≤ d) (ψ : 𝓢(Space d, ℂ)) :
    ∫⁻ x, ENNReal.ofReal ((‖x‖ ^ 2)⁻¹ * ‖ψ x‖ ^ 2) ≤
      ENNReal.ofReal (4 / ((d : ℝ) - 2) ^ 2 * ∑ i, ∫ x, ‖∂[i] ψ x‖ ^ 2)
```

**`Space.integrable_inv_norm_sq_mul_norm_sq`**, a lemma, [line 211](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/Hardy.lean#L211).

> For `d ≥ 3` the function `|ψ|²/‖x‖²` is integrable.

```lean
lemma integrable_inv_norm_sq_mul_norm_sq (hd : 3 ≤ d) (ψ : 𝓢(Space d, ℂ)) :
    Integrable (fun x => (‖x‖ ^ 2)⁻¹ * ‖ψ x‖ ^ 2) volume
```

**`Space.hardy_inequality`**, a lemma, [line 217](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/Hardy.lean#L217).

> **Hardy inequality** for `d ≥ 3`: `∫ |ψ|²/‖x‖² ≤ (2/(d-2))² ∑ᵢ ∫ |∂ᵢψ|²`.

```lean
lemma hardy_inequality (hd : 3 ≤ d) (ψ : 𝓢(Space d, ℂ)) :
    ∫ x, (‖x‖ ^ 2)⁻¹ * ‖ψ x‖ ^ 2 ≤ 4 / ((d : ℝ) - 2) ^ 2 * ∑ i, ∫ x, ‖∂[i] ψ x‖ ^ 2
```

## Depends on

- [Derivatives on Space](../part-01/derivatives-basic.md)

## Proof depends on

- [Integration by parts on space](integrals-integrationbyparts.md)
- [Regularized powers of the norm on space](norm-regularized.md)

## Sources

- [Physlib/SpaceAndTime/Space/Integrals/Hardy.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/Space/Integrals/Hardy.lean)
