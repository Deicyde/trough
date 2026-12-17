---
declaration: module
origin: cited
lean: ClassicalMechanics.ChargedParticle.kineticEnergy, ClassicalMechanics.ChargedParticle.kineticEnergy_nonneg, ClassicalMechanics.ChargedParticle.kineticEnergy_eq_iff, ClassicalMechanics.ChargedParticle.deriv_kineticEnergy, ClassicalMechanics.ChargedParticle.IsSolution.differentiable_kineticEnergy, ClassicalMechanics.ChargedParticle.IsSolution.deriv_kineticEnergy
statement: formalized
proof: formalized
---

# The kinetic energy of a charged particle

The module `PhyslibAlpha.ClassicalMechanics.ChargedParticle.KineticEnergy`, [PhyslibAlpha/ClassicalMechanics/ChargedParticle/KineticEnergy.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/KineticEnergy.lean): 6 declarations, 6 with a docstring.

> The nonrelativistic kinetic energy and its rate of change in electric and magnetic fields.

## i. Overview

> The nonrelativistic kinetic energy of a particle of mass `m` with velocity `v` is `m ‖v‖² / 2`. It
> changes at the rate `⟪dp/dt, v⟫`, where `p = m v` is the momentum. Newton's second law
> `dp/dt = q (E + v ⨯ B)` then gives the rate `q ⟪E, v⟫`, the power of the electric force, because the
> magnetic force does no work.
>
> Relativistic mechanics has another momentum and another kinetic energy as functions of the
> velocity. The rate of change is again `⟪dp/dt, v⟫`, and the argument is then the same. Only the
> nonrelativistic case is treated here.

## ii. Key results

> - `ChargedParticle.kineticEnergy` : The kinetic energy.
> - `ChargedParticle.deriv_kineticEnergy` : The rate of change of the kinetic energy is the scalar
>   product `⟪dp/dt, v⟫`.
> - `ChargedParticle.IsSolution.deriv_kineticEnergy` : Along a solution the rate of change is the
>   power of the electric force.

## iv. References

> * D. A. Gurnett and A. Bhattacharjee, Introduction to Plasma Physics, second edition, section 3.1,
>   equation (3.1.2) on page 23, for the scalar product of the equation of motion with the velocity.
>   [ref: gurnett\_bhattacharjee\_2017]

## A. The kinetic energy

**`ClassicalMechanics.ChargedParticle.kineticEnergy`**, a def, [line 65](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/KineticEnergy.lean#L65).

> The nonrelativistic kinetic energy `m ‖v‖² / 2` of a particle of mass `m` with the velocity
> `v`.

```lean
noncomputable def kineticEnergy (v : EuclideanSpace ℝ (Fin 3)) : ℝ
```

**`ClassicalMechanics.ChargedParticle.kineticEnergy_nonneg`**, a lemma, [line 68](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/KineticEnergy.lean#L68).

> The kinetic energy is not negative.

```lean
lemma kineticEnergy_nonneg (v : EuclideanSpace ℝ (Fin 3)) : 0 ≤ S.kineticEnergy v
```

**`ClassicalMechanics.ChargedParticle.kineticEnergy_eq_iff`**, a lemma, [line 72](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/KineticEnergy.lean#L72).

> Two velocities give the same kinetic energy if and only if the speeds are equal.

```lean
lemma kineticEnergy_eq_iff (v w : EuclideanSpace ℝ (Fin 3)) :
    S.kineticEnergy v = S.kineticEnergy w ↔ ‖v‖ = ‖w‖
```

## B. The rate of change of the kinetic energy

**`ClassicalMechanics.ChargedParticle.deriv_kineticEnergy`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/KineticEnergy.lean#L84).

> The rate of change of the kinetic energy of a particle with the velocity `v(t)` is the scalar
> product of the rate of change of the momentum with the velocity.

```lean
lemma deriv_kineticEnergy {v : Time → EuclideanSpace ℝ (Fin 3)} (hv : Differentiable ℝ v)
    (t : Time) : ∂ₜ (fun t => S.kineticEnergy (v t)) t =
      ⟪∂ₜ (fun t => S.momentum (v t)) t, v t⟫_ℝ
```

## C. The rate of change along a solution

**`ClassicalMechanics.ChargedParticle.IsSolution.differentiable_kineticEnergy`**, a lemma, [line 103](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/KineticEnergy.lean#L103).

> The kinetic energy is a differentiable function of time along a solution of the equation of
> motion.

```lean
lemma IsSolution.differentiable_kineticEnergy (h : S.IsSolution E B x) :
    Differentiable ℝ fun t => S.kineticEnergy (∂ₜᵥ x t)
```

**`ClassicalMechanics.ChargedParticle.IsSolution.deriv_kineticEnergy`**, a lemma, [line 110](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/KineticEnergy.lean#L110).

> Along a solution of the equation of motion in the electric field `E` and a magnetic field the
> kinetic energy changes at the rate `q ⟪E, v⟫`, the power of the electric force on a particle of
> charge `q` with the velocity `v`.

```lean
lemma IsSolution.deriv_kineticEnergy (h : S.IsSolution E B x) (t : Time) :
    ∂ₜ (fun t => S.kineticEnergy (∂ₜᵥ x t)) t = S.charge * ⟪E t (x t), ∂ₜᵥ x t⟫_ℝ
```

## Depends on

- [The equation of motion of a charged particle](equationofmotion.md)

## Sources

- [PhyslibAlpha/ClassicalMechanics/ChargedParticle/KineticEnergy.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalMechanics/ChargedParticle/KineticEnergy.lean)
