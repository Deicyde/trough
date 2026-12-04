---
declaration: module
origin: cited
lean: PhyslibAlpha.NewtonianPotential.integrable_mul_newtonPotential, PhyslibAlpha.NewtonianPotential.interactionEnergy, PhyslibAlpha.NewtonianPotential.interactionEnergy_apply, PhyslibAlpha.NewtonianPotential.interactionEnergy_eq_integral_integral, PhyslibAlpha.NewtonianPotential.interactionEnergy_eq_integral_prod, PhyslibAlpha.NewtonianPotential.interactionEnergy_comm, PhyslibAlpha.NewtonianPotential.isSymm_interactionEnergy, PhyslibAlpha.NewtonianPotential.interactionEnergy_sub_sub
statement: formalized
proof: formalized
---

# The gravitational interaction energy of two mass densities

The module `PhyslibAlpha.ClassicalMechanics.NewtonianPotential.InteractionEnergy`, [PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean): 9 declarations, 9 with a docstring.

## i. Overview

> For two mass densities `ρ₁`, `ρ₂` on `Space 3` given by Schwartz maps, the Newtonian
> gravitational interaction energy is
> `W(ρ₁, ρ₂) = ∫ ρ₁(x) Φ₂(x) dx = -G ∫∫ ρ₁(x) ρ₂(y) / ‖x - y‖ dx dy`,
> where `Φ₂` is the Newtonian potential of `ρ₂`. The gravitational self-energy of a single density
> `ρ` is `W(ρ, ρ) / 2`.
>
> This module defines `W` as a bilinear form on Schwartz maps and shows that it is symmetric and
> invariant under a common translation of both densities. As a consequence the interaction energy
> of a difference of two densities with itself expands as `W(ρ₁, ρ₁) + W(ρ₂, ρ₂) - 2 W(ρ₁, ρ₂)`.

## ii. Key results

> - `interactionEnergy` : the gravitational interaction energy of two Schwartz mass densities, as a
>   bilinear form.
> - `interactionEnergy_eq_integral_prod` : the interaction energy as an integral over the kernel
>   `1 / ‖x - y‖` on `Space 3 × Space 3`.
> - `interactionEnergy_comm` : the interaction energy is symmetric.
> - `interactionEnergy_sub_sub` : the interaction energy of a difference with itself.
> - `interactionEnergy_translateSchwartz` : invariance under a common translation.

## iv. References

> - None.

## A. The interaction energy

**`PhyslibAlpha.NewtonianPotential.integrable_mul_newtonPotential`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean#L63).

> A Schwartz density times a Newtonian potential is integrable.

```lean
lemma integrable_mul_newtonPotential (G : ℝ) (ρ₁ ρ₂ : 𝓢(Space 3, ℝ)) :
    Integrable (fun x : Space 3 => ρ₁ x * newtonPotential G ρ₂ x)
```

**`PhyslibAlpha.NewtonianPotential.interactionEnergy`**, a def, [line 70](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean#L70).

> The Newtonian gravitational interaction energy `W(ρ₁, ρ₂) = ∫ ρ₁(x) Φ₂(x) dx` of two mass
> densities on `Space 3`, where `Φ₂` is the Newtonian potential of `ρ₂` and `G` is the
> gravitational constant. It is a bilinear form in the two densities.

```lean
def interactionEnergy (G : ℝ) : LinearMap.BilinForm ℝ 𝓢(Space 3, ℝ)
```

**`PhyslibAlpha.NewtonianPotential.interactionEnergy_apply`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean#L88).

> The interaction energy as an integral of a density against the potential of the other.

```lean
lemma interactionEnergy_apply (G : ℝ) (ρ₁ ρ₂ : 𝓢(Space 3, ℝ)) :
    interactionEnergy G ρ₁ ρ₂ = ∫ x, ρ₁ x * newtonPotential G ρ₂ x
```

**`PhyslibAlpha.NewtonianPotential.interactionEnergy_eq_integral_integral`**, a lemma, [line 92](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean#L92).

> The interaction energy as a double integral over the kernel `1 / ‖x - y‖`.

```lean
lemma interactionEnergy_eq_integral_integral (G : ℝ) (ρ₁ ρ₂ : 𝓢(Space 3, ℝ)) :
    interactionEnergy G ρ₁ ρ₂ = -G * ∫ x, ∫ y, ρ₁ x * (ρ₂ y * ‖x - y‖⁻¹)
```

**`PhyslibAlpha.NewtonianPotential.interactionEnergy_eq_integral_prod`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean#L102).

> The interaction energy as an integral over `Space 3 × Space 3` of the kernel
> `1 / ‖x - y‖`.

```lean
lemma interactionEnergy_eq_integral_prod (G : ℝ) (ρ₁ ρ₂ : 𝓢(Space 3, ℝ)) :
    interactionEnergy G ρ₁ ρ₂ =
      -G * ∫ p : Space 3 × Space 3, ρ₁ p.1 * ρ₂ p.2 * ‖p.1 - p.2‖⁻¹
```

## B. Symmetry

**`PhyslibAlpha.NewtonianPotential.interactionEnergy_comm`**, a lemma, [line 118](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean#L118).

> The gravitational interaction energy is symmetric in the two densities.

```lean
lemma interactionEnergy_comm (G : ℝ) (ρ₁ ρ₂ : 𝓢(Space 3, ℝ)) :
    interactionEnergy G ρ₁ ρ₂ = interactionEnergy G ρ₂ ρ₁
```

**`PhyslibAlpha.NewtonianPotential.isSymm_interactionEnergy`**, a lemma, [line 129](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean#L129).

> The gravitational interaction energy is a symmetric bilinear form.

```lean
lemma isSymm_interactionEnergy (G : ℝ) : (interactionEnergy G).IsSymm
```

## C. The interaction energy of a difference

**`PhyslibAlpha.NewtonianPotential.interactionEnergy_sub_sub`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean#L140).

> The interaction energy of the difference of two densities with itself:
> `W(ρ₁ - ρ₂, ρ₁ - ρ₂) = W(ρ₁, ρ₁) + W(ρ₂, ρ₂) - 2 W(ρ₁, ρ₂)`.

```lean
lemma interactionEnergy_sub_sub (G : ℝ) (ρ₁ ρ₂ : 𝓢(Space 3, ℝ)) :
    interactionEnergy G (ρ₁ - ρ₂) (ρ₁ - ρ₂) =
      interactionEnergy G ρ₁ ρ₁ + interactionEnergy G ρ₂ ρ₂ - 2 * interactionEnergy G ρ₁ ρ₂
```

## D. Translation invariance

**`PhyslibAlpha.NewtonianPotential.interactionEnergy_translateSchwartz`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean#L153).

> The interaction energy is invariant under a common translation of both densities.

```lean
lemma interactionEnergy_translateSchwartz (G : ℝ) (ρ₁ ρ₂ : 𝓢(Space 3, ℝ))
    (a : EuclideanSpace ℝ (Fin 3)) :
    interactionEnergy G (translateSchwartz a ρ₁) (translateSchwartz a ρ₂) =
      interactionEnergy G ρ₁ ρ₂
```

## Depends on

- [The Newtonian potential of a Schwartz mass density](newtonpotential.md)

## Sources

- [PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/ClassicalMechanics/NewtonianPotential/InteractionEnergy.lean)
