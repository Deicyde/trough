---
declaration: module
origin: cited
lean: CanonicalEnsemble.twoState, CanonicalEnsemble.twoState_partitionFunction_apply, CanonicalEnsemble.twoState_partitionFunction_apply_eq_cosh, CanonicalEnsemble.twoState_energy_fst, CanonicalEnsemble.twoState_energy_snd, CanonicalEnsemble.twoState_probability_fst, CanonicalEnsemble.twoState_probability_snd, CanonicalEnsemble.twoState_meanEnergy_eq
statement: formalized
proof: formalized
---

# Two-state canonical ensemble

The module `Physlib.StatisticalMechanics.CanonicalEnsemble.TwoState`, [Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean): 15 declarations (1 instance with no name), 9 with a docstring.

> This module contains the definitions and properties related to the two-state
> canonical ensemble.

**`CanonicalEnsemble.twoState`**, a def, [line 29](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L29).

> The canonical ensemble corresponding to state system, with one state of energy
> `E₀` and the other state of energy `E₁`.

```lean
noncomputable def twoState (E₀ E₁ : ℝ) : CanonicalEnsemble (Fin 2)
```

**An instance with no name**, [line 35](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L35).

```lean
instance {E₀ E₁} : IsFinite (twoState E₀ E₁)
```

**`CanonicalEnsemble.twoState_partitionFunction_apply`**, a lemma, [line 40](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L40).

```lean
lemma twoState_partitionFunction_apply (E₀ E₁ : ℝ) (T : Temperature) :
    (twoState E₀ E₁).partitionFunction kB T = exp (- β kB T * E₀) + exp (- β kB T * E₁)
```

**`CanonicalEnsemble.twoState_partitionFunction_apply_eq_cosh`**, a lemma, [line 45](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L45).

```lean
lemma twoState_partitionFunction_apply_eq_cosh (E₀ E₁ : ℝ) (T : Temperature) :
    (twoState E₀ E₁).partitionFunction kB T =
    2 * exp (- β kB T * (E₀ + E₁) / 2) * cosh (β kB T * (E₁ - E₀) / 2)
```

**`CanonicalEnsemble.twoState_energy_fst`**, a lemma, [line 54](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L54).

```lean
lemma twoState_energy_fst (E₀ E₁ : ℝ) : (twoState E₀ E₁).energy 0 = E₀
```

**`CanonicalEnsemble.twoState_energy_snd`**, a lemma, [line 58](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L58).

```lean
lemma twoState_energy_snd (E₀ E₁ : ℝ) : (twoState E₀ E₁).energy 1 = E₁
```

**`CanonicalEnsemble.twoState_probability_fst`**, a lemma, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L62).

> Probability of the first state (energy `E₀`) in closed form.

```lean
lemma twoState_probability_fst (E₀ E₁ : ℝ) (T : Temperature) :
    (twoState E₀ E₁).probability kB T 0 = 1 / 2 * (1 + Real.tanh (β kB T * (E₁ - E₀) / 2))
```

**`CanonicalEnsemble.twoState_probability_snd`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L79).

> Probability of the second state (energy `E₁`) in closed form.

```lean
lemma twoState_probability_snd (E₀ E₁ : ℝ) (T : Temperature) :
    (twoState E₀ E₁).probability kB T 1 = 1 / 2 * (1 - Real.tanh (β kB T * (E₁ - E₀) / 2))
```

**`CanonicalEnsemble.twoState_meanEnergy_eq`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L95).

```lean
lemma twoState_meanEnergy_eq (E₀ E₁ : ℝ) (T : Temperature) :
    (twoState E₀ E₁).meanEnergy kB T =
    (E₀ + E₁) / 2 - (E₁ - E₀) / 2 * Real.tanh (β kB T * (E₁ - E₀) / 2)
```

**`CanonicalEnsemble.twoState_energyVariance_eq`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L106).

> The energy variance of the two-state canonical ensemble in closed form.
>
> Since `β kB 0 = 0`, at `T = 0` the right-hand side is `(E₁ - E₀) ^ 2 / 4`,
> the same value as in the infinite-temperature limit.

```lean
lemma twoState_energyVariance_eq (E₀ E₁ : ℝ) (T : Temperature) :
    (twoState E₀ E₁).energyVariance kB T =
    (E₁ - E₀) ^ 2 / (4 * Real.cosh (β kB T * (E₁ - E₀) / 2) ^ 2)
```

**`CanonicalEnsemble.twoState_heatCapacity_eq`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L132).

> The heat capacity of the two-state canonical ensemble in closed form: `k_B x² / cosh² x`,
> where `x` is half the energy gap divided by the thermal energy `k_B T`. As a function of
> temperature it has a peak, known as the Schottky anomaly.
>
> The temperature is taken positive, as required by the fluctuation-dissipation theorem, from
> which the result follows.

```lean
lemma twoState_heatCapacity_eq (E₀ E₁ : ℝ) (T : Temperature) (hT : 0 < T.val) :
    (twoState E₀ E₁).heatCapacity kB T =
    (kB : ℝ) * (β kB T * (E₁ - E₀) / 2) ^ 2 / Real.cosh (β kB T * (E₁ - E₀) / 2) ^ 2
```

**`CanonicalEnsemble.twoState_entropy_eq`**, a lemma, [line 145](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L145).

> A simplification of the `entropy` of the two-state canonical ensemble.
>
> Since `β kB 0 = 0`, at `T = 0` the right-hand side evaluates to `kB * Real.log 2`.
> See `twoState_entropy_eq_T_neq_zero` for the same statement carrying `T ≠ 0`.

```lean
lemma twoState_entropy_eq (E₀ E₁ : ℝ) (T : Temperature) :
    (twoState E₀ E₁).thermodynamicEntropy kB T =
      (kB : ℝ) * (Real.log (2 * Real.cosh (β kB T * (E₁ - E₀) / 2))
        - β kB T * (E₁ - E₀) / 2 * Real.tanh (β kB T * (E₁ - E₀) / 2))
```

**`CanonicalEnsemble.twoState_entropy_eq_T_neq_zero`**, a lemma, [line 167](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L167).

> An instance of `twoState_entropy_eq` assuming T ≠ 0

```lean
lemma twoState_entropy_eq_T_neq_zero (E₀ E₁ : ℝ) (T : Temperature) (_ : T ≠ 0) :
    (twoState E₀ E₁).thermodynamicEntropy kB T =
      (kB : ℝ) * (Real.log (2 * Real.cosh (β kB T * (E₁ - E₀) / 2))
        - β kB T * (E₁ - E₀) / 2 * Real.tanh (β kB T * (E₁ - E₀) / 2))
```

**`CanonicalEnsemble.twoState_helmholtzFreeEnergy_eq`**, a lemma, [line 174](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L174).

> A simplification of the `helmholtzFreeEnergy` of the two-state canonical ensemble.

```lean
lemma twoState_helmholtzFreeEnergy_eq (E₀ E₁ : ℝ) (T : Temperature) :
    (twoState E₀ E₁).helmholtzFreeEnergy kB T =
      (β kB T  * (E₀ + E₁) / 2 - Real.log
          (2 * Real.cosh (β kB T * (E₁ - E₀) / 2))) / β kB T
```

**`CanonicalEnsemble.twoState_helmholtzFreeEnergy_eq_T_neq_zero`**, a lemma, [line 199](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean#L199).

> An instance of `twoState_helmholtzFreeEnergy_eq` assuming T ≠ 0

```lean
lemma twoState_helmholtzFreeEnergy_eq_T_neq_zero (E₀ E₁ : ℝ) (T : Temperature) (Th : T ≠ 0) :
    (twoState E₀ E₁).helmholtzFreeEnergy kB T =
      (E₀ + E₁) / 2 - Real.log (2 * Real.cosh (β kB T * (E₁ - E₀) / 2)) / β kB T
```

## Depends on

- [Finite Canonical Ensemble](finite.md)

## Sources

- [Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/CanonicalEnsemble/TwoState.lean)
