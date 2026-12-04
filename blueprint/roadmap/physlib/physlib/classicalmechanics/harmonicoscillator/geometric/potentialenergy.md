---
declaration: module
origin: cited
lean: ClassicalMechanics.HarmonicOscillator.geometricPotentialEnergy, ClassicalMechanics.HarmonicOscillator.geometricPotentialEnergy_eq_potentialEnergy
statement: formalized
proof: formalized
---

# Geometric potential energy of the harmonic oscillator

The module `Physlib.ClassicalMechanics.HarmonicOscillator.Geometric.PotentialEnergy`, [Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/PotentialEnergy.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/PotentialEnergy.lean): 2 declarations, 2 with a docstring.

> Spring potential energy is determined by the distance from equilibrium.

## i. Overview

> At configuration `q`, the oscillator occupies the point `q.toSpace` in physical space
> `Space 1`. With equilibrium at the origin, the spring extension has magnitude
> `dist q.toSpace 0`. The geometric potential energy is half the spring constant `S.k` times
> the square of this distance. It vanishes at equilibrium and takes the same value for equal
> displacements on either side. In the global coordinate, the distance is `‖q.val‖`, so the
> geometric definition recovers `S.potentialEnergy q.val`.

## ii. Key results

> - `geometricPotentialEnergy` assigns the energy `(1 / 2) * S.k * dist q.toSpace 0 ^ 2`
>   to a configuration `q`.
> - `geometricPotentialEnergy_eq_potentialEnergy` identifies it with the coordinate potential energy.

## iv. References

> * See `Physlib.ClassicalMechanics.HarmonicOscillator.Basic` for the coordinate energy.

## A. Spring potential energy

**`ClassicalMechanics.HarmonicOscillator.geometricPotentialEnergy`**, a def, [line 51](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/PotentialEnergy.lean#L51).

> The spring potential energy is half the spring constant times the squared distance
> from the equilibrium position at the origin.

```lean
noncomputable def geometricPotentialEnergy (S : HarmonicOscillator) (q : ConfigurationSpace) : ℝ
```

**`ClassicalMechanics.HarmonicOscillator.geometricPotentialEnergy_eq_potentialEnergy`**, a lemma, [line 55](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/PotentialEnergy.lean#L55).

> The physical displacement and the global coordinate give the same spring potential energy.

```lean
lemma geometricPotentialEnergy_eq_potentialEnergy
    (S : HarmonicOscillator) (q : ConfigurationSpace) :
    S.geometricPotentialEnergy q = S.potentialEnergy q.val
```

## Depends on

- [The Classical Harmonic Oscillator](../basic.md)
- [Configuration space of the harmonic oscillator](basic.md)

## Sources

- [Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/PotentialEnergy.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ClassicalMechanics/HarmonicOscillator/Geometric/PotentialEnergy.lean)
