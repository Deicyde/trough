---
declaration: module
origin: cited
lean: ClassicalMechanics.ChargedParticle.EquationOfMotion, ClassicalMechanics.ChargedParticle.IsSolution, ClassicalMechanics.ChargedParticle.IsSolution.acceleration_eq, ClassicalMechanics.ChargedParticle.equationOfMotion_chargeConjugate_iff, ClassicalMechanics.ChargedParticle.isSolution_chargeConjugate_iff
statement: formalized
proof: formalized
---

# The equation of motion of a charged particle

The module `PhyslibAlpha.ClassicalMechanics.ChargedParticle.EquationOfMotion`, [PhyslibAlpha/ClassicalMechanics/ChargedParticle/EquationOfMotion.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/EquationOfMotion.lean): 5 declarations, 5 with a docstring.

> Newton's second law for a charged particle in given electric and magnetic fields.

## i. Overview

> A particle of mass `m` and charge `q` moves in an electric field `E` and a magnetic field `B`
> according to Newton's second law with the Lorentz force,
> `dp/dt = q (E(t, x) + v ⨯ B(t, x))`, in SI units, where `x` is the position, `v = dx/dt` the
> velocity and `p = m v` the momentum. The motion is taken to be nonrelativistic, and the loss of
> energy by radiation is neglected. For relativistic motion the law has the same form with another
> momentum.
>
> The fields may depend on time and position. The equation of motion is a condition on a path in
> space. A solution is a path that satisfies it and whose position and velocity are differentiable.
> The existence of solutions is not part of this module.
>
> In `ClassicalMechanics.PointParticle.NewtonianSystem` the forces are recorded by their values along
> the motion, as functions of time in the coordinates of a reference frame. Here the force is given
> as a law, a function of the time, the position and the velocity, and the motion is a path in
> `Space`. A solution of the equation of motion determines a Newtonian system with one particle and
> one external force. That relation is not formalized here.
>
> Reversal of the charge has the same effect as reversal of both fields. A particle and its charge
> conjugate therefore have the same trajectories in opposite fields.

## ii. Key results

> - `ChargedParticle.EquationOfMotion` : Newton's second law with the Lorentz force.
> - `ChargedParticle.IsSolution` : A solution of the equation of motion.
> - `ChargedParticle.IsSolution.acceleration_eq` : The acceleration of the particle.
> - `ChargedParticle.isSolution_chargeConjugate_iff` : Reversal of the charge and the fields.

## iv. References

> * D. A. Gurnett and A. Bhattacharjee, Introduction to Plasma Physics, second edition, section 3.6,
>   equation (3.6.1) on page 47. [ref: gurnett\_bhattacharjee\_2017]

## A. The equation of motion

**`ClassicalMechanics.ChargedParticle.EquationOfMotion`**, a def, [line 75](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/EquationOfMotion.lean#L75).

> The path `x` satisfies the nonrelativistic equation of motion
> `dp/dt = q (E(t, x) + v ⨯ B(t, x))`, in SI units, of a particle of mass `m` and charge `q` in the
> electric field `E` and the magnetic field `B`, where `v = dx/dt` is the velocity and `p = m v` the
> momentum. The velocity is the derivative `∂ₜᵥ x` of a path of points, which is a vector.

```lean
def EquationOfMotion (S : ChargedParticle) (E : ElectricField) (B : MagneticField)
    (x : Time → Space) : Prop
```

## B. Solutions

**`ClassicalMechanics.ChargedParticle.IsSolution`**, a structure, [line 90](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/EquationOfMotion.lean#L90).

> The path `x` is a solution of the equation of motion of a charged particle in the electric field
> `E` and the magnetic field `B`. The position and the velocity are required to be differentiable.
> Without this condition a path that is not differentiable could satisfy the equation, because Mathlib
> gives its derivative the value zero.

```lean
structure IsSolution (S : ChargedParticle) (E : ElectricField) (B : MagneticField)
    (x : Time → Space) : Prop where
  /-- The position is a differentiable function of time. -/
  differentiable_position : Differentiable ℝ x
  /-- The velocity is a differentiable function of time. -/
  differentiable_velocity : Differentiable ℝ (∂ₜᵥ x)
  /-- The path satisfies the equation of motion. -/
  equationOfMotion : S.EquationOfMotion E B x
```

**`ClassicalMechanics.ChargedParticle.IsSolution.acceleration_eq`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/EquationOfMotion.lean#L101).

> Along a solution of the equation of motion the acceleration is the Lorentz force divided by the
> mass.

```lean
lemma IsSolution.acceleration_eq {S : ChargedParticle} {E : ElectricField} {B : MagneticField}
    {x : Time → Space} (h : S.IsSolution E B x) (t : Time) :
    ∂ₜ (∂ₜᵥ x) t = S.mass⁻¹ • S.lorentzForce E B t (x t) (∂ₜᵥ x t)
```

## C. Reversal of the charge

**`ClassicalMechanics.ChargedParticle.equationOfMotion_chargeConjugate_iff`**, a lemma, [line 115](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/EquationOfMotion.lean#L115).

> A path satisfies the equation of motion of the charge conjugate in the opposite electric and
> magnetic fields if and only if it satisfies that of the particle in the original fields.

```lean
lemma equationOfMotion_chargeConjugate_iff {S : ChargedParticle} {E : ElectricField}
    {B : MagneticField} {x : Time → Space} :
    S.chargeConjugate.EquationOfMotion (-E) (-B) x ↔ S.EquationOfMotion E B x
```

**`ClassicalMechanics.ChargedParticle.isSolution_chargeConjugate_iff`**, a lemma, [line 122](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/EquationOfMotion.lean#L122).

> The charge conjugate has the same trajectories in the opposite electric and magnetic fields as
> the particle in the original fields.

```lean
lemma isSolution_chargeConjugate_iff {S : ChargedParticle} {E : ElectricField}
    {B : MagneticField} {x : Time → Space} :
    S.chargeConjugate.IsSolution (-E) (-B) x ↔ S.IsSolution E B x
```

## Depends on

- [The Lorentz force on a charged particle](lorentzforce.md)
- [The momentum of a charged particle](momentum.md)

## Sources

- [PhyslibAlpha/ClassicalMechanics/ChargedParticle/EquationOfMotion.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/EquationOfMotion.lean)
