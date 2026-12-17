---
declaration: module
origin: cited
lean: LorentzGroup.mem_connectedComponent_iff, LorentzGroup.restricted_pathConnectedSpace, LorentzGroup.restricted_isPathConnected, LorentzGroup.restricted_isConnected, LorentzGroup.restricted_eq_identity_component
statement: formalized
proof: formalized
---

# The connected components of the Lorentz group

The module `Physlib.Relativity.LorentzGroup.Restricted.Connected`, [Physlib/Relativity/LorentzGroup/Restricted/Connected.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Relativity/LorentzGroup/Restricted/Connected.lean): 5 declarations, 5 with a docstring, 1 listed as significant.

> The restricted Lorentz group is connected, and is the identity component of the Lorentz group.

## i. Overview

> The restricted Lorentz group `SO⁺(1, d)` consists of the Lorentz transformations which are
> proper and orthochronous. In this file we prove that it is path connected, and deduce that it
> is the connected component of the identity in the Lorentz group `O(1, d)`.
>
> The proof uses the homeomorphism `toBoostRotation` between the restricted Lorentz group and the
> product of the Lorentz velocities with the rotation group `SO(d)`. Physically, every restricted
> Lorentz transformation is a rotation followed by a boost. The Lorentz velocities form one sheet
> of a hyperboloid, which is path connected, and `SO(d)` is path connected, so their product is.
>
> As a consequence, two Lorentz transformations lie in the same connected component if and only
> if they agree on whether they are proper and on whether they are orthochronous. In particular,
> a time reversal is never in the connected component of the identity, and the parity
> transformation is in it exactly when the number of spatial dimensions `d` is even.

## ii. Key results

> - `LorentzGroup.restricted_isConnected` states that the restricted Lorentz group is connected.
> - `LorentzGroup.restricted_eq_identity_component` states that the restricted Lorentz group is
>   the connected component of the identity in the Lorentz group.
> - `LorentzGroup.mem_connectedComponent_iff` characterizes the connected components of the
>   Lorentz group in terms of the properties of being proper and orthochronous.

## iv. References

> * Weinberg, The Quantum Theory of Fields, Vol 1, Section 2.3. [ref: weinberg\_qft1]

## A. The restricted Lorentz group is connected

**`LorentzGroup.restricted_pathConnectedSpace`**, an instance, [line 61](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Relativity/LorentzGroup/Restricted/Connected.lean#L61).

> The restricted Lorentz group is a path connected space.

```lean
instance restricted_pathConnectedSpace {d : ℕ} : PathConnectedSpace (restricted d)
```

**`LorentzGroup.restricted_isPathConnected`**, a lemma, [line 67](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Relativity/LorentzGroup/Restricted/Connected.lean#L67).

> The restricted Lorentz group is path connected, as a subset of the Lorentz group.

```lean
lemma restricted_isPathConnected {d : ℕ} :
    IsPathConnected (restricted d : Set (LorentzGroup d))
```

**`LorentzGroup.restricted_isConnected`**, a lemma, [line 72](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Relativity/LorentzGroup/Restricted/Connected.lean#L72).

> The restricted Lorentz group is connected.

```lean
lemma restricted_isConnected {d : ℕ} :
    IsConnected (restricted d : Set (LorentzGroup d))
```

**`LorentzGroup.restricted_eq_identity_component`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Relativity/LorentzGroup/Restricted/Connected.lean#L78).

> The restricted Lorentz group is the connected component of the identity in the
> Lorentz group.

```lean
lemma restricted_eq_identity_component {d : ℕ} :
    (restricted d) = connectedComponent (1 : LorentzGroup d)
```

## B. The connected components of the Lorentz group

**`LorentzGroup.mem_connectedComponent_iff`**, a theorem, [line 90](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Relativity/LorentzGroup/Restricted/Connected.lean#L90). Listed as a significant result in [Theorems.txt](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/scripts/lint/exemptions/Theorems.txt).

> Two Lorentz transformations lie in the same connected component of the Lorentz group if and
> only if they agree on whether they are proper and on whether they are orthochronous.

```lean
theorem mem_connectedComponent_iff {d : ℕ} {Λ Λ' : LorentzGroup d} :
    Λ' ∈ connectedComponent Λ ↔
    (IsProper Λ ↔ IsProper Λ') ∧ (IsOrthochronous Λ ↔ IsOrthochronous Λ')
```

## Depends on

- [The Restricted Lorentz Group](restricted-basic.md)

## Proof depends on

- [The special orthogonal group is path connected](../../mathematics/formathlib/part-02/specialorthogonal.md)
- [The construction of an element of the Lorentz group from a boost and a rotation](restricted-fromboostrotation.md)

## Sources

- [Physlib/Relativity/LorentzGroup/Restricted/Connected.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Relativity/LorentzGroup/Restricted/Connected.lean)
