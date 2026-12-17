---
declaration: module
origin: cited
lean: ClassicalMechanics.PointParticle.NewtonianSystem.Particle.virial, ClassicalMechanics.PointParticle.NewtonianSystem.Particle.hasDerivAt_virial, ClassicalMechanics.PointParticle.NewtonianSystem.virial, ClassicalMechanics.PointParticle.NewtonianSystem.forceVirial, ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_virial
statement: formalized
proof: formalized
---

# The instantaneous virial identity

The module `Physlib.ClassicalMechanics.PointParticle.NewtonianSystem.Virial`, [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Virial.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Virial.lean): 5 declarations, 5 with a docstring.

> The time derivative of the scalar virial of a Newtonian system.

## i. Overview

> For each particle, pair its position with its momentum and sum to obtain the scalar virial
> `G`. Newton's second law gives `G' = 2 T + W`, where `T` is total kinetic energy and `W`
> is the sum of positions paired with net forces.
> These instantaneous identities hold for finite Newtonian systems in any spatial dimension.
> A time-averaged virial theorem requires further conditions on the boundary term.

## ii. Key results

> - `Particle.hasDerivAt_virial` gives the single-particle identity.
> - `hasDerivAt_virial` gives the derivative of the total scalar virial.

## iv. References

> * See the Newtonian-system API map.

## A. Single-particle virial identities

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.virial`**, a def, [line 54](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Virial.lean#L54).

> The scalar virial of a particle about its frame's origin.

```lean
def Particle.virial {S : NewtonianSystem d} (p : S.Particle) (t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.hasDerivAt_virial`**, a lemma, [line 58](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Virial.lean#L58).

> The scalar virial changes at twice the kinetic energy plus position paired with net force.

```lean
lemma Particle.hasDerivAt_virial {S : NewtonianSystem d} (p : S.Particle) (t : ℝ) :
    HasDerivAt p.virial
      (2 * p.kineticEnergy t + ⟪p.pos t, netForce p S.internalForces S.externalForces t⟫_ℝ) t
```

## B. Total virial

**`ClassicalMechanics.PointParticle.NewtonianSystem.virial`**, a def, [line 84](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Virial.lean#L84).

> The sum of the scalar virials of the particles.

```lean
def virial (t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.forceVirial`**, a def, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Virial.lean#L88).

> The sum of particle positions paired with the net forces acting on them.

```lean
def forceVirial (t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_virial`**, a lemma, [line 92](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Virial.lean#L92).

> The total scalar virial changes at twice the kinetic energy plus the force virial.

```lean
lemma hasDerivAt_virial (t : ℝ) :
    HasDerivAt S.virial (2 * S.kineticEnergy t + S.forceVirial t) t
```

## Depends on

- [Kinetic energy of a Newtonian system](kineticenergy.md)

## Sources

- [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Virial.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Virial.lean)
