---
declaration: module
origin: cited
lean: Submodule.reflection_orthogonal_span_singleton_eq, Submodule.continuousOn_reflection_orthogonal_span_singleton, Matrix.reflectionMatrix, Matrix.toEuclideanCLM_reflectionMatrix, Matrix.reflectionMatrix_zero, Matrix.reflectionMatrix_smul, Matrix.reflectionMatrix_mul_self, Matrix.reflectionMatrix_mem_orthogonalGroup
statement: formalized
proof: formalized
---

# The special orthogonal group is path connected

The module `Physlib.Mathematics.ForMathlib.SpecialOrthogonal`, [Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean): 19 declarations, 15 with a docstring; 1 private, not shown.

> The real special orthogonal group `SO(n)` is path connected.

## i. Overview

> This file proves that `Matrix.specialOrthogonalGroup n ℝ` is path connected, for every finite
> index type `n`.
>
> By the Cartan–Dieudonné theorem (`LinearIsometryEquiv.reflections_generate_dim`), every
> orthogonal matrix is a product of matrices of reflections in hyperplanes `(ℝ ∙ v)ᗮ`. The
> reflection in `(ℝ ∙ v)ᗮ` has determinant `-1` when `v ≠ 0`, so a special orthogonal matrix is
> a product of an even number of them.
>
> It therefore suffices to join a product of two reflections, in `(ℝ ∙ v)ᗮ` and in `(ℝ ∙ w)ᗮ`,
> to the identity. If the segment from `w` to `v` avoids the origin, we move `w` to `v` along
> that segment, and use that a reflection squares to the identity. Otherwise `w` is a multiple
> of `v`, the two reflections agree, and their product is already the identity.

## ii. Key results

> - `Matrix.reflectionMatrix` is the matrix of the reflection in the hyperplane `(ℝ ∙ v)ᗮ`.
> - `Matrix.exists_list_prod_reflectionMatrix_of_mem_orthogonalGroup` writes every orthogonal
>   matrix as a product of reflection matrices of non-zero vectors.
> - `Matrix.isPathConnected_specialOrthogonalGroup` states that the special orthogonal group is
>   path connected as a subset of the matrices.
> - `Matrix.instPathConnectedSpaceSpecialOrthogonalGroup` is the corresponding instance.

## iv. References

> * None.

## A. Reflections in hyperplanes as continuous linear maps

**`Submodule.reflection_orthogonal_span_singleton_eq`**, a lemma, [line 72](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L72).

> The reflection in the hyperplane `(ℝ ∙ v)ᗮ` sends `x` to `x - (2 / ‖v‖ ^ 2) • ⟪v, x⟫ • v`,
> as an equality of continuous linear maps.

```lean
lemma reflection_orthogonal_span_singleton_eq (v : F) :
    ((ℝ ∙ v)ᗮ.reflection : F →L[ℝ] F) =
    ContinuousLinearMap.id ℝ F - (2 / ‖v‖ ^ 2) • (innerSL ℝ v).smulRight v
```

**`Submodule.continuousOn_reflection_orthogonal_span_singleton`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L84).

> The reflection in the hyperplane `(ℝ ∙ v)ᗮ`, as a continuous linear map, depends
> continuously on `v` away from the origin.

```lean
lemma continuousOn_reflection_orthogonal_span_singleton :
    ContinuousOn (fun v : F => ((ℝ ∙ v)ᗮ.reflection : F →L[ℝ] F)) {0}ᶜ
```

## B. Matrices of reflections

**`Matrix.reflectionMatrix`**, a def, [line 110](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L110).

> The matrix of the reflection in the hyperplane `(ℝ ∙ v)ᗮ` of `EuclideanSpace ℝ n`. It is the
> identity when `v = 0`, and the Householder matrix `1 - 2 v vᵀ / ‖v‖ ^ 2` otherwise.

```lean
noncomputable def reflectionMatrix (v : EuclideanSpace ℝ n) : Matrix n n ℝ
```

### B.1. Basic properties

**`Matrix.toEuclideanCLM_reflectionMatrix`**, a lemma, [line 121](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L121).

```lean
lemma toEuclideanCLM_reflectionMatrix (v : EuclideanSpace ℝ n) :
    toEuclideanCLM (n := n) (𝕜 := ℝ) (reflectionMatrix v) =
    ((ℝ ∙ v)ᗮ.reflection : EuclideanSpace ℝ n →L[ℝ] EuclideanSpace ℝ n)
```

**`Matrix.reflectionMatrix_zero`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L127).

```lean
lemma reflectionMatrix_zero : reflectionMatrix (0 : EuclideanSpace ℝ n) = 1
```

**`Matrix.reflectionMatrix_smul`**, a lemma, [line 134](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L134).

> The reflection matrix of `v` only depends on the line spanned by `v`.

```lean
lemma reflectionMatrix_smul {c : ℝ} (hc : c ≠ 0) (v : EuclideanSpace ℝ n) :
    reflectionMatrix (c • v) = reflectionMatrix v
```

**`Matrix.reflectionMatrix_mul_self`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L140).

> A reflection matrix squares to the identity.

```lean
lemma reflectionMatrix_mul_self (v : EuclideanSpace ℝ n) :
    reflectionMatrix v * reflectionMatrix v = 1
```

### B.2. Determinant, orthogonality and continuity

**`Matrix.reflectionMatrix_mem_orthogonalGroup`**, a lemma, [line 154](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L154).

```lean
lemma reflectionMatrix_mem_orthogonalGroup (v : EuclideanSpace ℝ n) :
    reflectionMatrix v ∈ orthogonalGroup n ℝ
```

**`Matrix.det_toEuclideanCLM`**, a lemma, [line 161](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L161).

> The determinant of a matrix is the determinant of the associated linear map on Euclidean
> space.

```lean
lemma det_toEuclideanCLM (A : Matrix n n ℝ) :
    LinearMap.det (toEuclideanCLM (n := n) (𝕜 := ℝ) A).toLinearMap = A.det
```

**`Matrix.det_reflectionMatrix`**, a lemma, [line 167](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L167).

> The reflection matrix of a non-zero vector has determinant `-1`.

```lean
lemma det_reflectionMatrix {v : EuclideanSpace ℝ n} (hv : v ≠ 0) :
    (reflectionMatrix v).det = -1
```

**`Matrix.reflectionMatrix_mul_reflectionMatrix_mem_specialOrthogonalGroup`**, a lemma, [line 175](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L175).

> A product of two reflection matrices of non-zero vectors is special orthogonal.

```lean
lemma reflectionMatrix_mul_reflectionMatrix_mem_specialOrthogonalGroup
    {v w : EuclideanSpace ℝ n} (hv : v ≠ 0) (hw : w ≠ 0) :
    reflectionMatrix v * reflectionMatrix w ∈ specialOrthogonalGroup n ℝ
```

**`Matrix.continuousOn_reflectionMatrix`**, a lemma, [line 183](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L183).

> The reflection matrix of `v` depends continuously on `v` away from the origin.

```lean
lemma continuousOn_reflectionMatrix :
    ContinuousOn (reflectionMatrix (n := n)) {0}ᶜ
```

**`Matrix.det_list_prod_reflectionMatrix`**, a lemma, [line 189](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L189).

```lean
lemma det_list_prod_reflectionMatrix (l : List (EuclideanSpace ℝ n)) (hl : ∀ v ∈ l, v ≠ 0) :
    (l.map reflectionMatrix).prod.det = (-1) ^ l.length
```

### B.3. Orthogonal matrices as products of reflection matrices

**`Matrix.exists_list_ne_zero_prod_reflectionMatrix_eq`**, a lemma, [line 204](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L204).

> The zero vectors can be removed from a product of reflection matrices.

```lean
lemma exists_list_ne_zero_prod_reflectionMatrix_eq (l : List (EuclideanSpace ℝ n)) :
    ∃ l' : List (EuclideanSpace ℝ n), (∀ v ∈ l', v ≠ 0) ∧
      (l'.map reflectionMatrix).prod = (l.map reflectionMatrix).prod
```

**`Matrix.exists_list_prod_reflectionMatrix_of_mem_orthogonalGroup`**, a lemma, [line 220](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L220).

> Every orthogonal matrix is a product of matrices of reflections in the hyperplanes
> orthogonal to non-zero vectors.

```lean
lemma exists_list_prod_reflectionMatrix_of_mem_orthogonalGroup {A : Matrix n n ℝ}
    (hA : A ∈ orthogonalGroup n ℝ) :
    ∃ l : List (EuclideanSpace ℝ n), (∀ v ∈ l, v ≠ 0) ∧ A = (l.map reflectionMatrix).prod
```

## C. Joining products of reflection matrices to the identity

### C.1. Products of two reflection matrices

**`Matrix.reflectionMatrix_eq_of_zero_mem_segment`**, a lemma, [line 253](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L253).

> If the origin lies on the segment between two non-zero vectors, then their reflection
> matrices agree.

```lean
lemma reflectionMatrix_eq_of_zero_mem_segment {v w : EuclideanSpace ℝ n}
    (hv : v ≠ 0) (hw : w ≠ 0) (h : (0 : EuclideanSpace ℝ n) ∈ segment ℝ w v) :
    reflectionMatrix w = reflectionMatrix v
```

**`Matrix.joinedIn_one_reflectionMatrix_mul_reflectionMatrix`**, a lemma, [line 263](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L263).

> A product of two reflection matrices of non-zero vectors is joined to the identity within
> the special orthogonal group.

```lean
lemma joinedIn_one_reflectionMatrix_mul_reflectionMatrix {v w : EuclideanSpace ℝ n}
    (hv : v ≠ 0) (hw : w ≠ 0) :
    JoinedIn (specialOrthogonalGroup n ℝ : Set (Matrix n n ℝ)) 1
      (reflectionMatrix v * reflectionMatrix w)
```

### C.2. Products of lists of reflection matrices

## D. The special orthogonal group is path connected

**`Matrix.isPathConnected_specialOrthogonalGroup`**, a lemma, [line 321](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L321).

> The real special orthogonal group is path connected, as a subset of the matrices.

```lean
lemma isPathConnected_specialOrthogonalGroup :
    IsPathConnected (specialOrthogonalGroup n ℝ : Set (Matrix n n ℝ))
```

**`Matrix.instPathConnectedSpaceSpecialOrthogonalGroup`**, an instance, [line 331](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean#L331).

> The real special orthogonal group is a path connected space.

```lean
instance instPathConnectedSpaceSpecialOrthogonalGroup :
    PathConnectedSpace (specialOrthogonalGroup n ℝ)
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/SpecialOrthogonal.lean)
