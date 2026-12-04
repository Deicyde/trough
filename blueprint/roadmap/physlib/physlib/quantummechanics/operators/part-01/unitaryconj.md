---
declaration: module
origin: cited
lean: LinearIsometryEquiv.unitaryConj, LinearIsometryEquiv.mem_unitaryConj_domain_iff, LinearIsometryEquiv.map_mem_unitaryConj_domain, LinearIsometryEquiv.unitaryConj_apply, LinearIsometryEquiv.unitaryConj_apply_map, LinearPMap.IsFormalAdjoint.unitaryConj, LinearPMap.HasDenseDomain.unitaryConj, LinearPMap.unitaryConj_sub_smul_surjective
statement: formalized
proof: formalized
---

# Unitary conjugation

The module `Physlib.QuantumMechanics.Operators.UnitaryConj`, [Physlib/QuantumMechanics/Operators/UnitaryConj.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/UnitaryConj.lean): 8 declarations, 8 with a docstring.

## i. Overview

> This module defines the conjugation of partially-defined operators by a unitary operator
> (*i.e.* linear isometry equivalence).

## ii. Key results

> - `unitaryConj u` : For `u : H ≃ₗᵢ[ℂ] H'`, the map from `H →ₗ.[ℂ] H` to `H' →ₗ.[ℂ] H'` which sends
>   `A` to the conjugated operator "`u A u⁻¹`".
> - `IsFormalAdjoint.unitaryConj` : Conjugation by `u` preserves formal adjoints.
> - `HasDenseDomain.unitaryConj` : Conjugation by `u` preserves dense domains.
> - `unitaryConj_sub_smul_surjective` : For a partially-defined operator `A`,
>   if `A - z • 1` is surjective then so too is `u.unitaryConj A - z • 1`.

## iv. References

## A. Definition of unitary conjugation

**`LinearIsometryEquiv.unitaryConj`**, a def, [line 53](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L53).

> For a unitary operator `u : H ≃ₗᵢ[ℂ] H'`, the map which sends a partially-defined
> operator `A : H →ₗ.[ℂ] H` to the conjugated operator `u A u⁻¹ : H' →ₗ.[ℂ] H'`
> that has domain `u (A.domain) = u⁻¹ ⁻¹' (A.domain)` and acts as `y ↦ u (A (u⁻¹ y)) `.

```lean
def unitaryConj : H' →ₗ.[ℂ] H'
```

### A.1. Domain

**`LinearIsometryEquiv.mem_unitaryConj_domain_iff`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L65).

> Membership in the conjugated domain: `x ∈ D(u A u⁻¹) ↔ u⁻¹ x ∈ D(A)`.

```lean
lemma mem_unitaryConj_domain_iff {x : H'} : x ∈ (unitaryConj u A).domain ↔ u.symm x ∈ A.domain
```

**`LinearIsometryEquiv.map_mem_unitaryConj_domain`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L70).

> `u` maps `D(A)` into `D(u A u⁻¹)`.

```lean
lemma map_mem_unitaryConj_domain (y : A.domain) : u (y : H) ∈ (unitaryConj u A).domain
```

### A.2. Linear map

**`LinearIsometryEquiv.unitaryConj_apply`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L78).

> The defining formula `(u A u⁻¹) x = u (A (u⁻¹ x))`.

```lean
lemma unitaryConj_apply (x : (u.unitaryConj A).domain) :
    u.unitaryConj A x = u (A ⟨u.symm x, mem_unitaryConj_domain_iff.mp x.2⟩)
```

**`LinearIsometryEquiv.unitaryConj_apply_map`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L83).

> The action on the image domain: `(u A u⁻¹)(u y) = u (A y)` for `y ∈ D(A)`.

```lean
lemma unitaryConj_apply_map (y : A.domain) :
    u.unitaryConj A ⟨u y, u.map_mem_unitaryConj_domain y⟩ = u (A y)
```

## B. Miscellanea

**`LinearPMap.IsFormalAdjoint.unitaryConj`**, a lemma, [line 100](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L100).

> Unitary conjugation preserves formal adjointness. If `A` is a formal adjoint of `B`, then
> `u A u⁻¹` is a formal adjoint of `u B u⁻¹`. Unitary conjugation preserves symmetry when `A = B`.

```lean
lemma IsFormalAdjoint.unitaryConj {B : H →ₗ.[ℂ] H} (h : A.IsFormalAdjoint B) :
    (u.unitaryConj A).IsFormalAdjoint (u.unitaryConj B)
```

**`LinearPMap.HasDenseDomain.unitaryConj`**, a lemma, [line 112](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L112).

> If `A` has dense domain, then so does `u A u⁻¹`: the domain `u⁻¹ ⁻¹' (A.domain)` is the
> preimage of a dense set under a homeomorphism.

```lean
lemma HasDenseDomain.unitaryConj (hdense : A.HasDenseDomain) : (u.unitaryConj A).HasDenseDomain
```

**`LinearPMap.unitaryConj_sub_smul_surjective`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L116).

> If `A - z` is surjective for a scalar `z : ℂ`, then so is `u A u⁻¹ - z`.

```lean
lemma unitaryConj_sub_smul_surjective {z : ℂ} (h : Function.Surjective (A - z • 1).toFun) :
    Function.Surjective (u.unitaryConj A - z • 1).toFun
```

## Depends on

- [Unbounded operators (Basic)](basic.md)

## Sources

- [Physlib/QuantumMechanics/Operators/UnitaryConj.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/UnitaryConj.lean)
