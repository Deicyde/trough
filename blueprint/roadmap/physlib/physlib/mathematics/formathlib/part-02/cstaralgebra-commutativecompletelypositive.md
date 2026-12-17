---
declaration: module
origin: cited
lean: nonneg_iff_norm_algebraMap_sub_le, ContinuousMap.exists_sum_smul_approx, CStarMatrix.nonneg_iff_posSemidef, CStarMatrix.map_nonneg_of_positiveLinearMap, CStarMatrix.map_smul_nonneg, CStarMatrix.gelfandTransform, CStarMatrix.gelfandTransform_injective, CStarMatrix.nonneg_of_forall_map_nonneg
statement: formalized
proof: formalized
---

# Complete positivity and commutative C⋆-algebras

The module `Physlib.Mathematics.ForMathlib.CStarAlgebra.CommutativeCompletelyPositive`, [Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean): 11 declarations, 11 with a docstring.

> A positive map is completely positive as soon as its source or its target is commutative.

## i. Overview

> A commutative C⋆-algebra `B` is the algebra of continuous functions on its characters. A matrix `M`
> over `B` is thus a continuous family of scalar matrices `M.map χ`, one for each character `χ`. It is
> positive exactly when every scalar matrix in the family is positive.
>
> For a positive map `f` into `B` every `χ ∘ f` is a positive functional. A positive functional sends
> a positive matrix `star N * N` to a sum of Gram matrices. So every `(M.map f).map χ` is positive
> whenever `M` is.
>
> For a positive map `f` out of `B` a positive matrix `M` is a limit of finite sums of positive
> scalar matrices times positive elements of `B`. The map `f` keeps each such sum positive. The
> positive matrices form a closed set, so `M.map f` is positive as well.

## ii. Key results

> - `CStarMatrix.nonneg_of_forall_map_nonneg` : a self-adjoint matrix over a commutative
>   C⋆-algebra is positive when every character sends it to a positive scalar matrix.
> - `PositiveLinearMap.isCompletelyPositive_of_commutative_target` : a positive map into a
>   commutative C⋆-algebra is completely positive.
> - `PositiveLinearMap.isCompletelyPositive_of_commutative_source` : a positive map out of a
>   commutative C⋆-algebra is completely positive.

## iv. References

## A. Positivity through the norm

**`nonneg_iff_norm_algebraMap_sub_le`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean#L69).

> A self-adjoint element `a` with `‖a‖ ≤ t` is positive exactly when it lies within distance `t`
> of the scalar `t`.

```lean
lemma nonneg_iff_norm_algebraMap_sub_le {a : A} (ha : IsSelfAdjoint a) {t : ℝ}
    (ht : ‖a‖ ≤ t) : 0 ≤ a ↔ ‖algebraMap ℝ A t - a‖ ≤ t
```

## B. Approximation by partitions of unity

**`ContinuousMap.exists_sum_smul_approx`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean#L80).

> A continuous map on a compact space is approximated by finite sums of its sampled values
> weighted by nonnegative continuous functions.

```lean
lemma ContinuousMap.exists_sum_smul_approx {X E : Type*} [TopologicalSpace X] [T2Space X]
    [CompactSpace X] [NormedAddCommGroup E] [NormedSpace ℝ E] (F : C(X, E)) {ε : ℝ} (hε : 0 < ε) :
    ∃ (s : Finset X) (w : X → C(X, ℝ)), (∀ i x, 0 ≤ w i x) ∧
      ∀ x, dist (∑ i ∈ s, w i x • F i) (F x) < ε
```

## C. Positive scalar matrices

**`CStarMatrix.nonneg_iff_posSemidef`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean#L101).

> A scalar matrix is positive exactly when it is positive semidefinite.

```lean
lemma nonneg_iff_posSemidef {M : CStarMatrix n n ℂ} :
    0 ≤ M ↔ (ofMatrix.symm M).PosSemidef
```

**`CStarMatrix.map_nonneg_of_positiveLinearMap`**, a lemma, [line 109](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean#L109).

> A positive functional keeps positive matrices positive. It sends `star N * N` to the sum
> over the rows of `N` of the Gram matrices of their entries.

```lean
lemma map_nonneg_of_positiveLinearMap (ω : A →ₚ[ℂ] ℂ) {M : CStarMatrix n n A} (hM : 0 ≤ M) :
    0 ≤ M.map ω
```

**`CStarMatrix.map_smul_nonneg`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean#L127).

> Multiplying every entry of a positive scalar matrix by the same positive element `star b * b`
> conjugates the matrix by the diagonal matrix of `b`.

```lean
lemma map_smul_nonneg {M : CStarMatrix n n ℂ} (hM : 0 ≤ M) {a : A} (ha : 0 ≤ a) :
    0 ≤ M.map (· • a)
```

## D. Matrices over a commutative C⋆-algebra

**`CStarMatrix.gelfandTransform`**, a def, [line 141](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean#L141).

> The Gelfand transform of matrices sends a matrix to the continuous family of the scalar
> matrices of its characters.

```lean
noncomputable def gelfandTransform :
    CStarMatrix n n B →⋆ₙₐ[ℂ] C(characterSpace ℂ B, CStarMatrix n n ℂ)
```

**`CStarMatrix.gelfandTransform_injective`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean#L155).

> A matrix over a commutative C⋆-algebra is determined by its character images.

```lean
lemma gelfandTransform_injective :
    Function.Injective (gelfandTransform (B := B) (n := n))
```

**`CStarMatrix.nonneg_of_forall_map_nonneg`**, a lemma, [line 164](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean#L164).

> A self-adjoint matrix over a commutative C⋆-algebra is positive when every character sends it
> to a positive scalar matrix.

```lean
lemma nonneg_of_forall_map_nonneg {N : CStarMatrix n n B} (hN : IsSelfAdjoint N)
    (h : ∀ χ : characterSpace ℂ B, 0 ≤ N.map χ) : 0 ≤ N
```

**`CStarMatrix.exists_sum_smul_approx`**, a lemma, [line 182](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean#L182).

> Matrices over a commutative algebra are approximated by finite sums of their character
> images weighted by nonnegative elements of the algebra.

```lean
lemma exists_sum_smul_approx (M : CStarMatrix n n B) {ε : ℝ} (hε : 0 < ε) :
    ∃ (s : Finset (characterSpace ℂ B)) (a : characterSpace ℂ B → B), (∀ χ, 0 ≤ a χ) ∧
      dist M (∑ χ ∈ s, (M.map χ).map (· • a χ)) < ε
```

## E. Positive maps into a commutative C⋆-algebra

**`PositiveLinearMap.isCompletelyPositive_of_commutative_target`**, a lemma, [line 219](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean#L219).

> A positive map into a commutative C⋆-algebra is completely positive. Every character turns it
> into a positive functional.

```lean
lemma isCompletelyPositive_of_commutative_target (f : A →ₚ[ℂ] B) :
    f.toLinearMap.IsCompletelyPositive
```

## F. Positive maps out of a commutative C⋆-algebra

**`PositiveLinearMap.isCompletelyPositive_of_commutative_source`**, a lemma, [line 231](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean#L231).

> A positive map out of a commutative C⋆-algebra is completely positive. A positive matrix is a
> limit of sums of positive scalar matrices times positive elements, which the map keeps positive.

```lean
lemma isCompletelyPositive_of_commutative_source (f : B →ₚ[ℂ] A) :
    f.toLinearMap.IsCompletelyPositive
```

## Depends on

- [Complete positivity of linear maps](../part-01/completelypositivemap.md)

## Sources

- [Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/CStarAlgebra/CommutativeCompletelyPositive.lean)
