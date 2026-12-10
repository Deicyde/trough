---
declaration: module
origin: cited
lean: LinearIsometryEquiv.unitaryConj, LinearIsometryEquiv.unitaryConj_domain, LinearIsometryEquiv.unitaryConj_domain', LinearIsometryEquiv.mem_unitaryConj_domain_iff, LinearIsometryEquiv.map_mem_unitaryConj_domain, LinearIsometryEquiv.unitaryConj_map_apply, LinearIsometryEquiv.unitaryConj_map_apply', LinearIsometryEquiv.refl_unitaryConj
statement: formalized
proof: formalized
---

# Unitary conjugation

The module `Physlib.QuantumMechanics.Operators.UnitaryConj`, [Physlib/QuantumMechanics/Operators/UnitaryConj.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean): 25 declarations, 14 with a docstring.

## i. Overview

> This module defines the conjugation of partially-defined operators by a unitary operator
> (*i.e.* linear isometry equivalence).

## ii. Key results

> Definitions
> - `unitaryConj u` : For `u : H ≃ₗᵢ[ℂ] H'`, the map from `H →ₗ.[ℂ] H` to `H' →ₗ.[ℂ] H'` which sends
>   `A` to the conjugated operator "`u A u⁻¹`".
> - `unitaryConjAddHom u` : `unitaryConj u` bundled as an additive monoid homomorphism.
> - `unitaryConjMulHom u` : `unitaryConj u` bundled as a multiplicative monoid homomorphism.
>
> Results
> - `unitaryConj_comp_unitaryConj` / `unitaryConj_map_unitaryConj` :
>   The identity `v (u A u⁻¹) v⁻¹ = (v u) A (v u)⁻¹`.
> - `unitaryConj_map_mul` : The identity `(A * B) u⁻¹ = (u A u⁻¹) * (u B u⁻¹)`.
> - `IsFormalAdjoint.unitaryConj` : Conjugation by `u` preserves formal adjoints.
> - `HasDenseDomain.unitaryConj` : Conjugation by `u` preserves dense domains.
> - `unitaryConj_sub_smul_surjective` : For a partially-defined operator `A`,
>   if `A - z • 1` is surjective then so too is `(u A u⁻¹) - z • 1`.

## iv. References

## A. Definition of unitary conjugation

**`LinearIsometryEquiv.unitaryConj`**, a def, [line 63](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L63).

> For a unitary operator `u : H ≃ₗᵢ[ℂ] H'`, the map which sends a partially-defined
> operator `A : H →ₗ.[ℂ] H` to the conjugated operator `u A u⁻¹ : H' →ₗ.[ℂ] H'`
> that has domain `u (A.domain) = u⁻¹ ⁻¹' (A.domain)` and acts as `y ↦ u (A (u⁻¹ y)) `.

```lean
def unitaryConj : H' →ₗ.[ℂ] H'
```

### A.1. Domain

**`LinearIsometryEquiv.unitaryConj_domain`**, a lemma, [line 73](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L73).

> The domain of `u A u⁻¹` is the pull-back of `D(A)` by `u⁻¹`.

```lean
lemma unitaryConj_domain : (u.unitaryConj A).domain = A.domain.comap u.symm.toLinearMap
```

**`LinearIsometryEquiv.unitaryConj_domain'`**, a lemma, [line 76](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L76).

> The domain of `u A u⁻¹` is the push-forward of `D(A)` by `u`.

```lean
lemma unitaryConj_domain' : (u.unitaryConj A).domain = A.domain.map u.toLinearMap
```

**`LinearIsometryEquiv.mem_unitaryConj_domain_iff`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L84).

> Membership in the conjugated domain: `x ∈ D(u A u⁻¹) ↔ u⁻¹ x ∈ D(A)`.

```lean
lemma mem_unitaryConj_domain_iff {x : H'} : x ∈ (u.unitaryConj A).domain ↔ u.symm x ∈ A.domain
```

**`LinearIsometryEquiv.map_mem_unitaryConj_domain`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L89).

> `u` maps `D(A)` into `D(u A u⁻¹)`.

```lean
lemma map_mem_unitaryConj_domain (y : A.domain) : u y ∈ (u.unitaryConj A).domain
```

### A.2. Linear map

**`LinearIsometryEquiv.unitaryConj_map_apply`**, a lemma, [line 96](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L96).

> The defining formula `(u A u⁻¹) x = u (A (u⁻¹ x))`.

```lean
lemma unitaryConj_map_apply (x : (u.unitaryConj A).domain) :
    u.unitaryConj A x = u (A ⟨u.symm x, mem_unitaryConj_domain_iff.mp x.2⟩)
```

**`LinearIsometryEquiv.unitaryConj_map_apply'`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L102).

> The action on the image domain: `(u A u⁻¹)(u y) = u (A y)` for `y ∈ D(A)`.

```lean
lemma unitaryConj_map_apply' (y : A.domain) :
    u.unitaryConj A ⟨u y, u.map_mem_unitaryConj_domain y⟩ = u (A y)
```

## B. Basic properties

**`LinearIsometryEquiv.refl_unitaryConj`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L113).

```lean
lemma refl_unitaryConj : (refl ℂ H).unitaryConj = id
```

**`LinearIsometryEquiv.neg_unitaryConj`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L116).

```lean
lemma neg_unitaryConj : (neg _ : H ≃ₗᵢ[ℂ] H).unitaryConj = id
```

**`LinearIsometryEquiv.unitaryConj_comp_unitaryConj`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L124).

```lean
lemma unitaryConj_comp_unitaryConj
    {H'' : Type*} [NormedAddCommGroup H''] [InnerProductSpace ℂ H''] (u' : H' ≃ₗᵢ[ℂ] H'') :
    u'.unitaryConj ∘ u.unitaryConj = (u.trans u').unitaryConj
```

**`LinearIsometryEquiv.unitaryConj_map_unitaryConj`**, a lemma, [line 130](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L130).

> The identity `u' (u A u⁻¹) u'⁻¹ = (u' u) A (u' u)⁻¹`.

```lean
lemma unitaryConj_map_unitaryConj
    {H'' : Type*} [NormedAddCommGroup H''] [InnerProductSpace ℂ H''] (u' : H' ≃ₗᵢ[ℂ] H'') :
    u'.unitaryConj (u.unitaryConj A) = (u.trans u').unitaryConj A
```

**`LinearIsometryEquiv.symm_unitaryConj_map_unitaryConj`**, a lemma, [line 136](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L136).

```lean
lemma symm_unitaryConj_map_unitaryConj : u.symm.unitaryConj (u.unitaryConj A) = A
```

**`LinearIsometryEquiv.unitaryConj_map_symm_unitaryConj`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L140).

```lean
lemma unitaryConj_map_symm_unitaryConj (A' : H' →ₗ.[ℂ] H') :
    u.unitaryConj (u.symm.unitaryConj A') = A'
```

**`LinearIsometryEquiv.unitaryConj_map_zero`**, a lemma, [line 145](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L145).

```lean
lemma unitaryConj_map_zero : u.unitaryConj 0 = 0
```

**`LinearIsometryEquiv.unitaryConj_map_one`**, a lemma, [line 148](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L148).

```lean
lemma unitaryConj_map_one : u.unitaryConj 1 = 1
```

**`LinearIsometryEquiv.unitaryConj_map_neg`**, a lemma, [line 150](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L150).

```lean
lemma unitaryConj_map_neg : u.unitaryConj (-A) = -u.unitaryConj A
```

**`LinearIsometryEquiv.unitaryConj_map_smul`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L153).

```lean
lemma unitaryConj_map_smul (c : ℂ) : u.unitaryConj (c • A) = c • u.unitaryConj A
```

**`LinearIsometryEquiv.unitaryConj_map_add`**, a lemma, [line 156](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L156).

```lean
lemma unitaryConj_map_add : u.unitaryConj (A + B) = u.unitaryConj A + u.unitaryConj B
```

**`LinearIsometryEquiv.unitaryConj_map_sub`**, a lemma, [line 159](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L159).

```lean
lemma unitaryConj_map_sub : u.unitaryConj (A - B) = u.unitaryConj A - u.unitaryConj B
```

**`LinearIsometryEquiv.unitaryConj_map_mul`**, a lemma, [line 163](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L163).

> The identity `u (A * B) u⁻¹ = (u A u⁻¹) * (u B u⁻¹)`.

```lean
lemma unitaryConj_map_mul : u.unitaryConj (A * B) = u.unitaryConj A * u.unitaryConj B
```

## C. As monoid homomorphisms

> `u.unitaryConj` is both an additive and multiplicative homomorphism.
> It cannot be upgraded to a ring homomorphism because `H →ₗ.[ℂ] H` is not a `Module`
> (*e.g.* because `0 * A ≤ 0`, not `0 * A = 0`: in general the domains do not match).

**`LinearIsometryEquiv.unitaryConjAddHom`**, a def, [line 176](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L176).

> `u.unitaryConj` bundled as an additive monoid homomorphism.

```lean
def unitaryConjAddHom : (H →ₗ.[ℂ] H) →+ H' →ₗ.[ℂ] H'
```

**`LinearIsometryEquiv.unitaryConjMulHom`**, a def, [line 183](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L183).

> `u.unitaryConj` bundled as a multiplicative monoid homomorphism.

```lean
def unitaryConjMulHom : (H →ₗ.[ℂ] H) →* H' →ₗ.[ℂ] H'
```

## D. Miscellanea

**`LinearPMap.IsFormalAdjoint.unitaryConj`**, a lemma, [line 201](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L201).

> Unitary conjugation preserves formal adjointness. If `A` is a formal adjoint of `B`, then
> `u A u⁻¹` is a formal adjoint of `u B u⁻¹`. Unitary conjugation preserves symmetry when `A = B`.

```lean
lemma IsFormalAdjoint.unitaryConj (h : A.IsFormalAdjoint B) :
    (u.unitaryConj A).IsFormalAdjoint (u.unitaryConj B)
```

**`LinearPMap.HasDenseDomain.unitaryConj`**, a lemma, [line 213](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L213).

> If `A` has dense domain, then so does `u A u⁻¹`: the domain `u⁻¹ ⁻¹' (A.domain)` is the
> preimage of a dense set under a homeomorphism.

```lean
lemma HasDenseDomain.unitaryConj (hdense : A.HasDenseDomain) : (u.unitaryConj A).HasDenseDomain
```

**`LinearPMap.unitaryConj_sub_smul_surjective`**, a lemma, [line 217](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean#L217).

> If `A - z` is surjective for a scalar `z : ℂ`, then so is `u A u⁻¹ - z`.

```lean
lemma unitaryConj_sub_smul_surjective {z : ℂ} (h : Function.Surjective (A - z • 1).toFun) :
    Function.Surjective (u.unitaryConj A - z • 1).toFun
```

## Depends on

- [Unbounded operators (Basic)](basic.md)

## Sources

- [Physlib/QuantumMechanics/Operators/UnitaryConj.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/UnitaryConj.lean)
