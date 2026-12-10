---
declaration: module
origin: cited
lean: ClassicalMechanics.PointParticle.NewtonianSystem.centerOfMass, ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_centerOfMass, ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_centerOfMass_of_netExternalForce_eq_zero, ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_centerOfMass_of_noExternalForces, ClassicalMechanics.PointParticle.NewtonianSystem.centerOfMass_eq_of_netExternalForce_eq_zero, ClassicalMechanics.PointParticle.NewtonianSystem.centerOfMass_eq_of_noExternalForces
statement: formalized
proof: formalized
---

# Center of mass of a Newtonian system

The module `Physlib.ClassicalMechanics.PointParticle.NewtonianSystem.CenterOfMass`, [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/CenterOfMass.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/CenterOfMass.lean): 6 declarations, 6 with a docstring.

> Motion of the mass-weighted average of the particle positions in an inertial frame.

## i. Overview

> The center of mass is the mass-weighted average of the particle positions. Its velocity is
> the total momentum divided by the total mass. By `hasDerivAt_momentum`, the derivative
> of total momentum is the net external force. When that force vanishes, the center of mass
> moves with constant velocity. Its position at any time is determined by its position and
> the total momentum at a reference time.

## ii. Key results

> - `hasDerivAt_centerOfMass` expresses the center-of-mass velocity in terms of total momentum.
> - `centerOfMass_eq_of_netExternalForce_eq_zero` gives the center-of-mass position at any time from
>   its position and the total momentum at a reference time.

## iv. References

> * [ref: goldstein\_classicalmechanics], Chapter 1.

## A. Motion of the center of mass

**`ClassicalMechanics.PointParticle.NewtonianSystem.centerOfMass`**, a def, [line 53](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/CenterOfMass.lean#L53).

> The center of mass in the system's frame coordinates.

```lean
def centerOfMass (t : ℝ) : S.Vector
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_centerOfMass`**, a lemma, [line 57](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/CenterOfMass.lean#L57).

> The center-of-mass velocity is the total momentum divided by the total mass.

```lean
lemma hasDerivAt_centerOfMass (t : ℝ) :
    HasDerivAt S.centerOfMass (S.mass⁻¹ • S.momentum t) t
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_centerOfMass_of_netExternalForce_eq_zero`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/CenterOfMass.lean#L66).

> If the net external force vanishes, the center of mass moves with constant velocity.

```lean
lemma hasDerivAt_centerOfMass_of_netExternalForce_eq_zero (hExt : S.netExternalForce = 0)
    (t₀ t : ℝ) : HasDerivAt S.centerOfMass (S.mass⁻¹ • S.momentum t₀) t
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_centerOfMass_of_noExternalForces`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/CenterOfMass.lean#L75).

> In the absence of external forces, the center of mass moves with a constant velocity.

```lean
lemma hasDerivAt_centerOfMass_of_noExternalForces (hExt : S.externalForces = 0) (t₀ t : ℝ) :
    HasDerivAt S.centerOfMass (S.mass⁻¹ • S.momentum t₀) t
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.centerOfMass_eq_of_netExternalForce_eq_zero`**, a lemma, [line 81](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/CenterOfMass.lean#L81).

> The center of mass follows the straight line fixed by its initial position and momentum.

```lean
lemma centerOfMass_eq_of_netExternalForce_eq_zero (hExt : S.netExternalForce = 0) (t₀ t : ℝ) :
    S.centerOfMass t = S.centerOfMass t₀ + (t - t₀) • (S.mass⁻¹ • S.momentum t₀)
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.centerOfMass_eq_of_noExternalForces`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/CenterOfMass.lean#L94).

> With no external forces, the center of mass follows its initial straight-line motion.

```lean
lemma centerOfMass_eq_of_noExternalForces (hExt : S.externalForces = 0) (t₀ t : ℝ) :
    S.centerOfMass t = S.centerOfMass t₀ + (t - t₀) • (S.mass⁻¹ • S.momentum t₀)
```

## Depends on

- [Newtonian point-particle systems](basic.md)

## Sources

- [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/CenterOfMass.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/CenterOfMass.lean)
