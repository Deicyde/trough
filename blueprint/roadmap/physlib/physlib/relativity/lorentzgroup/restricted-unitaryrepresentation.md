---
declaration: module
origin: cited
lean: LorentzGroup.restricted_monoidHom_unitaryGroup_eq_one, LorentzGroup.restricted_monoidHom_eq_one, LorentzGroup.restricted_le_ker
statement: formalized
proof: formalized
---

# Finite-dimensional unitary representations of the restricted Lorentz group

The module `Physlib.Relativity.LorentzGroup.Restricted.UnitaryRepresentation`, [Physlib/Relativity/LorentzGroup/Restricted/UnitaryRepresentation.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzGroup/Restricted/UnitaryRepresentation.lean): 3 declarations, 3 with a docstring, 1 listed as significant.

> The restricted Lorentz group has no finite-dimensional unitary representation other than the
> trivial one.

## i. Overview

> Boosts can have arbitrarily large rapidity, so the restricted Lorentz group `SO⁺(1, 3)` is not
> compact. A consequence is the following no-go theorem: the only representation of the restricted
> Lorentz group by unitary matrices is the trivial one, in which every Lorentz transformation acts
> as the identity. This is why the finite-dimensional representations carried by fields, such as
> Lorentz vectors, Weyl and Dirac spinors and tensors, are not unitary, and why the unitary
> representations carried by the states of a relativistic quantum theory are infinite-dimensional.
>
> The theorem is proved in a general form: every group homomorphism from the restricted Lorentz
> group to a compact Hausdorff group is trivial (A). The unitary matrices `U(n)` form such a group,
> which gives the no-go theorem (B). The homomorphism is not assumed to be continuous, so not even
> a discontinuous finite-dimensional unitary representation exists.
>
> The proof uses that `SL(2, ℂ)` covers the restricted Lorentz group,
> `Lorentz.SL2C.toRestrictedLorentzGroup_surjective`. The element `!![1, b; 0, 1]` of `SL(2, ℂ)`,
> which covers a null rotation, is conjugate to each of its powers. In a compact group the powers
> of an element return arbitrarily close to the identity, which forces the element to be
> represented by the identity. Such elements generate `SL(2, ℂ)`, `Matrix.SL2.monoidHom_eq_one`.
>
> A homomorphism from the full Lorentz group need not be trivial, since parity and time reversal
> can be represented by signs, but it is trivial on the restricted Lorentz group.

## ii. Key results

> - `restricted_monoidHom_eq_one` : every homomorphism from the restricted Lorentz group to a
>   compact Hausdorff group is trivial.
> - `restricted_le_ker` : a homomorphism from the Lorentz group to a compact Hausdorff group is
>   trivial on the restricted Lorentz group.
> - `restricted_monoidHom_unitaryGroup_eq_one` : the restricted Lorentz group has no non-trivial
>   finite-dimensional unitary representation.

## iv. References

> * J. von Neumann and E. P. Wigner, *Minimally almost periodic groups*, Annals of Mathematics 41
>   (1940), 746–750. [ref: von\_neumann\_wigner\_1940]

## A. Homomorphisms to compact groups

**`LorentzGroup.restricted_monoidHom_eq_one`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzGroup/Restricted/UnitaryRepresentation.lean#L78).

> Every group homomorphism from the restricted Lorentz group to a compact Hausdorff group is
> trivial. The homomorphism need not be continuous.

```lean
lemma restricted_monoidHom_eq_one (φ : restricted 3 →* K) : φ = 1
```

**`LorentzGroup.restricted_le_ker`**, a lemma, [line 86](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzGroup/Restricted/UnitaryRepresentation.lean#L86).

> A group homomorphism from the Lorentz group to a compact Hausdorff group sends every
> element of the restricted Lorentz group to the identity.

```lean
lemma restricted_le_ker (φ : LorentzGroup 3 →* K) : restricted 3 ≤ φ.ker
```

## B. Unitary representations

**`LorentzGroup.restricted_monoidHom_unitaryGroup_eq_one`**, a theorem, [line 100](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzGroup/Restricted/UnitaryRepresentation.lean#L100). Listed as a significant result in [Theorems.txt](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/scripts/lint/exemptions/Theorems.txt).

> The no-go theorem for unitary representations of the restricted Lorentz group: a
> finite-dimensional unitary representation, given here as a group homomorphism to the unitary
> matrices, is trivial. Over the real numbers the unitary matrices are the orthogonal matrices,
> so the same holds for orthogonal representations.

```lean
theorem restricted_monoidHom_unitaryGroup_eq_one {n 𝕜 : Type*} [Fintype n] [DecidableEq n]
    [RCLike 𝕜] (ρ : restricted 3 →* unitaryGroup n 𝕜) : ρ = 1
```

## Depends on

- [The Restricted Lorentz Group](restricted-basic.md)

## Proof depends on

- [Homomorphisms into compact groups](../../mathematics/formathlib/part-01/compactgrouphom.md)
- [`SL(2, ℂ)` is a double cover of the restricted Lorentz group](../sl2c/cover.md)

## Sources

- [Physlib/Relativity/LorentzGroup/Restricted/UnitaryRepresentation.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzGroup/Restricted/UnitaryRepresentation.lean)
