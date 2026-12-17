---
declaration: module
origin: cited
lean: ClassicalMechanics.ChargedParticle.potentialEnergy, ClassicalMechanics.ChargedParticle.differentiable_potentialEnergy, ClassicalMechanics.ChargedParticle.deriv_potentialEnergy, ClassicalMechanics.ChargedParticle.energy, ClassicalMechanics.ChargedParticle.IsSolution.kineticEnergy_conserved, ClassicalMechanics.ChargedParticle.IsSolution.norm_velocity_conserved, ClassicalMechanics.ChargedParticle.IsSolution.differentiable_energy, ClassicalMechanics.ChargedParticle.IsSolution.deriv_energy_eq_zero
statement: formalized
proof: formalized
---

# The energy of a charged particle

The module `PhyslibAlpha.ClassicalMechanics.ChargedParticle.Energy`, [PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean): 10 declarations, 10 with a docstring; 1 private, not shown.

> The nonrelativistic energy and its conservation in a magnetic field and a static electric potential.

## i. Overview

> The nonrelativistic energy of a particle of mass `m` and charge `q` at the position `x` with the
> velocity `v` in a static electric potential `φ` is `m ‖v‖² / 2 + q φ(x)`. Two conservation laws hold
> along a solution of the nonrelativistic equation of motion.
>
> - Without an electric field the kinetic energy and the speed are constant.
> - If the electric field is `-∇ φ` with a potential `φ` that does not depend on time, the energy is
>   constant. The potential has to be differentiable only at the points of the path. The Coulomb
>   potential of a fixed point charge is therefore included, for a path that does not meet the
>   charge.
>
> Both laws hold for any given magnetic field, also if it depends on time, because the magnetic force
> does no work. Fields that satisfy Faraday's law are more special. The electric field has no curl in
> both cases, and the magnetic field is then static. The fields of static potentials in
> `Electromagnetism.ElectromagneticPotential.ofStaticPotentials` are of this kind.

## ii. Key results

> - `ChargedParticle.potentialEnergy` : The potential energy `q φ(x)` in a static electric potential.
> - `ChargedParticle.energy` : The sum of the nonrelativistic kinetic energy and the potential energy.
> - `ChargedParticle.IsSolution.norm_velocity_conserved` : The speed is constant in a magnetic field
>   without an electric field.
> - `ChargedParticle.IsSolution.energy_conserved` : The energy is constant in a magnetic field and a
>   static electric potential.
> - `ChargedParticle.IsSolution.energy_conserved_ofStaticPotentials` : The energy is constant in the
>   fields of a static scalar potential and a static vector potential.

## iv. References

> * D. A. Gurnett and A. Bhattacharjee, Introduction to Plasma Physics, second edition, section 3.1,
>   equation (3.1.2) on page 23, for the kinetic energy in a magnetic field, and section 3.9.1,
>   equation (3.9.6) on page 66, for the energy in static fields. [ref: gurnett\_bhattacharjee\_2017]

## A. The potential energy

**`ClassicalMechanics.ChargedParticle.potentialEnergy`**, a def, [line 76](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean#L76).

> The potential energy `q φ(x)` of a particle of charge `q` at the position `x` in the static
> electric potential `φ`.

```lean
def potentialEnergy (φ : Space → ℝ) (x : Space) : ℝ
```

**`ClassicalMechanics.ChargedParticle.differentiable_potentialEnergy`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean#L80).

> The potential energy is a differentiable function of time along a differentiable path, if the
> potential is differentiable at the points of the path.

```lean
lemma differentiable_potentialEnergy {φ : Space → ℝ} {x : Time → Space}
    (hφ : ∀ t, DifferentiableAt ℝ φ (x t)) (hx : Differentiable ℝ x) :
    Differentiable ℝ fun t => S.potentialEnergy φ (x t)
```

**`ClassicalMechanics.ChargedParticle.deriv_potentialEnergy`**, a lemma, [line 87](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean#L87).

> The potential energy in the static electric potential `φ` changes at the rate `q ⟪∇ φ, v⟫` along
> a path with the velocity `v`, for a particle of charge `q`.

```lean
lemma deriv_potentialEnergy {φ : Space → ℝ} {x : Time → Space} {t : Time}
    (hφ : DifferentiableAt ℝ φ (x t)) (hx : Differentiable ℝ x) :
    ∂ₜ (fun t => S.potentialEnergy φ (x t)) t = S.charge * ⟪∇ φ (x t), ∂ₜᵥ x t⟫_ℝ
```

## B. The energy

**`ClassicalMechanics.ChargedParticle.energy`**, a def, [line 105](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean#L105).

> The nonrelativistic energy `m ‖v‖² / 2 + q φ(x)` of a particle of mass `m` and charge `q` at the
> position `x` with the velocity `v` in the static electric potential `φ`.

```lean
noncomputable def energy (φ : Space → ℝ) (x : Space) (v : EuclideanSpace ℝ (Fin 3)) : ℝ
```

## C. Motion in a magnetic field

**`ClassicalMechanics.ChargedParticle.IsSolution.kineticEnergy_conserved`**, a lemma, [line 129](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean#L129).

> The kinetic energy is constant along a solution of the equation of motion in a magnetic field
> without an electric field.

```lean
lemma kineticEnergy_conserved (h : S.IsSolution 0 B x) (t t' : Time) :
    S.kineticEnergy (∂ₜᵥ x t) = S.kineticEnergy (∂ₜᵥ x t')
```

**`ClassicalMechanics.ChargedParticle.IsSolution.norm_velocity_conserved`**, a lemma, [line 136](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean#L136).

> The speed is constant along a solution of the equation of motion in a magnetic field without an
> electric field.

```lean
lemma norm_velocity_conserved (h : S.IsSolution 0 B x) (t t' : Time) :
    ‖∂ₜᵥ x t‖ = ‖∂ₜᵥ x t'‖
```

## D. Motion in a magnetic field and a static electric potential

**`ClassicalMechanics.ChargedParticle.IsSolution.differentiable_energy`**, a lemma, [line 149](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean#L149).

> The energy in a static electric potential is a differentiable function of time along a solution
> of the equation of motion, if the potential is differentiable at the points of the path. The
> potential need not be that of the electric field.

```lean
lemma differentiable_energy (hφ : ∀ t, DifferentiableAt ℝ φ (x t)) (h : S.IsSolution E B x) :
    Differentiable ℝ fun t => S.energy φ (x t) (∂ₜᵥ x t)
```

**`ClassicalMechanics.ChargedParticle.IsSolution.deriv_energy_eq_zero`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean#L155).

> The energy in the static electric potential `φ` has zero rate of change along a solution of the
> equation of motion in the electric field `-∇ φ` and any given magnetic field.

```lean
lemma deriv_energy_eq_zero (hφ : ∀ t, DifferentiableAt ℝ φ (x t))
    (h : S.IsSolution (fun _ => -∇ φ) B x) (t : Time) :
    ∂ₜ (fun t => S.energy φ (x t) (∂ₜᵥ x t)) t = 0
```

**`ClassicalMechanics.ChargedParticle.IsSolution.energy_conserved`**, a lemma, [line 167](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean#L167).

> The energy in the static electric potential `φ` is constant along a solution of the equation of
> motion in the electric field `-∇ φ` and any given magnetic field.

```lean
lemma energy_conserved (hφ : ∀ t, DifferentiableAt ℝ φ (x t))
    (h : S.IsSolution (fun _ => -∇ φ) B x) (t t' : Time) :
    S.energy φ (x t) (∂ₜᵥ x t) = S.energy φ (x t') (∂ₜᵥ x t')
```

**`ClassicalMechanics.ChargedParticle.IsSolution.energy_conserved_ofStaticPotentials`**, a lemma, [line 175](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean#L175).

> The energy in the static electric potential `φ` is constant along a solution of the equation of
> motion in the electric and magnetic fields of the static scalar potential `φ` and the static vector
> potential `A`.

```lean
lemma energy_conserved_ofStaticPotentials {c : SpeedOfLight} {A : Space → EuclideanSpace ℝ (Fin 3)}
    (hφ : ∀ t, DifferentiableAt ℝ φ (x t))
    (h : S.IsSolution ((ElectromagneticPotential.ofStaticPotentials c φ A).electricField c)
      ((ElectromagneticPotential.ofStaticPotentials c φ A).magneticField c) x) (t t' : Time) :
    S.energy φ (x t) (∂ₜᵥ x t) = S.energy φ (x t') (∂ₜᵥ x t')
```

## Depends on

- [The Magnetic Field (Kinematics/MagneticField)](../../../physlib/electromagnetism/kinematics/magneticfield.md)
- [The kinetic energy of a charged particle](kineticenergy.md)

## Sources

- [PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/Energy.lean)
