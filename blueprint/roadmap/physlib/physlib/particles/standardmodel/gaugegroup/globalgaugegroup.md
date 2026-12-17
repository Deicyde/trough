---
declaration: module
origin: cited
lean: StandardModel.globalGaugeGroup, StandardModel.gaugeGroupEquiv, StandardModel.gaugeGroupEquiv_val, StandardModel.gaugeGroupEquiv_inv_val
statement: formalized
proof: formalized
---

# The Standard Model gauge group as a global gauge group

The module `Physlib.Particles.StandardModel.GaugeGroup.GlobalGaugeGroup`, [Physlib/Particles/StandardModel/GaugeGroup/GlobalGaugeGroup.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Particles/StandardModel/GaugeGroup/GlobalGaugeGroup.lean): 4 declarations, 4 with a docstring.

> The gauge group `SU(3) × SU(2) × U(1)` as block-diagonal `6 × 6` complex matrices.

## i. Overview

> A gauge transformation of the Standard Model is a triple `(g₃, g₂, u)` in
> `SU(3) × SU(2) × U(1)`, acting on `ℂ³ ⊕ ℂ² ⊕ ℂ` by the block-diagonal matrix `diag(g₃, g₂, u)`.
> These matrices form the global gauge group, whose elements are those of `GaugeGroupI`, the gauge
> group with no discrete quotient taken.

## ii. Key results

> - `StandardModel.globalGaugeGroup` : the global gauge group `SU(3) × SU(2) × U(1)`.
> - `StandardModel.gaugeGroupEquiv` : its elements are those of `GaugeGroupI`.
> - `StandardModel.gaugeGroupEquiv_val` : an element of `GaugeGroupI` is the block-diagonal
>   matrix of its three components.

## iv. References

> * None.

## A. The global gauge group

**`StandardModel.globalGaugeGroup`**, a def, [line 55](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Particles/StandardModel/GaugeGroup/GlobalGaugeGroup.lean#L55).

> The global gauge group of the Standard Model, `SU(3) × SU(2) × U(1)` as the
> block-diagonal matrices `diag(g₃, g₂, u)` on `ℂ³ ⊕ ℂ² ⊕ ℂ`.

```lean
def globalGaugeGroup : GlobalGaugeGroup (Fin 3 ⊕ (Fin 2 ⊕ Fin 1))
```

**`StandardModel.gaugeGroupEquiv`**, a def, [line 60](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Particles/StandardModel/GaugeGroup/GlobalGaugeGroup.lean#L60).

> The gauge group `GaugeGroupI` of the Standard Model is its global gauge group, through the
> block-diagonal matrices.

```lean
noncomputable def gaugeGroupEquiv : GaugeGroupI ≃* globalGaugeGroup.toSubgroup
```

**`StandardModel.gaugeGroupEquiv_val`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Particles/StandardModel/GaugeGroup/GlobalGaugeGroup.lean#L70).

> An element of `GaugeGroupI` is the block-diagonal matrix of its three components.

```lean
lemma gaugeGroupEquiv_val (g : GaugeGroupI) :
    (((gaugeGroupEquiv g : globalGaugeGroup.toSubgroup) : GL (Fin 3 ⊕ (Fin 2 ⊕ Fin 1)) ℂ) :
      Matrix (Fin 3 ⊕ (Fin 2 ⊕ Fin 1)) (Fin 3 ⊕ (Fin 2 ⊕ Fin 1)) ℂ) =
      fromBlocks (g.toSU3 : Matrix (Fin 3) (Fin 3) ℂ) 0 0
        (fromBlocks (g.toSU2 : Matrix (Fin 2) (Fin 2) ℂ) 0 0 (scalar (Fin 1) (g.toU1 : ℂ)))
```

**`StandardModel.gaugeGroupEquiv_inv_val`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Particles/StandardModel/GaugeGroup/GlobalGaugeGroup.lean#L79).

> The inverse of an element of `GaugeGroupI` is the block-diagonal matrix of the conjugate
> transposes of its three components.

```lean
lemma gaugeGroupEquiv_inv_val (g : GaugeGroupI) :
    ((gaugeGroupEquiv g).1⁻¹).1 =
      fromBlocks (star (g.toSU3 : Matrix (Fin 3) (Fin 3) ℂ)) 0 0
        (fromBlocks (star (g.toSU2 : Matrix (Fin 2) (Fin 2) ℂ)) 0 0
          (scalar (Fin 1) (star (g.toU1 : ℂ))))
```

## Depends on

- [The product of global gauge groups](../../../classicalfieldtheory/gaugetheory/globalgaugegroup-prod.md)
- [The global gauge group SU(n)](../../../classicalfieldtheory/gaugetheory/globalgaugegroup-su.md)
- [The global gauge group U(1)](../../../classicalfieldtheory/gaugetheory/globalgaugegroup-u1.md)
- [The Standard Model gauge group](basic.md)

## Sources

- [Physlib/Particles/StandardModel/GaugeGroup/GlobalGaugeGroup.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Particles/StandardModel/GaugeGroup/GlobalGaugeGroup.lean)
