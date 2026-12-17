---
declaration: module
origin: cited
lean: GlobalGaugeGroup.U1, GlobalGaugeGroup.mem_U1_iff_mem_unitaryGroup, GlobalGaugeGroup.U1.groupEquiv, GlobalGaugeGroup.U1.groupEquiv_val
statement: formalized
proof: formalized
---

# The global gauge group U(1)

The module `Physlib.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.U1`, [Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean): 4 declarations, 3 with a docstring.

> The group of phases as a closed subgroup of `GL(1, ℂ)`.

## i. Overview

> As a global gauge group, `U(1)` is the group of unitary `1 × 1` complex matrices acting on a
> charged field by a phase, and its elements are the phases of Mathlib's `unitary ℂ` as scalar
> matrices.

## ii. Key results

> - `GlobalGaugeGroup.U1` : the global gauge group `U(1)`.
> - `GlobalGaugeGroup.U1.groupEquiv` : the isomorphism with the group of phases.

## iv. References

> * None.

## A. The group U(1)

**`GlobalGaugeGroup.U1`**, a def, [line 49](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean#L49).

> The global gauge group `U(1)`, the unitary `1 × 1` complex matrices.

```lean
def U1 : GlobalGaugeGroup (Fin 1)
```

**`GlobalGaugeGroup.mem_U1_iff_mem_unitaryGroup`**, a lemma, [line 53](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean#L53).

> An invertible `1 × 1` complex matrix lies in `U(1)` exactly when it is unitary.

```lean
lemma mem_U1_iff_mem_unitaryGroup {g : GeneralLinearGroup (Fin 1) ℂ} :
    g ∈ U1.toSubgroup ↔ (g : Matrix (Fin 1) (Fin 1) ℂ) ∈ unitaryGroup (Fin 1) ℂ
```

## B. Elements as phases

**`GlobalGaugeGroup.U1.groupEquiv`**, a def, [line 65](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean#L65).

> The phases are the elements of the global gauge group `U(1)`, as scalar `1 × 1`
> matrices.

```lean
noncomputable def U1.groupEquiv : unitary ℂ ≃* U1.toSubgroup
```

**`GlobalGaugeGroup.U1.groupEquiv_val`**, a lemma, [line 82](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean#L82).

```lean
lemma U1.groupEquiv_val (u : unitary ℂ) :
    (((U1.groupEquiv u : U1.toSubgroup) : GeneralLinearGroup (Fin 1) ℂ) :
      Matrix (Fin 1) (Fin 1) ℂ) = scalar (Fin 1) (u : ℂ)
```

## Depends on

- [Global gauge groups](globalgaugegroup-basic.md)

## Sources

- [Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean)
