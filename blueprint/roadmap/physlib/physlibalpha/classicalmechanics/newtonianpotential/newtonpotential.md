---
declaration: module
origin: cited
lean: PhyslibAlpha.NewtonianPotential.abs_mul_inv_norm_sub_le, PhyslibAlpha.NewtonianPotential.integrable_abs_mul_inv_norm_sub, PhyslibAlpha.NewtonianPotential.exists_integral_abs_mul_inv_norm_sub_le, PhyslibAlpha.NewtonianPotential.integrable_mul_inv_norm_sub, PhyslibAlpha.NewtonianPotential.newtonPotential, PhyslibAlpha.NewtonianPotential.newtonPotential_apply, PhyslibAlpha.NewtonianPotential.measurable_mul_inv_norm_sub, PhyslibAlpha.NewtonianPotential.integrable_prod_mul_mul_inv_norm_sub
statement: formalized
proof: formalized
---

# The Newtonian potential of a Schwartz mass density

The module `PhyslibAlpha.ClassicalMechanics.NewtonianPotential.NewtonPotential`, [PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean): 12 declarations, 12 with a docstring.

## i. Overview

> For a mass density `ρ` on `Space 3` given by a Schwartz map, the Newtonian potential is
> `Φ(x) = -G ∫ ρ(y) / ‖x - y‖ dy`. This module defines `Φ`, shows that it is bounded and hence
> defines a tempered distribution, and proves Poisson's equation `ΔΦ = 4πGρ` in the weak form:
> `(Δᵈ Φ) η = 4πG ∫ η ρ` for every Schwartz map `η`.
>
> The proof exchanges the two integrals (Fubini) and applies the Laplacian of the point-source
> potential `‖x - y‖⁻¹`, which is `-4π` times the Dirac delta at `y`.

## ii. Key results

> - `newtonPotential` : the Newtonian potential of a Schwartz mass density, linear in the density.
> - `integrable_abs_mul_inv_norm_sub` : `|f(y)| / ‖x - y‖` is integrable for a bounded integrable
>   `f`.
> - `exists_integral_abs_mul_inv_norm_sub_le` : `∫ |ρ(y)| / ‖x - y‖ dy` is bounded uniformly in `x`.
> - `exists_abs_newtonPotential_le` : the Newtonian potential is bounded.
> - `isDistBounded_newtonPotential` : hence it defines a tempered distribution.
> - `newtonPotential_translateSchwartz` : the potential of a translated density.
> - `distLaplacian_newtonPotential_apply` : Poisson's equation in weak form.

## iv. References

> - None.

## A. A uniform bound for the potential integral

**`PhyslibAlpha.NewtonianPotential.abs_mul_inv_norm_sub_le`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean#L63).

> For `|f| ≤ S`, near `x` the function `|f(y)| / ‖x - y‖` is at most `S / ‖x - y‖`, away from
> `x` it is at most `|f(y)|`.

```lean
lemma abs_mul_inv_norm_sub_le {f : Space 3 → ℝ} {S : ℝ} (hS : ∀ y, |f y| ≤ S) (x y : Space 3) :
    |f y| * ‖x - y‖⁻¹ ≤ S * 8 * (‖y - x‖⁻¹ * ((1 + ‖y - x‖) ^ 3)⁻¹) + |f y|
```

**`PhyslibAlpha.NewtonianPotential.integrable_abs_mul_inv_norm_sub`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean#L85).

> For a bounded integrable `f` on `Space 3`, the integrand `|f(y)| / ‖x - y‖` is integrable.

```lean
lemma integrable_abs_mul_inv_norm_sub {f : Space 3 → ℝ} (hf : Integrable f) {S : ℝ}
    (hS : ∀ y, |f y| ≤ S) (x : Space 3) :
    Integrable (fun y => |f y| * ‖x - y‖⁻¹)
```

**`PhyslibAlpha.NewtonianPotential.exists_integral_abs_mul_inv_norm_sub_le`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean#L98).

> For a Schwartz map `ρ` on `Space 3`, the integral `∫ |ρ(y)| / ‖x - y‖ dy` is bounded
> uniformly in `x`.

```lean
lemma exists_integral_abs_mul_inv_norm_sub_le (ρ : 𝓢(Space 3, ℝ)) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ x : Space 3, ∫ y, |ρ y| * ‖x - y‖⁻¹ ≤ C
```

## B. The Newtonian potential

**`PhyslibAlpha.NewtonianPotential.integrable_mul_inv_norm_sub`**, a lemma, [line 126](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean#L126).

> The integrand of the Newtonian potential is integrable for every `x`.

```lean
lemma integrable_mul_inv_norm_sub (ρ : 𝓢(Space 3, ℝ)) (x : Space 3) :
    Integrable (fun y : Space 3 => ρ y * ‖x - y‖⁻¹)
```

**`PhyslibAlpha.NewtonianPotential.newtonPotential`**, a def, [line 132](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean#L132).

> The Newtonian gravitational potential `Φ(x) = -G ∫ ρ(y) / ‖x - y‖ dy` of a mass density
> `ρ` on `Space 3`, with `G` the gravitational constant. It is linear in the density.

```lean
def newtonPotential (G : ℝ) : 𝓢(Space 3, ℝ) →ₗ[ℝ] Space 3 → ℝ
```

**`PhyslibAlpha.NewtonianPotential.newtonPotential_apply`**, a lemma, [line 141](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean#L141).

> The Newtonian potential evaluated at a point.

```lean
lemma newtonPotential_apply (G : ℝ) (ρ : 𝓢(Space 3, ℝ)) (x : Space 3) :
    newtonPotential G ρ x = -G * ∫ y, ρ y * ‖x - y‖⁻¹
```

**`PhyslibAlpha.NewtonianPotential.measurable_mul_inv_norm_sub`**, a lemma, [line 146](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean#L146).

> The kernel `(x, y) ↦ ρ(y) / ‖x - y‖` is jointly measurable.

```lean
lemma measurable_mul_inv_norm_sub (ρ : 𝓢(Space 3, ℝ)) :
    Measurable (fun p : Space 3 × Space 3 => ρ p.2 * ‖p.1 - p.2‖⁻¹)
```

**`PhyslibAlpha.NewtonianPotential.integrable_prod_mul_mul_inv_norm_sub`**, a lemma, [line 152](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean#L152).

> The product kernel `(x, y) ↦ ψ(x) ρ(y) / ‖x - y‖` is integrable for Schwartz maps `ψ` and
> `ρ`. This is what allows the two integrals to be exchanged.

```lean
lemma integrable_prod_mul_mul_inv_norm_sub (ψ ρ : 𝓢(Space 3, ℝ)) :
    Integrable (fun p : Space 3 × Space 3 => ψ p.1 * (ρ p.2 * ‖p.1 - p.2‖⁻¹))
      (volume.prod volume)
```

**`PhyslibAlpha.NewtonianPotential.newtonPotential_translateSchwartz`**, a lemma, [line 171](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean#L171).

> The Newtonian potential of a translated density is the translated potential.

```lean
lemma newtonPotential_translateSchwartz (G : ℝ) (ρ : 𝓢(Space 3, ℝ))
    (a : EuclideanSpace ℝ (Fin 3)) (x : Space 3) :
    newtonPotential G (translateSchwartz a ρ) x =
      newtonPotential G ρ (x - basis.repr.symm a)
```

**`PhyslibAlpha.NewtonianPotential.exists_abs_newtonPotential_le`**, a lemma, [line 184](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean#L184).

> The Newtonian potential of a Schwartz density is bounded.

```lean
lemma exists_abs_newtonPotential_le (G : ℝ) (ρ : 𝓢(Space 3, ℝ)) :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ x : Space 3, |newtonPotential G ρ x| ≤ B
```

**`PhyslibAlpha.NewtonianPotential.isDistBounded_newtonPotential`**, a lemma, [line 195](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean#L195).

> The Newtonian potential of a Schwartz density is bounded, hence defines a distribution.

```lean
lemma isDistBounded_newtonPotential (G : ℝ) (ρ : 𝓢(Space 3, ℝ)) :
    IsDistBounded (newtonPotential G ρ)
```

## C. Poisson's equation

**`PhyslibAlpha.NewtonianPotential.distLaplacian_newtonPotential_apply`**, a lemma, [line 212](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean#L212).

> **Poisson's equation** for the Newtonian potential, in weak form: for a Schwartz mass
> density `ρ` and every Schwartz test function `η`, `(Δᵈ Φ) η = 4πG ∫ η ρ`, i.e. `ΔΦ = 4πGρ`.

```lean
lemma distLaplacian_newtonPotential_apply (G : ℝ) (ρ η : 𝓢(Space 3, ℝ)) :
    (Δᵈ (distOfFunction (newtonPotential G ρ) (isDistBounded_newtonPotential G ρ))) η =
      4 * Real.pi * G * ∫ x, η x * ρ x
```

## Depends on

- [The Laplacian operator on `Space d`](../../../physlib/spaceandtime/space/part-01/derivatives-laplacian.md)
- [Translations on space](../../../physlib/spaceandtime/space/part-01/translations.md)

## Proof depends on

- [The norm on space](../../../physlib/spaceandtime/space/part-02/norm-basic.md)
- [Polynomially bounded functions and integrability on `Space d`](../../quantummechanics/hydrogen/polybounded.md)

## Sources

- [PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/NewtonPotential.lean)
