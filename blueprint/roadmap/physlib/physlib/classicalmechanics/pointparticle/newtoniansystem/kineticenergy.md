---
declaration: module
origin: cited
lean: ClassicalMechanics.PointParticle.NewtonianSystem.Particle.kineticEnergy, ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy, ClassicalMechanics.PointParticle.NewtonianSystem.Particle.kineticEnergy_eq, ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy_eq_sum, ClassicalMechanics.PointParticle.NewtonianSystem.Particle.hasDerivAt_kineticEnergy, ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy_eq_centerOfMass_add_relative
statement: formalized
proof: formalized
---

# Kinetic energy of a Newtonian system

The module `Physlib.ClassicalMechanics.PointParticle.NewtonianSystem.KineticEnergy`, [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean): 6 declarations, 6 with a docstring.

> The total kinetic energy splits into motion of the center of mass and motion relative to it.

## i. Overview

> The total kinetic energy is the sum of the particles' kinetic energies.
> The velocity of the center of mass is the mass-weighted average of the particle velocities.
> When each particle velocity is written as the sum of this velocity and its relative velocity,
> the cross terms in the total kinetic energy cancel.

## ii. Key results

> - `Particle.kineticEnergy` and `kineticEnergy` give the particle and system kinetic energies.
> - `Particle.hasDerivAt_kineticEnergy` gives the derivative of a particle's kinetic energy.
> - `kineticEnergy_eq_centerOfMass_add_relative` gives the kinetic-energy decomposition.

## iv. References

> * [ref: goldstein\_classicalmechanics], Chapter 1.

## A. Particle and system kinetic energy

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.kineticEnergy`**, a def, [line 51](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean#L51).

> The kinetic energy of a particle at time `t`.

```lean
def Particle.kineticEnergy {system : NewtonianSystem d} (particle : system.Particle) (t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy`**, a def, [line 55](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean#L55).

> The total kinetic energy of a Newtonian system at time `t`.

```lean
def kineticEnergy (system : NewtonianSystem d) (t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.kineticEnergy_eq`**, a lemma, [line 59](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean#L59).

> The kinetic energy of a particle in terms of its mass and speed.

```lean
lemma Particle.kineticEnergy_eq {system : NewtonianSystem d} (p : system.Particle) (t : ℝ) :
    p.kineticEnergy t = p.mass.val * ‖p.velocity t‖ ^ 2 / 2
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy_eq_sum`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean#L63).

> Total kinetic energy is the sum of the kinetic energies of the particles.

```lean
lemma kineticEnergy_eq_sum (system : NewtonianSystem d) (t : ℝ) :
    system.kineticEnergy t = ∑ p : system.Particle, p.kineticEnergy t
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.hasDerivAt_kineticEnergy`**, a lemma, [line 68](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean#L68).

> The derivative of a particle's kinetic energy is its mass times the inner product of
> velocity and acceleration.

```lean
lemma Particle.hasDerivAt_kineticEnergy {system : NewtonianSystem d} (p : system.Particle) (t : ℝ) :
    HasDerivAt p.kineticEnergy (p.mass.val * ⟪p.velocity t, p.acceleration t⟫_ℝ) t
```

## B. Kinetic energy decomposition

**`ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy_eq_centerOfMass_add_relative`**, a lemma, [line 82](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean#L82).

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

- [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/KineticEnergy.lean)
