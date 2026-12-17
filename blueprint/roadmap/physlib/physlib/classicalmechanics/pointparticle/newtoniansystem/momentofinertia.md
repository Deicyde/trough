---
declaration: module
origin: cited
lean: ClassicalMechanics.PointParticle.NewtonianSystem.Particle.momentOfInertia, ClassicalMechanics.PointParticle.NewtonianSystem.Particle.hasDerivAt_momentOfInertia, ClassicalMechanics.PointParticle.NewtonianSystem.momentOfInertia, ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_momentOfInertia, ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_deriv_momentOfInertia, ClassicalMechanics.PointParticle.NewtonianSystem.deriv_deriv_momentOfInertia
statement: formalized
proof: formalized
---

# Moment of inertia about the origin

The module `Physlib.ClassicalMechanics.PointParticle.NewtonianSystem.MomentOfInertia`, [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean): 6 declarations, 6 with a docstring.

> The mass-weighted squared radius of a Newtonian particle system.

## i. Overview

> The scalar moment of inertia about the inertial frame's origin is the sum of the particle
> masses times their squared distances from the origin. Its derivative is twice the scalar
> virial. Differentiating once more gives the Lagrange-Jacobi identity.

## ii. Key results

> - `hasDerivAt_momentOfInertia` gives the first derivative.
> - `deriv_deriv_momentOfInertia` gives the second derivative in terms of kinetic energy and
>   the force virial.

## iv. References

> * See the Newtonian-system API map.

## A. Particle moment of inertia

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.momentOfInertia`**, a def, [line 53](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean#L53).

> The mass-weighted squared distance of a particle from its frame's origin.

```lean
def Particle.momentOfInertia {S : NewtonianSystem d} (p : S.Particle) (t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.hasDerivAt_momentOfInertia`**, a lemma, [line 57](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean#L57).

> The mass-weighted squared distance changes at twice the scalar virial.

```lean
lemma Particle.hasDerivAt_momentOfInertia {S : NewtonianSystem d} (p : S.Particle) (t : ℝ) :
    HasDerivAt p.momentOfInertia (2 * p.virial t) t
```

## B. System moment of inertia

**`ClassicalMechanics.PointParticle.NewtonianSystem.momentOfInertia`**, a def, [line 74](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean#L74).

> The total mass-weighted squared distance to the inertial frame's origin.

```lean
def momentOfInertia (t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_momentOfInertia`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean#L78).

> The total mass-weighted squared radius changes at twice the scalar virial.

```lean
lemma hasDerivAt_momentOfInertia (t : ℝ) :
    HasDerivAt S.momentOfInertia (2 * S.virial t) t
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_deriv_momentOfInertia`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean#L85).

> The derivative of the mass-weighted squared radius has derivative `4 T + 2 W`.

```lean
lemma hasDerivAt_deriv_momentOfInertia (t : ℝ) :
    HasDerivAt (deriv S.momentOfInertia)
      (4 * S.kineticEnergy t + 2 * S.forceVirial t) t
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.deriv_deriv_momentOfInertia`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean#L95).

> The Lagrange-Jacobi identity for a finite Newtonian particle system.

```lean
lemma deriv_deriv_momentOfInertia (t : ℝ) :
    deriv (deriv S.momentOfInertia) t = 4 * S.kineticEnergy t + 2 * S.forceVirial t
```

## Depends on

- [The instantaneous virial identity](virial.md)

## Sources

- [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean)
