---
declaration: module
origin: cited
lean: ClassicalMechanics.SimplePendulum.inertia_mul_sq_deriv_eq_of_isSolution_of_deriv_zero, ClassicalMechanics.SimplePendulum.sq_deriv_eq_of_isSolution_of_deriv_zero, ClassicalMechanics.SimplePendulum.sq_deriv_eq_of_isSolution_of_deriv_zero', ClassicalMechanics.SimplePendulum.abs_angle_le_abs_initial_of_isSolution_of_deriv_zero, ClassicalMechanics.SimplePendulum.deriv_eq_zero_iff_abs_angle_eq_abs_initial, ClassicalMechanics.SimplePendulum.releasedFromRest, ClassicalMechanics.SimplePendulum.releasedFromRest_eq, ClassicalMechanics.SimplePendulum.releasedFromRest_at_zero
statement: formalized
proof: formalized
---

# The simple pendulum released from rest

The module `Physlib.ClassicalMechanics.Pendulum.SimplePendulum.ReleasedFromRest`, [Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean): 11 declarations, 11 with a docstring.

## i. Overview

> This module collects what is known about the simple pendulum released from rest at an angle
> `θ₀`, across both the exact nonlinear dynamics and the small-angle approximation.
>
> For the exact equation of motion, this module begins the identification of
> `SimplePendulum.periodFormula` with the actual period of the nonlinear pendulum, the theorem
> left open by `Physlib.ClassicalMechanics.Pendulum.SimplePendulum.PeriodFormula`. The classical
> argument (Landau & Lifshitz, §11, Problem 1) starts from the energy first integral: multiplying
> the equation of motion by the angular velocity and integrating once, using energy conservation,
> gives `θ̇² = (2g/ℓ)(cos θ - cos θ₀)` along a solution released from rest at the angle `θ₀`. That
> identity follows from energy conservation and the initial data. When `|θ₀| < π`, it combines
> with continuity to show that `|θ| ≤ |θ₀|` at all times, with equality exactly when the angular
> velocity vanishes. See the module docstring of `PeriodFormula` for the remaining milestones.
>
> For the small-angle approximation, this module also records the linearized motion released from
> rest, the cosine `θ₀ cos (ω t)`: its identification with the small-angle trajectory of the
> corresponding initial data, its initial angle and vanishing initial angular velocity, and its
> dynamics — satisfying the linearized equation of motion and being periodic with the small-angle
> period.

## ii. Key results

> - `SimplePendulum.inertia_mul_sq_deriv_eq_of_isSolution_of_deriv_zero`: along a solution `θ` of
>   the exact equation of motion with `θ 0 0 = θ₀` and released from rest,
>   `I θ̇² = 2 m g ℓ (cos θ - cos θ₀)` at every instant.
> - `SimplePendulum.sq_deriv_eq_of_isSolution_of_deriv_zero`: the same identity with the mass and
>   moment of inertia cancelled, `θ̇² = 2 ω² (cos θ - cos θ₀)`.
> - `SimplePendulum.sq_deriv_eq_of_isSolution_of_deriv_zero'`: the classical form,
>   `θ̇² = (2 g / ℓ) (cos θ - cos θ₀)`.
> - `SimplePendulum.abs_angle_le_abs_initial_of_isSolution_of_deriv_zero` bounds the absolute angle
>   by its initial value when `|θ₀| < π`.
> - `SimplePendulum.deriv_eq_zero_iff_abs_angle_eq_abs_initial` characterizes zero angular velocity
>   by equality in that bound.
> - `SimplePendulum.releasedFromRest` is the small-angle motion released from rest at angle `θ₀`,
>   the cosine `θ₀ cos (ω t)`, identified with the small-angle trajectory of the corresponding
>   initial data by `releasedFromRest_eq`, with its initial data recorded by
>   `releasedFromRest_at_zero` and `releasedFromRest_velocity_at_zero`, and its dynamics by
>   `releasedFromRest_linearizedEquationOfMotion` and `releasedFromRest_periodic`.

## iv. References

> - Landau & Lifshitz, Mechanics, 3rd ed., §11, Problem 1 (the quadrature of the energy first
>   integral on the descent).
> - The module `Physlib.ClassicalMechanics.Pendulum.SimplePendulum.PeriodFormula`, for the theorem
>   this quadrature is a first step towards.
> - The module `Physlib.ClassicalMechanics.Pendulum.SimplePendulum.SmallAngle`, for the small-angle
>   approximation and its solution theory, of which section B is a specialization.

## A. The nonlinear motion released from rest

### A.1. The energy first integral

> A solution released from rest at the angle `θ₀` has, at the initial instant, vanishing kinetic
> energy and potential energy `m g ℓ (1 - cos θ₀)`; by energy conservation this total is carried
> unchanged to every later instant, and reading off the kinetic energy there gives the quadrature.
> The computation is the same rearrangement used throughout `SimplePendulum.Basic`, so no new
> analytic input is needed here, only the two special values of the energy at time `0`.

**`ClassicalMechanics.SimplePendulum.inertia_mul_sq_deriv_eq_of_isSolution_of_deriv_zero`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean#L107).

> Along a solution of the simple pendulum with `θ 0 0 = θ₀` and released from rest,
> `∂ₜ θ 0 = 0`, the energy first integral holds at every instant in the form
> `I θ̇² = 2 m g ℓ (cos θ - cos θ₀)`, with the moment of inertia `I` and the mass `m` not yet
> cancelled. This is read off from energy conservation (`IsSolution.energy_eq`) at the two
> special values of the energy at time `0`: zero kinetic energy and potential energy
> `m g ℓ (1 - cos θ₀)`.

```lean
lemma inertia_mul_sq_deriv_eq_of_isSolution_of_deriv_zero
    {θ : Time → EuclideanSpace ℝ (Fin 1)} {θ₀ : ℝ} (h : S.IsSolution θ) (hx0 : θ 0 0 = θ₀)
    (hv0 : ∂ₜ θ 0 = 0) (t : Time) :
    S.inertia * (∂ₜ θ t 0) ^ 2 = 2 * (S.m * S.g * S.ℓ) * (Real.cos (θ t 0) - Real.cos θ₀)
```

**`ClassicalMechanics.SimplePendulum.sq_deriv_eq_of_isSolution_of_deriv_zero`**, a lemma, [line 120](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean#L120).

> Along a solution of the simple pendulum with `θ 0 0 = θ₀` and released from rest,
> `∂ₜ θ 0 = 0`, the energy first integral holds with the mass cancelled,
> `θ̇² = 2 ω² (cos θ - cos θ₀)`, where `ω = √(g/ℓ)`.

```lean
lemma sq_deriv_eq_of_isSolution_of_deriv_zero
    {θ : Time → EuclideanSpace ℝ (Fin 1)} {θ₀ : ℝ} (h : S.IsSolution θ) (hx0 : θ 0 0 = θ₀)
    (hv0 : ∂ₜ θ 0 = 0) (t : Time) :
    (∂ₜ θ t 0) ^ 2 = 2 * S.ω ^ 2 * (Real.cos (θ t 0) - Real.cos θ₀)
```

**`ClassicalMechanics.SimplePendulum.sq_deriv_eq_of_isSolution_of_deriv_zero'`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean#L132).

> Along a solution of the simple pendulum with `θ 0 0 = θ₀` and released from rest,
> `∂ₜ θ 0 = 0`, the energy first integral in the classical `g / ℓ` form:
> `θ̇² = (2 g / ℓ) (cos θ - cos θ₀)`.

```lean
lemma sq_deriv_eq_of_isSolution_of_deriv_zero'
    {θ : Time → EuclideanSpace ℝ (Fin 1)} {θ₀ : ℝ} (h : S.IsSolution θ) (hx0 : θ 0 0 = θ₀)
    (hv0 : ∂ₜ θ 0 = 0) (t : Time) :
    (∂ₜ θ t 0) ^ 2 = 2 * (S.g / S.ℓ) * (Real.cos (θ t 0) - Real.cos θ₀)
```

### A.2. Amplitude bound and turning points

> Below the inverted position, the initial energy is smaller than the potential energy at either
> angle `±π`. By continuity the angle stays in `(-π, π)`. On this interval the cosine decreases
> as the absolute angle increases, so the first integral bounds the absolute angle by its initial
> value and determines when the angular velocity vanishes.

**`ClassicalMechanics.SimplePendulum.abs_angle_le_abs_initial_of_isSolution_of_deriv_zero`**, a lemma, [line 151](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean#L151).

> A nonlinear pendulum released from rest at an absolute angle less than `π` stays within
> its initial amplitude.

```lean
lemma abs_angle_le_abs_initial_of_isSolution_of_deriv_zero
    {θ : Time → EuclideanSpace ℝ (Fin 1)} {θ₀ : ℝ} (h : S.IsSolution θ) (hx0 : θ 0 0 = θ₀)
    (hv0 : ∂ₜ θ 0 = 0) (hθ₀ : |θ₀| < π) (t : Time) : |θ t 0| ≤ |θ₀|
```

**`ClassicalMechanics.SimplePendulum.deriv_eq_zero_iff_abs_angle_eq_abs_initial`**, a lemma, [line 180](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean#L180).

> For a nonlinear pendulum released from rest at an absolute angle less than `π`, the angular
> velocity vanishes exactly when the absolute angle equals its initial value.

```lean
lemma deriv_eq_zero_iff_abs_angle_eq_abs_initial
    {θ : Time → EuclideanSpace ℝ (Fin 1)} {θ₀ : ℝ} (h : S.IsSolution θ) (hx0 : θ 0 0 = θ₀)
    (hv0 : ∂ₜ θ 0 = 0) (hθ₀ : |θ₀| < π) (t : Time) :
    ∂ₜ θ t 0 = 0 ↔ |θ t 0| = |θ₀|
```

## B. The linearized motion released from rest

> The classical small-angle experiment: the pendulum is displaced to an angle `θ₀` and released
> from rest. Its small-angle motion is the cosine `θ₀ cos (ω t)`, the small-angle trajectory of
> the initial conditions with initial angle `θ₀` and zero initial angular velocity; it starts at
> the angle `θ₀` with vanishing angular velocity, and satisfies the linearized equation of
> motion.

### B.1. The motion and its identification with the small-angle trajectory

**`ClassicalMechanics.SimplePendulum.releasedFromRest`**, a def, [line 216](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean#L216).

> The small-angle motion of the pendulum released from rest at initial angle `θ₀`: the
> cosine `θ₀ cos (ω t)` of angular frequency `ω`.

```lean
noncomputable def releasedFromRest (θ₀ : ℝ) : Time → EuclideanSpace ℝ (Fin 1)
```

**`ClassicalMechanics.SimplePendulum.releasedFromRest_eq`**, a lemma, [line 221](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean#L221).

> The motion released from rest at angle `θ₀` is the small-angle trajectory of the initial
> conditions with initial angle `θ₀` and zero initial angular velocity.

```lean
lemma releasedFromRest_eq (θ₀ : ℝ) :
    S.releasedFromRest θ₀ = S.smallAngleTrajectory ⟨EuclideanSpace.single 0 θ₀, 0⟩
```

### B.2. Initial data and dynamics

**`ClassicalMechanics.SimplePendulum.releasedFromRest_at_zero`**, a lemma, [line 236](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean#L236).

> At time `0` the motion released from rest at angle `θ₀` is at the angle `θ₀`.

```lean
lemma releasedFromRest_at_zero (θ₀ : ℝ) :
    S.releasedFromRest θ₀ 0 = EuclideanSpace.single 0 θ₀
```

**`ClassicalMechanics.SimplePendulum.releasedFromRest_velocity_at_zero`**, a lemma, [line 243](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean#L243).

> The motion released from rest at angle `θ₀` is genuinely released from rest: its angular
> velocity at time `0` vanishes.

```lean
lemma releasedFromRest_velocity_at_zero (θ₀ : ℝ) : ∂ₜ (S.releasedFromRest θ₀) 0 = 0
```

**`ClassicalMechanics.SimplePendulum.releasedFromRest_linearizedEquationOfMotion`**, a lemma, [line 249](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean#L249).

> The motion released from rest at angle `θ₀` satisfies the linearized equation of
> motion.

```lean
lemma releasedFromRest_linearizedEquationOfMotion (θ₀ : ℝ) :
    S.LinearizedEquationOfMotion (S.releasedFromRest θ₀)
```

**`ClassicalMechanics.SimplePendulum.releasedFromRest_periodic`**, a lemma, [line 256](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean#L256).

> The motion released from rest at angle `θ₀` is periodic with the small-angle period: after
> each time `2π √(ℓ/g)` the motion returns to the angle `θ₀` with zero angular velocity.

```lean
lemma releasedFromRest_periodic (θ₀ : ℝ) :
    Function.Periodic (S.releasedFromRest θ₀) (S.smallAnglePeriod : Time)
```

## Depends on

- [Small-angle motion of the simple gravity pendulum](smallangle.md)

## Sources

- [Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/Pendulum/SimplePendulum/ReleasedFromRest.lean)
