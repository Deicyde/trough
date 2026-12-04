---
declaration: module
origin: cited
lean: ClassicalMechanics.HarmonicOscillator.geometricLagrangian, ClassicalMechanics.HarmonicOscillator.geometricLagrangian_eq_lagrangian, ClassicalMechanics.HarmonicOscillator.contMDiff_geometricLagrangian
statement: formalized
proof: formalized
---

# Geometric Lagrangian of the harmonic oscillator

The module `Physlib.ClassicalMechanics.HarmonicOscillator.Geometric.Lagrangian`, [Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/Lagrangian.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/Lagrangian.lean): 3 declarations, 3 with a docstring.

> The oscillator Lagrangian is its kinetic energy minus its spring potential energy.

## i. Overview

> At a configuration `q` with tangent velocity `v`, the mass metric determines the kinetic
> energy and the displacement from equilibrium determines the spring potential energy.

## ii. Key results

> - `geometricLagrangian` gives kinetic energy minus spring potential energy at a tangent vector.
> - `geometricLagrangian_eq_lagrangian` identifies it with the coordinate Lagrangian at every time.
> - `contMDiff_geometricLagrangian` establishes smoothness on the tangent bundle.

## iv. References

> * See `Physlib.ClassicalMechanics.HarmonicOscillator.Basic` for the coordinate Lagrangian.

## A. Geometric Lagrangian

**`ClassicalMechanics.HarmonicOscillator.geometricLagrangian`**, a def, [line 47](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/Lagrangian.lean#L47).

> The kinetic energy of the tangent velocity `v` minus the spring potential energy at `q`.

```lean
noncomputable def geometricLagrangian
    (S : HarmonicOscillator) (q : ConfigurationSpace)
    (v : TangentSpace 𝓘(ℝ, EuclideanSpace ℝ (Fin 1)) q) : ℝ
```

**`ClassicalMechanics.HarmonicOscillator.geometricLagrangian_eq_lagrangian`**, a lemma, [line 54](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/Lagrangian.lean#L54).

> In global position and velocity coordinates, the geometric Lagrangian agrees with the
> oscillator's coordinate Lagrangian at every time `t`.

```lean
lemma geometricLagrangian_eq_lagrangian
    (S : HarmonicOscillator) (q : ConfigurationSpace)
    (v : TangentSpace 𝓘(ℝ, EuclideanSpace ℝ (Fin 1)) q)
    (t : Time) :
    S.geometricLagrangian q v = S.lagrangian t q.val (tangentCoord q v)
```

**`ClassicalMechanics.HarmonicOscillator.contMDiff_geometricLagrangian`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/Lagrangian.lean#L63).

> The geometric Lagrangian is smooth on the tangent bundle of the configuration space.

```lean
lemma contMDiff_geometricLagrangian
    (S : HarmonicOscillator) :
    ContMDiff (𝓡 1).tangent 𝓘(ℝ, ℝ) ∞
      (fun p : TangentBundle (𝓡 1) ConfigurationSpace =>
        S.geometricLagrangian p.1 p.2)
```

## Depends on

- [Geometric kinetic energy of the harmonic oscillator](kineticenergy.md)
- [Geometric potential energy of the harmonic oscillator](potentialenergy.md)

## Sources

- [Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/Lagrangian.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/Lagrangian.lean)
