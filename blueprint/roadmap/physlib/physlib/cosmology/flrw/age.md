---
declaration: module
origin: cited
lean: Cosmology.FLRW.FriedmannEquation.age, Cosmology.FLRW.FriedmannEquation.age_eq, Cosmology.FLRW.FriedmannEquation.age_reducedHubble_einsteinDeSitter, Cosmology.FLRW.FriedmannEquation.age_reducedHubble_radiation
statement: formalized
proof: formalized
---

# The age of the universe

The module `Physlib.Cosmology.FLRW.Age`, [Physlib/Cosmology/FLRW/Age.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Cosmology/FLRW/Age.lean): 4 declarations, 4 with a docstring.

## i. Overview

> Integrating `dt = da / (a H)` from `a = 0` to the present value of the scale factor, with
> `H = H₀ E(a / a₀)` for a reduced Hubble function `E` (for instance `reducedHubble` of
> `Physlib.Cosmology.FLRW.ReducedHubble`), gives the age of the universe
> `t₀ = H₀⁻¹ ∫₀¹ dx / (x E(x))`. It is proportional to `1 / H₀`: the dimensionless integral depends
> only on the shape of `E`.
>
> The age is defined here for an arbitrary function `E`, as an interval integral; no convergence
> is asserted.

## ii. Key results

> - `age`: `t₀ = H₀⁻¹ ∫₀¹ dx / (x E(x))`.
> - `age_eq`: `t₀ ∝ 1 / H₀`.
> - `age_reducedHubble_einsteinDeSitter`: a universe of matter alone (`E(x) = x^(-3/2)`) has age
>   `t₀ = 2 / (3 H₀)`.
> - `age_reducedHubble_radiation`: a universe of radiation alone (`E(x) = x⁻²`) has age
>   `t₀ = 1 / (2 H₀)`.

## iv. References

> * D. Tong, Lectures on Cosmology, §1.3.1. [ref: tong\_cosmology]

## A. The age of the universe

**`Cosmology.FLRW.FriedmannEquation.age`**, a def, [line 58](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Cosmology/FLRW/Age.lean#L58).

> The age of the universe `t₀ = H₀⁻¹ ∫₀¹ dx / (x E(x))` for a reduced Hubble function `E`:
> the time elapsed since `a = 0`, obtained by integrating `dt = da / (a H)` with
> `H = H₀ E(a / a₀)` (interval integral; no convergence is asserted here).

```lean
noncomputable def age (H₀ : ℝ) (E : ℝ → ℝ) : ℝ
```

**`Cosmology.FLRW.FriedmannEquation.age_eq`**, a lemma, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Cosmology/FLRW/Age.lean#L62).

> The age is proportional to `1 / H₀`.

```lean
lemma age_eq (H₀ : ℝ) (E : ℝ → ℝ) : age H₀ E = (1 / H₀) * age 1 E
```

## B. Universes of a single component

**`Cosmology.FLRW.FriedmannEquation.age_reducedHubble_einsteinDeSitter`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Cosmology/FLRW/Age.lean#L74).

> In a universe of matter alone (the Einstein-de Sitter universe), with reduced Hubble function
> `E(x) = x^(-3/2)`, the age of the universe is `t₀ = 2 / (3 H₀)`.

```lean
lemma age_reducedHubble_einsteinDeSitter (H₀ : ℝ) :
    age H₀ (reducedHubble 0 1 0 0) = 2 / (3 * H₀)
```

**`Cosmology.FLRW.FriedmannEquation.age_reducedHubble_radiation`**, a lemma, [line 92](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Cosmology/FLRW/Age.lean#L92).

> In a universe of radiation alone, with reduced Hubble function `E(x) = x⁻²`, the age of the
> universe is `t₀ = 1 / (2 H₀)`.

```lean
lemma age_reducedHubble_radiation (H₀ : ℝ) :
    age H₀ (reducedHubble 0 0 1 0) = 1 / (2 * H₀)
```

## Depends on

- [The reduced Hubble function of the standard cosmological model](reducedhubble.md)

## Sources

- [Physlib/Cosmology/FLRW/Age.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Cosmology/FLRW/Age.lean)
