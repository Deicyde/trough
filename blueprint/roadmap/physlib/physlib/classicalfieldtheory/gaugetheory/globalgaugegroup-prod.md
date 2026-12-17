---
declaration: module
origin: cited
lean: GlobalGaugeGroup.prod, GlobalGaugeGroup.mem_prod_iff, GlobalGaugeGroup.prodGroupHom, GlobalGaugeGroup.prodGroupHom_val, GlobalGaugeGroup.prodGroupHom_surjective, GlobalGaugeGroup.prodGroupHom_injective, GlobalGaugeGroup.prodGroupEquiv, GlobalGaugeGroup.prodGroupEquiv_apply
statement: formalized
proof: formalized
---

# The product of global gauge groups

The module `Physlib.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.Prod`, [Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean): 8 declarations, 6 with a docstring.

> The product of two global gauge groups as a group of block-diagonal matrices.

## i. Overview

> When two fields transform independently under gauge groups `G₁` and `G₂`, a pair of
> transformations acts on their direct sum by the block-diagonal matrix `diag(g₁, g₂)`. These
> matrices form the product gauge group.

## ii. Key results

> - `GlobalGaugeGroup.prod` : the product of two global gauge groups.
> - `GlobalGaugeGroup.mem_prod_iff` : an invertible matrix lies in the product exactly when it
>   is `diag(g₁, g₂)` with `g₁ ∈ G₁` and `g₂ ∈ G₂`.
> - `GlobalGaugeGroup.prodGroupEquiv` : the isomorphism with the group of pairs of elements of
>   the two groups.

## iv. References

> * None.

## A. The product of two groups

**`GlobalGaugeGroup.prod`**, a def, [line 57](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L57).

> The product of two global gauge groups `G₁` and `G₂`, made of the block-diagonal matrices
> `diag(g₁, g₂)` with `g₁ ∈ G₁` and `g₂ ∈ G₂`.

```lean
def prod : GlobalGaugeGroup (κ₁ ⊕ κ₂)
```

**`GlobalGaugeGroup.mem_prod_iff`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L80).

> An invertible matrix lies in the product exactly when it is `diag(g₁, g₂)` with
> `g₁ ∈ G₁` and `g₂ ∈ G₂`.

```lean
lemma mem_prod_iff {g : GeneralLinearGroup (κ₁ ⊕ κ₂) ℂ} :
    g ∈ (G₁.prod G₂).toSubgroup ↔ ∃ g₁ ∈ G₁.toSubgroup, ∃ g₂ ∈ G₂.toSubgroup,
      fromBlocks (g₁ : Matrix κ₁ κ₁ ℂ) 0 0 (g₂ : Matrix κ₂ κ₂ ℂ) = g
```

## B. Elements as pairs

**`GlobalGaugeGroup.prodGroupHom`**, a def, [line 96](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L96).

> The pair `(g₁, g₂)` as the element `diag(g₁, g₂)` of the product.

```lean
def prodGroupHom : G₁.toSubgroup × G₂.toSubgroup →* (G₁.prod G₂).toSubgroup
```

**`GlobalGaugeGroup.prodGroupHom_val`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L101).

```lean
lemma prodGroupHom_val (g : G₁.toSubgroup × G₂.toSubgroup) :
    (((prodGroupHom G₁ G₂ g : (G₁.prod G₂).toSubgroup) : GeneralLinearGroup (κ₁ ⊕ κ₂) ℂ) :
      Matrix (κ₁ ⊕ κ₂) (κ₁ ⊕ κ₂) ℂ) = fromBlocks ((g.1 : GeneralLinearGroup κ₁ ℂ) :
        Matrix κ₁ κ₁ ℂ) 0 0 ((g.2 : GeneralLinearGroup κ₂ ℂ) : Matrix κ₂ κ₂ ℂ)
```

**`GlobalGaugeGroup.prodGroupHom_surjective`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L107).

> Every element of the product is a block-diagonal matrix `diag(g₁, g₂)`.

```lean
lemma prodGroupHom_surjective : Function.Surjective (prodGroupHom G₁ G₂)
```

**`GlobalGaugeGroup.prodGroupHom_injective`**, a lemma, [line 112](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L112).

> A block-diagonal matrix determines its two blocks.

```lean
lemma prodGroupHom_injective : Function.Injective (prodGroupHom G₁ G₂)
```

**`GlobalGaugeGroup.prodGroupEquiv`**, a def, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L119).

> The isomorphism taking each pair `(g₁, g₂)` to the element `diag(g₁, g₂)` of the
> product.

```lean
noncomputable def prodGroupEquiv : G₁.toSubgroup × G₂.toSubgroup ≃* (G₁.prod G₂).toSubgroup
```

**`GlobalGaugeGroup.prodGroupEquiv_apply`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L124).

```lean
lemma prodGroupEquiv_apply (g : G₁.toSubgroup × G₂.toSubgroup) :
    prodGroupEquiv G₁ G₂ g = prodGroupHom G₁ G₂ g
```

## Depends on

- [Global gauge groups](globalgaugegroup-basic.md)

## Sources

- [Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean)
