---
declaration: module
origin: cited
lean: GlobalGaugeGroup.fromBlocks_mem_lieAlgebra_prod, GlobalGaugeGroup.eq_fromBlocks_of_mem_lieAlgebra_prod, GlobalGaugeGroup.toBlocks_mem_lieAlgebra_of_mem_lieAlgebra_prod, GlobalGaugeGroup.exp_smul_eq_fromBlocks_of_mem_lieAlgebra_prod, GlobalGaugeGroup.mem_lieAlgebra_prod_iff
statement: formalized
proof: formalized
---

# The Lie algebra of a product of global gauge groups

The module `PhyslibAlpha.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.Prod`, [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean): 5 declarations, 5 with a docstring.

> The generators of the product of two global gauge groups.

## i. Overview

> The Lie algebra of the product is the direct sum of the Lie algebras. A block-diagonal
> matrix `diag(X₁, X₂)` of generators is a generator of the product, since the exponential of
> a block-diagonal matrix is taken blockwise. Conversely, the one-parameter subgroup of a
> generator of the product lies in the closed subspace of block-diagonal matrices, so the
> generator, its derivative at `t = 0`, does too, and its diagonal blocks are generators.

## ii. Key results

> - `GlobalGaugeGroup.exp_smul_eq_fromBlocks_of_mem_lieAlgebra_prod` : the exponential of a
>   generator of the product is taken blockwise.
> - `GlobalGaugeGroup.mem_lieAlgebra_prod_iff` : the generators of the product are the
>   block-diagonal matrices of generators.

## iv. References

> * None.

## A. The generators of the product

**`GlobalGaugeGroup.fromBlocks_mem_lieAlgebra_prod`**, a lemma, [line 58](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L58).

> A block-diagonal matrix `diag(X₁, X₂)` of generators of `G₁` and `G₂` is a generator of
> the product, since its exponential is taken blockwise.

```lean
lemma fromBlocks_mem_lieAlgebra_prod {X₁ : Matrix κ₁ κ₁ ℂ} {X₂ : Matrix κ₂ κ₂ ℂ}
    (hX₁ : X₁ ∈ G₁.lieAlgebra) (hX₂ : X₂ ∈ G₂.lieAlgebra) :
    fromBlocks X₁ 0 0 X₂ ∈ (G₁.prod G₂).lieAlgebra
```

**`GlobalGaugeGroup.eq_fromBlocks_of_mem_lieAlgebra_prod`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L69).

> A generator of the product is block-diagonal. Its one-parameter subgroup lies in the
> closed subspace of block-diagonal matrices, and so does its derivative at `t = 0`.

```lean
lemma eq_fromBlocks_of_mem_lieAlgebra_prod {X : Matrix (κ₁ ⊕ κ₂) (κ₁ ⊕ κ₂) ℂ}
    (hX : X ∈ (G₁.prod G₂).lieAlgebra) : X = fromBlocks X.toBlocks₁₁ 0 0 X.toBlocks₂₂
```

**`GlobalGaugeGroup.toBlocks_mem_lieAlgebra_of_mem_lieAlgebra_prod`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L98).

> The diagonal blocks of a generator of the product are generators of `G₁` and `G₂`.

```lean
lemma toBlocks_mem_lieAlgebra_of_mem_lieAlgebra_prod {X : Matrix (κ₁ ⊕ κ₂) (κ₁ ⊕ κ₂) ℂ}
    (hX : X ∈ (G₁.prod G₂).lieAlgebra) :
    X.toBlocks₁₁ ∈ G₁.lieAlgebra ∧ X.toBlocks₂₂ ∈ G₂.lieAlgebra
```

**`GlobalGaugeGroup.exp_smul_eq_fromBlocks_of_mem_lieAlgebra_prod`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L124).

> The exponential of a generator of the product is the block-diagonal matrix of the
> exponentials of its diagonal blocks.

```lean
lemma exp_smul_eq_fromBlocks_of_mem_lieAlgebra_prod {X : Matrix (κ₁ ⊕ κ₂) (κ₁ ⊕ κ₂) ℂ}
    (hX : X ∈ (G₁.prod G₂).lieAlgebra) (t : ℝ) :
    exp (t • X) = fromBlocks (exp (t • X.toBlocks₁₁)) 0 0 (exp (t • X.toBlocks₂₂))
```

**`GlobalGaugeGroup.mem_lieAlgebra_prod_iff`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean#L132).

> The generators of the product of global gauge groups are the block-diagonal matrices
> `diag(X₁, X₂)` with `X₁` a generator of `G₁` and `X₂` a generator of `G₂`.

```lean
lemma mem_lieAlgebra_prod_iff {X : Matrix (κ₁ ⊕ κ₂) (κ₁ ⊕ κ₂) ℂ} :
    X ∈ (G₁.prod G₂).lieAlgebra ↔
      ∃ X₁ ∈ G₁.lieAlgebra, ∃ X₂ ∈ G₂.lieAlgebra, X = fromBlocks X₁ 0 0 X₂
```

## Depends on

- [The product of global gauge groups](../../../../physlib/classicalfieldtheory/gaugetheory/globalgaugegroup-prod.md)
- [The Lie algebra of a global gauge group](../part-03/globalgaugegroup-liealgebra-basic.md)

## Proof depends on

- [Exponentials of block-diagonal, Kronecker and scalar matrices](../../../mathematics/part-02/formathlib/analysis-normed-algebra-matrixexponential.md)

## Sources

- [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Prod.lean)
