---
declaration: module
origin: cited
lean: ClassicalMechanics.PointParticle.NewtonianSystem.totalPower, ClassicalMechanics.PointParticle.NewtonianSystem.totalPower_eq_sum, ClassicalMechanics.PointParticle.NewtonianSystem.work, ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_kineticEnergy_totalPower, ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy_sub_eq_integral_totalPower, ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy_sub_eq_work
statement: formalized
proof: formalized
---

# Power in a Newtonian system

The module `Physlib.ClassicalMechanics.PointParticle.NewtonianSystem.Power`, [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Power.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Power.lean): 6 declarations, 6 with a docstring.

> Total power, work, and the work–energy theorem for a Newtonian particle system.

## i. Overview

> The power delivered to a particle is the inner product of its velocity with the net force
> acting on it. Newton's second law identifies this power with the rate of change of the
> particle's kinetic energy. Summing over particles gives the total power. Its integral over
> an oriented time interval defines the work done on the system. When the total power is
> interval integrable, this work equals the change in total kinetic energy.

## ii. Key results

> - `totalPower` sums the powers delivered to the particles.
> - `work` integrates the total power over an oriented time interval.
> - `hasDerivAt_kineticEnergy_totalPower` gives the instantaneous work–energy relation.
> - `kineticEnergy_sub_eq_work` equates the change in total kinetic energy to the work done.

## iv. References

> * [ref: goldstein\_classicalmechanics], Chapter 1.

## A. Total power and kinetic energy

**`ClassicalMechanics.PointParticle.NewtonianSystem.totalPower`**, a def, [line 56](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Power.lean#L56).

> The total power delivered by the internal and external forces at time `t`.

```lean
def totalPower (t : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.totalPower_eq_sum`**, a lemma, [line 61](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Power.lean#L61).

> Total power is the sum over particles of velocity paired with net force.

```lean
lemma totalPower_eq_sum (t : ℝ) :
    system.totalPower t =
      ∑ p : system.Particle,
        ⟪p.velocity t, netForce p system.internalForces system.externalForces t⟫_ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.work`**, a def, [line 67](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Power.lean#L67).

> The work done on the system by all forces over the oriented time interval from `a` to `b`.

```lean
def work (a b : ℝ) : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_kineticEnergy_totalPower`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Power.lean#L70).

> The time derivative of total kinetic energy is the total power delivered to the system.

```lean
lemma hasDerivAt_kineticEnergy_totalPower (t : ℝ) :
    HasDerivAt system.kineticEnergy (system.totalPower t) t
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy_sub_eq_integral_totalPower`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Power.lean#L83).

> The change in total kinetic energy equals the integral of the total power over the
> oriented time interval from `a` to `b`.

```lean
lemma kineticEnergy_sub_eq_integral_totalPower (a b : ℝ)
    (h : IntervalIntegrable system.totalPower volume a b) :
    system.kineticEnergy b - system.kineticEnergy a = ∫ t in a..b, system.totalPower t
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.kineticEnergy_sub_eq_work`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Power.lean#L90).

> The work–energy theorem for the work done on the particle system from `a` to `b`.

```lean
lemma kineticEnergy_sub_eq_work (a b : ℝ) (h : IntervalIntegrable system.totalPower volume a b) :
    system.kineticEnergy b - system.kineticEnergy a = system.work a b
```

## Depends on

- [Kinetic energy of a Newtonian system](kineticenergy.md)

## Sources

- [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Power.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Power.lean)
