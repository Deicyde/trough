---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Linearized.newtonianPerturbation, GeneralRelativity.Metrics.Linearized.newtonianPerturbation_hComp_self, GeneralRelativity.Metrics.Linearized.newtonianPerturbation_hComp_of_ne
statement: formalized
proof: formalized
---

# Weak-field Newtonian perturbation

The module `PhyslibAlpha.Relativity.General.Metrics.Linearized.NewtonianPerturbation`, [PhyslibAlpha/Relativity/General/Metrics/Linearized/NewtonianPerturbation.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/NewtonianPerturbation.lean): 3 declarations, 3 with a docstring.

## i. Overview

> A weak potential `Φ` enters the metric through the isotropic diagonal perturbation
> `h_{μν} = -2 Φ δ_{μν}`, the static weak-field limit whose `00` component reproduces the Newtonian
> potential of a slowly moving source. The module records the components of the perturbation: the
> diagonal ones are `-2Φ` and the off-diagonal ones vanish.

## ii. Key results

> - `newtonianPerturbation` : weak-field isotropic Newtonian metric perturbation.
> - `newtonianPerturbation_hComp_self` : the diagonal components `h_{μμ} = -2Φ`.
> - `newtonianPerturbation_hComp_of_ne` : the off-diagonal components vanish.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18.
>   [ref: mtw\_1973\_gravitation]

## A. Weak-field Newtonian perturbation

> A weak potential `Φ` enters the metric through the isotropic diagonal perturbation
> `h_{μν} = -2 Φ δ_{μν}`, the static weak-field limit whose `00` component reproduces the Newtonian
> potential of a slowly moving source.

**`GeneralRelativity.Metrics.Linearized.newtonianPerturbation`**, a def, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/NewtonianPerturbation.lean#L62).

> Weak-field isotropic Newtonian metric perturbation `h_{μν} = -2 Φ δ_{μν}`.

```lean
noncomputable def newtonianPerturbation (Φ : SpaceTime d → ℝ) : MetricPerturbation d
```

**`GeneralRelativity.Metrics.Linearized.newtonianPerturbation_hComp_self`**, a lemma, [line 73](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/NewtonianPerturbation.lean#L73).

> The diagonal components of the Newtonian perturbation are `h_{μμ} = -2Φ`.

```lean
lemma newtonianPerturbation_hComp_self (Φ : SpaceTime d → ℝ) (x : SpaceTime d)
    (μ : Fin 1 ⊕ Fin d) :
    (newtonianPerturbation Φ).hComp x μ μ = -2 * Φ x
```

**`GeneralRelativity.Metrics.Linearized.newtonianPerturbation_hComp_of_ne`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/NewtonianPerturbation.lean#L80).

> The off-diagonal components of the Newtonian perturbation vanish.

```lean
lemma newtonianPerturbation_hComp_of_ne (Φ : SpaceTime d → ℝ) (x : SpaceTime d)
    {μ ν : Fin 1 ⊕ Fin d} (hμν : μ ≠ ν) :
    (newtonianPerturbation Φ).hComp x μ ν = 0
```

## Depends on

- [Linearized metric perturbations](metrics-linearized-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Linearized/NewtonianPerturbation.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/NewtonianPerturbation.lean)
