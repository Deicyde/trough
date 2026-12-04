---
declaration: module
origin: cited
lean: ClassicalMechanics.PointParticle.NewtonianSystem, ClassicalMechanics.PointParticle.NewtonianSystem.Vector, ClassicalMechanics.PointParticle.NewtonianSystem.Particle, ClassicalMechanics.PointParticle.NewtonianSystem.Particle.mass, ClassicalMechanics.PointParticle.NewtonianSystem.Particle.pos, ClassicalMechanics.PointParticle.NewtonianSystem.Particle.velocity, ClassicalMechanics.PointParticle.NewtonianSystem.Particle.acceleration, ClassicalMechanics.PointParticle.NewtonianSystem.Particle.momentum
statement: formalized
proof: formalized
---

# Newtonian point-particle systems

The module `Physlib.ClassicalMechanics.PointParticle.NewtonianSystem.Basic`, [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean): 33 declarations (3 instances with no name), 31 with a docstring.

> Particles and their forces in an inertial reference frame.

## i. Overview

> This module defines `NewtonianSystem`, consisting of an inertial reference frame, a finite
> collection of point particles, and the internal and external forces acting on
> them. Particles carry masses and positions over time; forces carry vector values
> over time and identify the particles they act on.
>
> Newton's second law requires the net force on each particle to equal its mass
> times its acceleration. Newton's third law requires the multiset of internal
> forces to be invariant under equal-and-opposite reversal.
>
> Particles and forces are stored in multisets. For example, if two identical springs
> connect the same pair of particles, the net force on either particle must count
> both spring forces, even though they are equal.
>
> Many classical systems are specified by constraints rather than explicit position
> and force functions. Such models can be formalized as conditions on `NewtonianSystem`
> values: which particles and forces are present, geometric constraints such as
> fixed distances, and restrictions on the forces such as centrality.
>
> Results can be proved for arbitrary systems satisfying these conditions. An
> existence proof establishes that a satisfying system exists for given parameters
> and initial conditions; choice can then be used to select one. Explicit formulas
> for the positions and forces are not required to state the conditions or to
> reason about systems satisfying them.

## ii. Key results

> - `internalForce_sum_zero` gives the cancellation of all internal forces.
> - `hasDerivAt_momentum` gives the net external force as the derivative of total momentum.

## iv. References

> * [ref: goldstein\_classicalmechanics], Chapter 1.

## A. Systems

**`ClassicalMechanics.PointParticle.NewtonianSystem`**, a structure, [line 75](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L75).

> A finite system of point particles satisfying Newton's laws.

```lean
structure NewtonianSystem (d : ℕ) where
  /-- The system's reference frame. -/
  frame : ReferenceFrame d
  frame_inertial : frame.IsInertial
  /-- The particles in the system. -/
  particles : Multiset frame.Particle
  /-- Forces between particles in the system. -/
  internalForces : Multiset (frame.InternalForce particles)
  /-- Forces on the system from external sources. -/
  externalForces : Multiset (frame.Force particles)
  /-- Newton's second law: the net force on each particle equals its mass times its acceleration. -/
  newton_second_law : ∀ particle : particles,
    netForce particle internalForces externalForces = particle.1.mass • particle.1.acceleration
  /-- Newton's third law: internal forces and their reverses occur with equal multiplicities. -/
  newton_third_law : internalForces.map .reverse = internalForces
```

## B. System particles

**`ClassicalMechanics.PointParticle.NewtonianSystem.Vector`**, an abbrev, [line 100](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L100).

> Vectors in the system's frame.

```lean
abbrev Vector
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle`**, an abbrev, [line 103](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L103).

> A particle in `system`.

```lean
abbrev Particle : Type
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.mass`**, a def, [line 110](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L110).

> The particle's mass.

```lean
def mass : ℝ+
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.pos`**, a def, [line 113](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L113).

> The particle's position at `t`.

```lean
def pos : system.Vector
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.velocity`**, a def, [line 116](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L116).

> The particle's velocity at `t`.

```lean
def velocity : system.Vector
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.acceleration`**, a def, [line 119](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L119).

> The particle's acceleration at `t`.

```lean
def acceleration : system.Vector
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Particle.momentum`**, a def, [line 122](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L122).

> The particle's momentum at `t`.

```lean
def momentum : system.Vector
```

## C. System forces

**`ClassicalMechanics.PointParticle.NewtonianSystem.Force`**, an abbrev, [line 131](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L131).

> A force in `system`.

```lean
abbrev Force : Type
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Force.inner`**, a def, [line 139](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L139).

> The underlying force.

```lean
def inner : system.frame.Force system.Particle
```

**An instance with no name**, [line 142](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L142).

```lean
instance : Coe system.Force (system.frame.Force system.Particle)
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Force.value`**, a def, [line 145](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L145).

> The force at `t`.

```lean
def value (t : ℝ) : system.Vector
```

**An instance with no name**, [line 147](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L147).

```lean
instance : CoeFun system.Force (fun _ => ℝ → system.Vector)
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Force.target`**, a def, [line 151](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L151).

> The force's target.

```lean
def target : system.Particle
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Force.Internal`**, a def, [line 154](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L154).

> Whether `force` is internal.

```lean
def Internal : Prop
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.Force.External`**, a def, [line 157](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L157).

> Whether `force` is external.

```lean
def External : Prop
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.InternalForce`**, an abbrev, [line 162](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L162).

> An internal force in `system`.

```lean
abbrev InternalForce : Type
```

**An instance with no name**, [line 169](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L169).

> View an internal force as a system force.

```lean
instance : Coe system.InternalForce system.Force
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.InternalForce.value`**, a def, [line 172](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L172).

> The force at `t`.

```lean
def value (t : ℝ) : system.Vector
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.InternalForce.target`**, a def, [line 175](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L175).

> The force's target.

```lean
def target : system.Particle
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.InternalForce.source`**, a def, [line 178](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L178).

> The force's source.

```lean
def source : system.Particle
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.InternalForce.reverse_count_eq`**, a lemma, [line 181](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L181).

> A force and its reverse have the same multiplicity.

```lean
lemma reverse_count_eq :
    system.internalForces.count force.1.reverse = system.internalForces.count force.1
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.InternalForce.reverse`**, a def, [line 190](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L190).

> The reverse force.

```lean
def reverse : system.InternalForce
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.InternalForce.Central`**, a def, [line 194](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L194).

> Whether the force lies along the line joining its source and target.

```lean
def Central : Prop
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.internalForce_sum_zero`**, a lemma, [line 200](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L200).

> The internal forces cancel in pairs by Newton's third law.

```lean
lemma internalForce_sum_zero (t : ℝ) :
    (system.internalForces.map (fun f => f.value t)).sum = 0
```

## D. Aggregate quantities

**`ClassicalMechanics.PointParticle.NewtonianSystem.mass`**, a def, [line 221](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L221).

> Total mass.

```lean
def mass : ℝ
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.momentum`**, a def, [line 225](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L225).

> Total momentum at `t`.

```lean
def momentum : system.Vector
```

### D.1. Net external force

**`ClassicalMechanics.PointParticle.NewtonianSystem.netExternalForce`**, a def, [line 233](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L233).

> Net external force at `t`.

```lean
def netExternalForce : system.Vector
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.netExternalForce_eq_sum`**, a lemma, [line 237](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L237).

> The net external force is the sum over the multiset of external forces.

```lean
lemma netExternalForce_eq_sum :
    system.netExternalForce t = (system.externalForces.map (fun f => f.value t)).sum
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.netExternalForce_eq_zero_of_externalForces_eq_zero`**, a lemma, [line 246](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L246).

> If there are no external forces, their resultant vanishes.

```lean
lemma netExternalForce_eq_zero_of_externalForces_eq_zero (hExt : system.externalForces = 0) :
    system.netExternalForce = 0
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.sum_mass_acceleration_eq_netExternalForce`**, a lemma, [line 253](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L253).

> The sum of mass times acceleration equals the net external force.

```lean
lemma sum_mass_acceleration_eq_netExternalForce :
    ∑ p : system.Particle, p.mass.val • p.acceleration t = system.netExternalForce t
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.sum_mass_acceleration_eq_zero_of_externalForces_eq_zero`**, a lemma, [line 265](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L265).

> With no external forces, the sum of mass times acceleration vanishes.

```lean
lemma sum_mass_acceleration_eq_zero_of_externalForces_eq_zero
    (hExt : system.externalForces = 0) (t : ℝ) :
    ∑ p : system.Particle, p.mass.val • p.acceleration t = 0
```

**`ClassicalMechanics.PointParticle.NewtonianSystem.hasDerivAt_momentum`**, a lemma, [line 272](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean#L272).

> The time derivative of total momentum is the net external force.

```lean
lemma hasDerivAt_momentum : HasDerivAt system.momentum (system.netExternalForce t) t
```

## Depends on

- [Forces](../../force.md)
- [Point particles](../basic.md)

## Sources

- [Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Basic.lean)
