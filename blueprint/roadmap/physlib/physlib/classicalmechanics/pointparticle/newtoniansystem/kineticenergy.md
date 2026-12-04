---
declaration: module
origin: cited
lean: ClassicalMechanics.PointParticle.NewtonianSystem.Particle.kineticEnergy, ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy, ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy_eq_centerOfMass_add_relative
statement: formalized
proof: formalized
---

# Kinetic energy of a Newtonian system

The module `Physlib.ClassicalMechanics.PointParticle.NewtonianSystem.KineticEnergy`, [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean): 3 declarations, 3 with a docstring.

> The total kinetic energy splits into motion of the center of mass and motion relative to it.

## i. Overview

> The total kinetic energy is the sum of the particles' kinetic energies.
> The velocity of the center of mass is the mass-weighted average of the particle velocities.
> When each particle velocity is written as the sum of this velocity and its relative velocity,
> the cross terms in the total kinetic energy cancel.

## ii. Key results

> - `Particle.kineticEnergy` and `kineticEnergy` give the particle and system kinetic energies.
> - `kineticEnergy_eq_centerOfMass_add_relative` gives the kinetic-energy decomposition.

## iv. References

> * [ref: goldstein\_classicalmechanics], Chapter 1.

## A. Particle and system kinetic energy

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.kineticEnergy`**, a def, [line 50](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean#L50).

> The kinetic energy of a particle at time `t`.

```lean
def Particle.kineticEnergy {system : NewtonianSystem d} (particle : system.Particle) (t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy`**, a def, [line 54](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean#L54).

> The total kinetic energy of a Newtonian system at time `t`.

```lean
def kineticEnergy (system : NewtonianSystem d) (t : ℝ) : ℝ
```

## B. Kinetic energy decomposition

**`ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy_eq_centerOfMass_add_relative`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean#L63).

> The total kinetic energy is the sum of the translational kinetic energy of the center
> of mass and the kinetic energy of the particles relative to it.

```lean
lemma kineticEnergy_eq_centerOfMass_add_relative (S : NewtonianSystem d) (t : ℝ) :
    let v := deriv S.centerOfMass t
    S.kineticEnergy t = S.mass * ‖v‖ ^ 2 / 2 +
      ∑ p : S.Particle, p.mass.val * ‖p.velocity t - v‖ ^ 2 / 2
```

## Depends on

- [Center of mass of a Newtonian system](centerofmass.md)

## Sources

- [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean)
