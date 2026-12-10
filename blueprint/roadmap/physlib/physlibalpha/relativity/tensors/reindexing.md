---
declaration: module
origin: cited
lean: TensorSpecies.Tensor.IsReindexing.inv_eq_of_rightInverse, TensorSpecies.Tensor.IsReindexing.inv_swap, TensorSpecies.Tensor.IsReindexing.inv_cycle3
statement: formalized
proof: formalized
---

# Reindexing inverse helpers for tensor permutations

The module `PhyslibAlpha.Relativity.Tensors.Reindexing`, [PhyslibAlpha/Relativity/Tensors/Reindexing.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/Tensors/Reindexing.lean): 3 declarations, 3 with a docstring.

> Explicit evaluation lemmas for `TensorSpecies.IsReindexing.inv` on concrete index permutations.

## i. Overview

> When comparing tensor identities stated in index notation `{ ... }ᵀ` against standard-basis
> components, `permT_basis_repr_symm_apply` introduces `IsReindexing.inv` applied to concrete slot
> permutations such as the rank-two swap and cyclic 3-index shifts. This module supplies a general
> right-inverse evaluation lemma for `IsReindexing.inv` together with the cyclic 3-index shift
> arising in the first Bianchi identity.

## ii. Key results

> - `TensorSpecies.Tensor.IsReindexing.inv_eq_of_rightInverse` : evaluates `IsReindexing.inv` from an
>   explicit right inverse.
> - `TensorSpecies.Tensor.IsReindexing.inv_swap` : evaluates the inverse of the rank-two swap
>   `![1, 0]` as the swap itself.
> - `TensorSpecies.Tensor.IsReindexing.inv_cycle3` : evaluates the inverse of the 3-cycle
>   `![0, 3, 1, 2]` as `![0, 2, 3, 1]`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 2, Sec. 2.4. [ref: wald\_1984\_general\_relativity]

## A. Evaluation of reindexing inverses

> Given an explicit right inverse of a finite index permutation, `IsReindexing.inv` evaluates
> pointwise to that inverse.

**`TensorSpecies.Tensor.IsReindexing.inv_eq_of_rightInverse`**, a lemma, [line 56](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/Tensors/Reindexing.lean#L56).

> Evaluate `IsReindexing.inv` from an explicit injective permutation and its right inverse.

```lean
lemma inv_eq_of_rightInverse {C : Type} {n : ℕ} {c₁ c₂ : Fin n → C} (f g : Fin n → Fin n)
    (hinj : ∀ a b : Fin n, f a = f b → a = b)
    (hfg : ∀ i : Fin n, f (g i) = i) {hf : IsReindexing c₁ c₂ f} (i : Fin n) :
    IsReindexing.inv f hf i = g i
```

**`TensorSpecies.Tensor.IsReindexing.inv_swap`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/Tensors/Reindexing.lean#L63).

> The inverse of the rank-two swap `![1, 0]` is the swap itself.

```lean
lemma inv_swap {C : Type} {c₁ c₂ : Fin 2 → C} {hf : IsReindexing c₁ c₂ ![1, 0]} (i : Fin 2) :
    IsReindexing.inv ![1, 0] hf i = ![1, 0] i
```

**`TensorSpecies.Tensor.IsReindexing.inv_cycle3`**, a lemma, [line 68](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/Tensors/Reindexing.lean#L68).

> The inverse of the cyclic last-three-slot permutation `![0, 3, 1, 2]` is `![0, 2, 3, 1]`.

```lean
lemma inv_cycle3 {C : Type} {c₁ c₂ : Fin 4 → C} {hf : IsReindexing c₁ c₂ ![0, 3, 1, 2]}
    (i : Fin 4) : IsReindexing.inv ![0, 3, 1, 2] hf i = ![0, 2, 3, 1] i
```

## Depends on

- [Reindexing of tensor components](../../../physlib/relativity/tensors/part-01/reindexing.md)

## Sources

- [PhyslibAlpha/Relativity/Tensors/Reindexing.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/Tensors/Reindexing.lean)
