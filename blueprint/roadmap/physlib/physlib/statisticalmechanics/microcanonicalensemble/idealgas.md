---
declaration: module
origin: cited
lean: IdealGas.ideal_gas_law, IdealGas, IdealGas.partitionZ_eq, IdealGas.internalU_eq, IdealGas.helmholtzA_eq, IdealGas.entropyS_eq, IdealGas.ZIntegrable
statement: formalized
proof: formalized
---

# Ideal gas as a Micro Canonical Ensemble

The module `Physlib.StatisticalMechanics.MicroCanonicalEnsemble.IdealGas`, [Physlib/StatisticalMechanics/MicroCanonicalEnsemble/IdealGas.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/MicroCanonicalEnsemble/IdealGas.lean): 7 declarations, 6 with a docstring, 1 listed as significant.

> In this module we give the

**`IdealGas`**, a def, [line 25](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/MicroCanonicalEnsemble/IdealGas.lean#L25).

> The Hamiltonian for an ideal gas: particles live in a cube of volume V^(1/3), and each
> contributes an energy p^2/2. The per-particle mass is normalized to 1.

```lean
def IdealGas : NVEHamiltonian
```

**`IdealGas.partitionZ_eq`**, a lemma, [line 56](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/MicroCanonicalEnsemble/IdealGas.lean#L56).

> The partition function Z for an ideal gas.

```lean
lemma partitionZ_eq (hV : 0 < V) (hβ : 0 < β) :
    IdealGas.partitionZ (n,V) β = V ^ n * (2 * Real.pi / β) ^ (3 * n / 2 : ℝ)
```

**`IdealGas.internalU_eq`**, a lemma, [line 180](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/MicroCanonicalEnsemble/IdealGas.lean#L180).

> The internal energy of an ideal gas, `U = 3 n / (2 β)`, which is `(3/2) n T` at `β = 1 / T`.
> Each of the `3 n` momentum components contributes `1 / (2 β)`, as expected from equipartition,
> and `U` does not depend on the volume.

```lean
lemma internalU_eq (hV : 0 < V) (hβ : 0 < β) :
    IdealGas.internalU (n,V) β = 3 * n / (2 * β)
```

**`IdealGas.helmholtzA_eq`**, a lemma, [line 193](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/MicroCanonicalEnsemble/IdealGas.lean#L193).

> The Helmholtz Free Energy A for an ideal gas.

```lean
lemma helmholtzA_eq (hV : 0 < V) (hT : 0 < T) : IdealGas.helmholtzA (n,V) T =
    -n * T * (Real.log V + (3/2) * Real.log (2 * Real.pi * T))
```

**`IdealGas.entropyS_eq`**, a lemma, [line 205](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/MicroCanonicalEnsemble/IdealGas.lean#L205).

> The entropy of an ideal gas, `S = n (log V + (3/2) log (2 π T) + 3/2)`.
>
> This differs from the Sackur-Tetrode entropy in two ways. The particles are distinguishable, so
> the partition function has no factor `1 / n!`, and `S` is not extensive. The phase-space volume
> is not divided by a power of Planck's constant, which shifts `S` by a constant per particle.

```lean
lemma entropyS_eq (hV : 0 < V) (hT : 0 < T) : IdealGas.entropyS (n,V) T =
    n * (Real.log V + (3/2) * Real.log (2 * Real.pi * T) + 3/2)
```

**`IdealGas.ZIntegrable`**, a lemma, [line 216](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/MicroCanonicalEnsemble/IdealGas.lean#L216).

```lean
lemma ZIntegrable (hV : 0 < V) (hβ : 0 < β) : IdealGas.ZIntegrable (n,V) β
```

**`IdealGas.ideal_gas_law`**, a theorem, [line 227](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/MicroCanonicalEnsemble/IdealGas.lean#L227). Listed as a significant result in [Theorems.txt](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/scripts/lint/exemptions/Theorems.txt).

> The ideal gas law: PV = nRT. In our unitsless system, R = 1.

```lean
theorem ideal_gas_law (hV : 0 < V) (hT : 0 < T) :
    let P := IdealGas.pressure (n,V) T;
    let R := 1;
    P * V = n * R * T
```

## Depends on

- [The theormodynamical quantities of a microcanonical ensemble](thermoquantities.md)

## Sources

- [Physlib/StatisticalMechanics/MicroCanonicalEnsemble/IdealGas.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/StatisticalMechanics/MicroCanonicalEnsemble/IdealGas.lean)
