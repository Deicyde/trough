---
declaration: module
origin: cited
lean: ClassicalMechanics.PointParticle.NewtonianSystem.Particle.momentOfInertia, ClassicalMechanics.PointParticle.NewtonianSystem.Particle.hasDerivAt_momentOfInertia, ClassicalMechanics.PointParticle.NewtonianSystem.momentOfInertia, ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_momentOfInertia, ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_deriv_momentOfInertia, ClassicalMechanics.PointParticle.NewtonianSystem.deriv_deriv_momentOfInertia
statement: formalized
proof: formalized
---

# Moment of inertia about the origin

The module `Physlib.ClassicalMechanics.PointParticle.NewtonianSystem.MomentOfInertia`, [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean): 6 declarations, 6 with a docstring.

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

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.momentOfInertia`**, a def, [line 54](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean#L54).

> The mass-weighted squared distance of a particle from its frame's origin.

```lean
def Particle.momentOfInertia {S : NewtonianSystem d} (p : S.Particle) (t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.hasDerivAt_momentOfInertia`**, a lemma, [line 58](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean#L58).

> The mass-weighted squared distance changes at twice the scalar virial.

```lean
lemma Particle.hasDerivAt_momentOfInertia {S : NewtonianSystem d} (p : S.Particle) (t : ℝ) :
    HasDerivAt p.momentOfInertia (2 * p.virial t) t
```

## B. System moment of inertia

**`ClassicalMechanics.PointParticle.NewtonianSystem.momentOfInertia`**, a def, [line 75](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean#L75).

> The total mass-weighted squared distance to the inertial frame's origin.

```lean
def momentOfInertia (t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_momentOfInertia`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean#L79).

> The total mass-weighted squared radius changes at twice the scalar virial.

```lean
lemma hasDerivAt_momentOfInertia (t : ℝ) :
    HasDerivAt S.momentOfInertia (2 * S.virial t) t
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_deriv_momentOfInertia`**, a lemma, [line 86](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean#L86).

> The derivative of the mass-weighted squared radius has derivative `4 T + 2 W`.

```lean
lemma hasDerivAt_deriv_momentOfInertia (t : ℝ) :
    HasDerivAt (deriv S.momentOfInertia)
      (4 * S.kineticEnergy t + 2 * S.forceVirial t) t
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.deriv_deriv_momentOfInertia`**, a lemma, [line 96](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean#L96).

> The Lagrange-Jacobi identity for a finite Newtonian particle system.

```lean
lemma deriv_deriv_momentOfInertia (t : ℝ) :
    deriv (deriv S.momentOfInertia) t = 4 * S.kineticEnergy t + 2 * S.forceVirial t
```

## Depends on

- [The instantaneous virial identity](virial.md)

## Sources

- [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/MomentOfInertia.lean)
